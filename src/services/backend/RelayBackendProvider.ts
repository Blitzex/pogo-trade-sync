import { finalizeEvent, getPublicKey, type Event as NostrEvent } from 'nostr-tools';
import { RoomSyncClient } from '../../sync/syncEngine';
import { DEFAULT_INSTANT_RELAYS } from '../../sync/instantRoomSync';
import { decryptRoomPayload, deriveRoomSecrets, encryptRoomPayload } from '../../sync/roomCrypto';
import { normalizeProfileName } from '../storageService';
import type { BugReportItem, MemberSnapshot, SyncRoomConfig } from '../../types/appTypes';
import type {
  BackendProviderBundle,
  BugReportProvider,
  DataCatalogManifest,
  DataCatalogProvider,
  ProfileCheckResult,
  ProfileClaimRecord,
  ProfileRegistryProvider,
  RoomSyncProvider,
  TelemetryBatchPayload,
  TelemetryProvider,
  VivillonDirectoryEntry,
  VivillonDirectoryProvider,
} from './BackendTypes';

const LOCAL_CLAIMS_KEY = 'tradesync_pg_profile_claims_v1';
const LOCAL_BUGS_KEY = 'tradesync_pg_dev_bugs_v1';
const BUG_INBOX_CHANNEL = 'TRADESYNC-PG-DEV-BUG-INBOX-V3';

/** Reserved developer handle protected by developer recovery key */
export const RESERVED_DEVELOPER_HANDLE = 'blitzex';

function readLocalClaims(): Record<string, ProfileClaimRecord> {
  try {
    if (typeof window === 'undefined' || !window.localStorage) return {};
    const raw = window.localStorage.getItem(LOCAL_CLAIMS_KEY);
    return raw ? (JSON.parse(raw) as Record<string, ProfileClaimRecord>) : {};
  } catch {
    return {};
  }
}

function writeLocalClaims(map: Record<string, ProfileClaimRecord>): void {
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      window.localStorage.setItem(LOCAL_CLAIMS_KEY, JSON.stringify(map));
    }
  } catch {
    // ignore storage quota errors
  }
}

export function generateProfileOwnershipKeys(): {
  ownerPublicKey: string;
  recoveryKey: string;
} {
  const bytes = new Uint8Array(32);
  if (typeof crypto !== 'undefined' && crypto.getRandomValues) {
    crypto.getRandomValues(bytes);
  } else {
    for (let i = 0; i < 32; i++) bytes[i] = Math.floor(Math.random() * 256);
  }
  const recoveryKey = Array.from(bytes)
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
  const ownerPublicKey = getPublicKey(bytes);
  return { ownerPublicKey, recoveryKey };
}

export function derivePublicKeyFromRecoveryKey(recoveryKeyHex: string): string | null {
  const clean = recoveryKeyHex.trim().toLowerCase();
  if (!/^[0-9a-f]{64}$/.test(clean)) return null;
  try {
    const bytes = new Uint8Array(32);
    for (let i = 0; i < 32; i++) {
      bytes[i] = parseInt(clean.slice(i * 2, i * 2 + 2), 16);
    }
    return getPublicKey(bytes);
  } catch {
    return null;
  }
}

async function queryRelayProfileClaim(normalizedName: string): Promise<ProfileClaimRecord | null> {
  if (typeof WebSocket === 'undefined') return null;
  if (typeof import.meta !== 'undefined' && (import.meta as unknown as { env?: { MODE?: string } }).env?.MODE === 'test') {
    return null;
  }
  const tag = `tradesync-nick-${normalizedName}`;
  const relayUrl = DEFAULT_INSTANT_RELAYS[0];
  return new Promise((resolve) => {
    let settled = false;
    const finish = (val: ProfileClaimRecord | null) => {
      if (settled) return;
      settled = true;
      try {
        ws.close();
      } catch {
        // ignore
      }
      resolve(val);
    };
    const timer = setTimeout(() => finish(null), 1500);
    let ws: WebSocket;
    try {
      ws = new WebSocket(relayUrl);
    } catch {
      clearTimeout(timer);
      resolve(null);
      return;
    }
    ws.onopen = () => {
      try {
        ws.send(JSON.stringify(['REQ', `nick-${Date.now()}`, { kinds: [30078], '#d': [tag], limit: 1 }]));
      } catch {
        clearTimeout(timer);
        finish(null);
      }
    };
    ws.onmessage = (ev) => {
      try {
        const msg = JSON.parse(String(ev.data ?? ''));
        if (Array.isArray(msg) && msg[0] === 'EVENT' && msg[2]?.content) {
          const parsed = JSON.parse(msg[2].content) as ProfileClaimRecord;
          if (parsed.normalizedName === normalizedName && parsed.ownerPublicKey) {
            clearTimeout(timer);
            finish(parsed);
          }
        } else if (Array.isArray(msg) && msg[0] === 'EOSE') {
          clearTimeout(timer);
          finish(null);
        }
      } catch {
        // ignore malformed frames
      }
    };
    ws.onerror = () => {
      clearTimeout(timer);
      finish(null);
    };
  });
}

async function publishRelayEvent(event: NostrEvent): Promise<boolean> {
  if (typeof WebSocket === 'undefined') return false;
  return new Promise((resolve) => {
    let resolved = false;
    const done = (ok: boolean) => {
      if (resolved) return;
      resolved = true;
      resolve(ok);
    };
    const timer = setTimeout(() => done(false), 2500);
    try {
      const ws = new WebSocket(DEFAULT_INSTANT_RELAYS[0]);
      ws.onopen = () => {
        ws.send(JSON.stringify(['EVENT', event]));
        setTimeout(() => {
          clearTimeout(timer);
          try {
            ws.close();
          } catch {
            // ignore
          }
          done(true);
        }, 400);
      };
      ws.onerror = () => {
        clearTimeout(timer);
        done(false);
      };
    } catch {
      clearTimeout(timer);
      done(false);
    }
  });
}

function readLocalBugs(): BugReportItem[] {
  try {
    if (typeof window === 'undefined' || !window.localStorage) return [];
    const raw = window.localStorage.getItem(LOCAL_BUGS_KEY);
    return raw ? (JSON.parse(raw) as BugReportItem[]) : [];
  } catch {
    return [];
  }
}

function writeLocalBugs(list: BugReportItem[]): void {
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      window.localStorage.setItem(LOCAL_BUGS_KEY, JSON.stringify(list.slice(0, 100)));
    }
  } catch {
    // ignore
  }
}

const relayRoomSync: RoomSyncProvider = {
  mode: 'relay',
  connect(config: SyncRoomConfig, memberId, callbacks, initialKnownMembers = {}) {
    const client = new RoomSyncClient(config, memberId, callbacks, initialKnownMembers);
    return {
      start: () => client.start(),
      stop: () => client.stop(),
      pushSnapshot: (snap: MemberSnapshot) => client.pushSnapshot(snap),
      forceRefresh: () => void client.fetchOnce(),
    };
  },
};

const relayProfileRegistry: ProfileRegistryProvider = {
  mode: 'relay',
  async checkUsernameAvailability(username, localProfiles, recoveryPublicKey): Promise<ProfileCheckResult> {
    const norm = normalizeProfileName(username);
    if (norm.length < 2) {
      return { available: false, reason: 'El nombre debe tener al menos 2 caracteres.' };
    }

    // 1. Check local saved profiles
    const localMatch = localProfiles.find((p) => normalizeProfileName(p.username) === norm);
    if (localMatch) {
      if (recoveryPublicKey && localMatch.ownerPublicKey === recoveryPublicKey) {
        return { available: true };
      }
      return {
        available: false,
        existingOwnerPublicKey: localMatch.ownerPublicKey,
        reason: `El nick "${username.trim()}" ya existe en este dispositivo. Selecciona tu perfil guardado o restaura tu respaldo .json / clave de recuperación.`,
      };
    }

    // 2. Check local registry cache
    const localClaims = readLocalClaims();
    const cachedClaim = localClaims[norm];
    if (cachedClaim) {
      if (recoveryPublicKey && cachedClaim.ownerPublicKey === recoveryPublicKey) {
        return { available: true };
      }
      return {
        available: false,
        existingOwnerPublicKey: cachedClaim.ownerPublicKey,
        reason: `El nick "${username.trim()}" ya está registrado. Para usarlo en otro móvil, importa tu archivo .json o introduce tu clave de recuperación.`,
      };
    }

    // 3. Check reserved developer handle (requires recovery key or restoring .json backup)
    if (norm === RESERVED_DEVELOPER_HANDLE && !recoveryPublicKey) {
      return {
        available: false,
        reason:
          'El nick "Blitzex" está reservado y protegido por clave de desarrollador. Usa tu respaldo .json o clave de recuperación para acceder.',
      };
    }

    // 4. Lightweight relay check (fast 1.5s timeout; never blocks offline creation)
    const remoteClaim = await queryRelayProfileClaim(norm);
    if (remoteClaim) {
      if (recoveryPublicKey && remoteClaim.ownerPublicKey === recoveryPublicKey) {
        return { available: true };
      }
      localClaims[norm] = remoteClaim;
      writeLocalClaims(localClaims);
      return {
        available: false,
        existingOwnerPublicKey: remoteClaim.ownerPublicKey,
        reason: `El nick "${username.trim()}" ya pertenece a otro entrenador. Elige otro nombre o restaura tu copia .json / clave de recuperación.`,
      };
    }

    return { available: true };
  },

  async registerProfileClaim(claim: ProfileClaimRecord): Promise<boolean> {
    const claims = readLocalClaims();
    claims[claim.normalizedName] = claim;
    writeLocalClaims(claims);

    try {
      const secrets = await deriveRoomSecrets(`nick-${claim.normalizedName}`, claim.normalizedName);
      const event = finalizeEvent(
        {
          kind: 30078,
          created_at: Math.floor(Date.now() / 1000),
          tags: [
            ['d', `tradesync-nick-${claim.normalizedName}`],
            ['t', 'tradesync-pg-profiles'],
          ],
          content: JSON.stringify(claim),
        },
        secrets.memberSecretKey
      );
      return await publishRelayEvent(event);
    } catch {
      return false;
    }
  },
};

const relayBugReports: BugReportProvider = {
  mode: 'relay',
  async submitBugReport(report: BugReportItem): Promise<{ ok: boolean; message: string }> {
    const existing = readLocalBugs();
    writeLocalBugs([report, ...existing]);

    try {
      const secrets = await deriveRoomSecrets(BUG_INBOX_CHANNEL, report.id);
      const encrypted = await encryptRoomPayload(JSON.stringify(report), secrets.aesKeyBytes);
      const event = finalizeEvent(
        {
          kind: 30078,
          created_at: Math.floor(Date.now() / 1000),
          tags: [
            ['d', `bug-${report.id}`],
            ['t', secrets.roomTag],
          ],
          content: encrypted,
        },
        secrets.memberSecretKey
      );
      const sent = await publishRelayEvent(event);
      return {
        ok: true,
        message: sent
          ? 'Reporte enviado de forma cifrada al equipo de desarrollo. ¡Gracias!'
          : 'Reporte guardado en local (se reenviará cuando haya conexión con relays).',
      };
    } catch {
      return {
        ok: true,
        message: 'Reporte guardado localmente.',
      };
    }
  },

  async fetchBugReports(): Promise<BugReportItem[]> {
    const local = readLocalBugs();
    if (typeof WebSocket === 'undefined') return local;

    try {
      const secrets = await deriveRoomSecrets(BUG_INBOX_CHANNEL, 'dev-reader');
      const remoteBugs = await new Promise<BugReportItem[]>((resolve) => {
        const found: BugReportItem[] = [];
        let settled = false;
        const done = () => {
          if (settled) return;
          settled = true;
          try {
            ws.close();
          } catch {
            // ignore
          }
          resolve(found);
        };
        const timer = setTimeout(done, 2200);
        let ws: WebSocket;
        try {
          ws = new WebSocket(DEFAULT_INSTANT_RELAYS[0]);
        } catch {
          clearTimeout(timer);
          resolve([]);
          return;
        }
        ws.onopen = () => {
          ws.send(
            JSON.stringify([
              'REQ',
              `bugs-${Date.now()}`,
              { kinds: [30078], '#t': [secrets.roomTag], limit: 40 },
            ])
          );
        };
        ws.onmessage = async (ev) => {
          try {
            const msg = JSON.parse(String(ev.data ?? ''));
            if (Array.isArray(msg) && msg[0] === 'EVENT' && msg[2]?.content) {
              const dec = await decryptRoomPayload(msg[2].content, secrets.aesKeyBytes);
              if (dec) {
                const parsed = JSON.parse(dec) as BugReportItem;
                if (parsed?.id && parsed?.description) found.push(parsed);
              }
            } else if (Array.isArray(msg) && msg[0] === 'EOSE') {
              clearTimeout(timer);
              done();
            }
          } catch {
            // ignore
          }
        };
        ws.onerror = () => {
          clearTimeout(timer);
          done();
        };
      });

      const byId = new Map<string, BugReportItem>();
      for (const b of [...local, ...remoteBugs]) {
        const prev = byId.get(b.id);
        byId.set(b.id, prev ? { ...b, resolved: Boolean(prev.resolved || b.resolved) } : b);
      }
      const merged = Array.from(byId.values()).sort((a, b) => b.createdAt - a.createdAt);
      writeLocalBugs(merged);
      return merged;
    } catch {
      return local;
    }
  },

  async markBugResolved(reportId: string): Promise<void> {
    const list = readLocalBugs().map((b) => (b.id === reportId ? { ...b, resolved: true } : b));
    writeLocalBugs(list);
  },
};

const relayDataCatalog: DataCatalogProvider = {
  mode: 'relay',
  async fetchManifest(): Promise<DataCatalogManifest | null> {
    try {
      const res = await fetch(
        'https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/data-version.json',
        { cache: 'no-store' }
      );
      if (!res.ok) return null;
      const json = (await res.json()) as Partial<DataCatalogManifest>;
      if (!json.catalogVersion || !json.updatedAt) return null;
      return {
        catalogVersion: json.catalogVersion,
        updatedAt: json.updatedAt,
        datasets: json.datasets ?? {},
        events: Array.isArray(json.events) ? json.events : undefined,
        dailyBonuses:
          json.dailyBonuses && typeof json.dailyBonuses === 'object'
            ? json.dailyBonuses
            : undefined,
      };
    } catch {
      return null;
    }
  },
};

const VIVILLON_DIR_TAG = 'tradesync-pg-vivillon-dir-v1';
const VIVILLON_DIR_CACHE_KEY = 'tradesync_vivillon_dir_cache_v1';
const VIVILLON_LAST_PUB_KEY = 'tradesync_vivillon_last_pub_v1';
const VIVILLON_PUB_THROTTLE_MS = 24 * 60 * 60 * 1000; // 1 publish / 24h on app open

function readLocalVivillonCache(): VivillonDirectoryEntry[] {
  try {
    const raw = localStorage.getItem(VIVILLON_DIR_CACHE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? (parsed as VivillonDirectoryEntry[]) : [];
  } catch {
    return [];
  }
}

function writeLocalVivillonCache(entries: VivillonDirectoryEntry[]): void {
  try {
    localStorage.setItem(VIVILLON_DIR_CACHE_KEY, JSON.stringify(entries.slice(0, 200)));
  } catch {
    // ignore quota
  }
}

const relayVivillonDirectory: VivillonDirectoryProvider = {
  mode: 'relay',
  async publishEntry(entry: VivillonDirectoryEntry, force = false): Promise<boolean> {
    if (!entry.profileId || !entry.username || !entry.vivillonPatternId) return false;
    try {
      const lastPub = Number(localStorage.getItem(VIVILLON_LAST_PUB_KEY) || '0');
      if (!force && lastPub > 0 && Date.now() - lastPub < VIVILLON_PUB_THROTTLE_MS) {
        return true; // Throttled cleanly (1 event / 24h)
      }
    } catch {
      // ignore
    }

    // Strictly sanitize payload — ZERO city, country, or location fields ever emitted
    const sanitized: VivillonDirectoryEntry = {
      profileId: entry.profileId,
      username: entry.username.trim().slice(0, 32),
      vivillonPatternId: entry.vivillonPatternId,
      friendCode: entry.friendCode.trim().slice(0, 20),
      wantedHundoDexIds: entry.wantedHundoDexIds.slice(0, 120),
      wantedShinyDexIds: entry.wantedShinyDexIds.slice(0, 120),
      offerDexIds: entry.offerDexIds.slice(0, 120),
      directRoomCode: entry.directRoomCode,
      lastActiveAt: entry.lastActiveAt || Date.now(),
    };

    // Update local cache immediately
    const cached = readLocalVivillonCache().filter((e) => e.profileId !== sanitized.profileId);
    writeLocalVivillonCache([sanitized, ...cached]);

    try {
      const secrets = await deriveRoomSecrets(`vivillon-dir-${sanitized.profileId}`, sanitized.profileId);
      const event = finalizeEvent(
        {
          kind: 30078,
          created_at: Math.floor(Date.now() / 1000),
          tags: [
            ['d', `tradesync-vivillon-${sanitized.profileId}`],
            ['t', VIVILLON_DIR_TAG],
          ],
          content: JSON.stringify(sanitized),
        },
        secrets.memberSecretKey
      );
      const sent = await publishRelayEvent(event);
      if (sent) {
        try {
          localStorage.setItem(VIVILLON_LAST_PUB_KEY, String(Date.now()));
        } catch {
          // ignore
        }
      }
      return sent;
    } catch {
      return false;
    }
  },

  async removeEntry(profileId: string): Promise<boolean> {
    const cached = readLocalVivillonCache().filter((e) => e.profileId !== profileId);
    writeLocalVivillonCache(cached);
    try {
      const secrets = await deriveRoomSecrets(`vivillon-dir-${profileId}`, profileId);
      const event = finalizeEvent(
        {
          kind: 30078,
          created_at: Math.floor(Date.now() / 1000),
          tags: [
            ['d', `tradesync-vivillon-${profileId}`],
            ['t', VIVILLON_DIR_TAG],
          ],
          content: JSON.stringify({ profileId, removed: true, lastActiveAt: 0 }),
        },
        secrets.memberSecretKey
      );
      return await publishRelayEvent(event);
    } catch {
      return false;
    }
  },

  async fetchDirectory(): Promise<VivillonDirectoryEntry[]> {
    const local = readLocalVivillonCache();
    if (typeof WebSocket === 'undefined') return local;

    try {
      const remoteEntries = await new Promise<VivillonDirectoryEntry[]>((resolve) => {
        const found: VivillonDirectoryEntry[] = [];
        let settled = false;
        const done = () => {
          if (settled) return;
          settled = true;
          try {
            ws.close();
          } catch {
            // ignore
          }
          resolve(found);
        };
        const timer = setTimeout(done, 2400);
        let ws: WebSocket;
        try {
          ws = new WebSocket(DEFAULT_INSTANT_RELAYS[0]);
        } catch {
          clearTimeout(timer);
          resolve([]);
          return;
        }
        ws.onopen = () => {
          ws.send(
            JSON.stringify([
              'REQ',
              `vivdir-${Date.now()}`,
              { kinds: [30078], '#t': [VIVILLON_DIR_TAG], limit: 150 },
            ])
          );
        };
        ws.onmessage = (ev) => {
          try {
            const msg = JSON.parse(String(ev.data ?? ''));
            if (Array.isArray(msg) && msg[0] === 'EVENT' && msg[2]?.content) {
              const parsed = JSON.parse(msg[2].content) as Partial<VivillonDirectoryEntry> & {
                removed?: boolean;
              };
              if (parsed?.removed && parsed.profileId) {
                found.push({
                  profileId: parsed.profileId,
                  username: '',
                  vivillonPatternId: '',
                  friendCode: '',
                  wantedHundoDexIds: [],
                  wantedShinyDexIds: [],
                  offerDexIds: [],
                  lastActiveAt: 0,
                });
              } else if (parsed?.profileId && parsed.username && parsed.vivillonPatternId) {
                found.push({
                  profileId: parsed.profileId,
                  username: parsed.username,
                  vivillonPatternId: parsed.vivillonPatternId,
                  friendCode: parsed.friendCode ?? '',
                  wantedHundoDexIds: Array.isArray(parsed.wantedHundoDexIds) ? parsed.wantedHundoDexIds : [],
                  wantedShinyDexIds: Array.isArray(parsed.wantedShinyDexIds) ? parsed.wantedShinyDexIds : [],
                  offerDexIds: Array.isArray(parsed.offerDexIds) ? parsed.offerDexIds : [],
                  directRoomCode: parsed.directRoomCode,
                  lastActiveAt: Number(parsed.lastActiveAt) || Date.now(),
                });
              }
            } else if (Array.isArray(msg) && msg[0] === 'EOSE') {
              clearTimeout(timer);
              done();
            }
          } catch {
            // ignore malformed relay event
          }
        };
        ws.onerror = () => {
          clearTimeout(timer);
          done();
        };
      });

      const byProfile = new Map<string, VivillonDirectoryEntry>();
      for (const item of [...local, ...remoteEntries]) {
        const prev = byProfile.get(item.profileId);
        if (!prev || item.lastActiveAt >= prev.lastActiveAt || item.lastActiveAt === 0) {
          byProfile.set(item.profileId, item);
        }
      }
      const active = Array.from(byProfile.values()).filter((e) => e.lastActiveAt > 0 && e.username);
      writeLocalVivillonCache(active);
      return active;
    } catch {
      return local;
    }
  },
};

/**
 * Safeguarded Relay Telemetry Provider (Section 10):
 * Keeps diagnostic JSONL batches queued locally unless a dedicated encrypted collector endpoint is configured.
 * NEVER publishes telemetry in plaintext to public relays.
 */
const relayTelemetry: TelemetryProvider = {
  mode: 'relay',
  async sendBatch(_batch: TelemetryBatchPayload): Promise<{ uploaded: boolean; reason?: string }> {
    return {
      uploaded: false,
      reason: 'local_queue_only_until_encrypted_collector_configured',
    };
  },
};

export const RelayBackendProvider: BackendProviderBundle = {
  mode: 'relay',
  roomSync: relayRoomSync,
  profileRegistry: relayProfileRegistry,
  bugReports: relayBugReports,
  dataCatalog: relayDataCatalog,
  vivillonDirectory: relayVivillonDirectory,
  telemetry: relayTelemetry,
};
