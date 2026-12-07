import { EVOLUTION_CHAINS, POKEDEX_BY_ID } from '../../data/pokedex';
import { getCombatStats, type PokemonCombatStats } from '../../data/pokemonCombatStats';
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
  { floor: 1, label: '1 (Buena amistad)' },
  { floor: 2, label: '2 (Gran amistad)' },
  { floor: 3, label: '3 (Ultraamistad)' },
  { floor: 4, label: '4 (Clima)' },
  { floor: 5, label: '5 (Amistad sin igual / eterna)' },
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
