import { describe, it, expect } from 'vitest';
import {
  DEFAULT_COMPETITION_RULES,
  applyPresetToRules,
  computePlayerTotals,
  createDefaultCompetitionState,
} from '../src/data/competitionTemplates';
import { parseChangelogItems } from '../src/components/UpdateChangelogModal';

describe('Modo Competición 8h & Update Changelog Modal', () => {
  it('computes positive scores, negative CD Shiny penalties, and multi-day totals accurately', () => {
    const state = createDefaultCompetitionState('GO Fest 2026', 'gofest');
    const totals = computePlayerTotals(
      {
        day1: {
          shiny: 10, // +10
          cd_shiny: 3, // -6
          shundo: 1, // +12
          legendary_shiny: 2, // +4
        },
        day2: {
          regional_shiny: 2, // +6
          hundo: 2, // +4
        },
      },
      state.rules
    );

    expect(totals.day1).toBe(20);
    expect(totals.day2).toBe(10);
    expect(totals.total).toBe(30);
    expect(totals.totalCatches).toBe(20);
  });

  it('enables Formidables (Mighty) rules when switching to Área Silvestre preset and respects disabled rules', () => {
    const stdRules = applyPresetToRules('standard', DEFAULT_COMPETITION_RULES);
    const wildRules = applyPresetToRules('wildarea', DEFAULT_COMPETITION_RULES);

    expect(stdRules.find((r) => r.id === 'mighty_100')?.enabled).toBe(false);
    expect(wildRules.find((r) => r.id === 'mighty_100')?.enabled).toBe(true);
    expect(wildRules.find((r) => r.id === 'mighty_shundo')?.enabled).toBe(true);

    const stdScore = computePlayerTotals({ day1: { mighty_100: 5 }, day2: {} }, stdRules);
    const wildScore = computePlayerTotals({ day1: { mighty_100: 5 }, day2: {} }, wildRules);
    expect(stdScore.total).toBe(0);
    expect(wildScore.total).toBe(15);
  });

  it('parses structured changelog text into categorized visual items', () => {
    const raw = [
      'Modo Competición 8h sincronizado en vivo',
      'Arreglado el falso error de altura en metros exactos',
      'Optimización de batería a 0 fps en reposo',
      'Nueva ventana visual de Novedades',
    ].join('\n');

    const items = parseChangelogItems(raw);
    expect(items).toHaveLength(4);
    expect(items[0].category).toBe('feature');
    expect(items[1].category).toBe('fix');
    expect(items[2].category).toBe('perf');
    expect(items[3].category).toBe('ui');
  });
});
