import { EVOLUTION_CHAINS, POKEDEX, POKEDEX_BY_ID, formatDexNumber } from '../data/pokedex';
import {
  findVivillonByTag,
  getVivillonLocalizedTag,
  normalizeToken,
} from '../data/vivillon';
import type { AppLanguage } from '../types/appTypes';

export type FilterCategory = 'hundo' | 'shiny';

export interface DexFilterEntry {
  dexId: number;
  notes: string[]; // Inline Pokémon GO comment notes without leading `//`, e.g. ["galar"], ["hembra", "arena"]
}

/** Migrates legacy v1/v2 `{ dex: number }` entries transparently into `{ dexId: number }` */
export function migrateDexEntries(entries: unknown): DexFilterEntry[] {
  if (!Array.isArray(entries)) return [];
  const out: DexFilterEntry[] = [];
  const seen = new Set<number>();
  for (const raw of entries) {
    if (!raw || typeof raw !== 'object') continue;
    const obj = raw as { dexId?: unknown; dex?: unknown; notes?: unknown };
    const id = typeof obj.dexId === 'number' ? obj.dexId : typeof obj.dex === 'number' ? obj.dex : NaN;
    if (!Number.isInteger(id) || id < 1 || id > 1025 || seen.has(id)) continue;
    seen.add(id);
    const notes = Array.isArray(obj.notes)
      ? obj.notes.filter((n): n is string => typeof n === 'string' && n.trim().length > 0)
      : [];
    out.push({ dexId: id, notes });
  }
  return out.sort((a, b) => a.dexId - b.dexId);
}

export interface NamedFilterEntry {
  token: string; // e.g. "raichu", "+mr.mime", "+yamask"
  notes: string[]; // e.g. ["alola"], ["galar"]
  legacyAfterToken?: string; // Preserves original placement if parsed after e.g. "!ultraente"
}

export interface BuiltInFilterDef {
  id: string;
  token: string; // Exact Spanish Pokémon GO keyword, e.g. "!legendario"
  label: string;
  enLabel?: string;
  jaLabel?: string;
  description: string;
  enDescription?: string;
  jaDescription?: string;
  categoryHint?: 'common' | 'shiny-only' | 'costume';
}

export const BUILT_IN_FILTERS: BuiltInFilterDef[] = [
  { id: 'not-legendario', token: '!legendario', label: 'Sin Legendarios', enLabel: 'No Legendaries', jaLabel: '伝説を除く', description: 'Excluye Pokémon legendarios', enDescription: 'Excludes Legendary Pokémon', jaDescription: '伝説のポケモンを除外' },
  { id: 'not-mitico', token: '!mítico', label: 'Sin Míticos', enLabel: 'No Mythicals (ES)', jaLabel: '幻を除く (ES)', description: 'Excluye Pokémon míticos', enDescription: 'Excludes Mythical Pokémon', jaDescription: '幻のポケモンを除外' },
  { id: 'not-singular', token: '!singular', label: 'Sin Singulares', enLabel: 'No Mythicals', jaLabel: '幻を除く', description: 'Excluye Pokémon singulares', enDescription: 'Excludes Mythical Pokémon', jaDescription: '幻のポケモンを除外' },
  { id: 'not-ultraente', token: '!ultraente', label: 'Sin Ultraentes', enLabel: 'No Ultra Beasts', jaLabel: 'UBを除く', description: 'Excluye Ultraentes', enDescription: 'Excludes Ultra Beasts', jaDescription: 'ウルトラビーストを除外' },
  { id: 'not-variocolor', token: '!variocolor', label: 'Sin Shinies', enLabel: 'No Shinies', jaLabel: '色違いを除く', description: 'Excluye variocolor (ideal para Cienes)', enDescription: 'Excludes Shiny Pokémon (ideal for Hundos)', jaDescription: '色違いを除外（100%探しに最適）' },
  { id: 'only-variocolor', token: 'variocolor', label: 'Solo Shinies', enLabel: 'Shinies Only', jaLabel: '色違いのみ', description: 'Muestra únicamente variocolor (ideal para Shinies)', enDescription: 'Shows only Shiny Pokémon', jaDescription: '色違いのみ表示', categoryHint: 'shiny-only' },
  { id: 'not-oscuro', token: '!oscuro', label: 'Sin Oscuros', enLabel: 'No Shadows', jaLabel: 'シャドウを除く', description: 'Excluye Pokémon oscuros (no intercambiables)', enDescription: 'Excludes Shadow Pokémon (not tradeable)', jaDescription: '交換不可のシャドウを除外' },
  { id: 'not-purificado', token: '!purificado', label: 'Sin Purificados', enLabel: 'No Purified', jaLabel: 'リトレーンを除く', description: 'Excluye purificados', enDescription: 'Excludes Purified Pokémon', jaDescription: 'リトレーン済みを除外' },
  { id: 'not-intercambiados', token: '!intercambiados', label: 'Sin Intercambiados', enLabel: 'No Traded', jaLabel: '交換済みを除く', description: 'Excluye ya intercambiados', enDescription: 'Excludes already traded Pokémon', jaDescription: '既に交換されたポケモンを除外' },
  { id: 'not-4star', token: '!4*', label: 'Sin 100% (4*)', enLabel: 'No 100% (4*)', jaLabel: '100% (4*)を除く', description: 'Excluye Pokémon que ya son 4*', enDescription: 'Excludes 4* Hundos', jaDescription: '個体値100%（4*）を除外' },
  { id: 'not-favoritos', token: '!+favoritos', label: 'Sin Favoritos (+)', enLabel: 'No Favorites (+)', jaLabel: 'お気に入り(+)を除く', description: 'Excluye favoritos / etiqueta +favoritos', enDescription: 'Excludes +favorites tag', jaDescription: '+お気に入りタグを除外' },
  { id: 'not-favorito', token: '!favorito', label: 'Sin Favorito (nativo)', enLabel: 'No Favorites (native)', jaLabel: 'お気に入りを除く', description: 'Filtro nativo !favorito de Pokémon GO', enDescription: 'Native !favorite Pokémon GO filter', jaDescription: 'ポケモンGO公式の!おきにいりフィルター' },
  { id: 'only-disfraz', token: 'disfraz', label: 'Solo Disfraces', enLabel: 'Costumes Only', jaLabel: 'コスチュームのみ', description: 'Muestra solo Pokémon con disfraz', enDescription: 'Shows only costumed Pokémon', jaDescription: '特別な衣装のポケモンのみ表示', categoryHint: 'costume' },
  { id: 'not-disfraz', token: '!disfraz', label: 'Sin Disfraces', enLabel: 'No Costumes', jaLabel: 'コスチュームを除く', description: 'Excluye Pokémon con disfraz', enDescription: 'Excludes costumed Pokémon', jaDescription: '特別な衣装のポケモンを除外', categoryHint: 'costume' },
  { id: 'not-suerte', token: '!suerte', label: 'Sin Suerte', enLabel: 'No Lucky', jaLabel: 'キラを除く', description: 'Excluye Pokémon con suerte', enDescription: 'Excludes Lucky Pokémon', jaDescription: 'キラポケモンを除外' },
  { id: 'not-xxs', token: '!xxs', label: 'Sin XXS', enLabel: 'No XXS', jaLabel: 'XXSを除く', description: 'Excluye tamaño XXS', enDescription: 'Excludes XXS size', jaDescription: 'XXSサイズを除外' },
  { id: 'not-xxl', token: '!xxl', label: 'Sin XXL', enLabel: 'No XXL', jaLabel: 'XXLを除く', description: 'Excluye tamaño XXL', enDescription: 'Excludes XXL size', jaDescription: 'XXLサイズを除外' },
  { id: 'not-tagged', token: '!#', label: 'Sin Etiquetas (!#)', enLabel: 'Untagged Only (!#)', jaLabel: 'タグなしのみ (!#)', description: 'Muestra solo Pokémon sin ninguna etiqueta tuya puesta', enDescription: 'Shows only Pokémon with no personal tags', jaDescription: 'タグが付いていないポケモンのみ表示' },
  { id: 'only-tagged', token: '#', label: 'Solo Etiquetados (#)', enLabel: 'Tagged Only (#)', jaLabel: 'タグ付きのみ (#)', description: 'Muestra solo Pokémon con alguna etiqueta tuya', enDescription: 'Shows only tagged Pokémon', jaDescription: 'いずれかのタグが付いたポケモンのみ表示' },
  { id: 'not-alola', token: '!alola', label: 'Sin Alola', enLabel: 'No Alola', jaLabel: 'アローラを除く', description: 'Excluye formas regionales de Alola', enDescription: 'Excludes Alolan regional forms', jaDescription: 'アローラの姿を除外' },
  { id: 'not-galar', token: '!galar', label: 'Sin Galar', enLabel: 'No Galar', jaLabel: 'ガラルを除く', description: 'Excluye formas regionales de Galar', enDescription: 'Excludes Galarian regional forms', jaDescription: 'ガラルの姿を除外' },
  { id: 'not-hisui', token: '!hisui', label: 'Sin Hisui', enLabel: 'No Hisui', jaLabel: 'ヒスイを除く', description: 'Excluye formas regionales de Hisui', enDescription: 'Excludes Hisuian regional forms', jaDescription: 'ヒスイの姿を除外' },
  { id: 'not-paldea', token: '!paldea', label: 'Sin Paldea', enLabel: 'No Paldea', jaLabel: 'パルデアを除く', description: 'Excluye formas regionales de Paldea', enDescription: 'Excludes Paldean regional forms', jaDescription: 'パルデアの姿を除外' },
];

const BUILT_IN_TOKEN_SET = new Set(BUILT_IN_FILTERS.map((f) => normalizeToken(f.token)));
const BUILT_IN_CANONICAL_BY_NORM = new Map(
  BUILT_IN_FILTERS.map((f) => [normalizeToken(f.token), f.token])
);

/** Official English Pokémon GO search keyword equivalents mapped to canonical Spanish tokens & vice versa */
const EN_TO_CANONICAL_BUILTIN: Record<string, string> = {
  '!legendary': '!legendario',
  '!mythical': '!singular',
  '!ultra beasts': '!ultraente',
  '!ultrabeast': '!ultraente',
  '!ultrabeasts': '!ultraente',
  '!shiny': '!variocolor',
  shiny: 'variocolor',
  '!shadow': '!oscuro',
  '!purified': '!purificado',
  '!traded': '!intercambiados',
  '!favorite': '!favorito',
  '!+favorite': '!+favoritos',
  costume: 'disfraz',
  '!costume': '!disfraz',
  '!lucky': '!suerte',
};

const CANONICAL_TO_EN_BUILTIN: Record<string, string> = {
  '!legendario': '!legendary',
  '!mitico': '!mythical',
  '!singular': '!mythical',
  '!ultraente': '!ultra beasts',
  '!variocolor': '!shiny',
  variocolor: 'shiny',
  '!oscuro': '!shadow',
  '!purificado': '!purified',
  '!intercambiados': '!traded',
  '!intercambiado': '!traded',
  '!favorito': '!favorite',
  '!+favoritos': '!+favorite',
  disfraz: 'costume',
  '!disfraz': '!costume',
  '!suerte': '!lucky',
};

const CANONICAL_TO_JA_BUILTIN: Record<string, string> = {
  '!legendario': '!伝説のポケモン',
  '!mitico': '!まぼろし',
  '!singular': '!まぼろし',
  '!ultraente': '!ウルトラビースト',
  '!variocolor': '!色違い',
  variocolor: '色違い',
  '!oscuro': '!シャドウ',
  '!purificado': '!リトレーン',
  '!intercambiados': '!こうかん',
  '!intercambiado': '!こうかん',
  '!favorito': '!おきにいり',
  '!+favoritos': '!+おきにいり',
  disfraz: 'とくべつ',
  '!disfraz': '!とくべつ',
  '!suerte': '!キラ',
  '!alola': '!アローラ',
  '!galar': '!ガラル',
  '!hisui': '!ヒスイ',
  '!paldea': '!パルデア',
};

const JA_TO_CANONICAL_BUILTIN: Record<string, string> = {
  '!伝説のポケモン': '!legendario',
  '!でんせつ': '!legendario',
  '!まぼろし': '!singular',
  '!幻のポケモン': '!singular',
  '!ウルトラビースト': '!ultraente',
  '!色違い': '!variocolor',
  '!いろちがい': '!variocolor',
  '色違い': 'variocolor',
  'いろちがい': 'variocolor',
  '!シャドウ': '!oscuro',
  '!しゃどう': '!oscuro',
  '!リトレーン': '!purificado',
  '!らいと': '!purificado',
  '!こうかん': '!intercambiados',
  '!交換': '!intercambiados',
  '!おきにいり': '!favorito',
  '!+おきにいり': '!+favoritos',
  'とくべつ': 'disfraz',
  '!とくべつ': '!disfraz',
  '!キラ': '!suerte',
  '!きら': '!suerte',
  '!アローラ': '!alola',
  '!ガラル': '!galar',
  '!ヒスイ': '!hisui',
  '!パルデア': '!paldea',
};

for (const [enTok, esCanon] of Object.entries(EN_TO_CANONICAL_BUILTIN)) {
  BUILT_IN_TOKEN_SET.add(normalizeToken(enTok));
  BUILT_IN_CANONICAL_BY_NORM.set(normalizeToken(enTok), esCanon);
}
for (const [jaTok, esCanon] of Object.entries(JA_TO_CANONICAL_BUILTIN)) {
  BUILT_IN_TOKEN_SET.add(normalizeToken(jaTok));
  BUILT_IN_CANONICAL_BY_NORM.set(normalizeToken(jaTok), esCanon);
}

export function localizeBuiltInToken(token: string, language: AppLanguage = 'es'): string {
  const norm = normalizeToken(token);
  const canonical = EN_TO_CANONICAL_BUILTIN[norm] ?? JA_TO_CANONICAL_BUILTIN[norm] ?? token;
  if (language === 'ja') {
    return CANONICAL_TO_JA_BUILTIN[normalizeToken(canonical)] ?? canonical;
  }
  if (language === 'en') {
    return CANONICAL_TO_EN_BUILTIN[normalizeToken(canonical)] ?? canonical;
  }
  return canonical;
}

const INLINE_NOTE_ES_TO_EN: Record<string, string> = {
  macho: 'male',
  hembra: 'female',
  origen: 'origin',
  disfraz: 'costume',
  oscuro: 'shadow',
  suerte: 'lucky',
  fondo: 'background',
  teselia: 'unova',
};

const INLINE_NOTE_EN_TO_ES: Record<string, string> = {
  male: 'macho',
  female: 'hembra',
  origin: 'origen',
  costume: 'disfraz',
  shadow: 'oscuro',
  lucky: 'suerte',
  background: 'fondo',
  unova: 'teselia',
};

function localizeInlineNote(note: string, language: AppLanguage): string {
  const clean = note.replace(/^\/+/, '').trim();
  if (!clean) return '';
  const norm = normalizeToken(clean);
  if (language === 'en') return INLINE_NOTE_ES_TO_EN[norm] ?? clean;
  return INLINE_NOTE_EN_TO_ES[norm] ?? clean;
}

export interface FilterConfig {
  /** Wanted Pokémon by Pokédex number, sorted ascending */
  dexEntries: DexFilterEntry[];
  /** Additional named/family tokens like `raichu,//alola` or `+mr.mime,//galar` */
  namedEntries: NamedFilterEntry[];
  /** Built-in Pokémon GO filter clauses (e.g. `!legendario`, `!4*`, `variocolor`) */
  builtInFilters: string[];
  /** Custom exclusion tags (stored without leading `!` if negated, or exact token with `negated`) */
  customTags: string[];
  /** Excluded Vivillon patterns: map from Vivillon pattern id -> exact tag text (e.g. "Estepa", "Oceano", "Taiga") */
  excludedVivillon: Record<string, string>;
  /**
   * If true, emits `namedEntries` inside the main OR block so `+mr.mime` / `+yamask`
   * work cleanly with Pokémon GO's operator precedence (`,` binds tighter than `&`).
   * If false, preserves legacy placement right after `legacyAfterToken` (e.g. `!ultraente,raichu,...`).
   */
  optimizeNamedPlacement: boolean;
  /**
   * Normalized keys of unknown/advanced raw tokens the user explicitly chose to
   * "Mantener tal cual" so the unknown-token assistant won't warn about them again.
   */
  acknowledgedRawTokens?: string[];
}

export interface RawUnrecognizedToken {
  kind: 'out_of_range_dex' | 'orphan_comment';
  rawToken: string;
}

export interface FilterAnalysisWarning {
  severity: 'info' | 'warning';
  code: string;
  message: string;
}

export interface ParsedFilterResult {
  config: FilterConfig;
  warnings: FilterAnalysisWarning[];
  sanitizedInput: string;
  rawUnrecognized?: RawUnrecognizedToken[];
}

export interface FilterDiffSummary {
  addedDex: number[];
  removedDex: number[];
  addedVivillon: string[];
  removedVivillon: string[];
  addedTags: string[];
  removedTags: string[];
  totalChanges: number;
}

/**
 * Sanitizes copy-pasted Pokémon GO search strings:
 * - Removes accidental line breaks / carriage returns inside numbers (e.g. `22\n2` -> `222`)
 * - Normalizes semicolons (`;` is equivalent to `,` in Pokémon GO) and strips redundant whitespace around operators
 */
export function sanitizePogoString(raw: string): string {
  return raw
    .replace(/\r?\n/g, '')
    .replace(/\s*,\s*/g, ',')
    .replace(/\s*&\s*/g, '&')
    .replace(/\s*;\s*/g, ',')
    .trim();
}

function isPureDexNumber(token: string): boolean {
  return /^\d{1,4}$/.test(token);
}

function isCommentToken(token: string): boolean {
  return token.startsWith('//');
}

function parseCommentText(token: string): string {
  return token.replace(/^\/+/, '').trim();
}

/**
 * Parses ANY real-world Spanish Pokémon GO search string into our structured FilterConfig.
 */
export function parsePogoFilter(rawInput: string): ParsedFilterResult {
  const warnings: FilterAnalysisWarning[] = [];
  const hadLineBreaks = /\r?\n/.test(rawInput);
  const sanitizedInput = sanitizePogoString(rawInput);

  if (hadLineBreaks) {
    warnings.push({
      severity: 'info',
      code: 'LINE_BREAK_CLEANED',
      message: 'Se eliminaron saltos de línea accidentales (p. ej. números partidos al copiar y pegar).',
    });
  }

  const dexMap = new Map<number, DexFilterEntry>();
  const namedEntries: NamedFilterEntry[] = [];
  const builtInFilters: string[] = [];
  const customTags: string[] = [];
  const excludedVivillon: Record<string, string> = {};
  const rawUnrecognized: RawUnrecognizedToken[] = [];

  if (!sanitizedInput) {
    return {
      config: {
        dexEntries: [],
        namedEntries: [],
        builtInFilters: [],
        customTags: [],
        excludedVivillon: {},
        optimizeNamedPlacement: true,
        acknowledgedRawTokens: [],
      },
      warnings,
      sanitizedInput,
      rawUnrecognized,
    };
  }

  const andClauses = sanitizedInput.split('&').filter((c) => c.length > 0);

  andClauses.forEach((clause, clauseIndex) => {
    const orParts = clause.split(',').filter((p) => p.length > 0);

    if (clauseIndex === 0) {
      // First clause is normally the main OR list of wanted dex numbers, notes, and named entries
      // Check if clause 0 is actually a negation-only clause (when user has 0 dex entries)
      const looksLikeWantedList = orParts.some(
        (p) => isPureDexNumber(p) || isCommentToken(p) || (!p.startsWith('!') && !BUILT_IN_TOKEN_SET.has(normalizeToken(p)))
      );

      if (looksLikeWantedList) {
        let lastTarget: { kind: 'dex'; entry: DexFilterEntry } | { kind: 'named'; entry: NamedFilterEntry } | null = null;

        for (const part of orParts) {
          if (isCommentToken(part)) {
            const note = parseCommentText(part);
            if (note && lastTarget) {
              if (!lastTarget.entry.notes.includes(note)) {
                lastTarget.entry.notes.push(note);
              }
            } else if (note) {
              rawUnrecognized.push({ kind: 'orphan_comment', rawToken: part });
            }
          } else if (isPureDexNumber(part)) {
            const dexId = parseInt(part, 10);
            if (dexId >= 1 && dexId <= 1025) {
              let existing = dexMap.get(dexId);
              if (!existing) {
                existing = { dexId, notes: [] };
                dexMap.set(dexId, existing);
              }
              lastTarget = { kind: 'dex', entry: existing };
            } else {
              rawUnrecognized.push({ kind: 'out_of_range_dex', rawToken: part });
              warnings.push({
                severity: 'warning',
                code: 'INVALID_DEX',
                message: `Número de Pokédex fuera de rango ignorado: ${part}`,
              });
            }
          } else {
            const existingNamed = namedEntries.find(
              (n) => normalizeToken(n.token) === normalizeToken(part)
            );
            if (existingNamed) {
              lastTarget = { kind: 'named', entry: existingNamed };
            } else {
              const entry: NamedFilterEntry = { token: part, notes: [] };
              namedEntries.push(entry);
              lastTarget = { kind: 'named', entry };
            }
          }
        }
        return;
      }
    }

    // Subsequent `&` clauses (or single-clause exclusions)
    if (orParts.length === 1) {
      if (isCommentToken(orParts[0])) {
        rawUnrecognized.push({ kind: 'orphan_comment', rawToken: orParts[0] });
      } else {
        classifySingleClause(orParts[0], builtInFilters, customTags, excludedVivillon);
      }
    } else {
      // Multi-part OR inside an AND clause, e.g. `!ultraente,raichu,//alola,+mr.mime,//galar,+yamask,//galar`
      const head = orParts[0];
      if (isCommentToken(head)) {
        rawUnrecognized.push({ kind: 'orphan_comment', rawToken: head });
      } else {
        classifySingleClause(head, builtInFilters, customTags, excludedVivillon);
      }

      let lastNamed: NamedFilterEntry | null = null;
      const attachedNames: string[] = [];

      for (let i = 1; i < orParts.length; i++) {
        const part = orParts[i];
        if (isCommentToken(part)) {
          const note = parseCommentText(part);
          if (note && lastNamed && !lastNamed.notes.includes(note)) {
            lastNamed.notes.push(note);
          } else if (note) {
            rawUnrecognized.push({ kind: 'orphan_comment', rawToken: part });
          }
        } else if (isPureDexNumber(part)) {
          const dexId = parseInt(part, 10);
          if (dexId >= 1 && dexId <= 1025) {
            if (!dexMap.has(dexId)) {
              dexMap.set(dexId, { dexId, notes: [] });
            }
          } else {
            rawUnrecognized.push({ kind: 'out_of_range_dex', rawToken: part });
          }
        } else {
          const existing = namedEntries.find(
            (n) => normalizeToken(n.token) === normalizeToken(part)
          );
          if (existing) {
            lastNamed = existing;
          } else {
            const entry: NamedFilterEntry = {
              token: part,
              notes: [],
              legacyAfterToken: head,
            };
            namedEntries.push(entry);
            lastNamed = entry;
            attachedNames.push(part);
          }
        }
      }

      if (attachedNames.length > 0) {
        warnings.push({
          severity: 'info',
          code: 'PRECEDENCE_INLINE_NAMES',
          message: `Detectados ${attachedNames.join(', ')} junto a "${head}". En Pokémon GO la coma (,) agrupa antes que "&"; puedes mantener el formato exacto o moverlos al bloque principal OR para incluir toda la familia evolutiva.`,
        });
      }
    }
  });

  const dexEntries = Array.from(dexMap.values()).sort((a, b) => a.dexId - b.dexId);

  return {
    config: {
      dexEntries,
      namedEntries,
      builtInFilters,
      customTags,
      excludedVivillon,
      optimizeNamedPlacement: false, // Preserve user's exact layout by default on import; toggleable!
      acknowledgedRawTokens: [],
    },
    warnings,
    sanitizedInput,
    rawUnrecognized,
  };
}

function classifySingleClause(
  token: string,
  builtInFilters: string[],
  customTags: string[],
  excludedVivillon: Record<string, string>
): void {
  const norm = normalizeToken(token);
  if (BUILT_IN_TOKEN_SET.has(norm)) {
    const canonical = BUILT_IN_CANONICAL_BY_NORM.get(norm) ?? token;
    if (!builtInFilters.some((f) => normalizeToken(f) === norm)) {
      builtInFilters.push(canonical);
    }
    return;
  }

  if (token.startsWith('!')) {
    const tagBody = token.slice(1).trim();
    const vivillon = findVivillonByTag(tagBody);
    if (vivillon) {
      excludedVivillon[vivillon.id] = tagBody;
      return;
    }
    if (tagBody && !customTags.some((t) => normalizeToken(t) === normalizeToken(tagBody))) {
      customTags.push(tagBody);
    }
    return;
  }

  // Positive custom tag or unknown clause: store as exact token with leading `+` or raw text in customTags if needed
  if (!customTags.some((t) => normalizeToken(t) === norm)) {
    customTags.push(`=${token}`); // `=` prefix marks a positive custom tag internally
  }
}

export interface SerializeOptions {
  /** Extra local protected storage tags to append when copying a friend's filter (e.g. ["pvp", "intercambio"]) */
  appendProtectedTags?: string[];
  /** Override optimizeNamedPlacement */
  optimizeNamedPlacement?: boolean;
  /** Output search keywords language ('es' default, 'en' for official English Pokémon GO client) */
  language?: AppLanguage;
}

/**
 * Serializes a FilterConfig back into a valid Pokémon GO search string (Spanish or English).
 */
export function serializePogoFilter(
  config: FilterConfig,
  options: SerializeOptions = {}
): string {
  const lang: AppLanguage = options.language ?? 'es';
  const optimize = options.optimizeNamedPlacement ?? config.optimizeNamedPlacement;
  const clauses: string[] = [];

  // 1. Main OR block (wanted Pokémon + inline `//notes`)
  const mainOrParts: string[] = [];
  const sortedDex = [...config.dexEntries].sort((a, b) => a.dexId - b.dexId);

  for (const entry of sortedDex) {
    mainOrParts.push(formatDexNumber(entry.dexId));
    for (const note of entry.notes) {
      const clean = localizeInlineNote(note, lang);
      if (clean) {
        mainOrParts.push(`//${clean}`);
      }
    }
  }

  // Named entries attached to main OR block if optimizing or if they have no legacyAfterToken
  const legacyBuckets = new Map<string, NamedFilterEntry[]>();
  for (const named of config.namedEntries) {
    if (optimize || !named.legacyAfterToken) {
      mainOrParts.push(named.token);
      for (const note of named.notes) {
        const clean = note.replace(/^\/+/, '').trim();
        if (clean) mainOrParts.push(`//${clean}`);
      }
    } else {
      const key = normalizeToken(named.legacyAfterToken);
      const bucket = legacyBuckets.get(key) ?? [];
      bucket.push(named);
      legacyBuckets.set(key, bucket);
    }
  }

  if (mainOrParts.length > 0) {
    clauses.push(mainOrParts.join(','));
  }

  // 2. Built-in filters (plus any legacy inline named entries attached to e.g. `!ultraente`)
  // Keep `!+favoritos` after `!ultraente` if present to match natural user order
  const deferredBuiltIns: string[] = [];
  const primaryBuiltIns: string[] = [];

  for (const f of config.builtInFilters) {
    if (normalizeToken(f) === '!+favoritos' || normalizeToken(f) === '!favorito') {
      deferredBuiltIns.push(f);
    } else {
      primaryBuiltIns.push(f);
    }
  }

  // Check if `pvp` is in customTags and `!ultraente` is in builtIns (match user's classic order)
  const emittedTagNorms = new Set<string>();

  for (const f of primaryBuiltIns) {
    const norm = normalizeToken(f);
    const localized = localizeBuiltInToken(f, lang);
    const attached = legacyBuckets.get(norm);
    if (attached && attached.length > 0) {
      const parts = [localized];
      for (const n of attached) {
        parts.push(n.token);
        for (const note of n.notes) {
          const clean = note.replace(/^\/+/, '').trim();
          if (clean) parts.push(`//${clean}`);
        }
      }
      clauses.push(parts.join(','));
      legacyBuckets.delete(norm);
    } else {
      clauses.push(localized);
    }
  }

  // Any remaining legacy buckets whose anchor token was turned off -> emit safely in main OR or standalone
  for (const remaining of legacyBuckets.values()) {
    const parts: string[] = [];
    for (const n of remaining) {
      parts.push(n.token);
      for (const note of n.notes) {
        const clean = note.replace(/^\/+/, '').trim();
        if (clean) parts.push(`//${clean}`);
      }
    }
    if (parts.length > 0) {
      if (clauses.length > 0 && mainOrParts.length > 0) {
        clauses[0] = `${clauses[0]},${parts.join(',')}`;
      } else {
        clauses.unshift(parts.join(','));
      }
    }
  }

  for (const f of deferredBuiltIns) {
    clauses.push(localizeBuiltInToken(f, lang));
  }

  // 3. Custom exclusion tags
  for (const tag of config.customTags) {
    const trimmed = tag.trim();
    if (!trimmed) continue;
    if (trimmed.startsWith('=')) {
      const raw = trimmed.slice(1).trim();
      if (raw && !emittedTagNorms.has(`=${normalizeToken(raw)}`)) {
        emittedTagNorms.add(`=${normalizeToken(raw)}`);
        clauses.push(raw);
      }
    } else {
      const clean = trimmed.replace(/^!+/, '');
      const norm = normalizeToken(clean);
      if (clean && !emittedTagNorms.has(norm)) {
        emittedTagNorms.add(norm);
        clauses.push(`!${clean}`);
      }
    }
  }

  // 4. Vivillon pattern exclusions (always adapted bidirectionally to the copying player's language)
  for (const [patternId, tagText] of Object.entries(config.excludedVivillon)) {
    const rawTag = getVivillonLocalizedTag(patternId, tagText, lang);
    const clean = rawTag.replace(/^!+/, '').trim();
    const norm = normalizeToken(clean);
    if (clean && !emittedTagNorms.has(norm)) {
      emittedTagNorms.add(norm);
      clauses.push(`!${clean}`);
    }
  }

  // 5. Optional local protected storage tags (e.g., when copying friend's list into MY Pokémon GO)
  if (options.appendProtectedTags) {
    for (const pTag of options.appendProtectedTags) {
      const clean = pTag.replace(/^!+/, '').trim();
      const norm = normalizeToken(clean);
      if (clean && !emittedTagNorms.has(norm)) {
        emittedTagNorms.add(norm);
        clauses.push(`!${clean}`);
      }
    }
  }

  return clauses.join('&');
}

/**
 * Computes human-readable diff between two FilterConfigs (used for real-time notifications).
 */
export function diffFilterConfigs(prev: FilterConfig, next: FilterConfig): FilterDiffSummary {
  const prevDex = new Set(prev.dexEntries.map((e) => e.dexId));
  const nextDex = new Set(next.dexEntries.map((e) => e.dexId));

  const addedDex = [...nextDex].filter((d) => !prevDex.has(d));
  const removedDex = [...prevDex].filter((d) => !nextDex.has(d));

  const prevViv = new Set(Object.keys(prev.excludedVivillon));
  const nextViv = new Set(Object.keys(next.excludedVivillon));
  const addedVivillon = [...nextViv].filter((v) => !prevViv.has(v));
  const removedVivillon = [...prevViv].filter((v) => !nextViv.has(v));

  const prevTags = new Set(prev.customTags.map(normalizeToken));
  const nextTags = new Set(next.customTags.map(normalizeToken));
  const addedTags = next.customTags.filter((t) => !prevTags.has(normalizeToken(t)));
  const removedTags = prev.customTags.filter((t) => !nextTags.has(normalizeToken(t)));

  const totalChanges =
    addedDex.length +
    removedDex.length +
    addedVivillon.length +
    removedVivillon.length +
    addedTags.length +
    removedTags.length;

  return {
    addedDex,
    removedDex,
    addedVivillon,
    removedVivillon,
    addedTags,
    removedTags,
    totalChanges,
  };
}

/**
 * Virtual Pokémon model for mathematically testing any Pokémon GO search string!
 */
export interface SimulatedPokemon {
  dexId?: number;
  /** @deprecated Legacy alias kept for backwards compatibility; prefer dexId */
  dex?: number;
  name?: string;
  nickname?: string;
  tags?: string[];
  shiny?: boolean;
  legendary?: boolean;
  mythical?: boolean;
  singular?: boolean;
  ultraBeast?: boolean;
  shadow?: boolean;
  purified?: boolean;
  traded?: boolean;
  iv100?: boolean;
  favorite?: boolean;
  costume?: boolean;
  lucky?: boolean;
  xxs?: boolean;
  xxl?: boolean;
  regionalForm?: 'kanto' | 'johto' | 'hoenn' | 'sinnoh' | 'teselia' | 'kalos' | 'alola' | 'galar' | 'hisui' | 'paldea';
}

const ULTRA_BEAST_DEX = new Set([793, 794, 795, 796, 797, 798, 799, 803, 804, 805, 806]);

function getFamilyDexIds(dex: number): Set<number> {
  const species = POKEDEX_BY_ID.get(dex);
  if (!species) return new Set([dex]);
  return new Set(EVOLUTION_CHAINS.get(species.chainId) ?? [dex]);
}

function findSpeciesByName(query: string): number[] {
  const norm = normalizeToken(query).replace(/\./g, '').replace(/\s+/g, '');
  return POKEDEX.filter((p) => {
    const pNorm = normalizeToken(p.name).replace(/\./g, '').replace(/\s+/g, '');
    return pNorm === norm || pNorm.startsWith(norm);
  }).map((p) => p.id);
}

function evaluateAtom(rawAtom: string, mon: SimulatedPokemon): boolean {
  const atom = rawAtom.trim();
  if (!atom || atom.startsWith('//')) return false;

  if (atom.startsWith('!')) {
    return !evaluateAtom(atom.slice(1), mon);
  }

  const norm = normalizeToken(atom);
  const monDex = mon.dexId ?? mon.dex ?? 0;

  // Built-in Spanish & English keywords
  if (norm === 'legendario' || norm === 'legendary')
    return Boolean(mon.legendary ?? POKEDEX_BY_ID.get(monDex)?.isLegendary);
  if (norm === 'mitico' || norm === 'mythical')
    return Boolean(mon.mythical ?? POKEDEX_BY_ID.get(monDex)?.isMythical);
  if (norm === 'singular') return Boolean(mon.singular ?? POKEDEX_BY_ID.get(monDex)?.isMythical);
  if (norm === 'ultraente' || norm === 'ultra beasts' || norm === 'ultrabeast' || norm === 'ultrabeasts')
    return Boolean(mon.ultraBeast ?? ULTRA_BEAST_DEX.has(monDex));
  if (norm === 'variocolor' || norm === 'shiny') return Boolean(mon.shiny);
  if (norm === 'oscuro' || norm === 'shadow') return Boolean(mon.shadow);
  if (norm === 'purificado' || norm === 'purified') return Boolean(mon.purified);
  if (norm === 'intercambiados' || norm === 'intercambiado' || norm === 'traded')
    return Boolean(mon.traded);
  if (norm === '4*') return Boolean(mon.iv100);
  if (norm === 'favorito' || norm === 'favorite') return Boolean(mon.favorite);
  if (norm === 'disfraz' || norm === 'costume') return Boolean(mon.costume);
  if (norm === 'suerte' || norm === 'lucky') return Boolean(mon.lucky);
  if (norm === 'xxs') return Boolean(mon.xxs);
  if (norm === 'xxl') return Boolean(mon.xxl);
  const regionNorm = norm === 'unova' ? 'teselia' : norm;
  if (['alola', 'galar', 'hisui', 'paldea', 'kanto', 'johto', 'hoenn', 'sinnoh', 'teselia', 'kalos'].includes(regionNorm)) {
    if (mon.regionalForm) return mon.regionalForm === regionNorm;
    const speciesRegion = POKEDEX_BY_ID.get(monDex)?.region;
    return speciesRegion ? normalizeToken(speciesRegion) === regionNorm : false;
  }

  // Pure dex number
  if (/^\d{1,4}$/.test(atom)) {
    return monDex === parseInt(atom, 10);
  }

  // Dex range e.g. 1-151
  const rangeMatch = atom.match(/^(\d{1,4})-(\d{1,4})$/);
  if (rangeMatch) {
    const start = parseInt(rangeMatch[1], 10);
    const end = parseInt(rangeMatch[2], 10);
    return monDex >= start && monDex <= end;
  }

  // Family operator `+name` (also handles `+tag` if user used `+favoritos`)
  if (atom.startsWith('+')) {
    const body = atom.slice(1);
    const normBody = normalizeToken(body);
    // Check if matches tag or favorite directly
    if (normBody === 'favoritos' && mon.favorite) return true;
    if (mon.tags?.some((t) => normalizeToken(t) === normBody)) return true;
    const matchedSpecies = findSpeciesByName(body);
    if (matchedSpecies.length > 0) {
      const monFamily = getFamilyDexIds(monDex);
      return matchedSpecies.some((id) => monFamily.has(id));
    }
    return false;
  }

  // Custom tags (exact match case/accent-insensitive)
  if (mon.tags?.some((t) => normalizeToken(t) === norm)) {
    return true;
  }

  // Nickname prefix match (how Pokémon GO searches nicknames like "Floral", "Estepa", etc.)
  if (mon.nickname && normalizeToken(mon.nickname).startsWith(norm)) {
    return true;
  }

  // Species name prefix match
  const speciesName = mon.name ?? POKEDEX_BY_ID.get(monDex)?.name ?? '';
  if (
    normalizeToken(speciesName).replace(/\./g, '').replace(/\s+/g, '').startsWith(
      norm.replace(/\./g, '').replace(/\s+/g, '')
    )
  ) {
    return true;
  }

  return false;
}

/**
 * Evaluates a Pokémon GO search string against a virtual Pokémon following
 * exact Pokémon GO operator precedence: `,` / `;` (OR) binds tighter than `&` (AND).
 */
export function evaluatePogoSearch(searchString: string, mon: SimulatedPokemon): boolean {
  const sanitized = sanitizePogoString(searchString);
  if (!sanitized) return true;

  const andClauses = sanitized.split('&').filter(Boolean);
  for (const clause of andClauses) {
    const orTerms = clause.split(',').filter(Boolean);
    const clauseMatched = orTerms.some((term) => evaluateAtom(term, mon));
    if (!clauseMatched) return false;
  }
  return true;
}

/**
 * Inverts a Pokémon GO search string (De Morgan's Law for Pokémon GO precedence):
 * - Single OR list of dex numbers `025,133,150` -> `!025&!133&!150`
 * - Combined `A&B` -> `!A,!B` (or for filter configs, negates the main dex block cleanly)
 */
export function invertPogoSearch(searchString: string): string {
  const sanitized = sanitizePogoString(searchString);
  if (!sanitized) return '';

  const andClauses = sanitized.split('&').filter(Boolean);
  if (andClauses.length === 1) {
    const orTerms = andClauses[0]
      .split(',')
      .map((t) => t.trim())
      .filter((t) => t.length > 0 && !t.startsWith('//'));
    return orTerms
      .map((t) => (t.startsWith('!') ? t.slice(1) : `!${t}`))
      .join('&');
  }

  // Preserve safety exclusions (e.g. !4*, !variocolor, !legendario) while inverting the main wanted species list
  const [first, ...rest] = andClauses;
  const firstTerms = first
    .split(',')
    .map((t) => t.trim())
    .filter((t) => t.length > 0 && !t.startsWith('//'));
  const firstLooksLikeDexList = firstTerms.some((t) => /^\d{1,4}$/.test(t));
  if (firstLooksLikeDexList) {
    const invertedFirst = firstTerms
      .map((t) => (t.startsWith('!') ? t.slice(1) : `!${t}`))
      .join('&');
    return [invertedFirst, ...rest].join('&');
  }

  return andClauses
    .map((c) => {
      const terms = c.split(',').map((t) => t.trim()).filter((t) => t && !t.startsWith('//'));
      return terms.map((t) => (t.startsWith('!') ? t.slice(1) : `!${t}`)).join('&');
    })
    .join(',');
}

export function analyzeFilter(config: FilterConfig): FilterAnalysisWarning[] {
  const warnings: FilterAnalysisWarning[] = [];
  const hasVivillonDex = config.dexEntries.some(
    (e) => e.dexId === 664 || e.dexId === 665 || e.dexId === 666
  );
  const excludedCount = Object.keys(config.excludedVivillon).length;

  if (!hasVivillonDex && excludedCount > 0) {
    warnings.push({
      severity: 'info',
      code: 'ORPHAN_VIVILLON_EXCLUSIONS',
      message: `Tienes ${excludedCount} patrones de Vivillon excluidos, pero Scatterbug/Spewpa/Vivillon (664-666) ya no están en tu lista.`,
    });
  }

  if (hasVivillonDex && excludedCount >= 20) {
    warnings.push({
      severity: 'info',
      code: 'ALL_VIVILLON_OBTAINED',
      message: '¡Tienes los 20 motivos de Vivillon excluidos! Puedes quitar 664, 665 y 666 de tu lista.',
    });
  }

  const hasBothShiny =
    config.builtInFilters.some((f) => normalizeToken(f) === 'variocolor') &&
    config.builtInFilters.some((f) => normalizeToken(f) === '!variocolor');
  if (hasBothShiny) {
    warnings.push({
      severity: 'warning',
      code: 'CONFLICT_SHINY',
      message: 'Conflicto: tienes activos a la vez "variocolor" y "!variocolor", lo que devolverá 0 Pokémon.',
    });
  }

  const hasBothCostume =
    config.builtInFilters.some((f) => normalizeToken(f) === 'disfraz') &&
    config.builtInFilters.some((f) => normalizeToken(f) === '!disfraz');
  if (hasBothCostume) {
    warnings.push({
      severity: 'warning',
      code: 'CONFLICT_COSTUME',
      message: 'Conflicto: tienes activos a la vez "disfraz" y "!disfraz", lo que devolverá 0 Pokémon.',
    });
  }

  return warnings;
}
