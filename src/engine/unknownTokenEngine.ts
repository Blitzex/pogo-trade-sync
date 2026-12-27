import {
  EVOLUTION_CHAINS,
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  type PokemonSpecies,
  type RegionName,
} from '../data/pokedex';
import { VIVILLON_PATTERNS, normalizeToken } from '../data/vivillon';
import {
  BUILT_IN_FILTERS,
  type DexFilterEntry,
  type FilterConfig,
  type NamedFilterEntry,
  type ParsedFilterResult,
} from './pogoFilterEngine';
import { getAppLanguage, tr } from '../i18n/es';
import { getLocalizedRegionName } from '../data/pokedex';
import { getVivillonLocalizedName } from '../data/vivillon';

export type UnknownTokenSource =
  | 'named_entry'
  | 'positive_clause'
  | 'exclusion_typo'
  | 'negated_pokemon'
  | 'negated_pokemon_partial'
  | 'out_of_range_dex'
  | 'orphan_comment';

export interface UnknownTokenSuggestion {
  kind:
    | 'pokemon'
    | 'pokemon_family'
    | 'dex_range'
    | 'expand_region'
    | 'mark_pokemon_obtained'
    | 'mark_family_obtained'
    | 'built_in_filter'
    | 'vivillon';
  label: string;
  dexIds?: number[];
  builtInToken?: string;
  vivillonId?: string;
  vivillonTag?: string;
}

export interface UnknownCodeItem {
  /** Stable key used to store user decisions and "Mantener tal cual" acknowledgements */
  key: string;
  /** Exact raw token from the Pokémon GO string (e.g. `raichu`, `alola`, `!rock`, `!tsareena`) */
  rawToken: string;
  /** Clean display text for the UI */
  displayToken: string;
  source: UnknownTokenSource;
  /** Any inline `//notes` attached to this token (preserved if converted to a Pokémon) */
  notes: string[];
  /** Human-readable Spanish explanation of why the app doesn't recognize it */
  reason: string;
  /** True when the token explicitly used Pokémon GO's `+` evolution-family operator (e.g. `!+rock`, `+rockruff`) */
  isFamilyPlus?: boolean;
  /** Optional smart suggestion(s) the user can accept in 1 tap */
  suggestions: UnknownTokenSuggestion[];
}

export type UnknownTokenResolution =
  | { action: 'keep' }
  | { action: 'delete' }
  | { action: 'convert_to_dex'; dexIds: number[]; notes?: string[] }
  | { action: 'mark_obtained'; dexIds: number[] }
  | { action: 'convert_to_built_in'; builtInToken: string }
  | { action: 'convert_to_vivillon'; vivillonId: string; vivillonTag: string }
  | { action: 'convert_to_excluded_tag'; tag: string };

export interface DetectUnknownOptions {
  /**
   * When true, also flags positive region shorthands (alola, galar, hisui, paldea...)
   * and negated Pokémon exclusions (!minior, !tsareena, !rock, !whis...) so the code
   * can be cleanly adapted to canonical Pokédex format.
   */
  includeRegionAndNegatedPokemon?: boolean;
}

const REGION_SHORTHAND_MAP: Record<string, RegionName> = {
  kanto: 'Kanto',
  johto: 'Johto',
  hoenn: 'Hoenn',
  sinnoh: 'Sinnoh',
  teselia: 'Teselia',
  unova: 'Teselia',
  kalos: 'Kalos',
  alola: 'Alola',
  galar: 'Galar',
  hisui: 'Hisui',
  paldea: 'Paldea',
};

/** Common custom user tag words that should NEVER be confused with partial Pokémon names */
const COMMON_NON_POKEMON_TAGS = new Set([
  'pvp', 'favoritos', 'favorito', 'fav', 'regionales', 'regional', 'secundaria', 'sec',
  'intercambio', 'intercambios', 'intercambiado', 'trade', 'trades', 'lucky', 'suerte',
  'disfraz', 'disfraces', 'evento', 'eventos', 'shiny', 'shinies', 'hundo', 'hundos',
  'cienes', 'cien', 'lote', 'transfer', 'transferir', 'purificar', 'purificado', 'oscuro',
  'sombra', 'mega', 'megas', 'dinamax', 'gigamax', 'fondo', 'fondos', 'raid', 'raids',
  'incursion', 'gym', 'gimnasio', 'defensor', 'ataque', 'liga', 'super', 'ultra', 'master',
  'gl', 'ul', 'ml', 'lc', 'chica', 'xxl', 'xxs', 'xl', 'xs', 'nuevo', 'viejo', 'antiguo',
  'guardar', 'subir', 'evolucionar', 'evo', 'caramelo', 'distancia', 'lejos', 'amigo', 'amigos',
  'miguel', 'escopeta', 'sirescopeta', 'blitzex',
]);

/** Common English / alias Pokémon GO filter keywords mapped to our Spanish built-in tokens */
const ENGLISH_OR_ALIAS_FILTERS: Record<string, string> = {
  '!legendary': '!legendario',
  'legendary': '!legendario',
  '!mythical': '!mítico',
  'mythical': '!mítico',
  '!ultrabeast': '!ultraente',
  '!ultra_beast': '!ultraente',
  '!ultra-beast': '!ultraente',
  '!shiny': '!variocolor',
  'shiny': 'variocolor',
  '!shadow': '!oscuro',
  '!purified': '!purificado',
  '!traded': '!intercambiados',
  '!trade': '!intercambiados',
  '!intercambiado': '!intercambiados',
  '!favorite': '!favorito',
  '!favorites': '!+favoritos',
  '!costume': '!disfraz',
  'costume': 'disfraz',
  '!lucky': '!suerte',
  '!alolan': '!alola',
  '!galarian': '!galar',
  '!hisuian': '!hisui',
  '!paldean': '!paldea',
  '!4star': '!4*',
  '!hundo': '!4*',
};

function stripNonAlnum(s: string): string {
  return normalizeToken(s).replace(/[^a-z0-9]/g, '');
}

function levenshtein(a: string, b: string): number {
  if (a === b) return 0;
  if (a.length === 0) return b.length;
  if (b.length === 0) return a.length;
  const prev = new Array<number>(b.length + 1);
  const curr = new Array<number>(b.length + 1);
  for (let j = 0; j <= b.length; j++) prev[j] = j;
  for (let i = 1; i <= a.length; i++) {
    curr[0] = i;
    for (let j = 1; j <= b.length; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      curr[j] = Math.min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost);
    }
    for (let j = 0; j <= b.length; j++) prev[j] = curr[j];
  }
  return prev[b.length];
}

const POKEMON_BY_CLEAN_NAME: Map<string, PokemonSpecies> = new Map(
  POKEDEX.map((p) => [stripNonAlnum(p.name), p])
);

const BUILT_IN_BY_NORM: Map<string, string> = new Map(
  BUILT_IN_FILTERS.map((f) => [normalizeToken(f.token), f.token])
);

/** Returns all Pokédex IDs belonging to a positive region keyword (e.g. `alola`, `galar`, `hisui`). */
export function findRegionShorthandSuggestion(rawToken: string): UnknownTokenSuggestion | null {
  const clean = normalizeToken(rawToken.replace(/^=+/, '').trim());
  if (!clean || rawToken.trim().startsWith('!')) return null;
  const regionName = REGION_SHORTHAND_MAP[clean];
  if (!regionName) return null;
  const dexIds = POKEDEX.filter((p) => p.region === regionName).map((p) => p.id);
  if (dexIds.length === 0) return null;
  const displayRegion = getLocalizedRegionName(regionName, getAppLanguage());
  return {
    kind: 'expand_region',
    label: tr(
      `Expandir región ${regionName} (${dexIds.length} Pokémon) y quitar "${clean}"`,
      `Expand ${displayRegion} region (${dexIds.length} Pokémon) and remove "${clean}"`
    ),
    dexIds,
  };
}

function formatFamilyNames(sp: PokemonSpecies): { chain: number[]; labelNames: string } {
  const chain = EVOLUTION_CHAINS.get(sp.chainId) ?? [sp.id];
  const labelNames = chain
    .map((id) => POKEDEX_BY_ID.get(id)?.name ?? `#${id}`)
    .join(', ');
  return { chain, labelNames };
}

function buildNegatedSpeciesSuggestion(
  sp: PokemonSpecies,
  isFamily: boolean
): UnknownTokenSuggestion {
  const { chain, labelNames } = formatFamilyNames(sp);
  if (isFamily && chain.length > 1) {
    return {
      kind: 'mark_family_obtained',
      label: tr(
        `Familia #${formatDexNumber(sp.id)} ${sp.name} obtenida (${labelNames})`,
        `Mark #${formatDexNumber(sp.id)} ${sp.name} family obtained (${labelNames})`
      ),
      dexIds: chain,
    };
  }
  return {
    kind: 'mark_pokemon_obtained',
    label: tr(
      `Marcar #${formatDexNumber(sp.id)} ${sp.name} como obtenido`,
      `Mark #${formatDexNumber(sp.id)} ${sp.name} as obtained`
    ),
    dexIds: [sp.id],
  };
}

/**
 * Detects whether an excluded `!token` (e.g. `!minior`, `!tsareena`, `!rock`, `!+rock`, `!+rockruff`, `!whis`, `!774`)
 * represents a full or incomplete Pokémon name excluded because the trainer already owns it.
 */
export function findNegatedPokemonSuggestions(rawTagWithoutBang: string): {
  exact: boolean;
  isFamily: boolean;
  suggestions: UnknownTokenSuggestion[];
} {
  const trimmed = rawTagWithoutBang.trim();
  const isFamily = trimmed.startsWith('+');
  const body = trimmed.replace(/^[+!]+/, '').trim();
  const cleanKey = stripNonAlnum(body);

  // Pure numeric exclusion like `!774` or `!+744`
  if (/^\d{1,4}$/.test(body)) {
    const id = parseInt(body, 10);
    const sp = POKEDEX_BY_ID.get(id);
    if (sp) {
      const sugs: UnknownTokenSuggestion[] = [buildNegatedSpeciesSuggestion(sp, isFamily)];
      if (isFamily) {
        const chain = EVOLUTION_CHAINS.get(sp.chainId) ?? [sp.id];
        if (chain.length > 1) {
          sugs.push({
            kind: 'mark_pokemon_obtained',
            label: tr(
              `Solo #${formatDexNumber(sp.id)} ${sp.name} como obtenido`,
              `Mark only #${formatDexNumber(sp.id)} ${sp.name} as obtained`
            ),
            dexIds: [sp.id],
          });
        }
      }
      return { exact: true, isFamily, suggestions: sugs };
    }
    return { exact: false, isFamily, suggestions: [] };
  }

  const minLen = isFamily ? 3 : 4;
  if (cleanKey.length < minLen || COMMON_NON_POKEMON_TAGS.has(cleanKey)) {
    return { exact: false, isFamily, suggestions: [] };
  }
  // Ignore multi-word custom tags like "purificar 1k"
  if (/\s/.test(body) && !POKEMON_BY_CLEAN_NAME.has(cleanKey)) {
    return { exact: false, isFamily, suggestions: [] };
  }

  // 1. Exact species match (e.g. `!minior`, `!tsareena`, `!+rockruff`, `!+rowlet`)
  const exactSp = POKEMON_BY_CLEAN_NAME.get(cleanKey);
  if (exactSp) {
    const sugs: UnknownTokenSuggestion[] = [];
    const { chain, labelNames } = formatFamilyNames(exactSp);
    if (isFamily) {
      sugs.push(buildNegatedSpeciesSuggestion(exactSp, true));
      if (chain.length > 1) {
        sugs.push({
          kind: 'mark_pokemon_obtained',
          label: tr(
            `Solo #${formatDexNumber(exactSp.id)} ${exactSp.name} como obtenido`,
            `Mark only #${formatDexNumber(exactSp.id)} ${exactSp.name} as obtained`
          ),
          dexIds: [exactSp.id],
        });
      }
    } else {
      sugs.push(buildNegatedSpeciesSuggestion(exactSp, false));
      if (chain.length > 1) {
        sugs.push({
          kind: 'mark_family_obtained',
          label: tr(
            `Toda la familia de ${exactSp.name} obtenida (${labelNames})`,
            `Mark entire ${exactSp.name} family obtained (${labelNames})`
          ),
          dexIds: chain,
        });
      }
    }
    return { exact: true, isFamily, suggestions: sugs };
  }

  // 2. Prefix + substring matches for intentionally abbreviated Pokémon names
  // (e.g. `!rock` / `!+rock` -> Rockruff, `!whis` -> Whismur / Whiscash, `!+ruff` -> Rufflet + Rockruff)
  const prefixMatches = POKEDEX.filter((sp) => stripNonAlnum(sp.name).startsWith(cleanKey));
  const subMatches = POKEDEX.filter(
    (sp) => !stripNonAlnum(sp.name).startsWith(cleanKey) && stripNonAlnum(sp.name).includes(cleanKey)
  );
  const combinedMatches =
    prefixMatches.length > 0 && prefixMatches.length + subMatches.length <= 6
      ? [...prefixMatches, ...subMatches]
      : prefixMatches.length >= 1 && prefixMatches.length <= 6
        ? prefixMatches
        : subMatches.length >= 1 && subMatches.length <= 4
          ? subMatches
          : [];

  if (combinedMatches.length >= 1) {
    // Deduplicate by evolution chain when `+` is active so picking any member resolves the same family cleanly
    const seenChains = new Set<number>();
    const sugs: UnknownTokenSuggestion[] = [];
    for (const sp of combinedMatches) {
      if (isFamily) {
        if (seenChains.has(sp.chainId)) continue;
        seenChains.add(sp.chainId);
      }
      sugs.push(buildNegatedSpeciesSuggestion(sp, isFamily));
    }
    return { exact: false, isFamily, suggestions: sugs.slice(0, 6) };
  }

  // 4. Close 1-character typo on a long Pokémon name (e.g. `!tsarena` -> Tsareena, `!+rockruf` -> Rockruff family)
  if (cleanKey.length >= 5) {
    let best: PokemonSpecies | null = null;
    for (const sp of POKEDEX) {
      const k = stripNonAlnum(sp.name);
      if (Math.abs(k.length - cleanKey.length) <= 1 && levenshtein(cleanKey, k) === 1) {
        if (best) return { exact: false, isFamily, suggestions: [] }; // ambiguous typo -> skip
        best = sp;
      }
    }
    if (best) {
      return {
        exact: false,
        isFamily,
        suggestions: [buildNegatedSpeciesSuggestion(best, isFamily)],
      };
    }
  }

  return { exact: false, isFamily, suggestions: [] };
}

/** Searches exact, prefix, or fuzzy Pokémon species matches for a raw token like `raichu`, `+mr.mime`, `whis`, `pikacu`. */
export function findPokemonSuggestions(rawToken: string): UnknownTokenSuggestion[] {
  const isFamily = rawToken.startsWith('+');
  const cleanRaw = rawToken.replace(/^[+!]+/, '').trim();
  const cleanKey = stripNonAlnum(cleanRaw);
  if (cleanKey.length < 3) return [];

  const suggestions: UnknownTokenSuggestion[] = [];
  const exact = POKEMON_BY_CLEAN_NAME.get(cleanKey);

  if (exact) {
    if (isFamily) {
      const chain = EVOLUTION_CHAINS.get(exact.chainId) ?? [exact.id];
      if (chain.length > 1) {
        const names = chain
          .map((id) => POKEDEX_BY_ID.get(id)?.name ?? `#${id}`)
          .join(', ');
        suggestions.push({
          kind: 'pokemon_family',
          label: tr(
            `Toda la familia de ${exact.name} (${names})`,
            `Entire ${exact.name} family (${names})`
          ),
          dexIds: chain,
        });
      }
    }
    suggestions.push({
      kind: 'pokemon',
      label: `#${formatDexNumber(exact.id)} ${exact.name}`,
      dexIds: [exact.id],
    });
    return suggestions;
  }

  // Prefix matches for incomplete names (e.g. `whis` -> Whismur, Whiscash; `+rock` -> Rockruff family)
  const minPrefixLen = isFamily ? 3 : 4;
  if (cleanKey.length >= minPrefixLen && !COMMON_NON_POKEMON_TAGS.has(cleanKey)) {
    const prefixMatches = POKEDEX.filter((sp) => stripNonAlnum(sp.name).startsWith(cleanKey));
    if (prefixMatches.length >= 1 && prefixMatches.length <= 5) {
      for (const sp of prefixMatches) {
        if (isFamily) {
          const { chain, labelNames } = formatFamilyNames(sp);
          if (chain.length > 1) {
            suggestions.push({
              kind: 'pokemon_family',
              label: tr(
                `Toda la familia de ${sp.name} (${labelNames})`,
                `Entire ${sp.name} family (${labelNames})`
              ),
              dexIds: chain,
            });
            continue;
          }
        }
        suggestions.push({
          kind: 'pokemon',
          label: `#${formatDexNumber(sp.id)} ${sp.name}`,
          dexIds: [sp.id],
        });
      }
      return suggestions;
    }
  }

  // Fuzzy match (strict threshold to avoid random noise)
  const maxDist = cleanKey.length <= 5 ? 1 : 2;
  let best: { species: PokemonSpecies; dist: number } | null = null;
  for (const species of POKEDEX) {
    const key = stripNonAlnum(species.name);
    if (Math.abs(key.length - cleanKey.length) > maxDist) continue;
    const d = levenshtein(cleanKey, key);
    if (d <= maxDist && (!best || d < best.dist)) {
      best = { species, dist: d };
    }
  }

  if (best) {
    if (isFamily) {
      const chain = EVOLUTION_CHAINS.get(best.species.chainId) ?? [best.species.id];
      if (chain.length > 1) {
        suggestions.push({
          kind: 'pokemon_family',
          label: tr(
            `Familia de ${best.species.name} (${chain.length} Pokémon)`,
            `${best.species.name} family (${chain.length} Pokémon)`
          ),
          dexIds: chain,
        });
      }
    }
    suggestions.push({
      kind: 'pokemon',
      label: `#${formatDexNumber(best.species.id)} ${best.species.name}`,
      dexIds: [best.species.id],
    });
  }

  return suggestions;
}

/** Detects numeric Pokédex ranges such as `1-10` or `025-028`. */
function parseDexRange(rawToken: string): number[] | null {
  const m = rawToken.trim().match(/^(\d{1,4})\s*-\s*(\d{1,4})$/);
  if (!m) return null;
  const start = parseInt(m[1], 10);
  const end = parseInt(m[2], 10);
  if (start < 1 || end > 1025 || start > end) return null;
  // Cap expansion to reasonable size (e.g. 250) so a typo like 1-999 doesn't lag unexpectedly
  if (end - start > 250) return null;
  const ids: number[] = [];
  for (let i = start; i <= end; i++) ids.push(i);
  return ids;
}

/** Checks if a token looks like an English filter or near-typo of a built-in Spanish filter or Vivillon. */
function findFilterOrVivillonSuggestion(rawToken: string): UnknownTokenSuggestion | null {
  const norm = normalizeToken(rawToken);
  const directAlias = ENGLISH_OR_ALIAS_FILTERS[norm];
  if (directAlias) {
    return {
      kind: 'built_in_filter',
      label: tr(`Filtro oficial "${directAlias}"`, `Official filter "${directAlias}"`),
      builtInToken: directAlias,
    };
  }

  // Exact built-in match if user wrote it without `!` or in clause 0
  const exactBuiltIn = BUILT_IN_BY_NORM.get(norm) ?? BUILT_IN_BY_NORM.get(`!${norm}`);
  if (exactBuiltIn && exactBuiltIn !== rawToken) {
    return {
      kind: 'built_in_filter',
      label: tr(`Filtro oficial "${exactBuiltIn}"`, `Official filter "${exactBuiltIn}"`),
      builtInToken: exactBuiltIn,
    };
  }

  // Near-typo on built-in filters (distance 1 for length >= 5)
  if (norm.length >= 5) {
    const lang = getAppLanguage();
    for (const f of BUILT_IN_FILTERS) {
      const fNorm = normalizeToken(f.token);
      if (Math.abs(fNorm.length - norm.length) <= 1 && levenshtein(norm, fNorm) === 1) {
        const fLabel =
          lang === 'ja' ? (f.jaLabel ?? f.enLabel ?? f.label) : lang === 'en' ? (f.enLabel ?? f.label) : f.label;
        return {
          kind: 'built_in_filter',
          label: tr(
            `Filtro oficial "${f.token}" (${f.label})`,
            `Official filter "${f.token}" (${fLabel})`
          ),
          builtInToken: f.token,
        };
      }
    }
  }

  // Near-typo on Vivillon pattern names (only for excluded `!tag` with length >= 5)
  if (rawToken.startsWith('!')) {
    const body = normalizeToken(rawToken.slice(1));
    if (body.length >= 5) {
      const lang = getAppLanguage();
      for (const v of VIVILLON_PATTERNS) {
        const candidates = [v.defaultTag, ...v.aliases];
        for (const cand of candidates) {
          const cNorm = normalizeToken(cand);
          if (cNorm.length >= 5 && Math.abs(cNorm.length - body.length) <= 1 && levenshtein(body, cNorm) === 1) {
            return {
              kind: 'vivillon',
              label: tr(
                `Patrón Vivillon "${v.name}" (!${v.defaultTag})`,
                `Vivillon pattern "${getVivillonLocalizedName(v, lang)}" (!${v.defaultTag})`
              ),
              vivillonId: v.id,
              vivillonTag: v.defaultTag,
            };
          }
        }
      }
    }
  }

  return null;
}

export function buildUnknownItemKey(source: UnknownTokenSource, rawToken: string): string {
  return `${source}:${normalizeToken(rawToken)}`;
}

/**
 * Analyzes an ALREADY SAVED `FilterConfig` (or a freshly parsed one) and returns
 * every unknown / ambiguous element that has NOT yet been explicitly acknowledged by the user.
 */
export function detectUnknownTokensInConfig(
  config: FilterConfig,
  extraRawUnrecognized: ParsedFilterResult['rawUnrecognized'] = [],
  options: DetectUnknownOptions = {}
): UnknownCodeItem[] {
  const includeRegionAndNegated = options.includeRegionAndNegatedPokemon !== false;
  const ackSet = new Set((config.acknowledgedRawTokens ?? []).map(normalizeToken));
  const items: UnknownCodeItem[] = [];
  const seenKeys = new Set<string>();

  const pushItem = (item: UnknownCodeItem) => {
    const normKey = normalizeToken(item.key);
    if (ackSet.has(normKey) || seenKeys.has(normKey)) return;
    seenKeys.add(normKey);
    items.push(item);
  };

  // 1. Raw unrecognized tokens captured during fresh paste (out-of-range dex, orphan comments)
  for (const raw of extraRawUnrecognized ?? []) {
    if (raw.kind === 'out_of_range_dex') {
      pushItem({
        key: buildUnknownItemKey('out_of_range_dex', raw.rawToken),
        rawToken: raw.rawToken,
        displayToken: raw.rawToken,
        source: 'out_of_range_dex',
        notes: [],
        reason: tr(
          'Número de Pokédex fuera de rango (solo existen del #001 al #1025).',
          'Pokédex number out of range (only #001 to #1025 exist).'
        ),
        suggestions: [],
      });
    } else if (raw.kind === 'orphan_comment') {
      pushItem({
        key: buildUnknownItemKey('orphan_comment', raw.rawToken),
        rawToken: raw.rawToken,
        displayToken: raw.rawToken,
        source: 'orphan_comment',
        notes: [],
        reason: tr(
          'Nota "//..." sin ningún Pokémon delante al que asociarla.',
          'Note "//..." with no preceding Pokémon to attach it to.'
        ),
        suggestions: [],
      });
    }
  }

  // 2. Named / non-numeric entries in the wanted list (`namedEntries`)
  for (const ne of config.namedEntries) {
    const token = ne.token.trim();
    if (!token) continue;
    const key = buildUnknownItemKey('named_entry', token);
    const suggestions: UnknownTokenSuggestion[] = [];

    const regionSug = includeRegionAndNegated ? findRegionShorthandSuggestion(token) : null;
    if (regionSug) {
      suggestions.push(regionSug);
    }

    const rangeIds = parseDexRange(token);
    if (rangeIds && rangeIds.length > 0) {
      suggestions.push({
        kind: 'dex_range',
        label: tr(
          `Expandir a ${rangeIds.length} Pokémon (#${formatDexNumber(rangeIds[0])}–#${formatDexNumber(rangeIds[rangeIds.length - 1])})`,
          `Expand to ${rangeIds.length} Pokémon (#${formatDexNumber(rangeIds[0])}–#${formatDexNumber(rangeIds[rangeIds.length - 1])})`
        ),
        dexIds: rangeIds,
      });
    }

    // Never suggest inverted `!alola`/`!galar` when the user wrote a positive region shorthand!
    const filterSug = regionSug ? null : findFilterOrVivillonSuggestion(token);
    if (filterSug) suggestions.push(filterSug);

    const pokeSugs = regionSug ? [] : findPokemonSuggestions(token);
    suggestions.push(...pokeSugs);

    const reason = regionSug
      ? tr(
          'Región entera en la lista: puedes expandirla a sus Pokémon individuales en la Pokédex y quitar esta palabra del código.',
          'Full region in list: you can expand it into individual Pokédex entries and remove this keyword from the code.'
        )
      : rangeIds
        ? tr(
            'Rango numérico sin expandir: no marca los Pokémon individuales en la Pokédex.',
            'Unexpanded numeric range: does not mark individual Pokémon in the Pokédex.'
          )
        : pokeSugs.length > 0
          ? tr(
              'Escrito por nombre (o nombre incompleto) en vez de número de Pokédex.',
              'Written by name (or partial name) instead of Pokédex number.'
            )
          : tr(
              'Elemento en la lista de búsqueda que no corresponde a ningún número de Pokédex.',
              'Item in the search list that does not match any Pokédex number.'
            );

    pushItem({
      key,
      rawToken: token,
      displayToken: ne.notes.length > 0 ? `${token},${ne.notes.map((n) => `//${n}`).join(',')}` : token,
      source: 'named_entry',
      notes: [...ne.notes],
      reason,
      isFamilyPlus: token.startsWith('+'),
      suggestions,
    });
  }

  // 3. Unrecognized positive clauses (`=token` inside customTags), negated Pokémon exclusions & likely-typo exclusions
  for (const tag of config.customTags) {
    const trimmed = tag.trim();
    if (!trimmed) continue;

    if (trimmed.startsWith('=')) {
      const cleanToken = trimmed.slice(1).trim();
      if (!cleanToken) continue;
      const key = buildUnknownItemKey('positive_clause', cleanToken);
      const suggestions: UnknownTokenSuggestion[] = [];

      const regionSug = includeRegionAndNegated ? findRegionShorthandSuggestion(cleanToken) : null;
      if (regionSug) suggestions.push(regionSug);

      const filterSug = regionSug ? null : findFilterOrVivillonSuggestion(cleanToken);
      if (filterSug) suggestions.push(filterSug);

      const pokeSugs = regionSug ? [] : findPokemonSuggestions(cleanToken);
      suggestions.push(...pokeSugs);

      pushItem({
        key,
        rawToken: trimmed,
        displayToken: cleanToken,
        source: 'positive_clause',
        notes: [],
        reason: regionSug
          ? tr(
              'Región entera tras "&": puedes expandir sus Pokémon en tu Pokédex y quitar la etiqueta de región del código.',
              'Full region after "&": you can expand its Pokémon in your Pokédex and remove the region tag from the code.'
            )
          : tr(
              'Cláusula positiva tras "&" que la app no reconoce como filtro oficial.',
              'Positive clause after "&" not recognized as an official filter.'
            ),
        isFamilyPlus: cleanToken.startsWith('+'),
        suggestions,
      });
    } else {
      const cleanTag = trimmed.replace(/^!+/, '');
      // 3a. Check English filter or 1-char typo of a built-in/Vivillon
      const filterSug = findFilterOrVivillonSuggestion(`!${cleanTag}`);
      if (filterSug) {
        pushItem({
          key: buildUnknownItemKey('exclusion_typo', `!${cleanTag}`),
          rawToken: cleanTag,
          displayToken: `!${cleanTag}`,
          source: 'exclusion_typo',
          notes: [],
          reason:
            filterSug.kind === 'vivillon'
              ? tr(
                  'Parece un patrón de Vivillon con errata en lugar de una etiqueta propia.',
                  'Looks like a misspelled Vivillon pattern rather than a custom tag.'
                )
              : tr(
                  'Parece un filtro oficial de Pokémon GO en inglés o con errata.',
                  'Looks like an official Pokémon GO filter with a typo or alternate language.'
                ),
          suggestions: [filterSug],
        });
        continue;
      }

      // 3b. Check negated Pokémon exclusions (`!minior`, `!tsareena`, `!rock`, `!whis`, `!+rowlet`)
      if (includeRegionAndNegated) {
        const negMatch = findNegatedPokemonSuggestions(cleanTag);
        if (negMatch.suggestions.length > 0) {
          const source: UnknownTokenSource = negMatch.exact
            ? 'negated_pokemon'
            : 'negated_pokemon_partial';
          pushItem({
            key: buildUnknownItemKey(source, `!${cleanTag}`),
            rawToken: cleanTag,
            displayToken: `!${cleanTag}`,
            source,
            notes: [],
            isFamilyPlus: negMatch.isFamily,
            reason: negMatch.exact
              ? negMatch.isFamily
                ? tr(
                    'Exclusión de línea evolutiva (+) ya obtenida: se quitará el Pokémon y todas sus evoluciones de tu lista y se limpiará esta etiqueta.',
                    'Already-obtained evolution family (+) exclusion: removes the Pokémon and all its evolutions from your list and cleans up this tag.'
                  )
                : tr(
                    'Exclusión de Pokémon ya obtenido: puedes marcarlo como obtenido en tu Pokédex y quitar esta etiqueta del código.',
                    'Already-obtained Pokémon exclusion: you can mark it as obtained in your Pokédex and remove this tag from the code.'
                  )
              : negMatch.isFamily
                ? tr(
                    `Nombre incompleto con "+" (!${cleanTag}): elige a qué Pokémon corresponde y se quitará toda su línea evolutiva de los que faltan.`,
                    `Partial name with "+" (!${cleanTag}): pick which Pokémon it refers to and its entire evolution family will be removed from missing.`
                  )
                : tr(
                    `Parece el nombre incompleto de un Pokémon excluido (!${cleanTag}). ¿A cuál corresponde para marcarlo como obtenido y limpiar el código?`,
                    `Looks like a partial name of an excluded Pokémon (!${cleanTag}). Which one is it so we can mark it obtained and clean up the code?`
                  ),
            suggestions: negMatch.suggestions,
          });
        }
      }
    }
  }

  // Place positive region expansions first so the user sees the natural pipeline:
  // 1) Expand regions (Alola, Galar, Hisui, Paldea...) -> 2) Subtract exclusions (!+Rockruff, !+Rock...)
  items.sort((a, b) => {
    const aRegion = a.suggestions.some((s) => s.kind === 'expand_region') ? 0 : 1;
    const bRegion = b.suggestions.some((s) => s.kind === 'expand_region') ? 0 : 1;
    return aRegion - bRegion;
  });

  return items;
}

/** Convenience helper for freshly pasted raw Pokémon GO codes. */
export function detectUnknownTokensFromParsed(
  parsed: ParsedFilterResult,
  options: DetectUnknownOptions = { includeRegionAndNegatedPokemon: true }
): UnknownCodeItem[] {
  return detectUnknownTokensInConfig(parsed.config, parsed.rawUnrecognized, options);
}

/**
 * Applies the user's chosen per-item resolution to `FilterConfig`, returning an updated config
 * and a concise Spanish summary of what was applied.
 */
export function applyUnknownTokenResolutions(
  config: FilterConfig,
  items: UnknownCodeItem[],
  resolutions: Record<string, UnknownTokenResolution>
): { config: FilterConfig; summary: string; changedCount: number } {
  const dexMap = new Map<number, DexFilterEntry>(
    config.dexEntries.map((e) => [e.dexId, { dexId: e.dexId, notes: [...e.notes] }])
  );
  let namedEntries: NamedFilterEntry[] = config.namedEntries.map((n) => ({
    ...n,
    notes: [...n.notes],
  }));
  const builtInFilters = [...config.builtInFilters];
  let customTags = [...config.customTags];
  const excludedVivillon = { ...config.excludedVivillon };
  const ackSet = new Set((config.acknowledgedRawTokens ?? []).map(normalizeToken));

  let converted = 0;
  let markedObtained = 0;
  let kept = 0;
  let deleted = 0;

  const removeSourceFromConfig = (item: UnknownCodeItem) => {
    if (item.source === 'named_entry') {
      namedEntries = namedEntries.filter(
        (n) => normalizeToken(n.token) !== normalizeToken(item.rawToken)
      );
    } else if (item.source === 'positive_clause') {
      customTags = customTags.filter(
        (t) => normalizeToken(t) !== normalizeToken(item.rawToken)
      );
    } else if (
      item.source === 'exclusion_typo' ||
      item.source === 'negated_pokemon' ||
      item.source === 'negated_pokemon_partial'
    ) {
      customTags = customTags.filter(
        (t) => normalizeToken(t.replace(/^!+/, '')) !== normalizeToken(item.rawToken.replace(/^!+/, ''))
      );
    }
  };

  // PASS 1: Apply all non-removal resolutions (including region expansions & convert_to_dex) FIRST
  // so that PASS 2 (`mark_obtained`) cleanly subtracts excluded Pokémon (e.g. `!rock`, `!tsareena`)
  // from freshly expanded regions (`alola`, `galar`, `hisui`)!
  const deferredMarkObtained: { item: UnknownCodeItem; dexIds: number[] }[] = [];

  for (const item of items) {
    const res = resolutions[item.key];
    if (!res) continue;

    if (res.action === 'mark_obtained') {
      deferredMarkObtained.push({ item, dexIds: res.dexIds });
      continue;
    }

    if (res.action === 'keep') {
      ackSet.add(normalizeToken(item.key));
      // If it came from rawUnrecognized (not yet in config), preserve it cleanly as a raw clause
      if (item.source === 'out_of_range_dex' || item.source === 'orphan_comment') {
        const rawEntry = `=${item.rawToken}`;
        if (!customTags.some((t) => normalizeToken(t) === normalizeToken(rawEntry))) {
          customTags.push(rawEntry);
        }
        // Also acknowledge its resulting positive_clause key so it won't re-trigger later
        ackSet.add(normalizeToken(buildUnknownItemKey('positive_clause', item.rawToken)));
      }
      kept++;
      continue;
    }

    if (res.action === 'delete') {
      removeSourceFromConfig(item);
      deleted++;
      continue;
    }

    if (res.action === 'convert_to_dex') {
      removeSourceFromConfig(item);
      const notesToAttach = res.notes ?? item.notes;
      for (const dexId of res.dexIds) {
        if (!Number.isInteger(dexId) || dexId < 1 || dexId > 1025) continue;
        const existing = dexMap.get(dexId);
        if (existing) {
          for (const n of notesToAttach) {
            if (n && !existing.notes.includes(n)) existing.notes.push(n);
          }
        } else {
          dexMap.set(dexId, { dexId, notes: [...notesToAttach] });
        }
      }
      converted++;
      continue;
    }

    if (res.action === 'convert_to_built_in') {
      removeSourceFromConfig(item);
      const norm = normalizeToken(res.builtInToken);
      if (!builtInFilters.some((f) => normalizeToken(f) === norm)) {
        builtInFilters.push(res.builtInToken);
      }
      converted++;
      continue;
    }

    if (res.action === 'convert_to_vivillon') {
      removeSourceFromConfig(item);
      excludedVivillon[res.vivillonId] = res.vivillonTag;
      converted++;
      continue;
    }

    if (res.action === 'convert_to_excluded_tag') {
      removeSourceFromConfig(item);
      const clean = res.tag.replace(/^[=!+]+/, '').trim();
      if (clean && !customTags.some((t) => normalizeToken(t) === normalizeToken(clean))) {
        customTags.push(clean);
      }
      // Acknowledge so we don't nag again about this user-confirmed custom tag
      ackSet.add(normalizeToken(buildUnknownItemKey('exclusion_typo', `!${clean}`)));
      ackSet.add(normalizeToken(buildUnknownItemKey('negated_pokemon', `!${clean}`)));
      ackSet.add(normalizeToken(buildUnknownItemKey('negated_pokemon_partial', `!${clean}`)));
      converted++;
    }
  }

  // PASS 2: Subtract every confirmed obtained Pokémon from dexMap and strip its `!pokemon` tag
  for (const { item, dexIds } of deferredMarkObtained) {
    removeSourceFromConfig(item);
    for (const dexId of dexIds) {
      dexMap.delete(dexId);
    }
    markedObtained++;
  }

  const parts: string[] = [];
  if (converted > 0) parts.push(tr(`${converted} adaptado${converted === 1 ? '' : 's'}`, `${converted} adapted`));
  if (markedObtained > 0) {
    parts.push(
      tr(
        `${markedObtained} marcado${markedObtained === 1 ? '' : 's'} como obtenido`,
        `${markedObtained} marked obtained`
      )
    );
  }
  if (kept > 0) parts.push(tr(`${kept} mantenido${kept === 1 ? '' : 's'}`, `${kept} kept`));
  if (deleted > 0) parts.push(tr(`${deleted} eliminado${deleted === 1 ? '' : 's'}`, `${deleted} removed`));

  return {
    config: {
      ...config,
      dexEntries: Array.from(dexMap.values()).sort((a, b) => a.dexId - b.dexId),
      namedEntries,
      builtInFilters,
      customTags,
      excludedVivillon,
      acknowledgedRawTokens: Array.from(ackSet),
    },
    summary:
      parts.length > 0
        ? tr(`Código adaptado: ${parts.join(', ')}`, `Code adapted: ${parts.join(', ')}`)
        : tr('Código revisado', 'Code reviewed'),
    changedCount: converted + markedObtained + deleted + kept,
  };
}
