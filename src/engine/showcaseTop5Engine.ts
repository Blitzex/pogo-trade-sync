import type { SavedShowcaseCandidate } from '../types/appTypes';

export const SHOWCASE_TOP5_LIMIT = 5;

export interface Top5Evaluation {
  entersTop5: boolean;
  projectedRank: number | null; // 1..5 if it enters Top 5, null if transferable
  isTransferable: boolean;
  isFirstRecord: boolean;
  fifthScore: number | null;
  currentCount: number;
}

export function getTop5ForSpecies(
  candidates: SavedShowcaseCandidate[],
  dexId: number
): SavedShowcaseCandidate[] {
  return candidates
    .filter((c) => c.dexId === dexId)
    .sort((a, b) => b.maxPoints - a.maxPoints || b.minPoints - a.minPoints || b.savedAt - a.savedAt)
    .slice(0, SHOWCASE_TOP5_LIMIT);
}

/**
 * Evaluates a candidate score against the trainer's local Top 5 for that species
 * (aligned with Pokémon GO Showcase Tuesdays' 5-entry cap).
 */
export function evaluateAgainstTop5(
  candidates: SavedShowcaseCandidate[],
  dexId: number,
  candidateScore: number
): Top5Evaluation {
  const existing = getTop5ForSpecies(candidates, dexId);
  if (candidateScore <= 0) {
    return {
      entersTop5: false,
      projectedRank: null,
      isTransferable: false,
      isFirstRecord: existing.length === 0,
      fifthScore: existing.length >= SHOWCASE_TOP5_LIMIT ? existing[SHOWCASE_TOP5_LIMIT - 1].maxPoints : null,
      currentCount: existing.length,
    };
  }

  if (existing.length === 0) {
    return {
      entersTop5: true,
      projectedRank: 1,
      isTransferable: false,
      isFirstRecord: true,
      fifthScore: null,
      currentCount: 0,
    };
  }

  let rank = 1;
  for (const item of existing) {
    if (candidateScore > item.maxPoints) {
      break;
    }
    rank++;
  }

  const entersTop5 = rank <= SHOWCASE_TOP5_LIMIT;
  const fifthScore =
    existing.length >= SHOWCASE_TOP5_LIMIT ? existing[SHOWCASE_TOP5_LIMIT - 1].maxPoints : null;

  return {
    entersTop5,
    projectedRank: entersTop5 ? rank : null,
    isTransferable: !entersTop5,
    isFirstRecord: false,
    fifthScore,
    currentCount: existing.length,
  };
}

/**
 * Inserts a candidate and keeps at most the Top 5 scores per dexId (never discarding other species' Top 5).
 */
export function upsertTop5Candidate(
  candidates: SavedShowcaseCandidate[],
  entry: SavedShowcaseCandidate
): SavedShowcaseCandidate[] {
  const sameSpecies = [...candidates.filter((c) => c.dexId === entry.dexId), entry]
    .sort((a, b) => b.maxPoints - a.maxPoints || b.minPoints - a.minPoints || b.savedAt - a.savedAt)
    .slice(0, SHOWCASE_TOP5_LIMIT);
  const others = candidates.filter((c) => c.dexId !== entry.dexId);
  return [...sameSpecies, ...others].sort((a, b) => b.maxPoints - a.maxPoints || b.savedAt - a.savedAt);
}
