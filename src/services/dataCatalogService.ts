import { Preferences } from '@capacitor/preferences';
import { Capacitor } from '@capacitor/core';
import type { DataCatalogManifest, LiveRaidBossEntry } from './backend/BackendTypes';
import { getBackendProvider } from './backend/BackendRegistry';
import type { EventTemplate } from '../features/events/eventsCatalog';
import {
  saveCachedBonusOverride,
  type DailyBonusScheduleOverride,
} from '../features/bonuses/dailyBonusEngine';
import { POKEDEX, applyLivePokedexPatch } from '../data/pokedex';
import { applyLiveFormGroupsPatch } from '../data/pokemonForms';
import { DEFAULT_COSTUMES, applyLiveCostumesPatch } from '../data/costumes';
import { POKEMON_FORM_VARIANTS, applyLiveCombatStatsPatch } from '../data/pokemonCombatStats';
import { applyLiveShowcaseSizesPatch } from '../data/showcaseSizes';
import { applyLiveRegionalLocationsPatch } from '../data/regionalLocations';
import { applyLivePvpMetaRankingsPatch } from '../data/pvpMetaRankings';
import { applyLiveAvailabilityPatch } from '../data/availabilityCatalog';
import { tr } from '../i18n/es';

const CACHE_KEY = 'tradesync_pg_catalog_cache_v1';
const LAST_AUTO_REFRESH_KEY = 'tradesync_pg_catalog_last_refresh_v1';
const AUTO_REFRESH_INTERVAL_MS = 15 * 60 * 1000; // 15 minutes for real-time live events
const catalogListeners = new Set<() => void>();

let liveFeaturedRaidBosses: LiveRaidBossEntry[] = [];
let hydratedOnce = false;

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

function isValidRaidBossEntry(raw: unknown): raw is LiveRaidBossEntry {
  if (!raw || typeof raw !== 'object') return false;
  const obj = raw as Record<string, unknown>;
  return typeof obj.dexId === 'number' && Number.isInteger(obj.dexId) && obj.dexId > 0;
}

/**
 * Applies every live catalog layer (Pokédex, regional forms, alternate forms, costumes,
 * combat stats, showcase sizes, regional locations, and active raid bosses) in-place
 * across the running app without requiring an app reinstall.
 */
export function applyManifestToRuntimeCatalogs(manifest: DataCatalogManifest): number {
  let totalChanges = 0;

  const regionalTags = Array.isArray(manifest.regionalFormAdditions)
    ? manifest.regionalFormAdditions
        .filter((r) => r && Number.isInteger(r.dexId) && Boolean(r.regionTag))
        .map((r) => ({ dexId: r.dexId, regionTag: r.regionTag }))
    : undefined;

  totalChanges += applyLivePokedexPatch(manifest.pokedexAdditions, regionalTags);
  totalChanges += applyLiveFormGroupsPatch(
    manifest.formGroupAdditions,
    manifest.regionalFormAdditions
  );
  totalChanges += applyLiveCostumesPatch(manifest.costumeAdditions);
  totalChanges += applyLiveCombatStatsPatch(
    manifest.combatStatsAdditions,
    manifest.formStatsAdditions
  );
  totalChanges += applyLiveShowcaseSizesPatch(manifest.showcaseSizeAdditions);
  totalChanges += applyLiveRegionalLocationsPatch(manifest.regionalLocations);
  totalChanges += applyLivePvpMetaRankingsPatch(manifest.pvpMetaRankings);
  totalChanges += applyLiveAvailabilityPatch(manifest.availability);

  if (Array.isArray(manifest.featuredRaidBosses)) {
    const validBosses = manifest.featuredRaidBosses.filter(isValidRaidBossEntry);
    if (validBosses.length > 0) {
      liveFeaturedRaidBosses = validBosses;
      totalChanges += validBosses.length;
    }
  }

  if (manifest.dailyBonuses && typeof manifest.dailyBonuses === 'object') {
    saveCachedBonusOverride(manifest.dailyBonuses);
  }

  return totalChanges;
}

export function getLiveFeaturedRaidBosses(): LiveRaidBossEntry[] {
  if (!hydratedOnce) {
    hydrateCachedCatalogSync();
  }
  return liveFeaturedRaidBosses;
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

/**
 * Synchronously hydrates all cached live catalog additions on startup before first render.
 */
export function hydrateCachedCatalogSync(): boolean {
  hydratedOnce = true;
  try {
    if (typeof localStorage === 'undefined') return false;
    const raw = localStorage.getItem(CACHE_KEY);
    if (!raw) return false;
    const parsed = JSON.parse(raw) as unknown;
    if (!isValidManifest(parsed)) return false;
    applyManifestToRuntimeCatalogs(parsed);
    return true;
  } catch {
    return false;
  }
}

export interface CatalogStatus {
  source: 'cached_remote' | 'embedded';
  updatedAt: string;
  speciesCount: number;
  formVariantsCount: number;
  costumesCount: number;
}

export function getEmbeddedCatalogStatus(): CatalogStatus {
  return {
    source: 'embedded',
    updatedAt: '2026-12-23T00:00:00Z',
    speciesCount: POKEDEX.length,
    formVariantsCount: POKEMON_FORM_VARIANTS.length,
    costumesCount: DEFAULT_COSTUMES.length,
  };
}

export const EMBEDDED_CATALOG_STATUS: CatalogStatus = getEmbeddedCatalogStatus();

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
 * 1. Tries to load last validated local cached manifest and apply it to runtime catalogs.
 * 2. Falls back cleanly to embedded APK datasets if absent or corrupt.
 */
export async function loadCachedCatalogStatus(): Promise<CatalogStatus> {
  try {
    const raw = await readCacheRaw();
    if (!raw) return getEmbeddedCatalogStatus();
    const parsed = JSON.parse(raw) as unknown;
    if (!isValidManifest(parsed)) return getEmbeddedCatalogStatus();
    applyManifestToRuntimeCatalogs(parsed);
    return {
      source: 'cached_remote',
      updatedAt: parsed.updatedAt,
      speciesCount: POKEDEX.length,
      formVariantsCount: POKEMON_FORM_VARIANTS.length,
      costumesCount: DEFAULT_COSTUMES.length,
    };
  } catch {
    return getEmbeddedCatalogStatus();
  }
}

/**
 * Attempts a non-blocking remote catalog check across ALL app data layers.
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
        message: tr(
          'Sin cambios remotos válidos; se mantienen los datos locales offline.',
          'No valid remote changes; keeping offline local data.'
        ),
      };
    }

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
      pokedexAdditions: Array.isArray(manifest.pokedexAdditions)
        ? manifest.pokedexAdditions
        : undefined,
      regionalFormAdditions: Array.isArray(manifest.regionalFormAdditions)
        ? manifest.regionalFormAdditions
        : undefined,
      formGroupAdditions: Array.isArray(manifest.formGroupAdditions)
        ? manifest.formGroupAdditions
        : undefined,
      costumeAdditions: Array.isArray(manifest.costumeAdditions)
        ? manifest.costumeAdditions
        : undefined,
      combatStatsAdditions: Array.isArray(manifest.combatStatsAdditions)
        ? manifest.combatStatsAdditions
        : undefined,
      formStatsAdditions: Array.isArray(manifest.formStatsAdditions)
        ? manifest.formStatsAdditions
        : undefined,
      showcaseSizeAdditions: Array.isArray(manifest.showcaseSizeAdditions)
        ? manifest.showcaseSizeAdditions
        : undefined,
      featuredRaidBosses: Array.isArray(manifest.featuredRaidBosses)
        ? manifest.featuredRaidBosses.filter(isValidRaidBossEntry)
        : undefined,
      regionalLocations:
        manifest.regionalLocations && typeof manifest.regionalLocations === 'object'
          ? manifest.regionalLocations
          : undefined,
      pvpMetaRankings:
        manifest.pvpMetaRankings &&
        typeof manifest.pvpMetaRankings === 'object' &&
        manifest.pvpMetaRankings.entries &&
        typeof manifest.pvpMetaRankings.entries === 'object'
          ? manifest.pvpMetaRankings
          : undefined,
      availability:
        manifest.availability && typeof manifest.availability === 'object'
          ? manifest.availability
          : undefined,
    };

    applyManifestToRuntimeCatalogs(sanitizedManifest);
    await writeCacheRaw(JSON.stringify(sanitizedManifest));
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(LAST_AUTO_REFRESH_KEY, String(Date.now()));
      }
    } catch {
      // ignore storage errors
    }
    notifyCatalogListeners();

    return {
      ok: true,
      status: {
        source: 'cached_remote',
        updatedAt: sanitizedManifest.updatedAt,
        speciesCount: POKEDEX.length,
        formVariantsCount: POKEMON_FORM_VARIANTS.length,
        costumesCount: DEFAULT_COSTUMES.length,
      },
      message: tr(
        `Base de datos actualizada (${sanitizedManifest.catalogVersion})`,
        `Database updated (${sanitizedManifest.catalogVersion})`
      ),
    };
  } catch {
    return {
      ok: false,
      status: fallback,
      message: tr(
        'Modo offline: usando base de datos local verificada.',
        'Offline mode: using verified local database.'
      ),
    };
  }
}

/**
 * Throttled background refresh called once on app boot (max once every 6 hours unless forced).
 */
export async function maybeAutoRefreshDataCatalog(): Promise<void> {
  hydrateCachedCatalogSync();
  try {
    if (typeof localStorage !== 'undefined') {
      const last = Number(localStorage.getItem(LAST_AUTO_REFRESH_KEY) || '0');
      if (Date.now() - last < AUTO_REFRESH_INTERVAL_MS) return;
    }
  } catch {
    // proceed
  }
  await refreshDataCatalog();
}
