import { Preferences } from '@capacitor/preferences';
import { Capacitor } from '@capacitor/core';
import type { DataCatalogManifest } from './backend/BackendTypes';
import { getBackendProvider } from './backend/BackendRegistry';

const CACHE_KEY = 'tradesync_pg_catalog_cache_v1';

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

    await writeCacheRaw(JSON.stringify(manifest));
    return {
      ok: true,
      status: {
        source: 'cached_remote',
        updatedAt: manifest.updatedAt,
        speciesCount: EMBEDDED_CATALOG_STATUS.speciesCount,
        formVariantsCount: EMBEDDED_CATALOG_STATUS.formVariantsCount,
      },
      message: `Catálogo actualizado (${manifest.catalogVersion})`,
    };
  } catch {
    return {
      ok: false,
      status: fallback,
      message: 'Modo offline: usando base de datos local verificada.',
    };
  }
}
