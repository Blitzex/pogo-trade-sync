import { EVOLUTION_CHAINS, POKEDEX_BY_ID } from '../../data/pokedex';
import { getCombatStats, type PokemonCombatStats } from '../../data/pokemonCombatStats';
import {
  classifyPvpMetaTier,
  getPvpMetaRank,
  type PvpMetaLeagueKey,
  type PvpMetaRankEntry,
  type PvpMetaTier,
} from '../../data/pvpMetaRankings';
import {
  PVP_CPM_TABLE,
  calculatePowerUpCost,
  indexToLevel,
  levelToIndex,
} from './pvpCpmTable';

export type PvpLeagueId = 'little' | 'great' | 'ultra' | 'master';
export type PvpLevelCap = 40 | 50 | 51;

export interface PvpLeagueMeta {
  id: PvpLeagueId;
  label: string;
  shortLabel: string;
  cpCap: number;
}

export const PVP_LEAGUES: readonly PvpLeagueMeta[] = [
  { id: 'little', label: 'Copa Chica (500)', shortLabel: '500', cpCap: 500 },
  { id: 'great', label: 'Liga Super (1500)', shortLabel: 'Super', cpCap: 1500 },
  { id: 'ultra', label: 'Liga Ultra (2500)', shortLabel: 'Ultra', cpCap: 2500 },
  { id: 'master', label: 'Liga Máster (∞)', shortLabel: 'Máster', cpCap: 99999 },
];

export interface PvpIvFloorOption {
  floor: number;
  label: string;
}

export const PVP_IV_FLOORS: readonly PvpIvFloorOption[] = [
  { floor: 0, label: '0 (Salvaje)' },
  { floor: 1, label: '1 (Buena Amistad)' },
  { floor: 2, label: '2 (Gran Amistad)' },
  { floor: 3, label: '3 (Ultraamistad)' },
  { floor: 4, label: '4 (Clima)' },
  { floor: 5, label: '5 (Amistad sin Igual / Inquebrantable)' },
  { floor: 6, label: '6 (Oscuro Raid)' },
  { floor: 10, label: '10 (Incursión / Huevo / Misión)' },
  { floor: 12, label: '12 (Suerte)' },
];

export interface PvpSpreadMetrics {
  atkIv: number;
  defIv: number;
  staIv: number;
  level: number;
  cp: number;
  effAtk: number;
  effDef: number;
  effHp: number;
  statProduct: number;
  rank: number;
  statProductPct: number;
}

export interface PvpEvaluationResult {
  dexId: number;
  formId?: string;
  name: string;
  league: PvpLeagueId;
  cpCap: number;
  levelCap: PvpLevelCap;
  ivFloor: number;
  totalSpreads: number;
  spread: PvpSpreadMetrics;
  rank1: PvpSpreadMetrics;
  top5: PvpSpreadMetrics[];
  powerUpCost: { stardust: number; candy: number; xlCandy: number };
  /** Global PvPoke viability ranking for this species in the selected league (Great / Ultra / Master) */
  metaRank: PvpMetaRankEntry | null;
  metaTier: PvpMetaTier;
}

export function computePokemonCp(
  stats: PokemonCombatStats,
  atkIv: number,
  defIv: number,
  staIv: number,
  cpm: number
): number {
  const raw =
    (stats.baseAtk + atkIv) *
    Math.sqrt(stats.baseDef + defIv) *
    Math.sqrt(stats.baseSta + staIv) *
    cpm *
    cpm *
    0.1;
  return Math.max(10, Math.floor(raw));
}

function findMaxLevelUnderCap(
  stats: PokemonCombatStats,
  atkIv: number,
  defIv: number,
  staIv: number,
  cpCap: number,
  maxIdx: number
): { idx: number; cp: number } {
  // Binary search over CPM table (monotonic increasing)
  let lo = 0;
  let hi = maxIdx;
  let bestIdx = 0;
  let bestCp = computePokemonCp(stats, atkIv, defIv, staIv, PVP_CPM_TABLE[0]);

  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    const cp = computePokemonCp(stats, atkIv, defIv, staIv, PVP_CPM_TABLE[mid]);
    if (cp <= cpCap) {
      bestIdx = mid;
      bestCp = cp;
      lo = mid + 1;
    } else {
      hi = mid - 1;
    }
  }
  return { idx: bestIdx, cp: bestCp };
}

function buildSpreadMetric(
  stats: PokemonCombatStats,
  atkIv: number,
  defIv: number,
  staIv: number,
  cpCap: number,
  maxIdx: number
): Omit<PvpSpreadMetrics, 'rank' | 'statProductPct'> {
  const { idx, cp } = findMaxLevelUnderCap(stats, atkIv, defIv, staIv, cpCap, maxIdx);
  const cpm = PVP_CPM_TABLE[idx];
  const effAtk = (stats.baseAtk + atkIv) * cpm;
  const effDef = (stats.baseDef + defIv) * cpm;
  const effHp = Math.max(10, Math.floor((stats.baseSta + staIv) * cpm));
  const statProduct = effAtk * effDef * effHp;
  return {
    atkIv,
    defIv,
    staIv,
    level: indexToLevel(idx),
    cp,
    effAtk: Number(effAtk.toFixed(1)),
    effDef: Number(effDef.toFixed(1)),
    effHp,
    statProduct,
  };
}

// LRU-like small cache for ranked tables to make repeated IV slider drags instant (<0.1ms)
const RANK_CACHE = new Map<string, PvpSpreadMetrics[]>();

function getRankedSpreads(
  stats: PokemonCombatStats,
  cpCap: number,
  levelCap: PvpLevelCap,
  ivFloor: number
): PvpSpreadMetrics[] {
  const key = `${stats.dexId}:${stats.baseAtk}:${stats.baseDef}:${stats.baseSta}:${cpCap}:${levelCap}:${ivFloor}`;
  const cached = RANK_CACHE.get(key);
  if (cached) return cached;

  const maxIdx = levelToIndex(levelCap);
  const rawList: Omit<PvpSpreadMetrics, 'rank' | 'statProductPct'>[] = [];

  for (let a = ivFloor; a <= 15; a++) {
    for (let d = ivFloor; d <= 15; d++) {
      for (let s = ivFloor; s <= 15; s++) {
        rawList.push(buildSpreadMetric(stats, a, d, s, cpCap, maxIdx));
      }
    }
  }

  rawList.sort(
    (x, y) =>
      y.statProduct - x.statProduct ||
      y.cp - x.cp ||
      y.atkIv - x.atkIv ||
      y.defIv - x.defIv
  );

  const maxProd = rawList[0]?.statProduct || 1;
  const ranked: PvpSpreadMetrics[] = rawList.map((item, idx) => ({
    ...item,
    rank: idx + 1,
    statProductPct: Number(((item.statProduct / maxProd) * 100).toFixed(2)),
  }));

  if (RANK_CACHE.size > 40) {
    const firstKey = RANK_CACHE.keys().next().value;
    if (firstKey) RANK_CACHE.delete(firstKey);
  }
  RANK_CACHE.set(key, ranked);
  return ranked;
}

export function evaluatePvpSpread(params: {
  dexId: number;
  formId?: string;
  atkIv: number;
  defIv: number;
  staIv: number;
  league: PvpLeagueId;
  levelCap?: PvpLevelCap;
  ivFloor?: number;
  currentLevel?: number;
}): PvpEvaluationResult | null {
  const stats = getCombatStats(params.dexId, params.formId);
  if (!stats) return null;

  const leagueMeta = PVP_LEAGUES.find((l) => l.id === params.league) ?? PVP_LEAGUES[1];
  const levelCap: PvpLevelCap = params.levelCap ?? 50;
  const ivFloor = Math.max(0, Math.min(15, params.ivFloor ?? 0));
  const atkIv = Math.max(ivFloor, Math.min(15, Math.round(params.atkIv)));
  const defIv = Math.max(ivFloor, Math.min(15, Math.round(params.defIv)));
  const staIv = Math.max(ivFloor, Math.min(15, Math.round(params.staIv)));

  const ranked = getRankedSpreads(stats, leagueMeta.cpCap, levelCap, ivFloor);
  const found =
    ranked.find((r) => r.atkIv === atkIv && r.defIv === defIv && r.staIv === staIv) ?? ranked[0];
  const speciesName = POKEDEX_BY_ID.get(params.dexId)?.name ?? `#${params.dexId}`;
  const metaRank =
    params.league === 'great' || params.league === 'ultra' || params.league === 'master'
      ? getPvpMetaRank(params.dexId, params.league, params.formId)
      : null;

  return {
    dexId: params.dexId,
    formId: params.formId,
    name: speciesName,
    league: params.league,
    cpCap: leagueMeta.cpCap,
    levelCap,
    ivFloor,
    totalSpreads: ranked.length,
    spread: found,
    rank1: ranked[0],
    top5: ranked.slice(0, 5),
    powerUpCost: calculatePowerUpCost(params.currentLevel ?? 15, found.level),
    metaRank,
    metaTier: classifyPvpMetaTier(metaRank?.rank),
  };
}

/**
 * Evaluates a Pokémon AND all members of its evolution family (e.g., Eevee + all 8 Eeveelutions)
 * for the selected league, IVs, level cap, and IV floor.
 */
export function evaluateEvolutionFamilyPvp(params: {
  dexId: number;
  formId?: string;
  atkIv: number;
  defIv: number;
  staIv: number;
  league: PvpLeagueId;
  levelCap?: PvpLevelCap;
  ivFloor?: number;
  currentLevel?: number;
}): PvpEvaluationResult[] {
  const chainId = POKEDEX_BY_ID.get(params.dexId)?.chainId;
  const chain = (chainId != null ? EVOLUTION_CHAINS.get(chainId) : undefined) ?? [params.dexId];
  const startIdx = Math.max(0, chain.indexOf(params.dexId));
  // Include selected species and all its evolutions (or full chain if branched like Eevee)
  const targetIds = chain.length > 3 ? chain : chain.slice(startIdx);
  const results: PvpEvaluationResult[] = [];
  for (const id of targetIds) {
    const res = evaluatePvpSpread({
      ...params,
      dexId: id,
      formId: id === params.dexId ? params.formId : undefined,
    });
    if (res) results.push(res);
  }
  return results;
}

export type PvpLeagueUsefulness = 'ideal' | 'good' | 'meta_low_iv' | 'low_meta';

export interface PvpLeagueViabilitySummary {
  league: PvpMetaLeagueKey;
  bestMember: PvpEvaluationResult;
  metaRank: PvpMetaRankEntry | null;
  metaTier: PvpMetaTier;
  usefulness: PvpLeagueUsefulness;
  suitabilityScore: number;
  isRecommended: boolean;
}

export interface PvpMultiLeagueViability {
  leagues: Record<PvpMetaLeagueKey, PvpLeagueViabilitySummary | null>;
  orderedLeagues: PvpLeagueViabilitySummary[];
  recommendedLeague: PvpMetaLeagueKey | null;
  usefulLeagues: PvpMetaLeagueKey[];
}

function computeMemberLeagueSuitability(res: PvpEvaluationResult): {
  score: number;
  usefulness: PvpLeagueUsefulness;
} {
  const meta = res.metaRank;
  if (!meta) {
    return { score: 0, usefulness: 'low_meta' };
  }

  let metaFactor = meta.score;
  if (meta.rank <= 30) {
    metaFactor = meta.score;
  } else if (meta.rank <= 100) {
    metaFactor = meta.score * 0.94;
  } else if (meta.rank <= 250) {
    metaFactor = meta.score * 0.80;
  } else if (meta.rank <= 450) {
    metaFactor = meta.score * 0.55;
  } else {
    metaFactor = meta.score * 0.30;
  }

  const ivRank = res.spread.rank;
  let ivFactor = 0.42;
  if (ivRank <= 10) ivFactor = 1.0;
  else if (ivRank <= 50) ivFactor = 0.97;
  else if (ivRank <= 150) ivFactor = 0.92;
  else if (ivRank <= 400) ivFactor = 0.84;
  else if (ivRank <= 1000) ivFactor = 0.72;
  else if (ivRank <= 2000) ivFactor = 0.58;

  // In Master League, IV quality has a stricter floor (high IVs / 96%+ expected)
  if (res.league === 'master' && res.spread.statProductPct < 96.5) {
    ivFactor *= 0.65;
  }

  let cpCapPenalty = 1.0;
  if (res.league === 'ultra' && res.spread.cp < 2000 && meta.rank > 120) {
    cpCapPenalty = 0.4;
  } else if (res.league === 'great' && res.spread.cp < 1150 && meta.rank > 120) {
    cpCapPenalty = 0.4;
  }

  const score = Math.round(metaFactor * ivFactor * cpCapPenalty);

  let usefulness: PvpLeagueUsefulness = 'low_meta';
  if (meta.rank <= 100 && ivRank <= 150 && (res.league !== 'master' || res.spread.statProductPct >= 97.5)) {
    usefulness = 'ideal';
  } else if (meta.rank <= 250 && ivRank <= 600 && (res.league !== 'master' || res.spread.statProductPct >= 96.0)) {
    usefulness = 'good';
  } else if (meta.rank <= 150) {
    usefulness = 'meta_low_iv';
  }

  return { score, usefulness };
}

/**
 * Evaluates Great (1500), Ultra (2500), and Master (∞) across the entire evolution family
 * combining species IV rank + official PvPoke global meta ranking to determine which league(s)
 * the scanned Pokémon is actually useful for.
 */
export function evaluateMultiLeaguePvpViability(params: {
  dexId: number;
  formId?: string;
  atkIv: number;
  defIv: number;
  staIv: number;
  levelCap?: PvpLevelCap;
  ivFloor?: number;
  currentLevel?: number;
}): PvpMultiLeagueViability {
  const mainLeagues: PvpMetaLeagueKey[] = ['great', 'ultra', 'master'];
  const leagues: Record<PvpMetaLeagueKey, PvpLeagueViabilitySummary | null> = {
    great: null,
    ultra: null,
    master: null,
  };

  const candidates: PvpLeagueViabilitySummary[] = [];

  for (const league of mainLeagues) {
    const family = evaluateEvolutionFamilyPvp({ ...params, league });
    if (family.length === 0) continue;

    let bestRes = family[0];
    let bestEval = computeMemberLeagueSuitability(bestRes);

    for (let i = 1; i < family.length; i++) {
      const candidate = family[i];
      const candidateEval = computeMemberLeagueSuitability(candidate);
      const isBetter =
        candidateEval.score > bestEval.score ||
        (candidateEval.score === bestEval.score &&
          (candidate.metaRank?.rank ?? 99999) < (bestRes.metaRank?.rank ?? 99999)) ||
        (candidateEval.score === bestEval.score &&
          (candidate.metaRank?.rank ?? 99999) === (bestRes.metaRank?.rank ?? 99999) &&
          candidate.spread.rank < bestRes.spread.rank);
      if (isBetter) {
        bestRes = candidate;
        bestEval = candidateEval;
      }
    }

    const summary: PvpLeagueViabilitySummary = {
      league,
      bestMember: bestRes,
      metaRank: bestRes.metaRank,
      metaTier: bestRes.metaTier,
      usefulness: bestEval.usefulness,
      suitabilityScore: bestEval.score,
      isRecommended: false,
    };
    leagues[league] = summary;
    candidates.push(summary);
  }

  candidates.sort(
    (a, b) =>
      b.suitabilityScore - a.suitabilityScore ||
      (a.metaRank?.rank ?? 99999) - (b.metaRank?.rank ?? 99999) ||
      a.bestMember.spread.rank - b.bestMember.spread.rank
  );

  const usefulLeagues = candidates
    .filter((c) => c.usefulness === 'ideal' || c.usefulness === 'good')
    .map((c) => c.league);

  const topCandidate = candidates[0] ?? null;
  let recommendedLeague: PvpMetaLeagueKey | null = null;
  if (
    topCandidate &&
    (topCandidate.usefulness === 'ideal' || topCandidate.usefulness === 'good')
  ) {
    recommendedLeague = topCandidate.league;
    topCandidate.isRecommended = true;
  }

  return {
    leagues,
    orderedLeagues: candidates,
    recommendedLeague,
    usefulLeagues,
  };
}

/**
 * Formats a Pokémon GO-compliant (<= 12 chars) PvP nickname indicating PvP role,
 * species IV rank, and target league.
 * Examples (ES):
 * - #1 Ultra   -> "PvP #1 Ultra"  (12 chars)
 * - #1 Great   -> "PvP #1 Super"  (12 chars)
 * - #1 Master  -> "PvP #1 Mast"   (11 chars)
 * - #12 Great  -> "PvP #12 Sup"   (11 chars)
 * - #123 Ultra -> "PvP #123 Ult"  (12 chars)
 * - #1234 Grt  -> "PvP#1234 Sup"  (12 chars)
 */
import type { AppLanguage } from '../../types/appTypes';

export function formatPvpPokemonNickname(
  league: PvpLeagueId,
  rank: number,
  langOrIsEn: boolean | AppLanguage = false
): string {
  const safeRank = Math.max(1, Math.min(4096, Math.round(rank)));
  const rankStr = String(safeRank);
  const isJa = langOrIsEn === 'ja';
  const isEn = langOrIsEn === true || langOrIsEn === 'en';

  if (league === 'little') {
    const prefix = rankStr.length >= 4 ? 'PvP#' : 'PvP #';
    return `${prefix}${rankStr} 500`;
  }

  if (isJa) {
    const short = league === 'great' ? 'SL' : league === 'ultra' ? 'HL' : 'ML';
    const prefix = rankStr.length >= 4 ? 'PvP#' : 'PvP #';
    return `${prefix}${rankStr} ${short}`;
  }

  if (isEn) {
    if (rankStr.length === 1) {
      const full = league === 'great' ? 'Great' : league === 'ultra' ? 'Ultra' : 'Mast';
      return `PvP #${rankStr} ${full}`;
    }
    const short = league === 'great' ? 'GL' : league === 'ultra' ? 'UL' : 'ML';
    return `PvP #${rankStr} ${short}`;
  }

  // Spanish natural format
  if (rankStr.length === 1) {
    const full = league === 'great' ? 'Super' : league === 'ultra' ? 'Ultra' : 'Mast';
    return `PvP #${rankStr} ${full}`;
  }
  const short = league === 'great' ? 'Sup' : league === 'ultra' ? 'Ult' : 'Mst';
  const prefix = rankStr.length >= 4 ? 'PvP#' : 'PvP #';
  return `${prefix}${rankStr} ${short}`;
}
