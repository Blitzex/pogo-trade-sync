import { describe, it, expect } from 'vitest';
import {
  analyzeFilter,
  diffFilterConfigs,
  evaluatePogoSearch,
  parsePogoFilter,
  serializePogoFilter,
  type SimulatedPokemon,
} from '../src/engine/pogoFilterEngine';
import { USER_DEFAULT_HUNDO_CODE } from '../src/data/defaultUserFilter';

// Raw string with the exact line break (`22\n2`) from the user's pasted message
const USER_RAW_CODE_WITH_NEWLINE = USER_DEFAULT_HUNDO_CODE.replace('222,//johto', '22\n2,//johto');

describe('Pokémon GO Filter Engine — User Real Code & Semantics', () => {
  it('cleans accidental copy-paste line breaks (22\\n2 -> 222) and parses all dex entries, notes, tags, and Vivillon patterns', () => {
    const parsed = parsePogoFilter(USER_RAW_CODE_WITH_NEWLINE);

    expect(parsed.warnings.some((w) => w.code === 'LINE_BREAK_CLEANED')).toBe(true);
    expect(parsed.warnings.some((w) => w.code === 'PRECEDENCE_INLINE_NAMES')).toBe(true);

    const byDex = new Map(parsed.config.dexEntries.map((e) => [e.dex, e.notes]));

    // Verify specific dex entries and inline `//` comments
    expect(byDex.has(26)).toBe(true);
    expect(byDex.get(83)).toEqual(['kanto']);
    expect(byDex.get(144)).toEqual(['galar']);
    expect(byDex.get(145)).toEqual(['galar']);
    expect(byDex.get(146)).toEqual(['galar']);
    expect(byDex.get(222)).toEqual(['johto']); // Fixed from `22\n2`!
    expect(byDex.get(351)).toEqual(['hielo']);
    expect(byDex.get(412)).toEqual(['hembra', 'arena']);
    expect(byDex.get(413)).toEqual(['arena']);
    expect(byDex.get(421)).toEqual(['encapuchado']);
    expect(byDex.get(550)).toEqual(['azul', 'blanca']);
    expect(byDex.get(585)).toEqual(['primavera', 'invierno']);
    expect(byDex.get(586)).toEqual(['primavera', 'invierno']);
    expect(byDex.get(592)).toEqual(['macho']);
    expect(byDex.get(593)).toEqual(['macho']);
    expect(byDex.get(641)).toEqual(['avatar']);
    expect(byDex.get(664)).toEqual([]);
    expect(byDex.get(665)).toEqual([]);
    expect(byDex.get(666)).toEqual([]);
    expect(byDex.get(667)).toEqual(['macho']);
    expect(byDex.get(668)).toEqual(['macho']);
    expect(byDex.has(1025)).toBe(true);
    expect(parsed.config.dexEntries.length).toBeGreaterThan(220);

    // Verify named/family entries parsed from after `!ultraente`
    expect(parsed.config.namedEntries).toEqual([
      { token: 'raichu', notes: ['alola'], legacyAfterToken: '!ultraente' },
      { token: '+mr.mime', notes: ['galar'], legacyAfterToken: '!ultraente' },
      { token: '+yamask', notes: ['galar'], legacyAfterToken: '!ultraente' },
    ]);

    // Verify all 7 Vivillon patterns mapped cleanly preserving exact spelling
    expect(parsed.config.excludedVivillon).toEqual({
      'high-plains': 'Estepa',
      marine: 'Marino',
      modern: 'Moderno',
      sandstorm: 'Desierto',
      ocean: 'Oceano',
      monsoon: 'Monzon',
      polar: 'Taiga',
    });

    // Verify custom exclusion tags preserved
    for (const tag of ['pvp', 'ceuta', 'kufa', 'alfredo', 'pv', 'triturar', 'elsobix', 'gofest', 'tradegionales', 'marcos', 'alex']) {
      expect(parsed.config.customTags).toContain(tag);
    }

    // Verify built-in Spanish filters preserved
    for (const f of ['!legendario', '!mítico', '!singular', '!variocolor', '!oscuro', '!purificado', '!intercambiados', '!4*', '!ultraente', '!+favoritos']) {
      expect(parsed.config.builtInFilters).toContain(f);
    }
  });

  it('round-trips parse -> serialize -> parse with zero data loss and identical evaluation results', () => {
    const parsed1 = parsePogoFilter(USER_DEFAULT_HUNDO_CODE);
    const serialized = serializePogoFilter(parsed1.config);
    const parsed2 = parsePogoFilter(serialized);

    expect(parsed2.config.dexEntries).toEqual(parsed1.config.dexEntries);
    expect(parsed2.config.namedEntries).toEqual(parsed1.config.namedEntries);
    expect(parsed2.config.excludedVivillon).toEqual(parsed1.config.excludedVivillon);
    expect(parsed2.config.customTags).toEqual(parsed1.config.customTags);

    const testStorage: SimulatedPokemon[] = [
      { dex: 26 }, // Raichu wanted -> MATCH
      { dex: 26, shiny: true }, // Shiny excluded -> NO
      { dex: 26, iv100: true }, // 4* excluded -> NO
      { dex: 83 }, // Farfetch'd wanted -> MATCH
      { dex: 83, tags: ['alfredo'] }, // Reserved for alfredo -> NO
      { dex: 83, tags: ['pvp'] }, // PvP -> NO
      { dex: 83, traded: true }, // Already traded -> NO
      { dex: 83, shadow: true }, // Shadow -> NO
      { dex: 83, purified: true }, // Purified -> NO
      { dex: 1 }, // Bulbasaur not wanted -> NO
      { dex: 144, legendary: true }, // Legendary excluded by !legendario -> NO
      { dex: 664, nickname: 'Estepa' }, // Vivillon Estepa excluded -> NO
      { dex: 664, nickname: 'Floral' }, // Vivillon Floral NOT excluded yet -> MATCH
      { dex: 664, nickname: 'Oceano' }, // Vivillon Oceano excluded -> NO
      { dex: 793, ultraBeast: true }, // Ultra beast excluded -> NO
    ];

    for (const mon of testStorage) {
      expect(evaluatePogoSearch(serialized, mon)).toBe(
        evaluatePogoSearch(USER_DEFAULT_HUNDO_CODE, mon)
      );
    }
  });

  it('handles the exact Scatterbug Floral workflow (marking Floral obtained adds !Floral and excludes nicknamed Floral Scatterbugs)', () => {
    const parsed = parsePogoFilter(USER_DEFAULT_HUNDO_CODE);
    const beforeCode = serializePogoFilter(parsed.config);

    const scatterbugFloral: SimulatedPokemon = { dex: 664, nickname: 'Floral' };
    const scatterbugSolar: SimulatedPokemon = { dex: 664, nickname: 'Solar' };

    // Before obtaining Floral: both Floral and Solar appear
    expect(evaluatePogoSearch(beforeCode, scatterbugFloral)).toBe(true);
    expect(evaluatePogoSearch(beforeCode, scatterbugSolar)).toBe(true);

    // User gets 100% Floral -> marks Floral excluded
    const updatedConfig = {
      ...parsed.config,
      excludedVivillon: { ...parsed.config.excludedVivillon, meadow: 'Floral' },
    };
    const afterCode = serializePogoFilter(updatedConfig);
    expect(afterCode).toContain('&!Floral');

    // Now Floral is excluded, Solar still appears!
    expect(evaluatePogoSearch(afterCode, scatterbugFloral)).toBe(false);
    expect(evaluatePogoSearch(afterCode, scatterbugSolar)).toBe(true);
  });

  it('respects Pokémon GO precedence for +mr.mime and +yamask when optimizeNamedPlacement is enabled', () => {
    const parsed = parsePogoFilter(USER_DEFAULT_HUNDO_CODE);
    const mimeJr: SimulatedPokemon = { dex: 439, name: 'Mime Jr.' };
    const cofagrigus: SimulatedPokemon = { dex: 563, name: 'Cofagrigus' };

    // In legacy placement (after !ultraente), 439 and 563 are not in the main OR clause
    const legacyCode = serializePogoFilter(parsed.config, { optimizeNamedPlacement: false });
    expect(evaluatePogoSearch(legacyCode, mimeJr)).toBe(false);
    expect(evaluatePogoSearch(legacyCode, cofagrigus)).toBe(false);

    // In optimized placement (in main OR clause), +mr.mime and +yamask include their evolution families!
    const optimizedCode = serializePogoFilter(parsed.config, { optimizeNamedPlacement: true });
    expect(evaluatePogoSearch(optimizedCode, mimeJr)).toBe(true);
    expect(evaluatePogoSearch(optimizedCode, cofagrigus)).toBe(true);
    // And still excludes shinies / 4* / reserved tags!
    expect(evaluatePogoSearch(optimizedCode, { ...mimeJr, shiny: true })).toBe(false);
    expect(evaluatePogoSearch(optimizedCode, { ...cofagrigus, tags: ['ceuta'] })).toBe(false);
  });

  it('appends local protected storage tags without duplicates when copying a friend filter', () => {
    const parsed = parsePogoFilter('026,083&!4*&!alfredo');
    const code = serializePogoFilter(parsed.config, {
      appendProtectedTags: ['alfredo', 'marcos', 'ceuta'],
    });
    expect(code).toBe('026,083&!4*&!alfredo&!marcos&!ceuta');
  });

  it('detects filter conflicts and computes diffs accurately', () => {
    const conflictConfig = parsePogoFilter('026&variocolor&!variocolor&disfraz&!disfraz').config;
    const warnings = analyzeFilter(conflictConfig);
    expect(warnings.some((w) => w.code === 'CONFLICT_SHINY')).toBe(true);
    expect(warnings.some((w) => w.code === 'CONFLICT_COSTUME')).toBe(true);

    const a = parsePogoFilter('026,083,664&!Estepa&!pvp').config;
    const b = parsePogoFilter('026,131,664&!Estepa&!Floral&!pvp&!marcos').config;
    const diff = diffFilterConfigs(a, b);
    expect(diff.addedDex).toEqual([131]);
    expect(diff.removedDex).toEqual([83]);
    expect(diff.addedVivillon).toEqual(['meadow']);
    expect(diff.addedTags).toEqual(['marcos']);
    expect(diff.totalChanges).toBe(4);
  });

  it('maps all official Spanish Vivillon names cleanly (Polar vs Taiga, Oriental, Isleño, Fantasía, Poké Ball)', () => {
    const parsed = parsePogoFilter(
      '664,665,666&!Polar&!Taiga&!Oriental&!Isleño&!Vergel&!Oasis&!Pantano&!Fantasía&!PokeBall'
    );
    expect(parsed.config.excludedVivillon).toEqual({
      'icy-snow': 'Polar',
      polar: 'Taiga',
      elegant: 'Oriental',
      archipelago: 'Isleño',
      garden: 'Vergel',
      river: 'Oasis',
      savanna: 'Pantano',
      fancy: 'Fantasía',
      pokeball: 'PokeBall',
    });
  });
});
