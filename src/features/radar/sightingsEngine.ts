import { POKEDEX, POKEDEX_BY_ID } from '../../data/pokedex';
import { normalizeToken } from '../../data/vivillon';
import type { CategoryState, RadarSettings } from '../../types/appTypes';
import { isEventEntryWantedInCategory } from '../events/eventPlannerEngine';
import type { EventTemplate } from '../events/eventsCatalog';

export type SightingKind = 'hundo' | 'mission';

export interface FriendSighting {
  id: string;
  reporterUsername: string;
  reporterNormalized: string;
  kind: SightingKind;
  dexId: number;
  pokemonName: string;
  lat: number;
  lng: number;
  taskText?: string;
  stopName?: string;
  note?: string;
  createdAt: number;
  expiresAt: number;
}

export interface EvaluatedSighting {
  sighting: FriendSighting;
  distanceKm: number | null;
  withinRadius: boolean;
  wantedHundo: boolean;
  wantedShiny: boolean;
  isOwnReport: boolean;
  matchesUserCriteria: boolean;
  remainingMs: number;
}

export interface ParsedCoordinateInput {
  lat: number | null;
  lng: number | null;
  dexId: number | null;
  pokemonName: string | null;
  suggestedKind: SightingKind;
}

export interface ActiveWantedMission {
  eventId: string;
  eventName: string;
  task: string;
  rewards: Array<{
    dexId: number;
    displayName: string;
    wantedHundo: boolean;
    wantedShiny: boolean;
    maxCp100?: number;
  }>;
}

export const DEFAULT_RADAR_SETTINGS: RadarSettings = {
  radiusKm: 5,
  includeShinyWanted: false,
  notifyMatches: true,
};

/**
 * Computes exact great-circle distance in kilometers (Haversine formula).
 */
export function calculateDistanceKm(
  lat1: number,
  lng1: number,
  lat2: number,
  lng2: number
): number {
  const toRad = (deg: number) => (deg * Math.PI) / 180;
  const R = 6371.0088;
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLng / 2) ** 2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(Math.max(0, 1 - a)));
}

export function formatDistanceLabel(
  km: number | null,
  langOrIsEn: 'es' | 'en' | 'ja' | boolean = false
): string {
  const lang = typeof langOrIsEn === 'boolean' ? (langOrIsEn ? 'en' : 'es') : langOrIsEn;
  if (km == null || !Number.isFinite(km)) {
    return lang === 'ja' ? '位置未設定' : lang === 'en' ? 'No location set' : 'Sin ubicación';
  }
  if (km < 1) {
    return `${Math.max(1, Math.round(km * 1000))} m`;
  }
  if (km < 10) {
    return `${km.toFixed(1)} km`;
  }
  return `${Math.round(km)} km`;
}

export function buildGoogleMapsUrl(lat: number, lng: number): string {
  return `https://www.google.com/maps/search/?api=1&query=${lat.toFixed(6)},${lng.toFixed(6)}`;
}

export function computeEndOfTodayTimestamp(nowMs = Date.now()): number {
  const d = new Date(nowMs);
  d.setHours(23, 59, 59, 999);
  return d.getTime();
}

export function formatRemainingSightingTime(
  expiresAt: number,
  kind: SightingKind,
  nowMs = Date.now(),
  langOrIsEn: 'es' | 'en' | 'ja' | boolean = false
): string {
  const lang = typeof langOrIsEn === 'boolean' ? (langOrIsEn ? 'en' : 'es') : langOrIsEn;
  const rem = Math.max(0, expiresAt - nowMs);
  if (rem <= 0) return lang === 'ja' ? '期限切れ' : lang === 'en' ? 'Expired' : 'Caducado';
  if (kind === 'mission') {
    const hours = Math.floor(rem / 3_600_000);
    const mins = Math.floor((rem % 3_600_000) / 60_000);
    if (hours >= 1) {
      return lang === 'ja'
        ? `00:00まで（${hours}時間${mins}分）`
        : lang === 'en'
          ? `Until 00:00 (${hours}h ${mins}m)`
          : `Hasta 00:00 (${hours}h ${mins}m)`;
    }
    return lang === 'ja'
      ? `残り${Math.max(1, mins)}分`
      : lang === 'en'
        ? `${Math.max(1, mins)}m left`
        : `${Math.max(1, mins)} min`;
  }
  const mins = Math.max(1, Math.ceil(rem / 60_000));
  return lang === 'ja' ? `残り約${mins}分` : lang === 'en' ? `~${mins} min left` : `~${mins} min`;
}

// Sorted longest-name-first once for accurate multi-word species matching
const POKEDEX_BY_NAME_LENGTH = [...POKEDEX]
  .map((p) => ({ id: p.id, name: p.name, norm: normalizeToken(p.name) }))
  .filter((p) => p.norm.length >= 3)
  .sort((a, b) => b.norm.length - a.norm.length);

/**
 * Extracts coordinates (lat, lng), Pokémon species, and sighting type from pasted
 * WhatsApp/Telegram/Discord alerts, Google Maps links, or bare coordinate strings.
 */
export function parseCoordinatesAndSpecies(rawText: string): ParsedCoordinateInput {
  const text = (rawText || '').trim();
  if (!text) {
    return { lat: null, lng: null, dexId: null, pokemonName: null, suggestedKind: 'hundo' };
  }

  // 1. Extract lat/lng pair (plain "lat, lng", "@lat,lng", "query=lat,lng", "q=lat,lng", or whitespace-separated decimals)
  let lat: number | null = null;
  let lng: number | null = null;
  const coordRegex =
    /(?:@|query=|q=)?(-?\d{1,2}\.\d{3,8})\s*[,;\s]\s*(-?\d{1,3}\.\d{3,8})/;
  const coordMatch = text.match(coordRegex);
  if (coordMatch) {
    const cLat = Number(coordMatch[1]);
    const cLng = Number(coordMatch[2]);
    if (
      Number.isFinite(cLat) &&
      Number.isFinite(cLng) &&
      Math.abs(cLat) <= 90 &&
      Math.abs(cLng) <= 180
    ) {
      lat = Number(cLat.toFixed(6));
      lng = Number(cLng.toFixed(6));
    }
  }

  // 2. Detect Pokémon by #dexId or species name
  let dexId: number | null = null;
  let pokemonName: string | null = null;

  const dexMatch = text.match(/#(\d{1,4})\b/);
  if (dexMatch) {
    const id = Number(dexMatch[1]);
    const sp = POKEDEX_BY_ID.get(id);
    if (sp) {
      dexId = sp.id;
      pokemonName = sp.name;
    }
  }

  if (dexId == null) {
    const normText = ` ${normalizeToken(text)} `;
    for (const p of POKEDEX_BY_NAME_LENGTH) {
      const idx = normText.indexOf(` ${p.norm} `);
      if (idx !== -1) {
        dexId = p.id;
        pokemonName = p.name;
        break;
      }
    }
  }

  // 3. Detect whether the text refers to a PokéStop Field Research mission
  const normLower = normalizeToken(text);
  const isMissionHint = /\b(mision|mission|quest|tarea|parada|pokeparada|pokestop|investigacion|research)\b/.test(
    normLower
  );

  return {
    lat,
    lng,
    dexId,
    pokemonName,
    suggestedKind: isMissionHint ? 'mission' : 'hundo',
  };
}

export function getWantedStatusForSpecies(
  dexId: number,
  myHundo: CategoryState,
  myShiny: CategoryState
): { wantedHundo: boolean; wantedShiny: boolean } {
  const wantedHundo = myHundo.filter.dexEntries.some((e) => e.dexId === dexId);
  const wantedShiny = myShiny.filter.dexEntries.some((e) => e.dexId === dexId);
  return { wantedHundo, wantedShiny };
}

/**
 * Evaluates active friend sightings against the user's missing lists and local privacy radius.
 * Only sightings that match the user's missing Pokémon AND fall within radiusKm are marked
 * `matchesUserCriteria: true`.
 */
export function evaluateFriendSightings(params: {
  sightings: readonly FriendSighting[];
  myHundo: CategoryState;
  myShiny: CategoryState;
  radarSettings: RadarSettings;
  myNormalizedUsername: string;
  nowMs?: number;
}): {
  matched: EvaluatedSighting[];
  allActive: EvaluatedSighting[];
} {
  const now = params.nowMs ?? Date.now();
  const hasHome =
    typeof params.radarSettings.homeLat === 'number' &&
    typeof params.radarSettings.homeLng === 'number' &&
    Number.isFinite(params.radarSettings.homeLat) &&
    Number.isFinite(params.radarSettings.homeLng);
  const radiusKm = Math.max(0.5, params.radarSettings.radiusKm || DEFAULT_RADAR_SETTINGS.radiusKm);
  const myNorm = params.myNormalizedUsername.trim().toLowerCase();

  const allActive: EvaluatedSighting[] = [];

  for (const s of params.sightings) {
    if (!s || s.expiresAt <= now) continue;
    const distanceKm = hasHome
      ? calculateDistanceKm(
          params.radarSettings.homeLat!,
          params.radarSettings.homeLng!,
          s.lat,
          s.lng
        )
      : null;
    const withinRadius = distanceKm != null ? distanceKm <= radiusKm : true;
    const { wantedHundo, wantedShiny } = getWantedStatusForSpecies(
      s.dexId,
      params.myHundo,
      params.myShiny
    );
    const isOwnReport = Boolean(myNorm) && s.reporterNormalized === myNorm;
    const wantedMatch =
      wantedHundo || (params.radarSettings.includeShinyWanted && wantedShiny);
    const matchesUserCriteria = wantedMatch && withinRadius;

    allActive.push({
      sighting: s,
      distanceKm,
      withinRadius,
      wantedHundo,
      wantedShiny,
      isOwnReport,
      matchesUserCriteria,
      remainingMs: s.expiresAt - now,
    });
  }

  const sortFn = (a: EvaluatedSighting, b: EvaluatedSighting) => {
    if (a.distanceKm != null && b.distanceKm != null && Math.abs(a.distanceKm - b.distanceKm) > 0.05) {
      return a.distanceKm - b.distanceKm;
    }
    return b.sighting.createdAt - a.sighting.createdAt;
  };

  allActive.sort(sortFn);
  const matched = allActive.filter((item) => item.matchesUserCriteria);
  return { matched, allActive };
}

/**
 * Extracts active Field Research missions from currently live events whose encounter rewards
 * match the trainer's missing 100% or Shiny lists.
 */
export function extractActiveWantedMissions(params: {
  events: readonly EventTemplate[];
  myHundo: CategoryState;
  myShiny: CategoryState;
  includeShinyWanted: boolean;
  nowMs?: number;
}): ActiveWantedMission[] {
  const now = params.nowMs ?? Date.now();
  const results: ActiveWantedMission[] = [];

  for (const ev of params.events) {
    // Only consider currently active or imminent events (skip expired events)
    if (ev.endsAt) {
      const endMs = Date.parse(ev.endsAt);
      if (Number.isFinite(endMs) && now > endMs + 2 * 3_600_000) continue;
    }
    if (ev.startsAt) {
      const startMs = Date.parse(ev.startsAt);
      if (Number.isFinite(startMs) && now < startMs - 24 * 3_600_000) continue;
    }

    for (const sec of ev.sections) {
      if (!sec.customEntries || sec.customEntries.length === 0) continue;
      const byTask = new Map<string, ActiveWantedMission['rewards']>();
      for (const entry of sec.customEntries) {
        if (!entry.missionTask || entry.dexId <= 0) continue;
        const formHint = `${entry.displayName ?? ''} ${entry.markKey ?? ''} ${entry.subtitle ?? ''}`;
        const wantedHundo = isEventEntryWantedInCategory(params.myHundo, entry.dexId, formHint);
        const wantedShiny = isEventEntryWantedInCategory(params.myShiny, entry.dexId, formHint);
        if (!wantedHundo && !(params.includeShinyWanted && wantedShiny)) continue;
        const list = byTask.get(entry.missionTask) ?? [];
        if (!list.some((r) => r.dexId === entry.dexId && r.displayName === entry.displayName)) {
          list.push({
            dexId: entry.dexId,
            displayName: entry.displayName,
            wantedHundo,
            wantedShiny,
            maxCp100: entry.maxCp100,
          });
        }
        byTask.set(entry.missionTask, list);
      }
      for (const [task, rewards] of byTask.entries()) {
        if (rewards.length > 0) {
          results.push({
            eventId: ev.id,
            eventName: ev.name,
            task,
            rewards,
          });
        }
      }
    }
  }

  return results;
}
