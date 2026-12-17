import { POKEDEX_BY_ID } from '../data/pokedex';
import {
  getDexIdsByType,
  getPokemonSizeData,
  type PokemonSizeData,
  type PokemonTypeId,
} from '../data/showcaseSizes';
import { POKEMON_FORM_VARIANTS, getFormVariantsForDex } from '../data/pokemonCombatStats';
import { clampIv } from './ivRenameEngine';

export type ShowcaseMode = 'species' | 'type-legacy' | 'buddy';

export interface PokemonTypeMeta {
  id: PokemonTypeId;
  label: string;
  baselineDex: number;
  baselineName: string;
}

/**
 * Exact Niantic/PokemonDB type showcase baseline species (classic type-relative mode)
 * and Spanish labels for all 18 types.
 */
export const POKEMON_TYPES_ES: PokemonTypeMeta[] = [
  { id: 'normal', label: 'Normal', baselineDex: 486, baselineName: 'Regigigas' },
  { id: 'fire', label: 'Fuego', baselineDex: 146, baselineName: 'Moltres' },
  { id: 'water', label: 'Agua', baselineDex: 364, baselineName: 'Sealeo' },
  { id: 'electric', label: 'Eléctrico', baselineDex: 145, baselineName: 'Zapdos' },
  { id: 'grass', label: 'Planta', baselineDex: 192, baselineName: 'Sunflora' },
  { id: 'ice', label: 'Hielo', baselineDex: 144, baselineName: 'Articuno' },
  { id: 'fighting', label: 'Lucha', baselineDex: 783, baselineName: 'Hakamo-o' },
  { id: 'poison', label: 'Veneno', baselineDex: 24, baselineName: 'Arbok' },
  { id: 'ground', label: 'Tierra', baselineDex: 450, baselineName: 'Hippowdon' },
  { id: 'flying', label: 'Volador', baselineDex: 178, baselineName: 'Xatu' },
  { id: 'psychic', label: 'Psíquico', baselineDex: 65, baselineName: 'Alakazam' },
  { id: 'bug', label: 'Bicho', baselineDex: 402, baselineName: 'Kricketune' },
  { id: 'rock', label: 'Roca', baselineDex: 299, baselineName: 'Nosepass' },
  { id: 'ghost', label: 'Fantasma', baselineDex: 487, baselineName: 'Giratina' },
  { id: 'dragon', label: 'Dragón', baselineDex: 384, baselineName: 'Rayquaza' },
  { id: 'dark', label: 'Siniestro', baselineDex: 20, baselineName: 'Raticate' },
  { id: 'steel', label: 'Acero', baselineDex: 375, baselineName: 'Metang' },
  { id: 'fairy', label: 'Hada', baselineDex: 716, baselineName: 'Xerneas' },
];

export interface ShowcaseInput {
  dexId: number;
  formId?: string;
  heightM: number;
  weightKg: number;
  atk: number;
  def: number;
  sta: number;
  isXxl: boolean;
  mode: ShowcaseMode;
  typeFilter?: PokemonTypeId;
}

export interface ShowcaseScoreResult {
  minPoints: number;
  exactPoints: number;
  maxPoints: number;
  heightPoints: number;
  weightPoints: number;
  ivPoints: number;
  xxlBonus: number;
  sizeCategoryEstimate: 'XXS' | 'XS' | 'Normal' | 'XL' | 'XXL';
  baselineDex: number;
  baselineName: string;
  speciesBase: PokemonSizeData;
}

export function getEffectiveSpeciesSize(dexId: number, formId?: string): PokemonSizeData {
  const base = getPokemonSizeData(dexId);
  if (formId) {
    const variant = POKEMON_FORM_VARIANTS.find(
      (v) => v.dexId === dexId && v.formId === formId
    );
    if (variant) {
      return {
        ...base,
        heightM: variant.heightM,
        weightKg: variant.weightKg,
        xxlMultiplier: variant.xxlMultiplier || base.xxlMultiplier,
        weightStdDev: variant.weightStdDev,
      };
    }
  }
  return base;
}

function getBaselineForMode(
  dexId: number,
  mode: ShowcaseMode,
  typeFilter?: PokemonTypeId,
  formId?: string
): { dex: number; size: PokemonSizeData } {
  // Verified against real Pokémon GO Best Buddy showcase scores:
  // Best Buddy showcases score RELATIVE to each Pokémon's own species & form (NOT Wailord).
  if (mode === 'type-legacy' && typeFilter) {
    const meta = POKEMON_TYPES_ES.find((t) => t.id === typeFilter);
    if (meta) {
      return { dex: meta.baselineDex, size: getPokemonSizeData(meta.baselineDex) };
    }
  }
  return { dex: dexId, size: getEffectiveSpeciesSize(dexId, formId) };
}

function computeRawPoints(
  baseline: PokemonSizeData,
  heightM: number,
  weightKg: number,
  atk: number,
  def: number,
  sta: number,
  isXxl: boolean
): { total: number; heightPts: number; weightPts: number; ivPts: number; bonus: number } {
  const baseH = baseline.heightM;
  const baseW = baseline.weightKg;
  const mult = baseline.xxlMultiplier || 1.75;

  const h = Math.max(0, heightM);
  const w = Math.max(0, weightKg);

  const heightPts = baseH > 0 ? (800 * (h / baseH)) / mult : 0;
  // Exact Pokémon GO server weight max: baseW * mult + 4 * weightStdDev.
  // Equals baseW * (mult + 0.5) for normal Pokémon and handles Origin Dialga/Palkia accurately.
  const wStd = baseline.weightStdDev && baseline.weightStdDev > 0 ? baseline.weightStdDev : baseW / 8;
  const wMax = baseW * mult + 4 * wStd;
  const weightPts = wMax > 0 ? (150 * w) / wMax : 0;
  const ivPts = (50 * (clampIv(atk) + clampIv(def) + clampIv(sta))) / 45;
  const bonus = isXxl ? 178 : 0;

  return {
    total: heightPts + weightPts + ivPts + bonus,
    heightPts,
    weightPts,
    ivPts,
    bonus,
  };
}

export function estimateSizeCategory(
  heightM: number,
  baseHeightM: number
): 'XXS' | 'XS' | 'Normal' | 'XL' | 'XXL' {
  if (baseHeightM <= 0) return 'Normal';
  const ratio = heightM / baseHeightM;
  if (ratio >= 1.5) return 'XXL';
  if (ratio >= 1.25) return 'XL';
  if (ratio <= 0.5) return 'XXS';
  if (ratio <= 0.75) return 'XS';
  return 'Normal';
}

/**
 * Calculates Pokémon GO Showcase score using the exact PokemonDB / Niantic formula:
 * - 800 pts Height (80%)
 * - 150 pts Weight (15%)
 * - 50 pts IVs (5%)
 * - +178 pts XXL fudge bonus (max 1,178 for individual species / post-Sept 2024 type showcases)
 * Also computes min/max rounding range (+/-0.005m height, +/-0.05kg weight).
 */
export function calculateShowcaseScore(input: ShowcaseInput): ShowcaseScoreResult {
  const speciesBase = getEffectiveSpeciesSize(input.dexId, input.formId);
  const baseline = getBaselineForMode(input.dexId, input.mode, input.typeFilter, input.formId);

  const exact = computeRawPoints(
    baseline.size,
    input.heightM,
    input.weightKg,
    input.atk,
    input.def,
    input.sta,
    input.isXxl
  );
  const minRaw = computeRawPoints(
    baseline.size,
    Math.max(0, input.heightM - 0.005),
    Math.max(0, input.weightKg - 0.005),
    input.atk,
    input.def,
    input.sta,
    input.isXxl
  );
  const maxRaw = computeRawPoints(
    baseline.size,
    input.heightM + 0.005,
    input.weightKg + 0.005,
    input.atk,
    input.def,
    input.sta,
    input.isXxl
  );

  return {
    minPoints: Math.round(minRaw.total),
    exactPoints: Math.round(exact.total),
    maxPoints: Math.round(maxRaw.total),
    heightPoints: Math.round(exact.heightPts),
    weightPoints: Math.round(exact.weightPts),
    ivPoints: Math.round(exact.ivPts),
    xxlBonus: exact.bonus,
    sizeCategoryEstimate: estimateSizeCategory(input.heightM, speciesBase.heightM),
    baselineDex: baseline.dex,
    baselineName: POKEDEX_BY_ID.get(baseline.dex)?.name ?? `#${baseline.dex}`,
    speciesBase,
  };
}

/**
 * Returns true if a species has same-type forms with different official sizes/weights
 * (e.g. Pumpkaboo, Gourgeist, Lycanroc, Giratina).
 */
export function hasSameTypeSizeVariants(dexId: number): boolean {
  if (dexId === 710 || dexId === 711 || dexId === 745) return true;
  const variants = getFormVariantsForDex(dexId);
  if (variants.length === 0) return false;
  const base = getPokemonSizeData(dexId);
  return variants.some((v) => {
    const sameTypes =
      !v.type1 || (v.type1 === base.type1 && (v.type2 ?? '') === (base.type2 ?? ''));
    if (!sameTypes) return false;
    return (
      Math.abs(v.heightM - base.heightM) > 0.05 ||
      Math.abs(v.weightKg - base.weightKg) > 0.5 ||
      Math.abs((v.xxlMultiplier || 1.75) - (base.xxlMultiplier || 1.75)) > 0.02
    );
  });
}

/**
 * Automatically infers the exact size/form variant for Pumpkaboo (#710), Gourgeist (#711),
 * Lycanroc (#745), and other same-type multi-form species based on measured height/weight.
 */
export function inferShowcaseFormByMeasurements(
  dexId: number,
  heightM: number,
  weightKg: number
): string | undefined {
  const h = Number.isFinite(heightM) ? heightM : 0;
  const w = Number.isFinite(weightKg) ? weightKg : 0;
  if (h <= 0 && w <= 0) return undefined;

  if (dexId === 710) {
    if (h >= 0.65 || w >= 11.0) return 'super';
    if (h >= 0.45 || w >= 6.3) return 'large';
    if (h >= 0.35 || w >= 4.2) return 'average';
    return 'small';
  }

  if (dexId === 711) {
    if (h >= 1.4 || w >= 24.0) return 'super';
    if (h >= 1.0 || w >= 13.3) return 'large';
    if (h >= 0.8 || w >= 11.0) return 'average';
    return 'small';
  }

  const base = getPokemonSizeData(dexId);
  const variants = getFormVariantsForDex(dexId);
  if (variants.length === 0 || h <= 0) return undefined;

  const baseMaxPossible = base.heightM * (base.xxlMultiplier ?? 1.75) * 1.05;
  if (h > baseMaxPossible) {
    let bestForm: string | undefined;
    let bestDiff = Infinity;
    for (const v of variants) {
      if (v.heightM <= base.heightM + 0.05) continue;
      if (base.type1 && v.type1 && (base.type1 !== v.type1 || (base.type2 ?? '') !== (v.type2 ?? ''))) {
        continue;
      }
      const vMax = v.heightM * (v.xxlMultiplier || 1.75) * 1.15;
      if (h <= vMax) {
        const diff = Math.abs(h - v.heightM);
        if (diff < bestDiff) {
          bestDiff = diff;
          bestForm = v.formId;
        }
      }
    }
    return bestForm;
  }

  return undefined;
}

export function isWideShowcaseRange(score: Pick<ShowcaseScoreResult, 'minPoints' | 'maxPoints'>): boolean {
  return score.maxPoints > 0 && score.maxPoints - score.minPoints > 25;
}

export function formatShowcaseCopyLabel(
  score: Pick<ShowcaseScoreResult, 'exactPoints' | 'minPoints' | 'maxPoints'>
): string {
  if (score.exactPoints <= 0) return '';
  if (isWideShowcaseRange(score)) {
    const withSpace = `XXL ${score.minPoints}-${score.maxPoints}`;
    return withSpace.length > 12 ? `XXL${score.minPoints}-${score.maxPoints}` : withSpace;
  }
  const withSpace = `XXL ${score.exactPoints}`;
  return withSpace.length > 12 ? `XXL${score.exactPoints}` : withSpace;
}

export interface TopShowcaseSpecies {
  dexId: number;
  name: string;
  avgHeightM: number;
  avgWeightKg: number;
  estimatedMaxScore: number;
}

/**
 * Returns the Top 5 biggest Pokémon for a given type (or overall for Great Buddy mode).
 */
export function getTopShowcaseSpecies(
  typeFilter?: PokemonTypeId,
  limit = 5
): TopShowcaseSpecies[] {
  const candidates = typeFilter
    ? getDexIdsByType(typeFilter)
    : Array.from(POKEDEX_BY_ID.keys());

  const mode: ShowcaseMode = typeFilter ? 'type-legacy' : 'buddy';

  return candidates
    .map((dexId) => {
      const size = getPokemonSizeData(dexId);
      // Estimate an average XXL specimen (~1.625x height, ~2.0x weight, 15/15/15 IV)
      const score = calculateShowcaseScore({
        dexId,
        heightM: size.heightM * 1.625,
        weightKg: size.weightKg * 2.0,
        atk: 15,
        def: 15,
        sta: 15,
        isXxl: true,
        mode,
        typeFilter,
      });
      return {
        dexId,
        name: POKEDEX_BY_ID.get(dexId)?.name ?? `#${dexId}`,
        avgHeightM: size.heightM,
        avgWeightKg: size.weightKg,
        estimatedMaxScore: score.exactPoints,
      };
    })
    .sort((a, b) => b.estimatedMaxScore - a.estimatedMaxScore)
    .slice(0, limit);
}
