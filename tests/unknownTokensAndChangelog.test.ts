import { describe, expect, it } from 'vitest';
import { parsePogoFilter, serializePogoFilter } from '../src/engine/pogoFilterEngine';
import {
  applyUnknownTokenResolutions,
  detectUnknownTokensFromParsed,
  detectUnknownTokensInConfig,
  type UnknownTokenResolution,
} from '../src/engine/unknownTokenEngine';
import { parseChangelogItems } from '../src/components/UpdateChangelogModal';
import { parseUpdateManifest } from '../src/services/updaterService';
import { calculateShowcaseScore } from '../src/engine/showcaseEngine';
import { POKEDEX_BY_ID } from '../src/data/pokedex';
import { POKEMON_FORM_GROUPS } from '../src/data/pokemonForms';
import { normalizeToken } from '../src/data/vivillon';

describe('Unknown Code Token Detection & Interactive Resolution', () => {
  it('detects unknown items on a newly pasted code without false positives on valid tags', () => {
    const raw =
      '//suelta,026,//alola,9999,1-3,raichu,//alola,pikacu&!legendario&!pvp&!intercambio&edad0-7&!legendarioo&!estepaa';
    const parsed = parsePogoFilter(raw);
    const items = detectUnknownTokensFromParsed(parsed);

    const sourcesByToken = new Map(items.map((i) => [i.displayToken, i]));

    // Should detect all genuinely unknown / ambiguous tokens
    expect(sourcesByToken.has('//suelta')).toBe(true);
    expect(sourcesByToken.get('//suelta')?.source).toBe('orphan_comment');

    expect(sourcesByToken.has('9999')).toBe(true);
    expect(sourcesByToken.get('9999')?.source).toBe('out_of_range_dex');

    expect(sourcesByToken.has('1-3')).toBe(true);
    expect(sourcesByToken.get('1-3')?.suggestions[0]?.dexIds).toEqual([1, 2, 3]);

    expect(sourcesByToken.has('raichu,//alola')).toBe(true);
    expect(sourcesByToken.get('raichu,//alola')?.suggestions[0]?.dexIds).toEqual([26]);
    expect(sourcesByToken.get('raichu,//alola')?.notes).toEqual(['alola']);

    expect(sourcesByToken.has('pikacu')).toBe(true);
    expect(sourcesByToken.get('pikacu')?.suggestions[0]?.dexIds).toEqual([25]);

    expect(sourcesByToken.has('edad0-7')).toBe(true);
    expect(sourcesByToken.get('edad0-7')?.source).toBe('positive_clause');

    expect(sourcesByToken.has('!legendarioo')).toBe(true);
    expect(sourcesByToken.get('!legendarioo')?.suggestions[0]?.builtInToken).toBe('!legendario');

    expect(sourcesByToken.has('!estepaa')).toBe(true);
    expect(sourcesByToken.get('!estepaa')?.suggestions[0]?.vivillonTag).toBe('Estepa');

    // Should NOT falsely flag valid personal excluded tags or valid built-ins
    expect(sourcesByToken.has('!pvp')).toBe(false);
    expect(sourcesByToken.has('!intercambio')).toBe(false);
    expect(sourcesByToken.has('!legendario')).toBe(false);
  });

  it('detects unknown items in an ALREADY SAVED FilterConfig and respects user resolutions', () => {
    // Simulate a user who already had named entries, a typo built-in, and a positive clause saved
    const saved = parsePogoFilter('025,+mr.mime,//galar&!legendario&edad0-7&!oscuroo').config;

    const initialUnknowns = detectUnknownTokensInConfig(saved);
    expect(initialUnknowns.length).toBe(3);

    const mrMime = initialUnknowns.find((i) => i.rawToken === '+mr.mime')!;
    const edad = initialUnknowns.find((i) => i.displayToken === 'edad0-7')!;
    const shadowTypo = initialUnknowns.find((i) => i.displayToken === '!oscuroo')!;

    expect(mrMime.suggestions[0]?.kind).toBe('pokemon_family');
    expect(mrMime.suggestions[0]?.dexIds).toContain(122);
    expect(mrMime.suggestions[0]?.dexIds).toContain(439);
    expect(mrMime.suggestions[0]?.dexIds).toContain(866);

    const resolutions: Record<string, UnknownTokenResolution> = {
      [mrMime.key]: {
        action: 'convert_to_dex',
        dexIds: mrMime.suggestions[0]!.dexIds!,
        notes: mrMime.notes,
      },
      [edad.key]: { action: 'keep' },
      [shadowTypo.key]: { action: 'convert_to_built_in', builtInToken: '!oscuro' },
    };

    const { config: resolved } = applyUnknownTokenResolutions(saved, initialUnknowns, resolutions);

    // Mr. Mime family converted with preserved //galar note
    expect(resolved.dexEntries.find((e) => e.dexId === 122)?.notes).toEqual(['galar']);
    expect(resolved.dexEntries.find((e) => e.dexId === 866)?.notes).toEqual(['galar']);
    expect(resolved.namedEntries).toHaveLength(0);

    // !shadow converted to official !oscuro
    expect(resolved.builtInFilters).toContain('!oscuro');
    expect(resolved.customTags).not.toContain('shadow');

    // edad0-7 kept in serialized code AND acknowledged so it never nags again
    expect(serializePogoFilter(resolved)).toContain('&edad0-7');
    expect(detectUnknownTokensInConfig(resolved)).toHaveLength(0);
  });

  it('supports deleting unknown tokens and converting positive tokens into excluded tags', () => {
    const parsed = parsePogoFilter('001,basuraXYZ&evento&9999');
    const items = detectUnknownTokensFromParsed(parsed);

    const basura = items.find((i) => i.displayToken === 'basuraXYZ')!;
    const evento = items.find((i) => i.displayToken === 'evento')!;
    const badNum = items.find((i) => i.displayToken === '9999')!;

    const { config } = applyUnknownTokenResolutions(parsed.config, items, {
      [basura.key]: { action: 'delete' },
      [evento.key]: { action: 'convert_to_excluded_tag', tag: 'evento' },
      [badNum.key]: { action: 'delete' },
    });

    expect(config.namedEntries).toHaveLength(0);
    expect(config.customTags).toEqual(['evento']);
    expect(serializePogoFilter(config)).toBe('001&!evento');
    expect(detectUnknownTokensInConfig(config)).toHaveLength(0);
  });
});

describe('Concise Deduplicated Update Changelogs', () => {
  it('ignores duplicated intro summary paragraphs when bullets exist and strips redundant prefixes', () => {
    const v302Body = `TradeSync PG v3.0.2: Corregido el desplazamiento horizontal de la barra superior en móvil y añadidas notificaciones automáticas de nuevas versiones en segundo plano mediante Android WorkManager.

- Diseño: Corregida la barra superior para que todos los iconos encajen sin desplazar la pantalla
- Nuevo: Comprobación automática de actualizaciones en segundo plano (WorkManager cada 4h)
- Diseño: Corregida la barra superior para que todos los iconos encajen sin desplazar la pantalla hacia la derecha
- Verificación: 48/48 Vitest y 7/7 JUnit`;

    const items = parseChangelogItems(v302Body);

    // Must return ONLY 2 distinct items (intro paragraph skipped, duplicate bullet merged, verification noise dropped)
    expect(items).toHaveLength(2);
    expect(items[0].category).toBe('ui');
    expect(items[0].label).toBe('Diseño');
    expect(items[0].text.startsWith('Diseño:')).toBe(false);
    expect(items[1].category).toBe('feature');
    expect(items[1].label).toBe('Nuevo');
    expect(items[1].text.startsWith('Nuevo:')).toBe(false);
  });

  it('parses version.json highlights cleanly without concatenating duplicate releaseNotes', () => {
    const parsed = parseUpdateManifest({
      versionName: '3.0.3',
      versionCode: 21,
      apkUrl: 'https://example.com/TradeSync-PG.apk',
      releaseNotes: 'Resumen repetido de todo',
      highlights: [
        'Nuevo: Aviso interactivo para elementos desconocidos en códigos',
        'Mejora: Novedades de actualización más claras y sin repeticiones',
      ],
    });

    expect(parsed.ok).toBe(true);
    if (parsed.ok) {
      const items = parseChangelogItems(parsed.info.changelog);
      expect(items).toHaveLength(2);
      expect(items[0].text).toContain('Aviso interactivo');
      expect(items[1].text).toContain('Novedades de actualización');
    }
  });
});

describe('v3.0.3 Showcase Multipliers, Regional Forms, Oricorio Dedup & Minior Colors', () => {
  it('scores Ninetales (#38) accurately with Game Master xxlMultiplier = 2.0 (~1116 pts)', () => {
    const res = calculateShowcaseScore({
      dexId: 38,
      heightM: 2.14,
      weightKg: 38.17,
      atk: 14,
      def: 13,
      sta: 13,
      isXxl: true,
      mode: 'species',
    });
    expect(res.speciesBase.xxlMultiplier).toBe(2);
    expect(res.exactPoints).toBeGreaterThanOrEqual(1114);
    expect(res.exactPoints).toBeLessThanOrEqual(1118);
  });

  it('scores Alolan Raticate (#20 alola) accurately with 25.5kg base weight (~1036 pts)', () => {
    const res = calculateShowcaseScore({
      dexId: 20,
      formId: 'alola',
      heightM: 1.13,
      weightKg: 42.78,
      atk: 2,
      def: 0,
      sta: 5,
      isXxl: true,
      mode: 'species',
    });
    expect(res.speciesBase.weightKg).toBe(25.5);
    expect(res.exactPoints).toBeGreaterThanOrEqual(1033);
    expect(res.exactPoints).toBeLessThanOrEqual(1038);
  });

  it('provides all 7 Minior (#774) core colors in both Pokédex and Formas', () => {
    const minior = POKEDEX_BY_ID.get(774);
    expect(minior?.formSuggestions).toEqual([
      'rojo',
      'naranja',
      'amarillo',
      'verde',
      'azul',
      'añil',
      'violeta',
    ]);
    const miniorGroup = POKEMON_FORM_GROUPS.find((g) => g.dexId === 774);
    expect(miniorGroup?.variants).toHaveLength(7);
  });

  it('deduplicates Oricorio (#741) forms ignoring accents (single plácido)', () => {
    const oricorio = POKEDEX_BY_ID.get(741);
    const group = POKEMON_FORM_GROUPS.find((g) => g.dexId === 741);
    const seen = new Set<string>();
    const deduped: string[] = [];
    for (const s of [...(oricorio?.formSuggestions ?? []), ...(group?.variants.map((v) => v.id.split('-')[2]) ?? [])]) {
      const norm = normalizeToken(s);
      if (!seen.has(norm)) {
        seen.add(norm);
        deduped.push(s);
      }
    }
    expect(deduped).toEqual(['apasionado', 'animado', 'plácido', 'refinado']);
  });
});

