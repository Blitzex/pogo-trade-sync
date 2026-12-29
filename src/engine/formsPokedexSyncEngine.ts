import {
  FORM_GROUPS_BY_DEX,
  POKEMON_FORM_GROUPS,
  type PokemonFormGroup,
  type PokemonFormVariant,
} from '../data/pokemonForms';
import { normalizeToken } from '../data/vivillon';
import type { DexFilterEntry, FilterConfig } from './pogoFilterEngine';
import type { CategoryState } from '../types/appTypes';

function getLiveFormGroupByDex(dexId: number): PokemonFormGroup | undefined {
  return FORM_GROUPS_BY_DEX.get(dexId);
}

function lookupLiveVariantById(
  formId: string
): { group: PokemonFormGroup; variant: PokemonFormVariant } | undefined {
  for (const g of POKEMON_FORM_GROUPS) {
    for (const v of g.variants) {
      if (v.id === formId) return { group: g, variant: v };
    }
  }
  return undefined;
}

/**
 * Returns the canonical search-code note tag (e.g. "alola", "galar", "apasionado", "rojo")
 * representing a specific variant inside a dexEntry's `//notes`.
 */
export function getVariantNoteTag(variant: PokemonFormVariant): string {
  if (variant.regionTag && variant.regionTag.trim()) {
    return normalizeToken(variant.regionTag);
  }
  // Extract first meaningful slug from variant.id ("f-741-apasionado" -> "apasionado")
  const parts = variant.id.split('-');
  if (parts.length >= 3) {
    return normalizeToken(parts.slice(2).join('-'));
  }
  return normalizeToken(variant.label);
}

const SYNC_NOTE_TAG_ALIASES: Readonly<Record<string, string>> = {
  ordinary: 'habitual',
  resolute: 'brio',
  '10%': '10',
  '50%': '50',
  '100': 'completo',
  '100%': 'completo',
  completa: 'completo',
  complete: 'completo',
  ultranecrozma: 'ultra',
  'ultra-necrozma': 'ultra',
};

function variantMatchesAnyNote(variant: PokemonFormVariant, notes: string[]): boolean {
  if (notes.length === 0) return false;
  const normTag = getVariantNoteTag(variant);
  const normLabel = normalizeToken(variant.label);
  for (const raw of notes) {
    const n = normalizeToken(raw);
    if (!n) continue;
    const aliased = SYNC_NOTE_TAG_ALIASES[n] ?? n;
    if (n === normTag || aliased === normTag || n === normLabel) return true;
    if (normTag.length >= 4 && (n.includes(normTag) || normTag.includes(n))) return true;
  }
  return false;
}

/**
 * Derives the complete `formsObtained` map strictly from `FilterConfig.dexEntries` (Pokédex/Código).
 * Rules:
 * - Species NOT in `dexEntries` -> all forms of that species are OBTAINED (`true`).
 * - Species in `dexEntries` with NO notes (`notes.length === 0`) -> all forms are MISSING (`false`).
 * - Species in `dexEntries` WITH notes -> variants matching a note are MISSING (`false`),
 *   while variants NOT mentioned in the notes are OBTAINED (`true`).
 */
export function deriveFormsObtainedFromFilter(filter: FilterConfig): Record<string, boolean> {
  const entryByDex = new Map<number, DexFilterEntry>();
  for (const e of filter.dexEntries) {
    entryByDex.set(e.dexId, e);
  }

  const out: Record<string, boolean> = {};
  for (const group of POKEMON_FORM_GROUPS) {
    const entry = entryByDex.get(group.dexId);
    if (!entry) {
      for (const v of group.variants) {
        out[v.id] = true;
      }
      continue;
    }

    if (entry.notes.length === 0) {
      for (const v of group.variants) {
        out[v.id] = false;
      }
      continue;
    }

    // Check if any note in this entry maps to at least one known variant
    const anyVariantMentioned = group.variants.some((v) => variantMatchesAnyNote(v, entry.notes));
    if (!anyVariantMentioned) {
      // Notes are unrelated (e.g. "disfraz", "fondo"): keep all standard forms missing
      for (const v of group.variants) {
        out[v.id] = false;
      }
    } else {
      for (const v of group.variants) {
        out[v.id] = !variantMatchesAnyNote(v, entry.notes);
      }
    }
  }
  return out;
}

/**
 * Applies a Pokédex/Código `FilterConfig` update to `CategoryState` and keeps `formsObtained`
 * synchronized in real time.
 */
export function syncFilterChangeToCategoryState(
  state: CategoryState,
  nextFilter: FilterConfig,
  changeSummary: string
): CategoryState {
  const syncedForms = deriveFormsObtainedFromFilter(nextFilter);
  return {
    ...state,
    filter: nextFilter,
    formsObtained: syncedForms,
    updatedAt: Date.now(),
    lastChangeNote: changeSummary,
  };
}

/**
 * Bidirectional sync: toggling a form in the Formas screen updates both `formsObtained`
 * AND `filter.dexEntries` (Pokédex/Código) immediately and consistently.
 */
export function applyFormToggleToCategoryState(
  state: CategoryState,
  formVariantId: string,
  label: string,
  nextObtained: boolean
): CategoryState {
  const currentForms = deriveFormsObtainedFromFilter(state.filter);
  const nextForms: Record<string, boolean> = {
    ...currentForms,
    [formVariantId]: nextObtained,
  };

  const lookup = lookupLiveVariantById(formVariantId);
  if (!lookup) {
    return {
      ...state,
      formsObtained: nextForms,
      updatedAt: Date.now(),
      lastChangeNote: `${nextObtained ? 'Marcada forma obtenida' : 'Pendiente forma'}: ${label}`,
    };
  }

  const { group, variant } = lookup;
  const dexId = group.dexId;
  const tag = getVariantNoteTag(variant);
  const existing = state.filter.dexEntries.find((e) => e.dexId === dexId);

  let nextDexEntries = [...state.filter.dexEntries];

  if (nextObtained) {
    // Marking variant as OBTAINED
    if (existing) {
      const remainingMissingVariants = group.variants.filter((v) => !nextForms[v.id]);
      if (remainingMissingVariants.length === 0) {
        // Every variant of this species is now obtained -> remove from wanted dexEntries!
        nextDexEntries = nextDexEntries.filter((e) => e.dexId !== dexId);
      } else if (existing.notes.length > 0) {
        // Remove this variant's tag from notes
        const filteredNotes = existing.notes.filter((n) => !variantMatchesAnyNote(variant, [n]));
        if (filteredNotes.length === 0) {
          // If no notes remain, populate with the remaining still-missing variant tags
          const fallbackTags = remainingMissingVariants
            .map((v) => getVariantNoteTag(v))
            .filter(Boolean);
          nextDexEntries = nextDexEntries.map((e) =>
            e.dexId === dexId ? { ...e, notes: fallbackTags } : e
          );
        } else {
          nextDexEntries = nextDexEntries.map((e) =>
            e.dexId === dexId ? { ...e, notes: filteredNotes } : e
          );
        }
      } else {
        // Was missing without notes; now only the remaining missing variants stay wanted
        const remainingTags = remainingMissingVariants
          .map((v) => getVariantNoteTag(v))
          .filter(Boolean);
        nextDexEntries = nextDexEntries.map((e) =>
          e.dexId === dexId ? { ...e, notes: remainingTags } : e
        );
      }
    }
  } else {
    // Marking variant as MISSING
    if (!existing) {
      const notes = tag ? [tag] : [];
      nextDexEntries = [...nextDexEntries, { dexId, notes }].sort((a, b) => a.dexId - b.dexId);
    } else if (existing.notes.length > 0 && tag) {
      const alreadyTagged = variantMatchesAnyNote(variant, existing.notes);
      if (!alreadyTagged) {
        const nextNotes = [...existing.notes, tag];
        // If every variant in the group is now missing, keep explicit tags (or base if all regional)
        nextDexEntries = nextDexEntries.map((e) =>
          e.dexId === dexId ? { ...e, notes: nextNotes } : e
        );
      }
    }
    // If existing.notes.length === 0, the whole species is already marked missing in Pokédex/Código.
  }

  const nextFilter: FilterConfig = {
    ...state.filter,
    dexEntries: nextDexEntries,
  };

  return {
    ...state,
    filter: nextFilter,
    formsObtained: deriveFormsObtainedFromFilter(nextFilter),
    updatedAt: Date.now(),
    lastChangeNote: `${nextObtained ? 'Forma obtenida' : 'Forma pendiente'}: ${label}`,
  };
}

/**
 * Strict v3.1.0 migration helper:
 * Overwrites legacy independent `formsObtained` with the exact state derived from Pokédex/Código.
 */
export function migrateCategoryFormsFromPokedexV310(state: CategoryState): CategoryState {
  return {
    ...state,
    formsObtained: deriveFormsObtainedFromFilter(state.filter),
  };
}

export function getFormGroupForDex(dexId: number): PokemonFormGroup | undefined {
  return getLiveFormGroupByDex(dexId);
}
