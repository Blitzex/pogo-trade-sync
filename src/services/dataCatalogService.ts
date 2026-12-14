import { Preferences } from '@capacitor/preferences';
import { Capacitor } from '@capacitor/core';
import type { DataCatalogManifest } from './backend/BackendTypes';
import { getBackendProvider } from './backend/BackendRegistry';
import type { EventTemplate } from '../features/events/eventsCatalog';
import {
  saveCachedBonusOverride,
  type DailyBonusScheduleOverride,
} from '../features/bonuses/dailyBonusEngine';

const CACHE_KEY = 'tradesync_pg_catalog_cache_v1';
const catalogListeners = new Set<() => void>();

export function subscribeDataCatalogUpdates(listener: () => void): () => void {
  catalogListeners.add(listener);
  return () => {
    catalogListeners.delete(listener);
  };
}

function notifyCatalogListeners(): void {
  for (const fn of catalogListeners) {
    try {
      fn();
    } catch {
      // ignore subscriber errors
    }
  }
}

function isValidEventTemplate(raw: unknown): raw is EventTemplate {
  if (!raw || typeof raw !== 'object') return false;
  const obj = raw as Record<string, unknown>;
  return (
    typeof obj.id === 'string' &&
    obj.id.trim().length > 0 &&
    typeof obj.name === 'string' &&
    obj.name.trim().length > 0 &&
    typeof obj.dateRange === 'string' &&
    Array.isArray(obj.sections)
  );
}

/**
 * Merges validated remote official events onto the embedded baseline catalog:
 * - Matching event IDs (e.g. `go-tour-alola-2027`, `go-fest-global-next`) get updated in place.
 * - Brand-new officially announced events are appended cleanly without breaking user marks.
 */
export function mergeCatalogEvents(
  baseEvents: readonly EventTemplate[],
  remoteEvents?: readonly EventTemplate[] | null
): EventTemplate[] {
  if (!remoteEvents || remoteEvents.length === 0) return [...baseEvents];
  const validRemote = remoteEvents.filter(isValidEventTemplate);
  if (validRemote.length === 0) return [...baseEvents];

  const remoteById = new Map<string, EventTemplate>(validRemote.map((e) => [e.id, e]));
  const merged: EventTemplate[] = baseEvents.map((base) => remoteById.get(base.id) ?? base);
  const seen = new Set(baseEvents.map((b) => b.id));
  for (const rem of validRemote) {
    if (!seen.has(rem.id)) {
      merged.push(rem);
    }
  }
  return merged;
}

/** Reads synchronously cached remote official events from localStorage (offline-first). */
export function loadCachedRemoteEventsSync(): EventTemplate[] {
  try {
    if (typeof localStorage === 'undefined') return [];
    const raw = localStorage.getItem(CACHE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw) as DataCatalogManifest;
    if (!isValidManifest(parsed) || !Array.isArray(parsed.events)) return [];
    return parsed.events.filter(isValidEventTemplate);
  } catch {
    return [];
  }
}

export interface CatalogStatus {
  source: 'cached_remote' | 'embedded';
  updatedAt: string;
  speciesCount: number;
  formVariantsCount: number;
}

export const EMBEDDED_CATALOG_STATUS: CatalogStatus = {
  source: 'embedded',
  updatedAt: '2026-12-02T00:00:00Z',
  speciesCount: 1025,
  formVariantsCount: 35,
};

function isValidManifest(raw: unknown): raw is DataCatalogManifest {
  if (!raw || typeof raw !== 'object') return false;
  const obj = raw as Record<string, unknown>;
  return (
    typeof obj.catalogVersion === 'string' &&
    obj.catalogVersion.trim().length > 0 &&
    typeof obj.updatedAt === 'string' &&
    typeof obj.datasets === 'object' &&
    obj.datasets !== null
  );
}

async function readCacheRaw(): Promise<string | null> {
  try {
    if (Capacitor.isNativePlatform()) {
      const res = await Preferences.get({ key: CACHE_KEY });
      if (res.value) return res.value;
    }
    if (typeof localStorage !== 'undefined') {
      return localStorage.getItem(CACHE_KEY);
    }
  } catch {
    // ignore storage errors
  }
  return null;
}

async function writeCacheRaw(val: string): Promise<void> {
  try {
    if (Capacitor.isNativePlatform()) {
      await Preferences.set({ key: CACHE_KEY, value: val });
    }
    if (typeof localStorage !== 'undefined') {
      localStorage.setItem(CACHE_KEY, val);
    }
  } catch {
    // ignore quota errors
  }
}

/**
 * Offline-first catalog loader:
 * 1. Tries to load last validated local cached manifest.
 * 2. Falls back cleanly to embedded APK datasets if absent or corrupt.
 */
export async function loadCachedCatalogStatus(): Promise<CatalogStatus> {
  try {
    const raw = await readCacheRaw();
    if (!raw) return EMBEDDED_CATALOG_STATUS;
    const parsed = JSON.parse(raw) as unknown;
    if (!isValidManifest(parsed)) return EMBEDDED_CATALOG_STATUS;
    return {
      source: 'cached_remote',
      updatedAt: parsed.updatedAt,
      speciesCount: EMBEDDED_CATALOG_STATUS.speciesCount,
      formVariantsCount: EMBEDDED_CATALOG_STATUS.formVariantsCount,
    };
  } catch {
    return EMBEDDED_CATALOG_STATUS;
  }
}

/**
 * Attempts a non-blocking remote catalog check.
 * Only overwrites local cache if the fetched manifest passes integrity validation;
 * otherwise preserves the previous valid cache or embedded APK datasets.
 */
export async function refreshDataCatalog(
  manifestUrl?: string,
  fetcher?: (url: string) => Promise<unknown>
): Promise<{ ok: boolean; status: CatalogStatus; message: string }> {
  const fallback = await loadCachedCatalogStatus();
  try {
    let manifest: DataCatalogManifest | null = null;
    if (fetcher && manifestUrl) {
      const raw = await fetcher(manifestUrl);
      if (isValidManifest(raw)) {
        manifest = raw;
      }
    } else {
      const backend = getBackendProvider();
      const fetched = await backend.dataCatalog.fetchManifest();
      if (isValidManifest(fetched)) {
        manifest = fetched;
      }
    }

    if (!manifest) {
      return {
        ok: false,
        status: fallback,
        message: 'Sin cambios remotos válidos; se mantienen los datos locales offline.',
      };
    }

    // Sanitize optional events & dailyBonuses before saving
    const sanitizedManifest: DataCatalogManifest = {
      catalogVersion: manifest.catalogVersion,
      updatedAt: manifest.updatedAt,
      datasets: manifest.datasets ?? {},
      events: Array.isArray(manifest.events)
        ? manifest.events.filter(isValidEventTemplate)
        : undefined,
      dailyBonuses:
        manifest.dailyBonuses && typeof manifest.dailyBonuses === 'object'
          ? (manifest.dailyBonuses as DailyBonusScheduleOverride)
          : undefined,
    };

    await writeCacheRaw(JSON.stringify(sanitizedManifest));
    if (sanitizedManifest.dailyBonuses) {
      saveCachedBonusOverride(sanitizedManifest.dailyBonuses);
    }
    notifyCatalogListeners();

    return {
      ok: true,
      status: {
        source: 'cached_remote',
        updatedAt: sanitizedManifest.updatedAt,
        speciesCount: EMBEDDED_CATALOG_STATUS.speciesCount,
        formVariantsCount: EMBEDDED_CATALOG_STATUS.formVariantsCount,
      },
      message: `Catálogo actualizado (${sanitizedManifest.catalogVersion})`,
    };
  } catch {
    return {
      ok: false,
      status: fallback,
      message: 'Modo offline: usando base de datos local verificada.',
    };
  }
}
