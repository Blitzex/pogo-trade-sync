import { RoomSyncClient } from '../../sync/syncEngine';
import { normalizeProfileName } from '../storageService';
import type { BugReportItem, MemberSnapshot, SyncRoomConfig } from '../../types/appTypes';
import {
  RESERVED_DEVELOPER_HANDLE,
  type BackendProviderBundle,
  type DataCatalogManifest,
  type ProfileCheckResult,
  type ProfileClaimRecord,
} from './BackendTypes';

const STATIC_CATALOG_FALLBACK_URL =
  'https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/data-version.json';

/**
 * Dedicated Cloudflare Workers + D1 backend adapter for TradeSync PG (v3.1.4+).
 * Replaces legacy public relays completely: rooms, profiles, Vivillon directory,
 * live event catalog, bug reports and OCR telemetry all run over HTTPS on D1.
 */
export function createCustomServerBackendProvider(baseUrl: string): BackendProviderBundle {
  const cleanBase = baseUrl.trim().replace(/\/+$/, '');

  return {
    mode: 'custom_server',
    roomSync: {
      mode: 'custom_server',
      connect(config: SyncRoomConfig, memberId, callbacks, initialKnownMembers = {}) {
        const adaptedConfig: SyncRoomConfig =
          config.mode === 'offline' || !cleanBase
            ? config
            : { ...config, mode: 'custom', endpointUrl: cleanBase };

        const client = new RoomSyncClient(
          adaptedConfig,
          memberId,
          callbacks,
          initialKnownMembers
        );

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
        if (norm.length < 2) {
          return { available: false, reason: 'El nombre debe tener al menos 2 caracteres.' };
        }
        if (
          localProfiles.some(
            (p) =>
              normalizeProfileName(p.username) === norm &&
              (!recoveryPublicKey || p.ownerPublicKey !== recoveryPublicKey)
          )
        ) {
          return { available: false, reason: `El nick "${username.trim()}" ya existe localmente.` };
        }
        if (norm === RESERVED_DEVELOPER_HANDLE && !recoveryPublicKey) {
          return {
            available: false,
            reason:
              'El nick "Blitzex" está reservado y protegido por clave de desarrollador. Usa tu respaldo .json o clave de recuperación para acceder.',
          };
        }
        if (
          !cleanBase ||
          (typeof import.meta !== 'undefined' &&
            (import.meta as unknown as { env?: { MODE?: string } }).env?.MODE === 'test')
        ) {
          return { available: true };
        }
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
        const urls = cleanBase
          ? [`${cleanBase}/api/v1/catalog/manifest.json`, STATIC_CATALOG_FALLBACK_URL]
          : [STATIC_CATALOG_FALLBACK_URL];
        for (const url of urls) {
          try {
            const res = await fetch(url, { cache: 'no-store' });
            if (!res.ok) continue;
            const json = (await res.json()) as Partial<DataCatalogManifest>;
            if (json.catalogVersion && json.updatedAt) {
              return {
                catalogVersion: json.catalogVersion,
                updatedAt: json.updatedAt,
                datasets: json.datasets ?? {},
                events: Array.isArray(json.events) ? json.events : undefined,
                dailyBonuses:
                  json.dailyBonuses && typeof json.dailyBonuses === 'object'
                    ? json.dailyBonuses
                    : undefined,
                pokedexAdditions: Array.isArray(json.pokedexAdditions)
                  ? json.pokedexAdditions
                  : undefined,
                regionalFormAdditions: Array.isArray(json.regionalFormAdditions)
                  ? json.regionalFormAdditions
                  : undefined,
                formGroupAdditions: Array.isArray(json.formGroupAdditions)
                  ? json.formGroupAdditions
                  : undefined,
                costumeAdditions: Array.isArray(json.costumeAdditions)
                  ? json.costumeAdditions
                  : undefined,
                combatStatsAdditions: Array.isArray(json.combatStatsAdditions)
                  ? json.combatStatsAdditions
                  : undefined,
                formStatsAdditions: Array.isArray(json.formStatsAdditions)
                  ? json.formStatsAdditions
                  : undefined,
                showcaseSizeAdditions: Array.isArray(json.showcaseSizeAdditions)
                  ? json.showcaseSizeAdditions
                  : undefined,
                featuredRaidBosses: Array.isArray(json.featuredRaidBosses)
                  ? json.featuredRaidBosses
                  : undefined,
                regionalLocations:
                  json.regionalLocations && typeof json.regionalLocations === 'object'
                    ? json.regionalLocations
                    : undefined,
              };
            }
          } catch {
            // Try next fallback URL
          }
        }
        return null;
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
