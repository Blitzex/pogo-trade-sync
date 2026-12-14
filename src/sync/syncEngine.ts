import { diffFilterConfigs } from '../engine/pogoFilterEngine';
import {
  createEmptyHundoState,
  createEmptyShinyState,
  migrateCategoryState,
} from '../services/storageService';
import type { MemberSnapshot, SyncRoomConfig } from '../types/appTypes';
import { InstantRoomSyncClient, DEFAULT_INSTANT_RELAYS } from './instantRoomSync';
import { normalizeRoomCode } from './roomCrypto';

export type ConnectionState = 'offline' | 'connecting' | 'live' | 'polling' | 'error';

export interface RemoteUpdateEvent {
  memberId: string;
  snapshot: MemberSnapshot;
  summary: string;
  category: 'hundo' | 'shiny' | 'costume' | 'sync';
}

export interface SyncClientCallbacks {
  onStatusChange: (status: ConnectionState, message?: string) => void;
  onMembersSnapshot: (members: Record<string, MemberSnapshot>) => void;
  onRemoteUpdate: (event: RemoteUpdateEvent) => void;
  onOwnCloudSnapshot?: (snapshot: MemberSnapshot) => void;
  onRoomFull?: (maxMembers: number, activeCount: number) => void;
}

function sanitizePathSegment(raw: string): string {
  return (
    raw
      .trim()
      .toLowerCase()
      .replace(/[^a-z0-9_-]/g, '-')
      .replace(/-+/g, '-')
      .replace(/^-|-$/g, '') || 'default'
  );
}

export function normalizeBaseUrl(url: string): string {
  return url.trim().replace(/\/+$/, '');
}

/**
 * Builds the REST URL for Firebase Realtime Database or Custom Relay Server.
 */
export function buildRoomUrl(config: SyncRoomConfig, memberId?: string): string {
  const base = normalizeBaseUrl(config.endpointUrl);
  const rawRoom = config.roomPassword?.trim()
    ? `${config.roomCode.trim()}-${config.roomPassword.trim()}`
    : config.roomCode;
  const room = sanitizePathSegment(rawRoom);
  const suffix = memberId
    ? `/rooms/${encodeURIComponent(room)}/members/${encodeURIComponent(sanitizePathSegment(memberId))}.json`
    : `/rooms/${encodeURIComponent(room)}/members.json`;
  const authQuery = config.authSecret?.trim()
    ? `?auth=${encodeURIComponent(config.authSecret.trim())}`
    : '';
  return `${base}${suffix}${authQuery}`;
}

export function encodeRoomInviteCode(config: SyncRoomConfig): string {
  if (config.mode === 'instant') {
    return normalizeRoomCode(config.roomCode);
  }
  const payload = {
    m: config.mode,
    u: normalizeBaseUrl(config.endpointUrl),
    r: config.roomCode.trim(),
    s: config.authSecret?.trim() || '',
  };
  const json = JSON.stringify(payload);
  const b64 =
    typeof btoa === 'function'
      ? btoa(unescape(encodeURIComponent(json)))
      : Buffer.from(json, 'utf-8').toString('base64');
  return `POGO-SYNC:${b64}`;
}

/**
 * Accepts EITHER:
 * - A simple in-app room code like `PIKA-7K4M` (Instant Zero-Config Room)
 * - Or a legacy `POGO-SYNC:<base64>` code (Firebase / Custom Server)
 */
export function decodeRoomInviteCode(code: string):
  | {
      ok: true;
      config: SyncRoomConfig;
    }
  | {
      ok: false;
      error: string;
    } {
  const trimmed = code.trim();
  if (!trimmed) {
    return { ok: false, error: 'Introduce un código de sala válido.' };
  }

  if (trimmed.startsWith('POGO-SYNC:')) {
    try {
      const b64 = trimmed.slice('POGO-SYNC:'.length).trim();
      const json =
        typeof atob === 'function'
          ? decodeURIComponent(escape(atob(b64)))
          : Buffer.from(b64, 'base64').toString('utf-8');
      const parsed = JSON.parse(json) as { m?: string; u?: string; r?: string; s?: string };
      if (!parsed.u || !parsed.r || (parsed.m !== 'firebase' && parsed.m !== 'custom')) {
        return { ok: false, error: 'Código de sala incompleto o no válido.' };
      }
      return {
        ok: true,
        config: {
          mode: parsed.m,
          endpointUrl: normalizeBaseUrl(parsed.u),
          roomCode: parsed.r,
          authSecret: parsed.s || '',
          pollIntervalMs: 8000,
        },
      };
    } catch {
      return { ok: false, error: 'No se pudo leer el código de invitación.' };
    }
  }

  // Simple instant room code (e.g. PIKA-7K4M or any 4+ char room key)
  const normalized = normalizeRoomCode(trimmed);
  if (normalized.length < 4) {
    return {
      ok: false,
      error: 'El código de sala debe tener al menos 4 caracteres (ej: PIKA-7K4M).',
    };
  }

  return {
    ok: true,
    config: {
      mode: 'instant',
      endpointUrl: '',
      roomCode: normalized,
      authSecret: '',
      pollIntervalMs: 8000,
    },
  };
}

/**
 * Strict anti-symmetric freshness check so two slightly divergent snapshots from
 * different relays can NEVER ping-pong back and forth in an infinite update loop.
 */
export function isSnapshotStrictlyNewer(
  prev: MemberSnapshot | undefined,
  next: MemberSnapshot
): boolean {
  if (!prev) return true;
  if (next.updatedAt !== prev.updatedAt) {
    return next.updatedAt > prev.updatedAt;
  }
  return next.version > prev.version;
}

function normalizeRemoteSnapshot(raw: MemberSnapshot): MemberSnapshot {
  return {
    ...raw,
    hundo: migrateCategoryState(raw.hundo, createEmptyHundoState()),
    shiny: migrateCategoryState(raw.shiny, createEmptyShinyState()),
  };
}

export function summarizeMemberDiff(
  prev: MemberSnapshot | undefined,
  next: MemberSnapshot
): {
  summary: string;
  category: 'hundo' | 'shiny' | 'costume' | 'sync';
} | null {
  if (!prev) {
    return {
      summary: `${next.profile.username} se conectó a la sala`,
      category: 'sync',
    };
  }

  const hundoDiff = diffFilterConfigs(prev.hundo.filter, next.hundo.filter);
  const shinyDiff = diffFilterConfigs(prev.shiny.filter, next.shiny.filter);

  const prevHundoCostumes = JSON.stringify(prev.hundo.costumeStatuses ?? {});
  const nextHundoCostumes = JSON.stringify(next.hundo.costumeStatuses ?? {});
  const prevShinyCostumes = JSON.stringify(prev.shiny.costumeStatuses ?? {});
  const nextShinyCostumes = JSON.stringify(next.shiny.costumeStatuses ?? {});
  const costumeChanged =
    prevHundoCostumes !== nextHundoCostumes || prevShinyCostumes !== nextShinyCostumes;

  const formsOrUnownChanged =
    JSON.stringify(prev.hundo.formsObtained ?? {}) !== JSON.stringify(next.hundo.formsObtained ?? {}) ||
    JSON.stringify(prev.shiny.formsObtained ?? {}) !== JSON.stringify(next.shiny.formsObtained ?? {}) ||
    JSON.stringify(prev.hundo.unownObtained ?? {}) !== JSON.stringify(next.hundo.unownObtained ?? {}) ||
    JSON.stringify(prev.shiny.unownObtained ?? {}) !== JSON.stringify(next.shiny.unownObtained ?? {});

  const offersChanged =
    JSON.stringify(prev.offers ?? []) !== JSON.stringify(next.offers ?? []);

  const competitionChanged =
    JSON.stringify(prev.competition?.myCountsByDay ?? {}) !==
    JSON.stringify(next.competition?.myCountsByDay ?? {});

  if (hundoDiff.totalChanges > 0) {
    const parts: string[] = [];
    if (hundoDiff.addedDex.length) parts.push(`+${hundoDiff.addedDex.length} Pokémon`);
    if (hundoDiff.removedDex.length) parts.push(`-${hundoDiff.removedDex.length} Pokémon`);
    if (hundoDiff.addedVivillon.length) parts.push(`+${hundoDiff.addedVivillon.length} Vivillon`);
    if (hundoDiff.removedVivillon.length) parts.push(`-${hundoDiff.removedVivillon.length} Vivillon`);
    if (hundoDiff.addedTags.length || hundoDiff.removedTags.length) parts.push('etiquetas');
    return {
      summary: `${next.profile.username} actualizó Cienes (100%): ${parts.join(', ')}`,
      category: 'hundo',
    };
  }

  if (shinyDiff.totalChanges > 0) {
    const parts: string[] = [];
    if (shinyDiff.addedDex.length) parts.push(`+${shinyDiff.addedDex.length} Pokémon`);
    if (shinyDiff.removedDex.length) parts.push(`-${shinyDiff.removedDex.length} Pokémon`);
    if (shinyDiff.addedVivillon.length) parts.push(`+${shinyDiff.addedVivillon.length} Vivillon`);
    if (shinyDiff.removedVivillon.length) parts.push(`-${shinyDiff.removedVivillon.length} Vivillon`);
    if (shinyDiff.addedTags.length || shinyDiff.removedTags.length) parts.push('etiquetas');
    return {
      summary: `${next.profile.username} actualizó Shinies: ${parts.join(', ')}`,
      category: 'shiny',
    };
  }

  if (costumeChanged) {
    return {
      summary: `${next.profile.username} actualizó sus excepciones de disfraces`,
      category: 'costume',
    };
  }

  if (formsOrUnownChanged) {
    return {
      summary: `${next.profile.username} actualizó Formas / Unown`,
      category: 'sync',
    };
  }

  if (offersChanged) {
    return {
      summary: `${next.profile.username} actualizó su lista de Ofrezco`,
      category: 'sync',
    };
  }

  if (competitionChanged) {
    return {
      summary: `${next.profile.username} actualizó su marcador de Competición 8h`,
      category: 'sync',
    };
  }

  // Zero real content changes -> NEVER repeat an old stale `lastChangeNote`!
  return null;
}

/**
 * Unified cross-network real-time sync client supporting:
 * 1. `instant` (DEFAULT): Zero-config encrypted rooms created 100% inside the app.
 * 2. `firebase` / `custom`: Optional REST + SSE backend for advanced users.
 * 3. `offline`: Pure local mode.
 */
export class RoomSyncClient {
  private config: SyncRoomConfig;
  private myMemberId: string;
  private callbacks: SyncClientCallbacks;
  private instantClient: InstantRoomSyncClient | null = null;
  private eventSource: EventSource | null = null;
  private pollTimer: ReturnType<typeof setInterval> | null = null;
  private reconnectTimer: ReturnType<typeof setTimeout> | null = null;
  private knownMembers: Record<string, MemberSnapshot> = {};
  private lastNotifiedKey = new Map<string, string>();
  private queuedSnapshot: MemberSnapshot | null = null;
  private disposed = false;
  private hasInitialLoad = false;
  private roomFullBlocked = false;
  private memberEmitTimer: ReturnType<typeof setTimeout> | null = null;

  constructor(
    config: SyncRoomConfig,
    myMemberId: string,
    callbacks: SyncClientCallbacks,
    initialKnownMembers: Record<string, MemberSnapshot> = {}
  ) {
    this.config = config;
    this.myMemberId = sanitizePathSegment(myMemberId);
    this.callbacks = callbacks;
    const normalizedInit: Record<string, MemberSnapshot> = {};
    for (const [k, snap] of Object.entries(initialKnownMembers)) {
      if (snap && snap.profile && snap.hundo && snap.shiny) {
        const clean = normalizeRemoteSnapshot(snap);
        normalizedInit[k] = clean;
        this.lastNotifiedKey.set(k, `${clean.updatedAt}:${clean.version}`);
      }
    }
    this.knownMembers = normalizedInit;
  }

  private getEffectiveRoomKey(): string {
    const code = this.config.roomCode.trim();
    const pwd = this.config.roomPassword?.trim();
    return pwd ? `${code}::${pwd}` : code;
  }

  private checkRoomCapacity(membersMap: Record<string, MemberSnapshot>): boolean {
    let declaredLimit = this.config.maxMembers ?? 0;
    for (const snap of Object.values(membersMap)) {
      if (snap.roomMeta?.maxMembers && snap.roomMeta.maxMembers > 0) {
        declaredLimit =
          declaredLimit > 0
            ? Math.min(declaredLimit, snap.roomMeta.maxMembers)
            : snap.roomMeta.maxMembers;
      }
    }
    if (declaredLimit <= 0) {
      this.roomFullBlocked = false;
      return true;
    }
    const memberIds = new Set(Object.keys(membersMap).map((k) => sanitizePathSegment(k)));
    if (memberIds.has(this.myMemberId)) {
      this.roomFullBlocked = false;
      return true;
    }
    if (memberIds.size >= declaredLimit) {
      this.roomFullBlocked = true;
      this.callbacks.onStatusChange(
        'error',
        `Sala llena (${memberIds.size}/${declaredLimit} miembros)`
      );
      this.callbacks.onRoomFull?.(declaredLimit, memberIds.size);
      return false;
    }
    this.roomFullBlocked = false;
    return true;
  }

  private emitRemoteMembers(): void {
    const remoteOnly: Record<string, MemberSnapshot> = {};
    for (const [key, snap] of Object.entries(this.knownMembers)) {
      if (sanitizePathSegment(key) !== this.myMemberId) {
        remoteOnly[key] = snap;
      }
    }
    // Debounce bursty multi-user updates slightly when room has >4 members to avoid React thrashing
    const count = Object.keys(remoteOnly).length;
    if (count > 4) {
      if (this.memberEmitTimer) clearTimeout(this.memberEmitTimer);
      this.memberEmitTimer = setTimeout(() => {
        this.memberEmitTimer = null;
        if (!this.disposed) {
          this.callbacks.onMembersSnapshot(remoteOnly);
        }
      }, 150);
    } else {
      this.callbacks.onMembersSnapshot(remoteOnly);
    }
  }

  public start(): void {
    this.disposed = false;
    this.roomFullBlocked = false;

    if (this.config.mode === 'offline' || !this.config.roomCode.trim()) {
      this.callbacks.onStatusChange('offline', 'Modo local (sin sala)');
      return;
    }

    if (this.config.mode === 'instant') {
      this.instantClient = new InstantRoomSyncClient(
        this.getEffectiveRoomKey(),
        this.myMemberId,
        {
          onStatusChange: (st, msg) => {
            if (!this.roomFullBlocked) this.callbacks.onStatusChange(st, msg);
          },
          onSnapshotReceived: (memberId, snapshot, isOwnEcho) => {
            if (isOwnEcho) {
              this.callbacks.onOwnCloudSnapshot?.(snapshot);
              return;
            }
            this.handleSingleMemberUpdate(memberId, snapshot);
          },
        },
        this.config.customRelays ?? DEFAULT_INSTANT_RELAYS
      );
      void this.instantClient.start();
      // After initial burst window (1.8s), treat subsequent incoming updates as live notifications
      setTimeout(() => {
        this.hasInitialLoad = true;
      }, 1800);
      return;
    }

    if (!this.config.endpointUrl.trim()) {
      this.callbacks.onStatusChange('offline', 'Falta URL de servidor');
      return;
    }

    this.callbacks.onStatusChange('connecting', 'Conectando con el servidor...');
    void this.fetchOnce();
    if (!this.isStatelessRestBackend()) {
      this.connectSSE();
    }
    this.startFallbackPolling();
  }

  private isStatelessRestBackend(): boolean {
    const u = this.config.endpointUrl.toLowerCase();
    return this.config.mode === 'custom' && u.includes('.workers.dev');
  }

  public stop(): void {
    this.disposed = true;
    if (this.memberEmitTimer) {
      clearTimeout(this.memberEmitTimer);
      this.memberEmitTimer = null;
    }
    if (this.instantClient) {
      this.instantClient.stop();
      this.instantClient = null;
    }
    if (this.eventSource) {
      this.eventSource.close();
      this.eventSource = null;
    }
    if (this.pollTimer) {
      clearInterval(this.pollTimer);
      this.pollTimer = null;
    }
    if (this.reconnectTimer) {
      clearTimeout(this.reconnectTimer);
      this.reconnectTimer = null;
    }
  }

  public async pushSnapshot(snapshot: MemberSnapshot): Promise<boolean> {
    if (this.config.mode === 'offline' || this.roomFullBlocked) return false;

    if (this.config.mode === 'instant' && this.instantClient) {
      return this.instantClient.pushSnapshot(snapshot);
    }

    if (!this.config.endpointUrl.trim()) return false;

    const url = buildRoomUrl(this.config, this.myMemberId);
    try {
      const res = await fetch(url, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(snapshot),
      });
      if (res.status === 403) {
        this.roomFullBlocked = true;
        this.callbacks.onStatusChange('error', 'Sala llena: límite de miembros alcanzado');
        this.callbacks.onRoomFull?.(this.config.maxMembers ?? 0, Object.keys(this.knownMembers).length);
        return false;
      }
      if (!res.ok) {
        throw new Error(`HTTP ${res.status}`);
      }
      this.queuedSnapshot = null;
      return true;
    } catch {
      this.queuedSnapshot = snapshot;
      this.callbacks.onStatusChange('error', 'Sin conexión: cambios en cola local');
      return false;
    }
  }

  public async fetchOnce(): Promise<Record<string, MemberSnapshot> | null> {
    if (this.config.mode === 'offline') return null;

    if (this.config.mode === 'instant' && this.instantClient) {
      this.instantClient.requestRefresh();
      return this.knownMembers;
    }

    if (!this.config.endpointUrl.trim()) return null;
    const url = buildRoomUrl(this.config);
    try {
      const res = await fetch(url, {
        method: 'GET',
        headers: { Accept: 'application/json' },
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = (await res.json()) as Record<string, MemberSnapshot> | null;
      this.handleIncomingMembers(data ?? {});
      if (this.queuedSnapshot) {
        const pending = this.queuedSnapshot;
        await this.pushSnapshot(pending);
      }
      if (this.isStatelessRestBackend()) {
        this.callbacks.onStatusChange('live', 'Conectado al servidor');
      } else if (!this.eventSource || this.eventSource.readyState !== 1) {
        this.callbacks.onStatusChange('polling', 'Sincronizado (actualización periódica)');
      }
      return data ?? {};
    } catch {
      this.callbacks.onStatusChange('error', 'Error al conectar con la sala');
      return null;
    }
  }

  private connectSSE(): void {
    if (this.disposed || typeof EventSource === 'undefined') return;
    if (this.eventSource) {
      this.eventSource.close();
      this.eventSource = null;
    }

    const url = buildRoomUrl(this.config);
    try {
      const es = new EventSource(url);
      this.eventSource = es;

      es.onopen = () => {
        if (this.disposed) return;
        this.callbacks.onStatusChange('live', 'En vivo (tiempo real)');
        if (this.queuedSnapshot) {
          void this.pushSnapshot(this.queuedSnapshot);
        }
      };

      const handleEvent = (ev: MessageEvent) => {
        if (this.disposed || !ev.data || ev.data === 'null') return;
        try {
          const parsed = JSON.parse(ev.data) as { path?: string; data?: unknown };
          this.applyFirebaseSsePayload(parsed.path ?? '/', parsed.data);
        } catch {
          // ignore malformed keep-alive packets
        }
      };

      es.addEventListener('put', handleEvent as EventListener);
      es.addEventListener('patch', handleEvent as EventListener);

      es.onerror = () => {
        if (this.disposed) return;
        es.close();
        this.eventSource = null;
        this.callbacks.onStatusChange('polling', 'Reconectando tiempo real...');
        if (!this.reconnectTimer) {
          this.reconnectTimer = setTimeout(() => {
            this.reconnectTimer = null;
            if (!this.disposed) this.connectSSE();
          }, 5000);
        }
      };
    } catch {
      this.callbacks.onStatusChange('polling', 'Sincronización por sondeo');
    }
  }

  private startFallbackPolling(): void {
    if (this.pollTimer) clearInterval(this.pollTimer);
    const memberCount = Object.keys(this.knownMembers).length;
    const baseInterval = Math.max(3000, this.config.pollIntervalMs ?? 8000);
    // Scale polling interval gracefully as room size grows to save battery and bandwidth
    const adaptiveInterval = Math.round(baseInterval * (1 + Math.min(2, memberCount / 8)));
    this.pollTimer = setInterval(() => {
      if (this.disposed) return;
      if (typeof document !== 'undefined' && document.hidden) return;
      if (!this.eventSource || this.eventSource.readyState !== 1 || this.queuedSnapshot) {
        void this.fetchOnce();
      }
    }, adaptiveInterval);
  }

  private applyFirebaseSsePayload(path: string, data: unknown): void {
    if (path === '/' || path === '') {
      this.handleIncomingMembers((data as Record<string, MemberSnapshot>) ?? {});
      return;
    }
    const clean = path.replace(/^\/+/, '');
    const segments = clean.split('/');
    if (segments.length === 1 && data && typeof data === 'object') {
      const memberId = segments[0];
      const nextMap = { ...this.knownMembers, [memberId]: data as MemberSnapshot };
      this.handleIncomingMembers(nextMap);
      return;
    }
    void this.fetchOnce();
  }

  private maybeEmitNotification(
    id: string,
    prev: MemberSnapshot | undefined,
    snapshot: MemberSnapshot
  ): void {
    if (!this.hasInitialLoad) return;
    const fp = `${snapshot.updatedAt}:${snapshot.version}`;
    if (this.lastNotifiedKey.get(id) === fp) return;

    // Suppress stale historical snapshots (>2 min old) arriving late from slow/reconnected relays
    const ageMs = Date.now() - snapshot.updatedAt;
    if (!prev && ageMs > 120_000) {
      this.lastNotifiedKey.set(id, fp);
      return;
    }

    const diff = summarizeMemberDiff(prev, snapshot);
    this.lastNotifiedKey.set(id, fp);
    if (!diff) return;

    this.callbacks.onRemoteUpdate({
      memberId: id,
      snapshot,
      summary: diff.summary,
      category: diff.category,
    });
  }

  private handleSingleMemberUpdate(id: string, rawSnapshot: MemberSnapshot): void {
    const snapshot = normalizeRemoteSnapshot(rawSnapshot);
    const prev = this.knownMembers[id];
    if (!isSnapshotStrictlyNewer(prev, snapshot)) return;

    this.knownMembers = { ...this.knownMembers, [id]: snapshot };
    this.checkRoomCapacity(this.knownMembers);
    this.maybeEmitNotification(id, prev, snapshot);
    this.emitRemoteMembers();
  }

  private handleIncomingMembers(incoming: Record<string, MemberSnapshot>): void {
    const validMembers: Record<string, MemberSnapshot> = {};

    for (const [id, rawSnapshot] of Object.entries(incoming)) {
      if (!rawSnapshot || !rawSnapshot.profile || !rawSnapshot.hundo || !rawSnapshot.shiny) continue;
      const snapshot = normalizeRemoteSnapshot(rawSnapshot);
      validMembers[id] = snapshot;

      const isOtherUser = sanitizePathSegment(id) !== this.myMemberId;
      const prev = this.knownMembers[id];
      const isNewer = isSnapshotStrictlyNewer(prev, snapshot);

      if (!isOtherUser && isNewer) {
        this.callbacks.onOwnCloudSnapshot?.(snapshot);
      }

      if (isOtherUser && isNewer) {
        this.maybeEmitNotification(id, prev, snapshot);
      }
    }

    this.knownMembers = validMembers;
    this.hasInitialLoad = true;
    this.checkRoomCapacity(validMembers);
    this.emitRemoteMembers();
  }
}
