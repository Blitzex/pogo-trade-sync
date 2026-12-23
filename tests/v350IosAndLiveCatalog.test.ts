import { describe, it, expect } from 'vitest';
import { scanAppraisalRgba } from '../src/engine/screenshotScannerEngine';
import {
  filterTutorialStepsForPlatform,
  resolveTutorialForSection,
} from '../src/features/tutorials/tutorialEngine';
import { TUTORIAL_BY_SECTION } from '../src/features/tutorials/tutorialCatalog';
import { DEFAULT_COSTUMES } from '../src/data/costumes';
import { POKEDEX_BY_ID } from '../src/data/pokedex';
import { FORM_GROUPS_BY_DEX, classifyDexEntryRegionalStatus } from '../src/data/pokemonForms';
import { getPokemonSizeData } from '../src/data/showcaseSizes';
import { getCombatStats } from '../src/data/pokemonCombatStats';
import {
  getSpeciesLocationHint,
  getSpeciesRegionalBreakdown,
  isGeographicRegionalSpecies,
} from '../src/data/regionalLocations';
import { getRegionalSpawnsForLocation, OFFLINE_GEO_PLACES } from '../src/engine/regionalSpawnEngine';
import {
  applyManifestToRuntimeCatalogs,
  getLiveFeaturedRaidBosses,
} from '../src/services/dataCatalogService';

function buildSyntheticAppraisalRgba(
  w: number,
  h: number,
  cardTopY: number,
  ivs: [number, number, number]
): Uint8ClampedArray {
  const buf = new Uint8ClampedArray(w * h * 4);
  // Dark background
  for (let i = 0; i < buf.length; i += 4) {
    buf[i] = 32;
    buf[i + 1] = 32;
    buf[i + 2] = 32;
    buf[i + 3] = 255;
  }
  const setPx = (x: number, y: number, r: number, g: number, b: number) => {
    const idx = (y * w + x) * 4;
    buf[idx] = r;
    buf[idx + 1] = g;
    buf[idx + 2] = b;
    buf[idx + 3] = 255;
  };
  // White appraisal card
  for (let y = cardTopY; y < cardTopY + 165; y++) {
    for (let x = 30; x <= 235; x++) {
      setPx(x, y, 255, 255, 255);
    }
  }
  const ys = [cardTopY + 30, cardTopY + 72, cardTopY + 114];
  for (let b = 0; b < 3; b++) {
    const barLeft = 55;
    const barRight = 212;
    const fillEnd = barLeft + Math.round((barRight - barLeft) * (ivs[b] / 15));
    const isMax = ivs[b] === 15;
    for (let y = ys[b] - 4; y <= ys[b] + 4; y++) {
      for (let x = barLeft; x <= barRight; x++) {
        if (Math.abs(x - 107) <= 1 || Math.abs(x - 160) <= 1) {
          setPx(x, y, 255, 255, 255);
        } else if (ivs[b] > 0 && x <= fillEnd) {
          if (isMax) setPx(x, y, 230, 120, 120);
          else setPx(x, y, 238, 150, 50);
        } else {
          setPx(x, y, 220, 220, 220);
        }
      }
    }
  }
  return buf;
}

describe('TradeSync PG v3.5.0 — iPhone/iOS Compatibility & Unified Live Catalog', () => {
  it('scans Pokémon GO appraisal screenshots accurately on iOS across 1-line, 5-line and 7-line heights', () => {
    for (const topY of [780, 680, 500]) {
      const rgba = buildSyntheticAppraisalRgba(460, 1024, topY, [15, 10, 0]);
      const res = scanAppraisalRgba(rgba, 460, 1024);
      expect(res.found).toBe(true);
      expect(res.atk).toBe(15);
      expect(Math.abs(res.def - 10)).toBeLessThanOrEqual(1);
      expect(res.sta).toBe(0);
    }
  });

  it('serves iOS-specific tutorials on iPhone while keeping Android floating-bubble tutorials intact', () => {
    const scannerTut = TUTORIAL_BY_SECTION.get('scanner')!;
    const iosSteps = filterTutorialStepsForPlatform(scannerTut.steps, 'ios');
    const androidSteps = filterTutorialStepsForPlatform(scannerTut.steps, 'android');

    expect(iosSteps.some((s) => s.id === 'scanner-ios-screenshot')).toBe(true);
    expect(iosSteps.some((s) => s.id === 'scanner-compact')).toBe(false);

    expect(androidSteps.some((s) => s.id === 'scanner-compact')).toBe(true);
    expect(androidSteps.some((s) => s.id === 'scanner-ios-screenshot')).toBe(false);

    const iosHomeRes = resolveTutorialForSection('home', undefined, 'ios');
    expect(iosHomeRes?.steps.some((s) => s.id === 'home-ios-pwa-share')).toBe(true);
    const androidHomeRes = resolveTutorialForSection('home', undefined, 'android');
    expect(androidHomeRes?.steps.some((s) => s.id === 'home-ios-pwa-share')).toBe(false);
  });

  it('includes Winter Holiday 2026 costumes (Tangela, Tangrowth, Paldean Wooper & Clodsire)', () => {
    const ids = new Set(DEFAULT_COSTUMES.map((c) => c.id));
    expect(ids.has('c-114-winter-2026')).toBe(true);
    expect(ids.has('c-194-paldea-winter-2026')).toBe(true);
    expect(ids.has('c-465-winter-2026')).toBe(true);
    expect(ids.has('c-980-winter-2026')).toBe(true);
  });

  it('applies unified live catalog updates across Pokédex, regional forms, costumes, raids, stats and sizes', () => {
    const changes = applyManifestToRuntimeCatalogs({
      catalogVersion: '3.5.0-test',
      updatedAt: '2026-12-23T00:00:00Z',
      datasets: {},
      pokedexAdditions: [
        { id: 1099, name: 'Testmon', region: 'Paldea', chainId: 1099 },
      ],
      regionalFormAdditions: [
        {
          dexId: 25,
          pokemonName: 'Pikachu',
          baseRegionTag: 'kanto',
          regionTag: 'paldea',
          label: 'Forma de Paldea',
        },
      ],
      costumeAdditions: [
        {
          id: 'c-25-live-test-2027',
          dexId: 25,
          pokemonName: 'Pikachu',
          costumeName: 'Traje Evento Live',
          eventHint: 'Evento Live 2027',
        },
      ],
      combatStatsAdditions: [
        { dexId: 1099, baseAtk: 210, baseDef: 180, baseSta: 190, bcr: 0.2 },
      ],
      showcaseSizeAdditions: [
        { dexId: 1099, heightM: 1.4, weightKg: 42.5, xxlMultiplier: 1.55, type1: 'fairy' },
      ],
      featuredRaidBosses: [
        { dexId: 362, tier: 'mega', label: 'Mega Glalie' },
      ],
      regionalLocations: {
        species: { '1099': 'Evento Global' },
      },
    });

    expect(changes).toBeGreaterThan(0);
    expect(POKEDEX_BY_ID.get(1099)?.name).toBe('Testmon');
    expect(POKEDEX_BY_ID.get(25)?.formSuggestions).toContain('paldea');
    expect(FORM_GROUPS_BY_DEX.get(25)?.kind).toBe('regional');
    expect(classifyDexEntryRegionalStatus(25, 'Kanto', ['//paldea']).missingAlternateRegions).toEqual(['Paldea']);
    expect(DEFAULT_COSTUMES.some((c) => c.id === 'c-25-live-test-2027')).toBe(true);
    expect(getCombatStats(1099)?.baseAtk).toBe(210);
    expect(getPokemonSizeData(1099).xxlMultiplier).toBe(1.55);
    expect(getSpeciesLocationHint(1099)).toBe('Evento Global');
    expect(isGeographicRegionalSpecies(1099)).toBe(true);
    expect(isGeographicRegionalSpecies(439)).toBe(true); // Mime Jr. (Europe 5km eggs)
    expect(isGeographicRegionalSpecies(774)).toBe(true); // Minior (N/S hemisphere)
    expect(isGeographicRegionalSpecies(931)).toBe(true); // Squawkabilly (E/W hemisphere)
    expect(getSpeciesLocationHint(631)).toContain('Europa'); // Heatmor
    expect(getSpeciesLocationHint(632)).toContain('América'); // Durant
    expect(getLiveFeaturedRaidBosses().some((b) => b.dexId === 362)).toBe(true);
  });

  it('splits multi-form geographic regionals into clean per-form rows and computes accurate local spawns (Ceuta vs Madrid vs Barcelona)', () => {
    const taurosRows = getSpeciesRegionalBreakdown(128);
    expect(taurosRows.length).toBe(4);
    expect(taurosRows[0]).toEqual({ form: 'Kanto', region: 'Norteamérica' });
    expect(taurosRows[1].form).toBe('Paldea Combate');
    expect(taurosRows[1].region).toContain('España');

    const furfrouRows = getSpeciesRegionalBreakdown(676);
    expect(furfrouRows.length).toBeGreaterThanOrEqual(6);
    expect(furfrouRows.some((r) => r.form === 'Faraón' && r.region === 'Egipto')).toBe(true);

    const ceuta = OFFLINE_GEO_PLACES.find((p) => p.label === 'Ceuta')!;
    const madrid = OFFLINE_GEO_PLACES.find((p) => p.label === 'Madrid')!;
    const barcelona = OFFLINE_GEO_PLACES.find((p) => p.label === 'Barcelona')!;
    const tenerife = OFFLINE_GEO_PLACES.find((p) => p.label === 'Tenerife')!;

    const ceutaSpawns = getRegionalSpawnsForLocation(ceuta);
    const madridSpawns = getRegionalSpawnsForLocation(madrid);
    const bcnSpawns = getRegionalSpawnsForLocation(barcelona);
    const tfSpawns = getRegionalSpawnsForLocation(tenerife);

    // Ceuta gets Tropius (#357) + Paldea Combat Tauros + Shellos West; Madrid does NOT get Tropius
    expect(ceutaSpawns.some((s) => s.dexId === 357)).toBe(true);
    expect(madridSpawns.some((s) => s.dexId === 357)).toBe(false);
    expect(madridSpawns.some((s) => s.dexId === 128 && s.formLabel === 'Paldea Combate')).toBe(true);
    expect(madridSpawns.find((s) => s.dexId === 422)?.formLabel).toContain('Oeste');
    // Barcelona is East of Greenwich -> Shellos East (Blue)
    expect(bcnSpawns.find((s) => s.dexId === 422)?.formLabel).toContain('Este');
    // Tenerife (Canarias) gets Corsola + Tropius + Oricorio Plácido
    expect(tfSpawns.some((s) => s.dexId === 222)).toBe(true);
    expect(tfSpawns.some((s) => s.dexId === 357)).toBe(true);
    expect(tfSpawns.find((s) => s.dexId === 741)?.formLabel).toBe('Plácido');
  });
});
