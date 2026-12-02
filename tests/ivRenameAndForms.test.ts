import { describe, it, expect } from 'vitest';
import {
  calculateIvPercent,
  estimateIvFromBarRatio,
  formatPokemonNickname,
  toSuperscriptNumber,
} from '../src/engine/ivRenameEngine';
import { POKEMON_FORM_GROUPS, UNOWN_ALPHABET } from '../src/data/pokemonForms';
import { evaluatePogoSearch, parsePogoFilter } from '../src/engine/pogoFilterEngine';
import {
  calculateShowcaseScore,
  getTopShowcaseSpecies,
} from '../src/engine/showcaseEngine';
import {
  getFormLocationHint,
  getSpeciesLocationHint,
} from '../src/data/regionalLocations';

describe('PokeGenie-Style IV Renaming Engine (User Hierarchy)', () => {
  it('formats Kyurem and Garchomp exactly as user specification with 12-char limit prioritizing IV + ticks', () => {
    // Exact user example 1: Kyurem¹⁰⁰✓✓
    const kyurem50 = formatPokemonNickname({
      speciesName: 'Kyurem',
      atk: 15,
      def: 15,
      sta: 15,
      level: 50,
    });
    expect(kyurem50.nickname).toBe('Kyurem¹⁰⁰✓✓');
    expect(kyurem50.wasTruncated).toBe(false);
    expect(kyurem50.stars).toBe('4*');

    // Level 40-49.5 -> 1 tick
    const kyurem40 = formatPokemonNickname({
      speciesName: 'Kyurem',
      atk: 15,
      def: 15,
      sta: 15,
      level: 40,
    });
    expect(kyurem40.nickname).toBe('Kyurem¹⁰⁰✓');

    // Level <40 -> no tick
    const kyurem25 = formatPokemonNickname({
      speciesName: 'Kyurem',
      atk: 15,
      def: 15,
      sta: 15,
      level: 25,
    });
    expect(kyurem25.nickname).toBe('Kyurem¹⁰⁰');

    // Exact user screenshot example: Garchomp (8) + ¹⁰⁰✓✓ (5) = 13 -> trims from end -> Garchom¹⁰⁰✓✓ (12)
    const garchomp50 = formatPokemonNickname({
      speciesName: 'Garchomp',
      atk: 15,
      def: 15,
      sta: 15,
      level: 50,
    });
    expect(garchomp50.nickname).toBe('Garchom¹⁰⁰✓✓');
    expect(Array.from(garchomp50.nickname).length).toBe(12);
    expect(garchomp50.wasTruncated).toBe(true);

    // Very long name -> ALWAYS keeps IV + ticks intact and trims name from the end
    const feraligatr = formatPokemonNickname({
      speciesName: 'Crabominable',
      atk: 15,
      def: 15,
      sta: 14,
      level: 50,
    });
    expect(feraligatr.nickname).toBe('Crabomin⁹⁸✓✓');
    expect(Array.from(feraligatr.nickname).length).toBe(12);
  });

  it('calculates IV percentages, superscripts, and bar ratio estimates accurately', () => {
    expect(calculateIvPercent(15, 15, 15)).toBe(100);
    expect(calculateIvPercent(15, 15, 14)).toBe(98);
    expect(calculateIvPercent(15, 14, 14)).toBe(96);
    expect(toSuperscriptNumber(100)).toBe('¹⁰⁰');
    expect(toSuperscriptNumber(98)).toBe('⁹⁸');

    expect(estimateIvFromBarRatio(1.0, true)).toBe(15);
    expect(estimateIvFromBarRatio(14 / 15, false)).toBe(14);
    expect(estimateIvFromBarRatio(10 / 15, false)).toBe(10);
    expect(estimateIvFromBarRatio(0, false)).toBe(0);
  });
});

describe('Unown Alphabet (28) & Pokémon Forms Catalog + Regional Code Exceptions', () => {
  it('contains all 28 Unown letters (A-Z, !, ?) and 95 multi-form/regional species', () => {
    expect(UNOWN_ALPHABET.length).toBe(28);
    expect(UNOWN_ALPHABET.map((u) => u.label)).toContain('A');
    expect(UNOWN_ALPHABET.map((u) => u.label)).toContain('Z');
    expect(UNOWN_ALPHABET.map((u) => u.label)).toContain('!');
    expect(UNOWN_ALPHABET.map((u) => u.label)).toContain('?');

    const regionalCount = POKEMON_FORM_GROUPS.filter((g) => g.kind === 'regional').length;
    const otherCount = POKEMON_FORM_GROUPS.filter((g) => g.kind === 'form').length;
    expect(regionalCount).toBe(54);
    expect(otherCount).toBeGreaterThanOrEqual(55);
  });

  it('evaluates regional exclusions (!galar, !alola, !hisui, !paldea) properly in Pokémon GO filter engine', () => {
    const parsed = parsePogoFilter('026,083,144&!alola&!galar');
    expect(parsed.config.builtInFilters).toContain('!alola');
    expect(parsed.config.builtInFilters).toContain('!galar');

    expect(evaluatePogoSearch('026,083,144&!alola&!galar', { dex: 26, regionalForm: 'kanto' })).toBe(true);
    expect(evaluatePogoSearch('026,083,144&!alola&!galar', { dex: 26, regionalForm: 'alola' })).toBe(false);
    expect(evaluatePogoSearch('026,083,144&!alola&!galar', { dex: 144, regionalForm: 'galar' })).toBe(false);
  });

  it('includes regional spawn locations for Oricorio, Furfrou, Tauros, and classic regional Pokémon', () => {
    expect(getFormLocationHint('f-741-apasionado')).toContain('Europa');
    expect(getFormLocationHint('f-741-animado')).toContain('América');
    expect(getFormLocationHint('f-741-placido')).toContain('Canarias');
    expect(getFormLocationHint('f-741-refinado')).toContain('Asia-Pacífico');
    expect(getFormLocationHint('f-128-paldea-combat')).toContain('España');
    expect(getSpeciesLocationHint(357)).toContain('Andalucía');
  });

  it('calculates exact Pokémon GO XXL Showcase scores (1,178 max) and Top 5 biggest species', () => {
    // Max theoretical individual species XXL specimen (1.75x height, 2.25x weight, 15/15/15 IV, XXL) = 1178 pts
    const maxScore = calculateShowcaseScore({
      dexId: 25, // Pikachu: 0.4m, 6.0kg
      heightM: 0.4 * 1.75,
      weightKg: 6.0 * 2.25,
      atk: 15,
      def: 15,
      sta: 15,
      isXxl: true,
      mode: 'species',
    });
    expect(maxScore.exactPoints).toBe(1178);
    expect(maxScore.heightPoints).toBe(800);
    expect(maxScore.weightPoints).toBe(150);
    expect(maxScore.ivPoints).toBe(50);
    expect(maxScore.xxlBonus).toBe(178);
    expect(maxScore.minPoints).toBeLessThanOrEqual(maxScore.exactPoints);
    expect(maxScore.maxPoints).toBeGreaterThanOrEqual(maxScore.exactPoints);

    // Without XXL flag -> loses exact 178 bonus
    const noXxl = calculateShowcaseScore({
      dexId: 25,
      heightM: 0.4 * 1.75,
      weightKg: 6.0 * 2.25,
      atk: 15,
      def: 15,
      sta: 15,
      isXxl: false,
      mode: 'species',
    });
    expect(noXxl.exactPoints).toBe(1000);

    // Great Buddy Top 5 includes Wailord (#321) or giant Legendaries
    const topBuddy = getTopShowcaseSpecies(undefined, 5);
    expect(topBuddy.length).toBe(5);
    expect(topBuddy[0].estimatedMaxScore).toBeGreaterThan(1000);
  });
});
