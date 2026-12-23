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
import {
  getRegionalSpawnsForLocation,
  getVivillonPatternForLocation,
  OFFLINE_GEO_PLACES,
} from '../src/engine/regionalSpawnEngine';
import {
  applyManifestToRuntimeCatalogs,
  getLiveFeaturedRaidBosses,
} from '../src/services/dataCatalogService';
import {
  isEventCurrentlyLive,
  isEventVisibleInPlanner,
} from '../src/features/events/eventPlannerEngine';
import type { EventTemplate } from '../src/features/events/eventsCatalog';
import { APP_INFO } from '../src/config/appInfo';
import {
  TRAINER_AVATARS,
  getUnownInitialKey,
  resolveTrainerAvatar,
} from '../src/data/trainerAvatars';
import { parsePogoFilter, serializePogoFilter } from '../src/engine/pogoFilterEngine';
import {
  DEFAULT_BAG_CLEANER_OPTIONS,
  buildBagCleanerQuery,
} from '../src/features/bagCleaner/bagCleanerEngine';
import { getStrings, getUiCopy } from '../src/i18n/es';
import {
  createEmptyHundoState,
  createEmptyShinyState,
  isTrainerProfileIncomplete,
} from '../src/services/storageService';
import {
  FriendNotificationBatcher,
  buildFriendChangeSummary,
} from '../src/engine/friendNotificationEngine';
import type { MemberSnapshot } from '../src/types/appTypes';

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

    // Ceuta gets Tropius (#357) + Paldea Combat Tauros + Shellos West, and does NOT get Mr. Mime / Mime Jr.
    expect(ceutaSpawns.some((s) => s.dexId === 357)).toBe(true);
    expect(ceutaSpawns.some((s) => s.dexId === 122)).toBe(false);
    expect(ceutaSpawns.some((s) => s.dexId === 439)).toBe(false);
    // Madrid gets Mr. Mime + Mime Jr. + Paldea Combat Tauros, and does NOT get Tropius
    expect(madridSpawns.some((s) => s.dexId === 357)).toBe(false);
    expect(madridSpawns.some((s) => s.dexId === 122)).toBe(true);
    expect(madridSpawns.some((s) => s.dexId === 439)).toBe(true);
    expect(madridSpawns.some((s) => s.dexId === 128 && s.formLabel === 'Paldea Combate')).toBe(true);
    // Shellos rotated: West of Greenwich (Madrid/Ceuta) -> Este (Azul); East (Barcelona) -> Oeste (Rosa)
    expect(madridSpawns.find((s) => s.dexId === 422)?.formLabel).toContain('Este (Azul)');
    expect(bcnSpawns.find((s) => s.dexId === 422)?.formLabel).toContain('Oeste (Rosa)');
    // Tenerife (Canarias) gets Corsola + Tropius + Oricorio Plácido, and does NOT get Mr. Mime / Mime Jr.
    expect(tfSpawns.some((s) => s.dexId === 222)).toBe(true);
    expect(tfSpawns.some((s) => s.dexId === 357)).toBe(true);
    expect(tfSpawns.some((s) => s.dexId === 122)).toBe(false);
    expect(tfSpawns.some((s) => s.dexId === 439)).toBe(false);
    expect(tfSpawns.find((s) => s.dexId === 741)?.formLabel).toBe('Plácido');
    // Multi-form regionals also include global forms available everywhere (Furfrou, Squawkabilly, Flabébé, Minior)
    expect(madridSpawns.find((s) => s.dexId === 676)?.globalForms).toContain('Salvaje');
    expect(madridSpawns.find((s) => s.dexId === 931)?.globalForms).toContain('Amarillo');
    expect(madridSpawns.find((s) => s.dexId === 669)?.globalForms).toContain('Blanca');
    expect(madridSpawns.find((s) => s.dexId === 774)?.globalForms).toContain('Naranja');
    // Vivillon postcard patterns by private city/zone
    expect(getVivillonPatternForLocation(ceuta).id).toBe('marine');
    expect(getVivillonPatternForLocation(madrid).id).toBe('marine');
    expect(getVivillonPatternForLocation(barcelona).id).toBe('meadow');
    expect(getVivillonPatternForLocation(tenerife).id).toBe('river');
  });

  it('auto-shows temporary live events 24h before start and auto-hides them 2h after end, and exposes direct APK auto-download URL', () => {
    const startMs = Date.parse('2026-12-26T11:00:00');
    const endMs = Date.parse('2026-12-26T17:00:00');
    const tempEv: EventTemplate = {
      id: 'live-test-hatch-day',
      name: 'Día de Eclosión: Chingling',
      dateRange: '26 dic · 11:00–17:00',
      category: 'weekly',
      startsAt: '2026-12-26T11:00:00',
      endsAt: '2026-12-26T17:00:00',
      isTemporaryEvent: true,
      sections: [{ id: 's1', title: 'Huevos', dexIds: [433] }],
    };

    // Hidden 25h before start; visible 23h before start; live during window; visible 1h after end; hidden 2h05m after end
    expect(isEventVisibleInPlanner(tempEv, startMs - 25 * 3600 * 1000)).toBe(false);
    expect(isEventVisibleInPlanner(tempEv, startMs - 23 * 3600 * 1000)).toBe(true);
    expect(isEventCurrentlyLive(tempEv, startMs - 10 * 60 * 1000)).toBe(false);
    expect(isEventCurrentlyLive(tempEv, startMs + 60 * 60 * 1000)).toBe(true);
    expect(isEventCurrentlyLive(tempEv, endMs + 10 * 60 * 1000)).toBe(false);
    expect(isEventVisibleInPlanner(tempEv, endMs + 60 * 60 * 1000)).toBe(true);
    expect(isEventVisibleInPlanner(tempEv, endMs + 125 * 60 * 1000)).toBe(false);

    // Direct Android APK auto-download share URL
    expect(APP_INFO.directApkDownloadUrl).toBe(
      'https://github.com/Blitzex/pogo-trade-sync/releases/latest/download/PoGO-Trade-Sync.apk'
    );
  });

  it('resolves offline Unown initial avatars by default, generic person icon for digits/symbols, and bundled trainer sprites', () => {
    expect(getUnownInitialKey('Blitzex')).toBe('b');
    expect(getUnownInitialKey('Álvaro')).toBe('a');
    expect(getUnownInitialKey('!test')).toBe('exclamation');
    expect(getUnownInitialKey('?test')).toBe('question');
    expect(getUnownInitialKey('123')).toBeNull();
    expect(getUnownInitialKey('#user')).toBeNull();

    const defaultAv = resolveTrainerAvatar(undefined, 'Blitzex');
    expect(defaultAv.isUnown).toBe(true);
    expect(defaultAv.isGenericPerson).toBe(false);
    expect(defaultAv.url).toContain('avatars/unown/b.png');

    const numericAv = resolveTrainerAvatar(undefined, '123Trainer');
    expect(numericAv.isUnown).toBe(false);
    expect(numericAv.isGenericPerson).toBe(true);
    expect(numericAv.url).toBeNull();

    const trainerAv = resolveTrainerAvatar('trainer:cynthia', 'Blitzex');
    expect(trainerAv.isUnown).toBe(false);
    expect(trainerAv.isGenericPerson).toBe(false);
    expect(trainerAv.label).toBe('Cintia');
    expect(trainerAv.url).toContain('avatars/trainers/cynthia.png');
    expect(TRAINER_AVATARS.length).toBeGreaterThanOrEqual(50);
  });

  it('supports bilingual ES/EN UI dictionaries and official English Pokémon GO search codes', () => {
    expect(getUiCopy('es').friends).toBe('Amigos');
    expect(getUiCopy('en').friends).toBe('Friends');
    expect(getStrings('en').shundos.title).toContain('Shundo');

    // Parse an English Pokémon GO filter and serialize back in BOTH EN and ES cleanly (cross-language friend copy!)
    const parsedEn = parsePogoFilter('025,//female,150&!shiny&!legendary&!shadow&!lucky&!Meadow&!High Plains');
    expect(parsedEn.config.dexEntries.map((d) => d.dexId)).toEqual([25, 150]);
    expect(parsedEn.config.excludedVivillon.meadow).toBeTruthy();
    expect(parsedEn.config.excludedVivillon['high-plains']).toBeTruthy();

    const outEn = serializePogoFilter(parsedEn.config, { language: 'en' });
    expect(outEn).toContain('025,//female');
    expect(outEn).toContain('!shiny');
    expect(outEn).toContain('!legendary');
    expect(outEn).toContain('!shadow');
    expect(outEn).toContain('!lucky');
    expect(outEn).toContain('!Meadow');
    expect(outEn).toContain('!High Plains');

    // When a Spanish player copies an English friend's list, every keyword & Vivillon tag adapts to Spanish!
    const outEs = serializePogoFilter(parsedEn.config, { language: 'es' });
    expect(outEs).toContain('025,//hembra');
    expect(outEs).toContain('!variocolor');
    expect(outEs).toContain('!legendario');
    expect(outEs).toContain('!oscuro');
    expect(outEs).toContain('!suerte');
    expect(outEs).toContain('!Floral');
    expect(outEs).toContain('!Estepa');

    // Conversely, when an English player copies a Spanish friend's list, it adapts to English!
    const parsedEs = parsePogoFilter('025,//macho&!variocolor&!oscuro&!Estepa&!Floral');
    const esToEn = serializePogoFilter(parsedEs.config, { language: 'en' });
    expect(esToEn).toContain('025,//male');
    expect(esToEn).toContain('!shiny');
    expect(esToEn).toContain('!shadow');
    expect(esToEn).toContain('!High Plains');
    expect(esToEn).toContain('!Meadow');

    // Bag cleaner in English uses official EN Pokémon GO keywords
    const bagEn = buildBagCleanerQuery({ ...DEFAULT_BAG_CLEANER_OPTIONS, ageFilter: '0-7' }, 'en');
    expect(bagEn).toContain('!shiny');
    expect(bagEn).toContain('!legendary');
    expect(bagEn).toContain('!lucky');
    expect(bagEn).toContain('!costume');
    expect(bagEn).toContain('age0-7');
  });

  it('detects incomplete trainer profiles for post-registration and post-update setup prompts', () => {
    expect(
      isTrainerProfileIncomplete({
        id: 'p1',
        username: 'NewUser',
        city: '',
        team: 'mystic',
        trainerLevel: 40,
        createdAt: 1,
      })
    ).toBe(true);

    expect(
      isTrainerProfileIncomplete({
        id: 'p2',
        username: 'LegacyNoVivillon',
        city: '',
        team: 'valor',
        trainerLevel: 50,
        profileSetupCompleted: true,
        createdAt: 1,
      })
    ).toBe(true);

    expect(
      isTrainerProfileIncomplete({
        id: 'p3',
        username: 'CompleteTrainer',
        city: '',
        team: 'instinct',
        trainerLevel: 50,
        vivillonPatternId: 'marine',
        profileSetupCompleted: true,
        createdAt: 1,
      })
    ).toBe(false);
  });

  it('produces exact punctual friend notifications and coalesces rapid bulk edits without spam', () => {
    const baseSnap = (hundoCode: string, shinyCode = '', updatedAt = 1000): MemberSnapshot => ({
      profile: {
        id: 'f1',
        username: 'AmigoTest',
        city: '',
        team: 'valor',
        trainerLevel: 50,
        createdAt: 1,
      },
      hundo: {
        ...createEmptyHundoState(),
        filter: parsePogoFilter(hundoCode).config,
        updatedAt,
      },
      shiny: {
        ...createEmptyShinyState(),
        filter: parsePogoFilter(shinyCode).config,
        updatedAt,
      },
      updatedAt,
      version: 1,
    });

    // 1. Single punctual removal -> names the exact Pokémon!
    const s1 = baseSnap('025,133', '', 1000);
    const s2 = baseSnap('133', '', 2000);
    const single = buildFriendChangeSummary('f1', s1, s2, 'es');
    expect(single?.isBulk).toBe(false);
    expect(single?.body).toContain('Pikachu');
    expect(single?.body).toContain('Cienes (100%)');

    // 2. Rapid burst building a code from 0 -> coalesced into 1 single bulk summary after quiet window!
    const batcher = new FriendNotificationBatcher(45_000, 120_000);
    const empty = baseSnap('', '', 1000);
    const step1 = baseSnap('001,004', '', 2000);
    const step2 = baseSnap('001,004,007,025,133,150', '', 15_000);

    batcher.recordUpdate('f1', empty, step1, 2000);
    expect(batcher.flushReady(20_000, 'es')).toHaveLength(0); // still inside quiet window
    batcher.recordUpdate('f1', step1, step2, 15_000);
    expect(batcher.flushReady(40_000, 'es')).toHaveLength(0); // quiet window reset!

    const flushed = batcher.flushReady(61_000, 'es'); // 46s after last edit
    expect(flushed).toHaveLength(1);
    expect(flushed[0].isBulk).toBe(true);
    expect(flushed[0].body).toBe('AmigoTest ha actualizado su código de Cienes (100%)');
  });
});
