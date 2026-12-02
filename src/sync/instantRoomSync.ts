import { finalizeEvent, verifyEvent, type Event as NostrEvent } from 'nostr-tools';
import {
  decryptRoomPayload,
  deriveRoomSecrets,
  encryptRoomPayload,
  type RoomSecrets,
} from './roomCrypto';
import type { MemberSnapshot } from '../types/appTypes';
import type { ConnectionState } from './syncEngine';

export const DEFAULT_INSTANT_RELAYS = [
  'wss://relay.damus.io',
  'wss://nos.lol',
  'wss://relay.primal.net',
];

export interface InstantSyncCallbacks {
  onStatusChange: (status: ConnectionState, message: string) => void;
  onSnapshotReceived: (memberId: string, snapshot: MemberSnapshot, isOwnEcho: boolean) => void;
}

interface RelaySlot {
  url: string;
  ws: WebSocket | null;
  connected: boolean;
  reconnectTimer: ReturnType<typeof setTimeout> | null;
  backoffMs: number;
}

/**
 * Zero-config, end-to-end encrypted real-time cloud sync using NIP-33
 * Parameterized Replaceable Events (`kind: 30078`) across redundant public relays.
 * - Zero external accounts, API keys, or console setup.
 * - Real-time WebSocket push (<200ms across Madrid <-> Sevilla).
 * - Persistent latest-state storage on relays even while one phone is offline.
 */
export class InstantRoomSyncClient {
  private roomCode: string;
  private myMemberId: string;
  private relayUrls: string[];
  private callbacks: InstantSyncCallbacks;
  private secrets: RoomSecrets | null = null;
  private slots: RelaySlot[] = [];
  private disposed = false;
  private paused = false;
  private pauseTimer: ReturnType<typeof setTimeout> | null = null;
  private visibilityListener: (() => void) | null = null;
  private queuedEvent: NostrEvent | null = null;
  private seenEventIds = new Set<string>();
  private latestEventTimeByMember = new Map<string, number>();
  private subCounter = 0;

  constructor(
    roomCode: string,
    myMemberId: string,
    callbacks: InstantSyncCallbacks,
    relayUrls: string[] = DEFAULT_INSTANT_RELAYS
  ) {
    this.roomCode = roomCode;
    this.myMemberId = myMemberId
      .trim()
      .toLowerCase()
      .replace(/[^a-z0-9_-]/g, '-') || 'trainer';
    this.callbacks = callbacks;
    this.relayUrls = relayUrls;
  }

  public async start(): Promise<void> {
    this.disposed = false;
    this.callbacks.onStatusChange('connecting', 'Conectando sala instantánea...');

    try {
      this.secrets = await deriveRoomSecrets(this.roomCode, this.myMemberId);
    } catch {
      this.callbacks.onStatusChange('error', 'No se pudo inicializar el cifrado de la sala');
      return;
    }

    if (this.disposed) return;

    this.slots = this.relayUrls.map((url) => ({
      url,
      ws: null,
      connected: false,
      reconnectTimer: null,
      backoffMs: 2000,
    }));

    for (const slot of this.slots) {
      this.connectSlot(slot);
    }

    // Battery optimization: pause WebSockets 12s after app goes to background (e.g. while playing Pokémon GO),
    // and reconnect immediately when returning to the app.
    if (typeof document !== 'undefined' && !this.visibilityListener) {
      this.visibilityListener = () => {
        if (this.disposed) return;
        if (document.hidden) {
          if (!this.pauseTimer) {
            this.pauseTimer = setTimeout(() => {
              this.pauseTimer = null;
              if (!this.disposed && document.hidden) {
                this.pauseConnections();
              }
            }, 12_000);
          }
        } else {
          if (this.pauseTimer) {
            clearTimeout(this.pauseTimer);
            this.pauseTimer = null;
          }
          if (this.paused) {
            this.resumeConnections();
          }
        }
      };
      document.addEventListener('visibilitychange', this.visibilityListener);
    }
  }

  private pauseConnections(): void {
    this.paused = true;
    for (const slot of this.slots) {
      if (slot.reconnectTimer) {
        clearTimeout(slot.reconnectTimer);
        slot.reconnectTimer = null;
      }
      if (slot.ws) {
        try {
          slot.ws.close();
        } catch {
          // ignore
        }
        slot.ws = null;
      }
      slot.connected = false;
    }
  }

  private resumeConnections(): void {
    this.paused = false;
    for (const slot of this.slots) {
      slot.backoffMs = 2000;
      if (!slot.ws && !slot.reconnectTimer) {
        this.connectSlot(slot);
      }
    }
  }

  public stop(): void {
    this.disposed = true;
    this.paused = false;
    if (this.pauseTimer) {
      clearTimeout(this.pauseTimer);
      this.pauseTimer = null;
    }
    if (typeof document !== 'undefined' && this.visibilityListener) {
      document.removeEventListener('visibilitychange', this.visibilityListener);
      this.visibilityListener = null;
    }
    for (const slot of this.slots) {
      if (slot.reconnectTimer) {
        clearTimeout(slot.reconnectTimer);
        slot.reconnectTimer = null;
      }
      if (slot.ws) {
        try {
          slot.ws.close();
        } catch {
          // ignore
        }
        slot.ws = null;
      }
      slot.connected = false;
    }
    this.slots = [];
  }

  public requestRefresh(): void {
    if (this.disposed || !this.secrets) return;
    for (const slot of this.slots) {
      if (slot.ws && slot.connected && slot.ws.readyState === 1) {
        this.sendSubscription(slot);
      } else if (!slot.ws && !slot.reconnectTimer) {
        this.connectSlot(slot);
      }
    }
  }

  public async pushSnapshot(snapshot: MemberSnapshot): Promise<boolean> {
    if (this.disposed) return false;
    if (!this.secrets) {
      this.secrets = await deriveRoomSecrets(this.roomCode, this.myMemberId);
    }

    const encrypted = await encryptRoomPayload(
      JSON.stringify(snapshot),
      this.secrets.aesKeyBytes
    );

    const event = finalizeEvent(
      {
        kind: 30078,
        created_at: Math.floor(Date.now() / 1000),
        tags: [
          ['d', `${this.secrets.roomTag}:${this.myMemberId}`],
          ['t', this.secrets.roomTag],
          ['m', this.myMemberId],
        ],
        content: encrypted,
      },
      this.secrets.memberSecretKey
    );

    this.seenEventIds.add(event.id);
    this.queuedEvent = event;

    let sentCount = 0;
    for (const slot of this.slots) {
      if (slot.ws && slot.connected && slot.ws.readyState === 1) {
        try {
          slot.ws.send(JSON.stringify(['EVENT', event]));
          sentCount++;
        } catch {
          // will retry on reconnect
        }
      }
    }

    if (sentCount > 0) {
      return true;
    }
    this.updateAggregateStatus();
    return false;
  }

  private connectSlot(slot: RelaySlot): void {
    if (this.disposed || this.paused || typeof WebSocket === 'undefined') return;
    try {
      const ws = new WebSocket(slot.url);
      slot.ws = ws;

      ws.onopen = () => {
        if (this.disposed) {
          ws.close();
          return;
        }
        slot.connected = true;
        slot.backoffMs = 2000;
        this.updateAggregateStatus();
        this.sendSubscription(slot);

        // Flush any queued event immediately on connect
        if (this.queuedEvent) {
          try {
            ws.send(JSON.stringify(['EVENT', this.queuedEvent]));
          } catch {
            // ignore
          }
        }
      };

      ws.onmessage = (msgEvent) => {
        if (this.disposed) return;
        void this.handleRelayMessage(slot, String(msgEvent.data ?? ''));
      };

      ws.onerror = () => {
        // onclose will handle reconnect
      };

      ws.onclose = () => {
        slot.connected = false;
        slot.ws = null;
        if (this.disposed || this.paused) return;
        this.updateAggregateStatus();
        const delay = slot.backoffMs;
        slot.backoffMs = Math.min(slot.backoffMs * 2, 60_000);
        slot.reconnectTimer = setTimeout(() => {
          slot.reconnectTimer = null;
          if (!this.disposed && !this.paused) this.connectSlot(slot);
        }, delay);
      };
    } catch {
      slot.connected = false;
      this.updateAggregateStatus();
    }
  }

  private sendSubscription(slot: RelaySlot): void {
    if (!slot.ws || !this.secrets || slot.ws.readyState !== 1) return;
    const subId = `pts-${++this.subCounter}`;
    try {
      slot.ws.send(
        JSON.stringify([
          'REQ',
          subId,
          {
            kinds: [30078],
            '#t': [this.secrets.roomTag],
            limit: 50,
          },
        ])
      );
    } catch {
      // ignore
    }
  }

  private async handleRelayMessage(_slot: RelaySlot, raw: string): Promise<void> {
    if (!this.secrets) return;
    let parsed: unknown;
    try {
      parsed = JSON.parse(raw);
    } catch {
      return;
    }
    if (!Array.isArray(parsed) || parsed.length < 2) return;

    const [type, , payload] = parsed;

    if (type === 'OK' && parsed[2] === true && this.queuedEvent && parsed[1] === this.queuedEvent.id) {
      // Confirmed persisted on at least one relay
      return;
    }

    if (type !== 'EVENT' || !payload || typeof payload !== 'object') return;
    const ev = payload as NostrEvent;
    if (!ev.id || this.seenEventIds.has(ev.id)) return;
    this.seenEventIds.add(ev.id);

    // Keep seen set bounded
    if (this.seenEventIds.size > 500) {
      const first = this.seenEventIds.values().next().value;
      if (first) this.seenEventIds.delete(first);
    }

    const mTagPre = ev.tags.find((t) => t[0] === 'm')?.[1];
    if (mTagPre) {
      const cleanPre = mTagPre.trim().toLowerCase().replace(/[^a-z0-9_-]/g, '-');
      const prevTs = this.latestEventTimeByMember.get(cleanPre) ?? 0;
      if (typeof ev.created_at === 'number' && ev.created_at < prevTs) {
        return; // Drop stale older replaceable event coming from a lagging relay
      }
    }

    try {
      if (!verifyEvent(ev)) return;
    } catch {
      return;
    }

    const decrypted = await decryptRoomPayload(ev.content, this.secrets.aesKeyBytes);
    if (!decrypted) return;

    let snapshot: MemberSnapshot;
    try {
      snapshot = JSON.parse(decrypted) as MemberSnapshot;
    } catch {
      return;
    }

    if (!snapshot?.profile?.id || !snapshot.hundo || !snapshot.shiny) return;

    const dTag = ev.tags.find((t) => t[0] === 'd')?.[1] ?? '';
    const mTag = ev.tags.find((t) => t[0] === 'm')?.[1];
    const memberId =
      mTag ||
      (dTag.includes(':') ? dTag.split(':').pop() : null) ||
      snapshot.profile.id;

    const cleanMemberId = memberId
      .trim()
      .toLowerCase()
      .replace(/[^a-z0-9_-]/g, '-');

    if (typeof ev.created_at === 'number') {
      const prevTs = this.latestEventTimeByMember.get(cleanMemberId) ?? 0;
      if (ev.created_at < prevTs) return;
      this.latestEventTimeByMember.set(cleanMemberId, ev.created_at);
    }

    const isOwnEcho = cleanMemberId === this.myMemberId;
    this.callbacks.onSnapshotReceived(cleanMemberId, snapshot, isOwnEcho);
  }

  private updateAggregateStatus(): void {
    const total = this.slots.length;
    const active = this.slots.filter((s) => s.connected).length;
    if (active > 0) {
      this.callbacks.onStatusChange(
        'live',
        `En vivo (${active}/${total} servidores)`
      );
    } else {
      this.callbacks.onStatusChange(
        'connecting',
        'Reconectando con la sala...'
      );
    }
  }
}
