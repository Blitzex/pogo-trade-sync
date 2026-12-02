import { describe, it, expect } from 'vitest';
import {
  analyzeFilter,
  diffFilterConfigs,
  evaluatePogoSearch,
  invertPogoSearch,
  parsePogoFilter,
  serializePogoFilter,
  type SimulatedPokemon,
} from '../src/engine/pogoFilterEngine';

// Representative neutral test search code with inline notes, Vivillon tags, and legacy named entries
const SAMPLE_HUNDO_CODE =
  '026,083,//kanto,144,//galar,145,//galar,146,//galar,222,//johto,351,//hielo,412,//hembra,//arena,413,//arena,421,//encapuchado,550,//azul,//blanca,585,//primavera,//invierno,586,//primavera,//invierno,592,//macho,593,//macho,641,//avatar,664,665,666,667,//macho,668,//macho,1025&!legendario&!mítico&!singular&!variocolor&!oscuro&!purificado&!intercambiados&!4*&!ultraente,raichu,//alola,+mr.mime,//galar,+yamask,//galar&!pvp&!+favoritos&!Estepa&!Marino&!Moderno&!Desierto&!Oceano&!Monzon&!Taiga';

const SAMPLE_CODE_WITH_NEWLINE = SAMPLE_HUNDO_CODE.replace('222,//johto', '22\n2,//johto');

describe('Pokémon GO Filter Engine — Parsing, Serialization & Semantics', () => {
  it('cleans accidental copy-paste line breaks (22\\n2 -> 222) and parses all dexId entries, notes, tags, and Vivillon patterns', () => {
    const parsed = parsePogoFilter(SAMPLE_CODE_WITH_NEWLINE);

    expect(parsed.warnings.some((w) => w.code === 'LINE_BREAK_CLEANED')).toBe(true);
    expect(parsed.warnings.some((w) => w.code === 'PRECEDENCE_INLINE_NAMES')).toBe(true);

    const byDex = new Map(parsed.config.dexEntries.map((e) => [e.dexId, e.notes]));

    // Verify specific dexId entries and inline `//` comments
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
    expect(parsed.config.dexEntries.length).toBe(22);

    // Verify invertPogoSearch
    expect(invertPogoSearch('025,133,150')).toBe('!025&!133&!150');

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
    expect(parsed.config.customTags).toContain('pvp');

    // Verify built-in Spanish filters preserved
    for (const f of ['!legendario', '!mítico', '!singular', '!variocolor', '!oscuro', '!purificado', '!intercambiados', '!4*', '!ultraente', '!+favoritos']) {
      expect(parsed.config.builtInFilters).toContain(f);
    }
  });

  it('round-trips parse -> serialize -> parse with zero data loss and identical evaluation results', () => {
    const parsed1 = parsePogoFilter(SAMPLE_HUNDO_CODE);
    const serialized = serializePogoFilter(parsed1.config);
    const parsed2 = parsePogoFilter(serialized);

    expect(parsed2.config.dexEntries).toEqual(parsed1.config.dexEntries);
    expect(parsed2.config.namedEntries).toEqual(parsed1.config.namedEntries);
    expect(parsed2.config.excludedVivillon).toEqual(parsed1.config.excludedVivillon);
    expect(parsed2.config.customTags).toEqual(parsed1.config.customTags);

    const testStorage: SimulatedPokemon[] = [
      { dexId: 26 },
      { dexId: 26, shiny: true },
      { dexId: 26, iv100: true },
      { dexId: 83 },
      { dexId: 83, tags: ['pvp'] },
      { dexId: 83, traded: true },
      { dexId: 83, shadow: true },
      { dexId: 83, purified: true },
      { dexId: 1 },
      { dexId: 144, legendary: true },
      { dexId: 664, nickname: 'Estepa' },
      { dexId: 664, nickname: 'Floral' },
      { dexId: 664, nickname: 'Oceano' },
      { dexId: 793, ultraBeast: true },
    ];

    for (const mon of testStorage) {
      expect(evaluatePogoSearch(serialized, mon)).toBe(
        evaluatePogoSearch(SAMPLE_HUNDO_CODE, mon)
      );
    }
  });

  it('handles the exact Scatterbug Floral workflow (marking Floral obtained adds !Floral and excludes nicknamed Floral Scatterbugs)', () => {
    const parsed = parsePogoFilter(SAMPLE_HUNDO_CODE);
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
    const parsed = parsePogoFilter(SAMPLE_HUNDO_CODE);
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
    expect(evaluatePogoSearch(optimizedCode, { ...cofagrigus, tags: ['pvp'] })).toBe(false);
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
