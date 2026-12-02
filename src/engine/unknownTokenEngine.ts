import {
  EVOLUTION_CHAINS,
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  type PokemonSpecies,
} from '../data/pokedex';
import { VIVILLON_PATTERNS, normalizeToken } from '../data/vivillon';
import {
  BUILT_IN_FILTERS,
  type DexFilterEntry,
  type FilterConfig,
  type NamedFilterEntry,
  type ParsedFilterResult,
} from './pogoFilterEngine';

export type UnknownTokenSource =
  | 'named_entry'
  | 'positive_clause'
  | 'exclusion_typo'
  | 'out_of_range_dex'
  | 'orphan_comment';

export interface UnknownTokenSuggestion {
  kind: 'pokemon' | 'pokemon_family' | 'dex_range' | 'built_in_filter' | 'vivillon';
  label: string;
  dexIds?: number[];
  builtInToken?: string;
  vivillonId?: string;
  vivillonTag?: string;
}

export interface UnknownCodeItem {
  /** Stable key used to store user decisions and "Mantener tal cual" acknowledgements */
  key: string;
  /** Exact raw token from the Pokémon GO string (e.g. `raichu`, `=edad0-7`, `1-10`, `9999`, `!legendary`) */
  rawToken: string;
  /** Clean display text for the UI */
  displayToken: string;
  source: UnknownTokenSource;
  /** Any inline `//notes` attached to this token (preserved if converted to a Pokémon) */
  notes: string[];
  /** Human-readable Spanish explanation of why the app doesn't recognize it */
  reason: string;
  /** Optional smart suggestion(s) the user can accept in 1 tap */
  suggestions: UnknownTokenSuggestion[];
}

export type UnknownTokenResolution =
  | { action: 'keep' }
  | { action: 'delete' }
  | { action: 'convert_to_dex'; dexIds: number[]; notes?: string[] }
  | { action: 'convert_to_built_in'; builtInToken: string }
  | { action: 'convert_to_vivillon'; vivillonId: string; vivillonTag: string }
  | { action: 'convert_to_excluded_tag'; tag: string };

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

/** Searches exact or fuzzy Pokémon species matches for a raw token like `raichu`, `+mr.mime`, `pikacu`. */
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
          label: `Toda la familia de ${exact.name} (${names})`,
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
          label: `Familia de ${best.species.name} (${chain.length} Pokémon)`,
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
      label: `Filtro oficial "${directAlias}"`,
      builtInToken: directAlias,
    };
  }

  // Exact built-in match if user wrote it without `!` or in clause 0
  const exactBuiltIn = BUILT_IN_BY_NORM.get(norm) ?? BUILT_IN_BY_NORM.get(`!${norm}`);
  if (exactBuiltIn && exactBuiltIn !== rawToken) {
    return {
      kind: 'built_in_filter',
      label: `Filtro oficial "${exactBuiltIn}"`,
      builtInToken: exactBuiltIn,
    };
  }

  // Near-typo on built-in filters (distance 1 for length >= 5)
  if (norm.length >= 5) {
    for (const f of BUILT_IN_FILTERS) {
      const fNorm = normalizeToken(f.token);
      if (Math.abs(fNorm.length - norm.length) <= 1 && levenshtein(norm, fNorm) === 1) {
        return {
          kind: 'built_in_filter',
          label: `Filtro oficial "${f.token}" (${f.label})`,
          builtInToken: f.token,
        };
      }
    }
  }

  // Near-typo on Vivillon pattern names (only for excluded `!tag` with length >= 5)
  if (rawToken.startsWith('!')) {
    const body = normalizeToken(rawToken.slice(1));
    if (body.length >= 5) {
      for (const v of VIVILLON_PATTERNS) {
        const candidates = [v.defaultTag, ...v.aliases];
        for (const cand of candidates) {
          const cNorm = normalizeToken(cand);
          if (cNorm.length >= 5 && Math.abs(cNorm.length - body.length) <= 1 && levenshtein(body, cNorm) === 1) {
            return {
              kind: 'vivillon',
              label: `Patrón Vivillon "${v.name}" (!${v.defaultTag})`,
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
  extraRawUnrecognized: ParsedFilterResult['rawUnrecognized'] = []
): UnknownCodeItem[] {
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
        reason: 'Número de Pokédex fuera de rango (solo existen del #001 al #1025).',
        suggestions: [],
      });
    } else if (raw.kind === 'orphan_comment') {
      pushItem({
        key: buildUnknownItemKey('orphan_comment', raw.rawToken),
        rawToken: raw.rawToken,
        displayToken: raw.rawToken,
        source: 'orphan_comment',
        notes: [],
        reason: 'Nota "//..." sin ningún Pokémon delante al que asociarla.',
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

    const rangeIds = parseDexRange(token);
    if (rangeIds && rangeIds.length > 0) {
      suggestions.push({
        kind: 'dex_range',
        label: `Expandir a ${rangeIds.length} Pokémon (#${formatDexNumber(rangeIds[0])}–#${formatDexNumber(rangeIds[rangeIds.length - 1])})`,
        dexIds: rangeIds,
      });
    }

    const filterSug = findFilterOrVivillonSuggestion(token);
    if (filterSug) suggestions.push(filterSug);

    const pokeSugs = findPokemonSuggestions(token);
    suggestions.push(...pokeSugs);

    const reason = rangeIds
      ? 'Rango numérico sin expandir: no marca los Pokémon individuales en la Pokédex.'
      : pokeSugs.length > 0
        ? 'Escrito por nombre en vez de número de Pokédex (no aparece marcado en la cuadrícula).'
        : 'Elemento en la lista de búsqueda que no corresponde a ningún número de Pokédex.';

    pushItem({
      key,
      rawToken: token,
      displayToken: ne.notes.length > 0 ? `${token},${ne.notes.map((n) => `//${n}`).join(',')}` : token,
      source: 'named_entry',
      notes: [...ne.notes],
      reason,
      suggestions,
    });
  }

  // 3. Unrecognized positive clauses (`=token` inside customTags) & likely-typo exclusions
  for (const tag of config.customTags) {
    const trimmed = tag.trim();
    if (!trimmed) continue;

    if (trimmed.startsWith('=')) {
      const cleanToken = trimmed.slice(1).trim();
      if (!cleanToken) continue;
      const key = buildUnknownItemKey('positive_clause', cleanToken);
      const suggestions: UnknownTokenSuggestion[] = [];

      const filterSug = findFilterOrVivillonSuggestion(cleanToken);
      if (filterSug) suggestions.push(filterSug);

      const pokeSugs = findPokemonSuggestions(cleanToken);
      suggestions.push(...pokeSugs);

      pushItem({
        key,
        rawToken: trimmed,
        displayToken: cleanToken,
        source: 'positive_clause',
        notes: [],
        reason: 'Cláusula positiva tras "&" que la app no reconoce como filtro oficial.',
        suggestions,
      });
    } else {
      // Excluded `!tag` — ONLY flag if it clearly matches an English filter or 1-char typo of a built-in/Vivillon
      const cleanTag = trimmed.replace(/^!+/, '');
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
              ? 'Parece un patrón de Vivillon con errata en lugar de una etiqueta propia.'
              : 'Parece un filtro oficial de Pokémon GO en inglés o con errata.',
          suggestions: [filterSug],
        });
      }
    }
  }

  return items;
}

/** Convenience helper for freshly pasted raw Pokémon GO codes. */
export function detectUnknownTokensFromParsed(parsed: ParsedFilterResult): UnknownCodeItem[] {
  return detectUnknownTokensInConfig(parsed.config, parsed.rawUnrecognized);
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
    } else if (item.source === 'exclusion_typo') {
      customTags = customTags.filter(
        (t) => normalizeToken(t.replace(/^!+/, '')) !== normalizeToken(item.rawToken.replace(/^!+/, ''))
      );
    }
  };

  for (const item of items) {
    const res = resolutions[item.key];
    if (!res) continue;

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
      // If it still looks like a typo, acknowledge so we don't nag again
      ackSet.add(normalizeToken(buildUnknownItemKey('exclusion_typo', `!${clean}`)));
      converted++;
    }
  }

  const parts: string[] = [];
  if (converted > 0) parts.push(`${converted} convertido${converted === 1 ? '' : 's'}`);
  if (kept > 0) parts.push(`${kept} mantenido${kept === 1 ? '' : 's'}`);
  if (deleted > 0) parts.push(`${deleted} eliminado${deleted === 1 ? '' : 's'}`);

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
    summary: parts.length > 0 ? `Código revisado: ${parts.join(', ')}` : 'Código revisado',
    changedCount: converted + deleted + kept,
  };
}
