import type { VivillonDirectoryEntry } from '../../services/backend/BackendTypes';
import type { CategoryState, TradeOfferEntry } from '../../types/appTypes';

export const INACTIVE_DAYS_THRESHOLD = 15;
export const EXPIRY_DAYS_THRESHOLD = 30;

const DAY_MS = 24 * 60 * 60 * 1000;

export interface EnrichedVivillonTrainer {
  entry: VivillonDirectoryEntry;
  daysInactive: number;
  isInactive: boolean;
  offersMatchingMyWants: number;
  wantsMatchingMyOffers: number;
}

/**
 * Evaluates activity status purely client-side:
 * - >15 days since lastActiveAt -> flagged as inactive ("Usuario inactivo")
 * - >30 days since lastActiveAt -> expired (auto-hidden from directory until they reopen the app)
 */
export function evaluateDirectoryActivity(
  lastActiveAt: number,
  nowMs: number = Date.now()
): { daysInactive: number; isInactive: boolean; isExpired: boolean } {
  const diffMs = Math.max(0, nowMs - (lastActiveAt || 0));
  const daysInactive = Math.floor(diffMs / DAY_MS);
  return {
    daysInactive,
    isInactive: daysInactive > INACTIVE_DAYS_THRESHOLD,
    isExpired: daysInactive > EXPIRY_DAYS_THRESHOLD,
  };
}

/**
 * Filters, computes trade compatibility, and sorts directory trainers strictly by Vivillon pattern
 * and compatibility (ZERO location/country data ever used).
 */
export function buildVivillonDirectoryView(params: {
  entries: VivillonDirectoryEntry[];
  myProfileId: string;
  myHundo: CategoryState;
  myShiny: CategoryState;
  myOffers: TradeOfferEntry[];
  patternFilter: string | string[]; // '' or [] = all patterns
  hiddenUserIds: string[];
  nowMs?: number;
}): EnrichedVivillonTrainer[] {
  const {
    entries,
    myProfileId,
    myHundo,
    myShiny,
    myOffers,
    patternFilter,
    hiddenUserIds,
    nowMs = Date.now(),
  } = params;

  const hiddenSet = new Set(hiddenUserIds);
  const myWantedSet = new Set<number>([
    ...myHundo.filter.dexEntries.map((e) => e.dexId),
    ...myShiny.filter.dexEntries.map((e) => e.dexId),
  ]);
  const myOfferSet = new Set<number>(myOffers.map((o) => o.dexId));

  const out: EnrichedVivillonTrainer[] = [];

  const selectedPatterns = Array.isArray(patternFilter)
    ? patternFilter.filter(Boolean)
    : patternFilter
      ? [patternFilter]
      : [];
  const selectedPatternSet = selectedPatterns.length > 0 ? new Set(selectedPatterns) : null;

  for (const entry of entries) {
    if (!entry.profileId || entry.profileId === myProfileId) continue;
    if (hiddenSet.has(entry.profileId)) continue;
    if (selectedPatternSet && !selectedPatternSet.has(entry.vivillonPatternId)) continue;

    const activity = evaluateDirectoryActivity(entry.lastActiveAt, nowMs);
    if (activity.isExpired) continue;

    const theirWantedSet = new Set<number>([
      ...(entry.wantedHundoDexIds ?? []),
      ...(entry.wantedShinyDexIds ?? []),
    ]);
    const theirOfferSet = new Set<number>(entry.offerDexIds ?? []);

    let offersMatchingMyWants = 0;
    for (const id of theirOfferSet) {
      if (myWantedSet.has(id)) offersMatchingMyWants++;
    }

    let wantsMatchingMyOffers = 0;
    for (const id of myOfferSet) {
      if (theirWantedSet.has(id)) wantsMatchingMyOffers++;
    }

    out.push({
      entry,
      daysInactive: activity.daysInactive,
      isInactive: activity.isInactive,
      offersMatchingMyWants,
      wantsMatchingMyOffers,
    });
  }

  // Sort: active before inactive, higher compatibility first, then by Vivillon pattern & recency
  return out.sort((a, b) => {
    if (a.isInactive !== b.isInactive) return a.isInactive ? 1 : -1;
    const compatA = a.offersMatchingMyWants + a.wantsMatchingMyOffers;
    const compatB = b.offersMatchingMyWants + b.wantsMatchingMyOffers;
    if (compatA !== compatB) return compatB - compatA;
    if (a.entry.vivillonPatternId !== b.entry.vivillonPatternId) {
      return a.entry.vivillonPatternId.localeCompare(b.entry.vivillonPatternId);
    }
    return b.entry.lastActiveAt - a.entry.lastActiveAt;
  });
}
