import { describe, expect, it } from 'vitest';
import { APP_INFO } from '../src/config/appInfo';
import { APP_THEME_MODES } from '../src/theme/teamTheme';
import { getFriendPresenceInfo } from '../src/sync/presenceHelper';
import { getPokemonSizeData } from '../src/data/showcaseSizes';
import {
  calculateShowcaseScore,
  formatShowcaseCopyLabel,
  hasSameTypeSizeVariants,
  inferShowcaseFormByMeasurements,
} from '../src/engine/showcaseEngine';
import { evaluateAgainstTop5, upsertTop5Candidate } from '../src/engine/showcaseTop5Engine';
import {
  applyFormToggleToCategoryState,
  deriveFormsObtainedFromFilter,
} from '../src/engine/formsPokedexSyncEngine';
import {
  createInitialAppState,
  migratePersistedState,
} from '../src/services/storageService';
import { parsePogoFilter } from '../src/engine/pogoFilterEngine';
import {
  applyUnknownTokenResolutions,
  detectUnknownTokensFromParsed,
  detectUnknownTokensInConfig,
  type UnknownTokenResolution,
} from '../src/engine/unknownTokenEngine';
import {
  buildVivillonDirectoryView,
  evaluateDirectoryActivity,
} from '../src/features/vivillonFinder/vivillonFinderEngine';
import {
  getActiveBonusesForDate,
  getSpecialTradesCapForDate,
} from '../src/features/bonuses/dailyBonusEngine';
import {
  filterTutorialStepsForPlatform,
  markTutorialCompleted,
  resolveTutorialForSection,
} from '../src/features/tutorials/tutorialEngine';
import { SECTION_TUTORIALS, TUTORIAL_BY_SECTION } from '../src/features/tutorials/tutorialCatalog';
import { DEFAULT_EVENTS_CATALOG } from '../src/features/events/eventsCatalog';
import { autoMatchEventWithLists } from '../src/features/events/eventPlannerEngine';
import type { SavedShowcaseCandidate } from '../src/types/appTypes';

describe('TradeSync PG v3.1.0 Verification Suite', () => {
  it('updates legal notice to Scopely, Inc. and removes Niantic affiliation text', () => {
    expect(APP_INFO.versionName).toBe('3.5.10');
    expect(APP_INFO.versionCode).toBe(45);
    expect(APP_INFO.legalNotice).toContain('Scopely, Inc.');
    expect(APP_INFO.legalNotice).toContain('The Pokémon Company');
    expect(APP_INFO.legalNotice.toLowerCase()).not.toContain('niantic');
  });

  it('infers all 4 official Pumpkaboo & Gourgeist sizes and scores Super accurately', () => {
    expect(inferShowcaseFormByMeasurements(710, 0.28, 3.1)).toBe('small');
    expect(inferShowcaseFormByMeasurements(710, 0.40, 5.0)).toBe('average');
    expect(inferShowcaseFormByMeasurements(710, 0.52, 7.8)).toBe('large');
    expect(inferShowcaseFormByMeasurements(710, 0.82, 15.6)).toBe('super');

    expect(inferShowcaseFormByMeasurements(711, 0.68, 9.2)).toBe('small');
    expect(inferShowcaseFormByMeasurements(711, 0.90, 12.4)).toBe('average');
    expect(inferShowcaseFormByMeasurements(711, 1.12, 14.5)).toBe('large');
    expect(inferShowcaseFormByMeasurements(711, 1.75, 40.2)).toBe('super');

    // Scoring a Super Pumpkaboo (0.8m / 15kg) against Super base must NOT explode past ~1200 pts!
    const superScore = calculateShowcaseScore({
      dexId: 710,
      formId: 'super',
      heightM: 0.82,
      weightKg: 15.5,
      atk: 12,
      def: 12,
      sta: 12,
      isXxl: true,
      mode: 'species',
    });
    expect(superScore.exactPoints).toBeGreaterThan(950);
    expect(superScore.exactPoints).toBeLessThan(1250);
  });

  it('infers Lycanroc Midnight when height exceeds Midday max and flags same-type variants', () => {
    expect(hasSameTypeSizeVariants(745)).toBe(true);
    // Midday base is 0.8m * 1.75 * 1.05 = 1.47m -> 1.75m must infer midnight (1.1m base)
    expect(inferShowcaseFormByMeasurements(745, 1.75, 38.0)).toBe('midnight');
    expect(inferShowcaseFormByMeasurements(745, 0.82, 25.0)).toBeUndefined();
  });

  it('uses Minior Core Form (0.3m / 0.3kg) exclusively and handles <1kg weights accurately', () => {
    const miniorSize = getPokemonSizeData(774);
    expect(miniorSize.heightM).toBeCloseTo(0.3, 2);
    expect(miniorSize.weightKg).toBeCloseTo(0.3, 2);

    const score = calculateShowcaseScore({
      dexId: 774,
      heightM: 0.48,
      weightKg: 0.55,
      atk: 14,
      def: 13,
      sta: 15,
      isXxl: true,
      mode: 'species',
    });
    expect(score.exactPoints).toBeGreaterThan(950);
    expect(score.exactPoints).toBeLessThan(1250);
  });

  it('formats wide uncertain XXL ranges without averaging, enforces 12-char nickname limit, and tracks Top 5 per species', () => {
    expect(formatShowcaseCopyLabel({ exactPoints: 1010, minPoints: 980, maxPoints: 1040 })).toBe(
      'XXL 980-1040'
    );
    // 13-char 4-digit range strips space so it fits Pokémon GO's 12-character nickname limit
    expect(formatShowcaseCopyLabel({ exactPoints: 1093, minPoints: 1067, maxPoints: 1119 })).toBe(
      'XXL1067-1119'
    );
    expect(
      formatShowcaseCopyLabel({ exactPoints: 1093, minPoints: 1067, maxPoints: 1119 }).length
    ).toBeLessThanOrEqual(12);
    expect(formatShowcaseCopyLabel({ exactPoints: 1092, minPoints: 1087, maxPoints: 1100 })).toBe(
      'XXL 1092'
    );

    // Best Buddy showcase scores relative to species (not Wailord) and uses exact weightStdDev for Origin forms
    const tinyBuddy = calculateShowcaseScore({
      dexId: 480,
      heightM: 0.45,
      weightKg: 0.41,
      atk: 15,
      def: 15,
      sta: 15,
      isXxl: true,
      mode: 'buddy',
    });
    expect(tinyBuddy.baselineDex).toBe(480);
    expect(tinyBuddy.minPoints).toBeLessThanOrEqual(1009);
    expect(tinyBuddy.maxPoints).toBeGreaterThanOrEqual(1009);

    const originPalkia = calculateShowcaseScore({
      dexId: 484,
      formId: 'origin',
      heightM: 5.38,
      weightKg: 458.09,
      atk: 15,
      def: 15,
      sta: 14,
      isXxl: false,
      mode: 'buddy',
    });
    expect(originPalkia.minPoints).toBeLessThanOrEqual(548);
    expect(originPalkia.maxPoints).toBeGreaterThanOrEqual(548);

    let list: SavedShowcaseCandidate[] = [];
    for (const pts of [1020, 1080, 990, 1050, 1110]) {
      list = upsertTop5Candidate(list, {
        id: `p-${pts}`,
        dexId: 25,
        name: 'Pikachu',
        heightM: 0.65,
        weightKg: 9.5,
        isXxl: true,
        minPoints: pts,
        maxPoints: pts,
        savedAt: pts,
      });
    }
    expect(list).toHaveLength(5);

    const enters = evaluateAgainstTop5(list, 25, 1060);
    expect(enters.entersTop5).toBe(true);
    expect(enters.projectedRank).toBe(3);
    expect(enters.isTransferable).toBe(false);

    const transferable = evaluateAgainstTop5(list, 25, 950);
    expect(transferable.entersTop5).toBe(false);
    expect(transferable.isTransferable).toBe(true);
    expect(transferable.fifthScore).toBe(990);
  });

  it('migrates Formas strictly from Pokédex/Código on v3.1.0 and syncs bidirectionally', () => {
    // Legacy state where Pokédex says Raichu (#26) is ONLY missing //alola,
    // while legacy independent formsObtained falsely marked Alola as obtained and Kanto as missing!
    const legacyState = createInitialAppState();
    legacyState.formsSyncMigratedV310 = false;
    legacyState.myHundo.filter = parsePogoFilter('026,//alola&!4*').config;
    legacyState.myHundo.formsObtained = {
      'f-26-kanto': false,
      'f-26-alola': true,
    };
    // Existing user saved protected tags must NEVER be touched during migration!
    legacyState.settings.protectedStorageTags = ['miguel', 'regionales'];

    const migrated = migratePersistedState(legacyState);
    expect(migrated.formsSyncMigratedV310).toBe(true);
    // Pokédex wins: Kanto Raichu is obtained (true), Alolan Raichu is missing (false)!
    expect(migrated.myHundo.formsObtained?.['f-26-kanto']).toBe(true);
    expect(migrated.myHundo.formsObtained?.['f-26-alola']).toBe(false);
    // Existing saved tags preserved untouched!
    expect(migrated.settings.protectedStorageTags).toEqual(['miguel', 'regionales']);

    // New install starts completely neutral with zero hardcoded personal tags
    const freshInstall = createInitialAppState();
    expect(freshInstall.settings.protectedStorageTags).toEqual([]);

    // Bidirectional sync: marking Alolan Raichu as obtained in Formas removes #26 from Pokédex wanted list
    const afterMarkObtained = applyFormToggleToCategoryState(
      migrated.myHundo,
      'f-26-alola',
      'Raichu de Alola',
      true
    );
    expect(afterMarkObtained.filter.dexEntries.find((e) => e.dexId === 26)).toBeUndefined();
    expect(deriveFormsObtainedFromFilter(afterMarkObtained.filter)['f-26-alola']).toBe(true);

    // Marking Alolan Raichu missing again adds #26 with //alola back to Pokédex/Código
    const afterMarkMissing = applyFormToggleToCategoryState(
      afterMarkObtained,
      'f-26-alola',
      'Raichu de Alola',
      false
    );
    const readded = afterMarkMissing.filter.dexEntries.find((e) => e.dexId === 26);
    expect(readded).toBeDefined();
    expect(readded?.notes).toContain('alola');
  });

  it('enforces Vivillon Friend Finder >15d inactive badge, >30d auto-expiry, and compatibility', () => {
    const now = Date.UTC(2026, 11, 10, 12, 0, 0);
    const day = 24 * 60 * 60 * 1000;

    expect(evaluateDirectoryActivity(now - 5 * day, now)).toMatchObject({
      isInactive: false,
      isExpired: false,
    });
    expect(evaluateDirectoryActivity(now - 20 * day, now)).toMatchObject({
      isInactive: true,
      isExpired: false,
    });
    expect(evaluateDirectoryActivity(now - 35 * day, now)).toMatchObject({
      isInactive: true,
      isExpired: true,
    });

    const base = createInitialAppState();
    base.myHundo.filter = parsePogoFilter('025,133&!4*').config;
    const view = buildVivillonDirectoryView({
      entries: [
        {
          profileId: 'active-oasis',
          username: 'EntrenadorA',
          vivillonPatternId: 'sandstorm',
          friendCode: '1111 2222 3333',
          wantedHundoDexIds: [443],
          wantedShinyDexIds: [],
          offerDexIds: [25, 133],
          lastActiveAt: now - 2 * day,
        },
        {
          profileId: 'inactive-oasis',
          username: 'EntrenadorB',
          vivillonPatternId: 'sandstorm',
          friendCode: '4444 5555 6666',
          wantedHundoDexIds: [],
          wantedShinyDexIds: [],
          offerDexIds: [],
          lastActiveAt: now - 20 * day,
        },
        {
          profileId: 'expired-oasis',
          username: 'EntrenadorC',
          vivillonPatternId: 'sandstorm',
          friendCode: '7777 8888 9999',
          wantedHundoDexIds: [],
          wantedShinyDexIds: [],
          offerDexIds: [25],
          lastActiveAt: now - 35 * day,
        },
      ],
      myProfileId: 'me',
      myHundo: base.myHundo,
      myShiny: base.myShiny,
      myOffers: [{ dexId: 443 }],
      patternFilter: 'sandstorm',
      hiddenUserIds: [],
      nowMs: now,
    });

    expect(view).toHaveLength(2); // expired (>30d) removed automatically
    expect(view[0].entry.profileId).toBe('active-oasis');
    expect(view[0].isInactive).toBe(false);
    expect(view[0].offersMatchingMyWants).toBe(2);
    expect(view[0].wantsMatchingMyOffers).toBe(1);
    expect(view[1].entry.profileId).toBe('inactive-oasis');
    expect(view[1].isInactive).toBe(true);
  });

  it('computes Daily Discoveries bonuses including Friendship Friday (+2 special trades)', () => {
    // 2026-12-11 is a Friday
    const friday = new Date(2026, 11, 11, 12, 0, 0);
    expect(getSpecialTradesCapForDate(friday)).toBe(3);
    const fridayBonuses = getActiveBonusesForDate(friday);
    expect(fridayBonuses[0].title).toContain('Viernes de Amistad');

    // 2026-12-08 is a Tuesday (Showcase Tuesdays)
    const tuesday = new Date(2026, 11, 8, 12, 0, 0);
    expect(getSpecialTradesCapForDate(tuesday)).toBe(1);
    expect(getActiveBonusesForDate(tuesday)[0].title).toContain('Exhibiciones');
  });

  it('resolves contextual tutorials on 1st visit and shows ONLY delta steps on version updates', () => {
    const homeTut = TUTORIAL_BY_SECTION.get('home')!;
    expect(homeTut).toBeDefined();
    expect(SECTION_TUTORIALS.length).toBeGreaterThanOrEqual(8);

    // 1st visit -> full tutorial
    const firstVisit = resolveTutorialForSection('home', {});
    expect(firstVisit?.mode).toBe('full');
    expect(firstVisit?.steps.length).toBe(filterTutorialStepsForPlatform(homeTut.steps).length);

    // Completed current version -> nothing shown
    const completed = markTutorialCompleted({}, homeTut);
    expect(resolveTutorialForSection('home', completed)).toBeNull();

    // Older completed version missing a newly added step -> mini delta notice with ONLY unseen step
    const oldProgress = {
      home: {
        completedVersion: '3.0.7',
        seenStepIds: [homeTut.steps[0].id],
        updatedAt: Date.now() - 10000,
      },
    };
    const delta = resolveTutorialForSection('home', oldProgress);
    expect(delta?.mode).toBe('delta');
    expect(delta?.steps.length).toBeGreaterThan(0);
  });

  it('ships official Alola Tour 2027, clean awaitingOfficialInfo events, and Shundo targets', () => {
    const alola = DEFAULT_EVENTS_CATALOG.find((e) => e.id === 'go-tour-alola-2027');
    expect(alola).toBeDefined();
    expect(alola?.dateRange).toContain('27–28 feb 2027');
    expect(alola?.bonuses?.free.length).toBeGreaterThan(0);
    expect(alola?.bonuses?.ticket.length).toBeGreaterThan(0);

    const goFest = DEFAULT_EVENTS_CATALOG.find((e) => e.category === 'gofest');
    const wildArea = DEFAULT_EVENTS_CATALOG.find((e) => e.category === 'wildarea');
    expect(goFest?.awaitingOfficialInfo).toBe(true);
    expect(wildArea?.awaitingOfficialInfo).toBe(true);

    // Preserves manual Shundo target even when already owning 100% and Shiny
    const base = createInitialAppState();
    const matched = autoMatchEventWithLists(alola!, base.myHundo, base.myShiny, {
      772: { dexId: 772, interest: 'priority', tags: ['Shundo'] },
    });
    expect(matched[772].interest).toBe('priority');
    expect(matched[772].tags).toContain('Shundo');
  });

  it('expands positive regions (alola, hisui) and resolves exact + partial negated Pokémon (!rock, !whis, !tsareena)', () => {
    const raw =
      '026,alola,hisui&!4*&!variocolor&!minior&!tsareena&!rock&!whis&!miguel&!regionales';
    const parsed = parsePogoFilter(raw);
    const items = detectUnknownTokensFromParsed(parsed);

    const alolaItem = items.find((i) => i.rawToken.toLowerCase() === 'alola');
    const hisuiItem = items.find((i) => i.rawToken.toLowerCase() === 'hisui');
    const miniorItem = items.find((i) => i.displayToken === '!minior');
    const tsareenaItem = items.find((i) => i.displayToken === '!tsareena');
    const rockItem = items.find((i) => i.displayToken === '!rock');
    const whisItem = items.find((i) => i.displayToken === '!whis');

    expect(alolaItem?.suggestions[0]?.kind).toBe('expand_region');
    expect(hisuiItem?.suggestions[0]?.kind).toBe('expand_region');
    expect(miniorItem?.source).toBe('negated_pokemon');
    expect(tsareenaItem?.source).toBe('negated_pokemon');
    expect(rockItem?.source).toBe('negated_pokemon_partial');
    expect(rockItem?.suggestions.some((s) => s.dexIds?.includes(744))).toBe(true); // Rockruff
    expect(whisItem?.source).toBe('negated_pokemon_partial');
    expect(whisItem?.suggestions.some((s) => s.dexIds?.includes(340))).toBe(true); // Whiscash

    // Personal tags like !miguel and !regionales must NEVER be flagged as Pokémon!
    expect(items.some((i) => i.displayToken === '!miguel')).toBe(false);
    expect(items.some((i) => i.displayToken === '!regionales')).toBe(false);

    // Apply resolutions: expand Alola & Hisui, mark Minior/Tsareena/Rockruff/Whiscash obtained
    const resolutions: Record<string, UnknownTokenResolution> = {
      [alolaItem!.key]: { action: 'convert_to_dex', dexIds: alolaItem!.suggestions[0].dexIds! },
      [hisuiItem!.key]: { action: 'convert_to_dex', dexIds: hisuiItem!.suggestions[0].dexIds! },
      [miniorItem!.key]: { action: 'mark_obtained', dexIds: [774] },
      [tsareenaItem!.key]: { action: 'mark_obtained', dexIds: [763] },
      [rockItem!.key]: { action: 'mark_obtained', dexIds: [744] },
      [whisItem!.key]: { action: 'mark_obtained', dexIds: [340] },
    };

    const { config: adapted } = applyUnknownTokenResolutions(parsed.config, items, resolutions);
    const dexSet = new Set(adapted.dexEntries.map((e) => e.dexId));

    // Alola (#722 Rowlet) & Hisui (#899 Wyrdeer) are now individual Pokédex entries
    expect(dexSet.has(26)).toBe(true);
    expect(dexSet.has(722)).toBe(true);
    expect(dexSet.has(899)).toBe(true);
    // Excluded Pokémon are marked as obtained (removed from missing dexEntries)
    expect(dexSet.has(774)).toBe(false); // Minior
    expect(dexSet.has(763)).toBe(false); // Tsareena
    expect(dexSet.has(744)).toBe(false); // Rockruff
    expect(dexSet.has(340)).toBe(false); // Whiscash
    // Region tokens & negated Pokémon tags are cleanly stripped from the code
    expect(adapted.namedEntries).toHaveLength(0);
    expect(adapted.customTags).toEqual(['miguel', 'regionales']);
    // Re-checking produces zero remaining unknown tokens
    expect(detectUnknownTokensInConfig(adapted)).toHaveLength(0);

    // Existing Shiny list check (includeRegionAndNegatedPokemon: false) ignores negated Pokémon tags
    const shinyCheck = detectUnknownTokensInConfig(parsed.config, [], {
      includeRegionAndNegatedPokemon: false,
    });
    expect(shinyCheck.some((i) => i.displayToken === '!rock')).toBe(false);
    expect(shinyCheck.some((i) => i.displayToken === '!tsareena')).toBe(false);
  });

  it('supports v3.1.1/v3.1.2 multi-select Vivillon, per-letter Unown, 5-icon bottom bar, Lujo/Honor themes, honest presence, and full tutorials', () => {
    const base = createInitialAppState();
    expect(base.settings.themeMode).toBe('dark');
    expect(APP_THEME_MODES.dark.label).toBe('Lujo');
    expect(APP_THEME_MODES.light.label).toBe('Honor');
    expect(base.settings.homeStatCards).toEqual(['hundo', 'shiny']);
    expect(base.settings.pinnedShortcuts).toEqual(['iv', 'xxl']);
    expect(base.myNundos).toEqual([]);
    expect(base.playedEvents).toEqual([]);

    // Honest friend presence: only online when active heartbeat arrived within 2 minutes
    const nowPresence = Date.UTC(2026, 11, 11, 15, 0, 0);
    expect(getFriendPresenceInfo({ lastOnlineAt: nowPresence - 30_000, updatedAt: nowPresence - 30_000 }, nowPresence).isOnline).toBe(true);
    expect(getFriendPresenceInfo({ lastOnlineAt: nowPresence - 10 * 60_000, updatedAt: nowPresence - 10 * 60_000 }, nowPresence).isOnline).toBe(false);
    expect(getFriendPresenceInfo({ updatedAt: nowPresence - 3 * 3600_000 }, nowPresence).label).toContain('3 h');

    // Multi-select Vivillon pattern filter
    const now = Date.UTC(2026, 11, 10, 12, 0, 0);
    const multiView = buildVivillonDirectoryView({
      entries: [
        {
          profileId: 'u1',
          username: 'PolarUser',
          vivillonPatternId: 'polar',
          friendCode: '111122223333',
          wantedHundoDexIds: [],
          wantedShinyDexIds: [],
          offerDexIds: [],
          lastActiveAt: now,
        },
        {
          profileId: 'u2',
          username: 'MarineUser',
          vivillonPatternId: 'marine',
          friendCode: '444455556666',
          wantedHundoDexIds: [],
          wantedShinyDexIds: [],
          offerDexIds: [],
          lastActiveAt: now,
        },
        {
          profileId: 'u3',
          username: 'GardenUser',
          vivillonPatternId: 'garden',
          friendCode: '777788889999',
          wantedHundoDexIds: [],
          wantedShinyDexIds: [],
          offerDexIds: [],
          lastActiveAt: now,
        },
      ],
      myProfileId: 'me',
      myHundo: base.myHundo,
      myShiny: base.myShiny,
      myOffers: [],
      patternFilter: ['polar', 'marine'],
      hiddenUserIds: [],
      nowMs: now,
    });
    expect(multiView.map((v) => v.entry.profileId).sort()).toEqual(['u1', 'u2']);

    // Alola Tour Unown A-L-M-N-O-S-U individual letter cross-match against user's Unown obtained map
    const alola = DEFAULT_EVENTS_CATALOG.find((e) => e.id === 'go-tour-alola-2027')!;
    base.myHundo.unownObtained = { A: true, L: false };
    base.myShiny.unownObtained = { A: true, L: false };
    const matched = autoMatchEventWithLists(alola, base.myHundo, base.myShiny, {});
    expect(matched['201-A'].interest).toBe('skip'); // already have Unown A in 100% and Shiny
    expect(matched['201-L'].interest).toBe('interested'); // missing Unown L defaults to Interesa
    expect(matched['201-L'].tags).toContain('100%');
    expect(matched['201-L'].tags).toContain('Shiny');
    expect(matched['201-U'].interest).toBe('interested');

    // Full tutorial coverage across ALL tabs & utility modals
    expect(SECTION_TUTORIALS.length).toBeGreaterThanOrEqual(24);
    for (const id of [
      'home', 'dex_hub', 'pokedex', 'forms', 'vivillon', 'unown', 'costumes',
      'shundos', 'nundos', 'bag_cleaner', 'tags', 'eval_hub', 'scanner',
      'showcase', 'pvp', 'raids', 'trades', 'vivillon_finder', 'events_hub',
      'events', 'competition', 'box_value', 'profile', 'rooms', 'settings',
    ]) {
      expect(TUTORIAL_BY_SECTION.get(id)).toBeDefined();
    }
  });
});
