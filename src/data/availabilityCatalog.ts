import type { FilterCategory } from '../engine/pogoFilterEngine';
import type { CostumeItem } from './costumes';

export type AvailabilityUnavailableReason = 'unreleased' | 'shiny_locked' | null;

export interface LiveAvailabilityPatch {
  updatedAt?: string;
  /** Dex IDs released in Pokémon GO (source: pogoapi.net released_pokemon.json) */
  releasedDexIds: number[];
  /** Dex IDs with shiny released in Pokémon GO (source: pogoapi.net shiny_pokemon.json) */
  shinyReleasedDexIds: number[];
}

/**
 * Embedded offline baseline of Pokémon species NOT yet released in Pokémon GO
 * (live snapshot verified against Pokémon GO Wiki — List_of_Pokémon, Dec 2026).
 * Automatically kept up to date via Cloudflare live catalog sync without requiring an APK update.
 */
const EMBEDDED_UNRELEASED_DEX_IDS: readonly number[] = [
  489, 490, 493,
  746, 772, 773, 801,
  833, 834, 868, 869, 871, 875, 878, 879, 880, 881, 882, 883, 896, 897, 898, 902,
  951, 952, 953, 954, 963, 964, 967, 976, 981,
  984, 985, 986, 987, 988, 989, 990, 991, 992, 993, 994, 995,
  1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
  1014, 1015, 1016, 1017, 1018, 1020, 1021, 1022, 1023, 1024, 1025,
];

/**
 * Embedded offline baseline of released Pokémon species whose Shiny is NOT yet active in Pokémon GO
 * (live snapshot verified against Pokémon GO Wiki — List_of_Shiny_Pokémon, Dec 2026).
 */
const EMBEDDED_SHINY_LOCKED_DEX_IDS: readonly number[] = [
  494,
  718, 720, 721,
  764, 774, 778, 789, 790, 802, 803, 804, 807,
  824, 825, 826, 829, 830, 835, 836, 843, 844, 845, 846, 847,
  852, 853, 874, 885, 886, 887, 890, 891, 892, 893, 905,
  917, 918, 931, 932, 933, 934, 940, 941, 942, 943, 946, 947,
  950, 955, 956, 969, 970, 978, 1012, 1013,
];

/**
 * Cross-generation evolutions whose pre-evolution is already shiny-released in Pokémon GO
 * (guards against upstream APIs omitting evolution-only shinies).
 */
const KNOWN_SHINY_EVOLUTION_OVERRIDES: ReadonlySet<number> = new Set([
  866, // Mr. Rime (evolves from Shiny Galarian Mr. Mime)
  901, // Ursaluna (evolves from Shiny Teddiursa / Ursaring)
]);

/**
 * Specific event costumes confirmed shiny-locked in Pokémon GO
 * (Clones, Armored Mewtwo, Apex Shadow Legendaries, Pikachu Ph.D.).
 */
export const SHINY_LOCKED_COSTUME_IDS: ReadonlySet<string> = new Set([
  'c-3-copy-2019',
  'c-6-copy-2019',
  'c-9-copy-2019',
  'c-25-copy-2019',
  'c-150-a',
  'c-249-s',
  'c-250-s',
  'c-25-doctor',
]);

let liveReleasedSet: Set<number> | null = null;
let liveShinyReleasedSet: Set<number> | null = null;

const embeddedUnreleasedSet = new Set<number>(EMBEDDED_UNRELEASED_DEX_IDS);
const embeddedShinyLockedSet = new Set<number>(EMBEDDED_SHINY_LOCKED_DEX_IDS);

/**
 * Applies a live availability patch from Cloudflare catalog sync (`pogoapi.net`).
 * Computes `released = releasedDexIds ∪ shinyReleasedDexIds` to guard against upstream lag.
 */
export function applyLiveAvailabilityPatch(patch?: LiveAvailabilityPatch | null): number {
  if (!patch || !Array.isArray(patch.releasedDexIds) || patch.releasedDexIds.length < 400) {
    return 0;
  }
  const nextReleased = new Set<number>();
  for (const id of patch.releasedDexIds) {
    if (Number.isInteger(id) && id > 0) nextReleased.add(id);
  }
  const nextShiny = new Set<number>();
  if (Array.isArray(patch.shinyReleasedDexIds)) {
    for (const id of patch.shinyReleasedDexIds) {
      if (Number.isInteger(id) && id > 0) {
        nextShiny.add(id);
        nextReleased.add(id);
      }
    }
  }
  for (const id of KNOWN_SHINY_EVOLUTION_OVERRIDES) {
    if (nextReleased.has(id)) nextShiny.add(id);
  }
  liveReleasedSet = nextReleased;
  liveShinyReleasedSet = nextShiny;
  return nextReleased.size;
}

/** Resets runtime live availability override back to the embedded offline snapshot (for tests). */
export function resetLiveAvailabilityPatchForTests(): void {
  liveReleasedSet = null;
  liveShinyReleasedSet = null;
}

/**
 * Returns whether a species is currently released in Pokémon GO.
 */
export function isSpeciesReleasedInPogo(dexId: number): boolean {
  if (liveReleasedSet) {
    return liveReleasedSet.has(dexId);
  }
  return !embeddedUnreleasedSet.has(dexId);
}

/**
 * Returns whether a species' Shiny form is currently active in Pokémon GO.
 */
export function isSpeciesShinyReleasedInPogo(dexId: number): boolean {
  if (!isSpeciesReleasedInPogo(dexId)) return false;
  if (KNOWN_SHINY_EVOLUTION_OVERRIDES.has(dexId)) return true;
  if (liveShinyReleasedSet) {
    return liveShinyReleasedSet.has(dexId);
  }
  return !embeddedShinyLockedSet.has(dexId);
}

/**
 * Returns `'unreleased'` if the species is not active in Pokémon GO yet,
 * `'shiny_locked'` if viewing the Shiny list and its Shiny is not active yet,
 * or `null` when currently obtainable in the game.
 *
 * Visual indicator only: never blocks the user from adding/editing the Pokémon in filter codes.
 */
export function getSpeciesUnavailableReason(
  dexId: number,
  category: FilterCategory
): AvailabilityUnavailableReason {
  if (!isSpeciesReleasedInPogo(dexId)) return 'unreleased';
  if (category === 'shiny' && !isSpeciesShinyReleasedInPogo(dexId)) return 'shiny_locked';
  return null;
}

/**
 * Returns the unavailability reason for a specific costume item in the given category.
 */
export function getCostumeUnavailableReason(
  item: Pick<CostumeItem, 'id' | 'dexId' | 'isCustom'>,
  category: FilterCategory
): AvailabilityUnavailableReason {
  if (!isSpeciesReleasedInPogo(item.dexId)) return 'unreleased';
  if (category === 'shiny') {
    if (SHINY_LOCKED_COSTUME_IDS.has(item.id)) return 'shiny_locked';
    if (!isSpeciesShinyReleasedInPogo(item.dexId)) return 'shiny_locked';
  }
  return null;
}

import type { AppLanguage } from '../types/appTypes';

/**
 * Short localized badge label for cards and modals.
 */
export function getUnavailableBadgeLabel(
  reason: AvailabilityUnavailableReason,
  langOrIsEn: boolean | AppLanguage
): string {
  const isJa = langOrIsEn === 'ja';
  const isEn = langOrIsEn === true || langOrIsEn === 'en';
  if (reason === 'unreleased') {
    return isJa ? '未実装' : isEn ? 'Unreleased' : 'No activo';
  }
  if (reason === 'shiny_locked') {
    return isJa ? '色違い 🔒' : 'Shiny 🔒';
  }
  return '';
}
