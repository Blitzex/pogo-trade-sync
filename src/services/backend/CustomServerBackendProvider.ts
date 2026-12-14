import { RoomSyncClient } from '../../sync/syncEngine';
import { normalizeProfileName } from '../storageService';
import type { BugReportItem, MemberSnapshot, SyncRoomConfig } from '../../types/appTypes';
import type {
  BackendProviderBundle,
  DataCatalogManifest,
  ProfileCheckResult,
  ProfileClaimRecord,
} from './BackendTypes';
import { RelayBackendProvider } from './RelayBackendProvider';

/**
 * HTTP/D1 adapter for TradeSync PG's Cloudflare Workers backend.
 * Uses dual-sync for rooms (primary Cloudflare D1 + silent encrypted relay mirror)
 * so friends still on older APKs stay seamlessly synchronized during upgrades!
 */
export function createCustomServerBackendProvider(baseUrl: string): BackendProviderBundle {
  const cleanBase = baseUrl.trim().replace(/\/+$/, '');

  return {
    mode: 'custom_server',
    roomSync: {
      mode: 'custom_server',
      connect(config: SyncRoomConfig, memberId, callbacks, initialKnownMembers = {}) {
        const adaptedConfig: SyncRoomConfig = cleanBase
          ? { ...config, mode: 'custom', endpointUrl: cleanBase }
          : config;

        const mergedMembers: Record<string, MemberSnapshot> = { ...initialKnownMembers };
        const mergeAndEmit = (incoming: Record<string, MemberSnapshot>) => {
          let changed = false;
          for (const [id, snap] of Object.entries(incoming)) {
            const prev = mergedMembers[id];
            if (!prev || (snap.updatedAt ?? 0) >= (prev.updatedAt ?? 0)) {
              mergedMembers[id] = snap;
              changed = true;
            }
          }
          if (changed) {
            callbacks.onMembersSnapshot({ ...mergedMembers });
          }
        };

        const primary = new RoomSyncClient(
          adaptedConfig,
          memberId,
          {
            onStatusChange: callbacks.onStatusChange,
            onMembersSnapshot: mergeAndEmit,
            onRemoteUpdate: callbacks.onRemoteUpdate,
            onOwnCloudSnapshot: callbacks.onOwnCloudSnapshot,
          },
          initialKnownMembers
        );

        // Silent backward-compatible relay mirror for friends on older APKs (<= v3.1.3)
        const shouldMirrorRelay = config.mode === 'instant' && Boolean(config.roomCode?.trim());
        const relayMirror = shouldMirrorRelay
          ? RelayBackendProvider.roomSync.connect(
              config,
              memberId,
              {
                onStatusChange: () => {
                  // Primary Cloudflare Worker drives the visible connection status
                },
                onMembersSnapshot: mergeAndEmit,
                onRemoteUpdate: callbacks.onRemoteUpdate,
              },
              initialKnownMembers
            )
          : null;

        return {
          start: () => {
            primary.start();
            relayMirror?.start();
          },
          stop: () => {
            primary.stop();
            relayMirror?.stop();
          },
          pushSnapshot: async (snap: MemberSnapshot) => {
            const [primaryOk] = await Promise.all([
              primary.pushSnapshot(snap).catch(() => false),
              relayMirror ? relayMirror.pushSnapshot(snap).catch(() => false) : Promise.resolve(false),
            ]);
            return primaryOk;
          },
          forceRefresh: () => {
            void primary.fetchOnce();
            relayMirror?.forceRefresh();
          },
        };
      },
    },
    profileRegistry: {
      mode: 'custom_server',
      async checkUsernameAvailability(
        username,
        localProfiles,
        recoveryPublicKey
      ): Promise<ProfileCheckResult> {
        const norm = normalizeProfileName(username);
        if (localProfiles.some((p) => normalizeProfileName(p.username) === norm && p.ownerPublicKey !== recoveryPublicKey)) {
          return { available: false, reason: `El nick "${username.trim()}" ya existe localmente.` };
        }
        if (!cleanBase) return { available: true };
        try {
          const res = await fetch(`${cleanBase}/api/v1/profiles/${encodeURIComponent(norm)}`);
          if (res.status === 404) return { available: true };
          if (!res.ok) return { available: true };
          const data = (await res.json()) as ProfileClaimRecord;
          if (recoveryPublicKey && data.ownerPublicKey === recoveryPublicKey) {
            return { available: true };
          }
          return {
            available: false,
            existingOwnerPublicKey: data.ownerPublicKey,
            reason: `El nick "${username.trim()}" ya está registrado en el servidor.`,
          };
        } catch {
          return { available: true };
        }
      },
      async registerProfileClaim(claim: ProfileClaimRecord): Promise<boolean> {
        if (!cleanBase) return false;
        try {
          const res = await fetch(`${cleanBase}/api/v1/profiles`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(claim),
          });
          return res.ok;
        } catch {
          return false;
        }
      },
    },
    bugReports: {
      mode: 'custom_server',
      async submitBugReport(report: BugReportItem) {
        if (!cleanBase) return { ok: false, message: 'Configura la URL del servidor propio.' };
        try {
          const res = await fetch(`${cleanBase}/api/v1/bugs`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(report),
          });
          return {
            ok: res.ok,
            message: res.ok ? 'Reporte enviado al servidor.' : `Error HTTP ${res.status}`,
          };
        } catch {
          return { ok: false, message: 'No se pudo conectar con el servidor de reportes.' };
        }
      },
      async fetchBugReports(): Promise<BugReportItem[]> {
        if (!cleanBase) return [];
        try {
          const res = await fetch(`${cleanBase}/api/v1/bugs`);
          if (!res.ok) return [];
          return (await res.json()) as BugReportItem[];
        } catch {
          return [];
        }
      },
      async markBugResolved(reportId: string): Promise<void> {
        if (!cleanBase) return;
        try {
          await fetch(`${cleanBase}/api/v1/bugs/${encodeURIComponent(reportId)}/resolve`, {
            method: 'POST',
          });
        } catch {
          // ignore
        }
      },
    },
    dataCatalog: {
      mode: 'custom_server',
      async fetchManifest(): Promise<DataCatalogManifest | null> {
        if (cleanBase) {
          try {
            const res = await fetch(`${cleanBase}/api/v1/catalog/manifest.json`, {
              cache: 'no-store',
            });
            if (res.ok) {
              return (await res.json()) as DataCatalogManifest;
            }
          } catch {
            // Fall through to GitHub raw catalog mirror below
          }
        }
        return RelayBackendProvider.dataCatalog.fetchManifest();
      },
    },
    vivillonDirectory: {
      mode: 'custom_server',
      async publishEntry(entry) {
        if (!cleanBase) return false;
        try {
          const res = await fetch(`${cleanBase}/api/v1/vivillon-directory`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(entry),
          });
          return res.ok;
        } catch {
          return false;
        }
      },
      async removeEntry(profileId) {
        if (!cleanBase) return false;
        try {
          const res = await fetch(
            `${cleanBase}/api/v1/vivillon-directory/${encodeURIComponent(profileId)}`,
            { method: 'DELETE' }
          );
          return res.ok;
        } catch {
          return false;
        }
      },
      async fetchDirectory() {
        if (!cleanBase) return [];
        try {
          const res = await fetch(`${cleanBase}/api/v1/vivillon-directory`);
          if (!res.ok) return [];
          const data = await res.json();
          return Array.isArray(data) ? data : [];
        } catch {
          return [];
        }
      },
    },
    telemetry: {
      mode: 'custom_server',
      async sendBatch(batch) {
        if (!cleanBase) return { uploaded: false, reason: 'no_custom_server_url' };
        try {
          const res = await fetch(`${cleanBase}/api/v1/telemetry/batch`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(batch),
          });
          return { uploaded: res.ok, reason: res.ok ? undefined : `http_${res.status}` };
        } catch {
          return { uploaded: false, reason: 'network_error' };
        }
      },
    },
  };
}
