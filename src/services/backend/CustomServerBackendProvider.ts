import { RoomSyncClient } from '../../sync/syncEngine';
import { normalizeProfileName } from '../storageService';
import type { BugReportItem, MemberSnapshot, SyncRoomConfig } from '../../types/appTypes';
import type {
  BackendProviderBundle,
  DataCatalogManifest,
  ProfileCheckResult,
  ProfileClaimRecord,
} from './BackendTypes';

/**
 * Base HTTP/WebSocket adapter ready to plug into a future self-hosted TradeSync PG backend
 * using the exact same JSON schemas and AES-GCM encrypted payloads as RelayBackendProvider.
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
        const client = new RoomSyncClient(adaptedConfig, memberId, callbacks, initialKnownMembers);
        return {
          start: () => client.start(),
          stop: () => client.stop(),
          pushSnapshot: (snap: MemberSnapshot) => client.pushSnapshot(snap),
          forceRefresh: () => void client.fetchOnce(),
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
        if (!cleanBase) return null;
        try {
          const res = await fetch(`${cleanBase}/api/v1/catalog/manifest.json`);
          if (!res.ok) return null;
          return (await res.json()) as DataCatalogManifest;
        } catch {
          return null;
        }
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
