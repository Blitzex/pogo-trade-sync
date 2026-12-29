import { describe, expect, it } from 'vitest';
import { getPvpMetaRank, classifyPvpMetaTier } from '../src/data/pvpMetaRankings';
import {
  evaluateMultiLeaguePvpViability,
  formatPvpPokemonNickname,
} from '../src/features/pvp/pvpRankEngine';
import {
  calculateDistanceKm,
  evaluateFriendSightings,
  parseCoordinatesAndSpecies,
} from '../src/features/radar/sightingsEngine';
import {
  FRIENDSHIP_TIERS,
  advanceEntryAfterLevelUp,
  attachPostcardVivillonToFriend,
  computeLuckyEggSummary,
  findFriendsToVerifyVivillonDispute,
  formatInactivityDuration,
  formatLastUpdatedFreshness,
  groupFriendshipsByTier,
  isRemoteTradeAvailable,
  mergeOcrDuplicateFriendships,
  parseFriendshipOcrText,
  parseVivillonDisputeMessage,
  resolveEffectiveFriendshipVivillon,
  resolveKnownFriendshipForFriend,
  upsertFriendshipEntry,
  upsertFriendshipEntryWithStatus,
} from '../src/features/friendship/friendshipXpEngine';
import {
  FRIENDSHIP_LABELS,
  computeRoomTradeMatches,
} from '../src/features/tradeMatch/TradeMatchEngine';
import {
  autoMatchEventWithLists,
  groupEventsForPlanner,
  isEventEntryShinyPossible,
  isEventEntryWantedInCategory,
} from '../src/features/events/eventPlannerEngine';
import { translateCostumeName, translateFormVariantLabel } from '../src/i18n/dynamicTranslator';
import { ES_STRINGS } from '../src/i18n/es';
import {
  applyLiveAvailabilityPatch,
  getCostumeUnavailableReason,
  getSpeciesUnavailableReason,
  resetLiveAvailabilityPatchForTests,
} from '../src/data/availabilityCatalog';
import { DEFAULT_COSTUMES } from '../src/data/costumes';
import { FORM_GROUPS_BY_DEX } from '../src/data/pokemonForms';
import {
  resolveVivillonFromPostcardText,
  saveLearnedPostcardOverride,
} from '../src/features/friendship/postcardVivillonEngine';
import { parsePogoFilter } from '../src/engine/pogoFilterEngine';
import { getLocalizedRegionName, getLocalizedSpeciesName } from '../src/data/pokedex';
import { getVivillonLocalizedName, getVivillonLocalizedTag, VIVILLON_PATTERNS } from '../src/data/vivillon';
import { buildBagCleanerQuery, DEFAULT_BAG_CLEANER_OPTIONS } from '../src/features/bagCleaner/bagCleanerEngine';
import { getActiveBonusesForDate } from '../src/features/bonuses/dailyBonusEngine';
import {
  SECTION_TUTORIALS,
  getLocalizedSectionTutorial,
} from '../src/features/tutorials/tutorialCatalog';
import { tr } from '../src/i18n/es';
import type { CategoryState, FriendshipTrackerEntry } from '../src/types/appTypes';

function makeCategory(wantedDexIds: number[]): CategoryState {
  const base = parsePogoFilter('').config;
  return {
    filter: {
      ...base,
      dexEntries: wantedDexIds.map((dexId) => ({ dexId, notes: [] })),
    },
    costumeStatuses: {},
    customCostumes: [],
    updatedAt: Date.now(),
  };
}

describe('v3.5.8 Smart PvP Viability, Nicknames, Sightings Radar & Friendships XP/Postcard OCR', () => {
  it('identifies best league and PvPoke global meta rank across Great, Ultra & Master', () => {
    // Azumarill 0/15/15 -> Great League recommended
    const azu = evaluateMultiLeaguePvpViability({
      dexId: 184,
      atkIv: 0,
      defIv: 15,
      staIv: 15,
    });
    expect(azu.recommendedLeague).toBe('great');
    expect(azu.leagues.great?.bestMember.spread.rank).toBe(1);
    expect(azu.leagues.great?.metaRank?.rank).toBeGreaterThan(0);
    expect(classifyPvpMetaTier(getPvpMetaRank(184, 'great')?.rank)).toBe('strong');

    // Origin Palkia 15/15/15 -> Master League recommended (PvPoke #1)
    const palkia = evaluateMultiLeaguePvpViability({
      dexId: 484,
      formId: 'origin',
      atkIv: 15,
      defIv: 15,
      staIv: 15,
    });
    expect(palkia.recommendedLeague).toBe('master');
    expect(palkia.leagues.master?.metaRank?.rank).toBe(1);
    expect(palkia.leagues.master?.bestMember.spread.rank).toBe(1);
  });

  it('formats <=12-char Pokémon GO PvP nicknames across all rank digits and leagues', () => {
    expect(formatPvpPokemonNickname('ultra', 1)).toBe('PvP #1 Ultra');
    expect(formatPvpPokemonNickname('great', 1)).toBe('PvP #1 Super');
    expect(formatPvpPokemonNickname('master', 1)).toBe('PvP #1 Mast');
    expect(formatPvpPokemonNickname('great', 12)).toBe('PvP #12 Sup');
    expect(formatPvpPokemonNickname('ultra', 123)).toBe('PvP #123 Ult');
    expect(formatPvpPokemonNickname('master', 1234)).toBe('PvP#1234 Mst');
    for (const lg of ['little', 'great', 'ultra', 'master'] as const) {
      for (const r of [1, 9, 10, 99, 100, 999, 1000, 4096]) {
        expect(formatPvpPokemonNickname(lg, r, false).length).toBeLessThanOrEqual(12);
        expect(formatPvpPokemonNickname(lg, r, true).length).toBeLessThanOrEqual(12);
      }
    }
  });

  it('parses pasted coordinates + species and filters friend sightings by missing list & radius', () => {
    const parsed = parseCoordinatesAndSpecies('Gible 100% 40.416800, -3.703800');
    expect(parsed.dexId).toBe(443);
    expect(parsed.lat).toBeCloseTo(40.4168, 4);
    expect(parsed.lng).toBeCloseTo(-3.7038, 4);
    expect(parsed.suggestedKind).toBe('hundo');

    const dist = calculateDistanceKm(40.4168, -3.7038, 40.4268, -3.7038);
    expect(dist).toBeGreaterThan(1.0);
    expect(dist).toBeLessThan(1.2);

    const now = Date.now();
    const res = evaluateFriendSightings({
      sightings: [
        {
          id: 's1',
          reporterNormalized: 'friend1',
          reporterUsername: 'Friend1',
          kind: 'hundo',
          dexId: 443,
          pokemonName: 'Gible',
          lat: 40.42,
          lng: -3.7038,
          createdAt: now - 60_000,
          expiresAt: now + 20 * 60_000,
        },
        {
          id: 's2',
          reporterNormalized: 'friend1',
          reporterUsername: 'Friend1',
          kind: 'hundo',
          dexId: 443,
          pokemonName: 'Gible',
          lat: 41.3851,
          lng: 2.1734, // far away (~500 km)
          createdAt: now - 60_000,
          expiresAt: now + 20 * 60_000,
        },
      ],
      myHundo: makeCategory([443]),
      myShiny: makeCategory([]),
      radarSettings: {
        homeLat: 40.4168,
        homeLng: -3.7038,
        radiusKm: 5,
        includeShinyWanted: false,
        notifyMatches: true,
      },
      myNormalizedUsername: 'tester',
      nowMs: now,
    });
    expect(res.matched.length).toBe(1);
    expect(res.matched[0].sighting.id).toBe('s1');
  });

  it('parses all 2026 Spanish friendship OCR screens including Amistad Inquebrantable & 90-pt repeat + Lucky Egg XP', () => {
    const ultra = parseFriendshipOcrText(
      '17:12\nTrainerUltra\nUltraamistad\n¡Consigue 1 punto de amistad más jugando en compañía para alcanzar una Ultraamistad!'
    );
    expect(ultra).toEqual({
      trainerName: 'TrainerUltra',
      targetTier: 'ultra',
      pointsRemaining: 1,
      isLuckyFriend: false,
    });

    const foreverLucky = parseFriendshipOcrText(
      'TrainerLucky\namistad con suerte\n¡Consigue 2 puntos de amistad más jugando en compañía para alcanzar una Amistad Inquebrantable!\n¡Tu próximo intercambio con esta persona será con suerte!'
    );
    expect(foreverLucky).toEqual({
      trainerName: 'TrainerLucky',
      targetTier: 'forever',
      pointsRemaining: 2,
      isLuckyFriend: true,
    });

    const repeatBonus = parseFriendshipOcrText(
      'TrainerMax\nAmistad Inquebrantable\nJugad juntos para ganar 1 punto de amistad más y obtener bonus adicionales.'
    );
    expect(repeatBonus).toEqual({
      trainerName: 'TrainerMax',
      targetTier: 'forever_repeat',
      pointsRemaining: 1,
      isLuckyFriend: false,
    });

    // Tolerates noisy ML Kit digit confusions (l/I -> 1, punt0s) from animated Lucky bokeh
    const noisyLucky = parseFriendshipOcrText(
      'NoisyFriend\namistad con suerte\n¡Consigue l punt0 de amistad más jugando en compañía para alcanzar una Gran Amistad!'
    );
    expect(noisyLucky).toEqual({
      trainerName: 'NoisyFriend',
      targetTier: 'great',
      pointsRemaining: 1,
      isLuckyFriend: true,
    });

    // Never mistakes wrapped "Igual!" from "Amistad sin\nIgual!" for the trainer nickname
    const wrappedBest = parseFriendshipOcrText(
      '17:12\nTrainerBest93\n¡Consigue 1 punto de amistad más jugando\nen compañía para alcanzar una Amistad sin\nIgual!\nBONUS'
    );
    expect(wrappedBest).toEqual({
      trainerName: 'TrainerBest93',
      targetTier: 'best',
      pointsRemaining: 1,
      isLuckyFriend: false,
    });

    const entries: FriendshipTrackerEntry[] = [
      {
        id: 'trainerultra',
        trainerName: 'TrainerUltra',
        targetTier: 'ultra',
        pointsRemaining: 1,
        isLuckyFriend: false,
        updatedAt: Date.now(),
        source: 'ocr_screenshot',
      },
      {
        id: 'trainermax',
        trainerName: 'TrainerMax',
        targetTier: 'forever_repeat',
        pointsRemaining: 1,
        isLuckyFriend: false,
        updatedAt: Date.now() - 4 * 86_400_000,
        source: 'ocr_screenshot',
      },
    ];
    const summary = computeLuckyEggSummary(entries);
    expect(summary.readyCount).toBe(2);
    expect(summary.readyBaseXp).toBe(200_000); // 50k + 150k repeat!
    expect(summary.readyLuckyEggXp).toBe(400_000);
    expect(formatLastUpdatedFreshness(entries[1].updatedAt, Date.now(), false).staleLevel).toBe('stale');

    const advanced = advanceEntryAfterLevelUp(entries[0]);
    expect(advanced.targetTier).toBe('best');
    expect(advanced.pointsRemaining).toBe(60);

    // Remote Trade is ONLY unlocked after reaching Level 5 for the first time (hearts -> 90-pt bar)
    expect(FRIENDSHIP_TIERS.forever.unlocksRemoteTrade).toBeFalsy();
    expect(FRIENDSHIP_TIERS.forever_repeat.unlocksRemoteTrade).toBe(true);
    expect(isRemoteTradeAvailable(entries[0])).toBe(false);
    expect(isRemoteTradeAvailable(entries[1])).toBe(true);

    // Marking remote as used is preserved on OCR re-scan, and resets to true on next 90-pt level-up
    const withRemoteUsed = upsertFriendshipEntry(entries, {
      ...entries[1],
      remoteTradeAvailable: false,
    });
    const afterRescan = upsertFriendshipEntry(withRemoteUsed, {
      trainerName: 'TrainerMax',
      targetTier: 'forever_repeat',
      pointsRemaining: 10,
      isLuckyFriend: true,
      updatedAt: Date.now(),
      source: 'ocr_screenshot',
    });
    const maxEntry = afterRescan.find((e) => e.id === 'trainermax')!;
    expect(isRemoteTradeAvailable(maxEntry)).toBe(false);
    expect(maxEntry.isLuckyFriend).toBe(true);
    expect(isRemoteTradeAvailable(advanceEntryAfterLevelUp(maxEntry))).toBe(true);

    // Grouping by friendship level orders highest tier first (forever_repeat -> ultra)
    const grouped = groupFriendshipsByTier(afterRescan);
    expect(grouped.map((g) => g.tier)).toEqual(['forever_repeat', 'ultra']);

    // Stagnation detection (>= 1 week without progress on tier/points)
    const day0 = 1_700_000_000_000;
    const day5 = day0 + 5 * 86_400_000;
    const day10 = day0 + 10 * 86_400_000;
    const day11 = day0 + 11 * 86_400_000;
    const initScan = upsertFriendshipEntryWithStatus([], {
      trainerName: 'SlowFriend',
      targetTier: 'ultra',
      pointsRemaining: 14,
      isLuckyFriend: false,
      updatedAt: day0,
      source: 'ocr_screenshot',
    });
    expect(initScan.stagnantDays).toBe(0);
    // Re-scan after 5 days (< 1 week): no alert yet
    const scanDay5 = upsertFriendshipEntryWithStatus(initScan.entries, {
      trainerName: 'SlowFriend',
      targetTier: 'ultra',
      pointsRemaining: 14,
      isLuckyFriend: false,
      updatedAt: day5,
      source: 'ocr_screenshot',
    });
    expect(scanDay5.stagnantDays).toBe(0);
    // Re-scan after 10 days (>= 1 week, still stuck at 14 pts): triggers alert!
    const scanDay10 = upsertFriendshipEntryWithStatus(scanDay5.entries, {
      trainerName: 'SlowFriend',
      targetTier: 'ultra',
      pointsRemaining: 14,
      isLuckyFriend: false,
      updatedAt: day10,
      source: 'ocr_screenshot',
    });
    expect(scanDay10.stagnantDays).toBe(10);
    expect(scanDay10.entry.stagnantConfirmedSince).toBe(day0);
    expect(formatInactivityDuration(day0, day10, false)).toBe('10 días');
    // Progressing 1 point clears stagnation immediately
    const scanDay11 = upsertFriendshipEntryWithStatus(scanDay10.entries, {
      trainerName: 'SlowFriend',
      targetTier: 'ultra',
      pointsRemaining: 13,
      isLuckyFriend: false,
      updatedAt: day11,
      source: 'ocr_screenshot',
    });
    expect(scanDay11.stagnantDays).toBe(0);
    expect(scanDay11.entry.stagnantConfirmedSince).toBeUndefined();

    // Known friendship level resolution for Trades (forever = 4★ best, forever_repeat = 5★ forever)
    expect(FRIENDSHIP_LABELS.forever).toContain('Inquebrantable');
    expect(
      resolveKnownFriendshipForFriend(
        [
          {
            id: 'friend4',
            trainerName: 'Friend4',
            targetTier: 'forever',
            pointsRemaining: 20,
            isLuckyFriend: false,
            updatedAt: day0,
            source: 'ocr_screenshot',
          },
          {
            id: 'friend5',
            trainerName: 'Friend5',
            targetTier: 'forever_repeat',
            pointsRemaining: 40,
            isLuckyFriend: true,
            updatedAt: day0,
            source: 'ocr_screenshot',
          },
        ],
        'Friend4'
      )?.level
    ).toBe('best');
    expect(
      resolveKnownFriendshipForFriend(afterRescan, 'TrainerMax')?.level
    ).toBe('forever');
    const autoMatches = computeRoomTradeMatches({
      myHundo: makeCategory([150]),
      myShiny: makeCategory([]),
      myOffers: [],
      remoteMembers: {
        f1: {
          profile: { id: 'f1', username: 'TrainerMax', city: '', team: 'valor', createdAt: 1 },
          hundo: makeCategory([]),
          shiny: makeCategory([]),
          offers: [{ dexId: 150, shiny: false }],
          updatedAt: day0,
          version: 1,
        },
      },
      friendship: 'good',
      friendshipByFriendId: { f1: 'forever' },
    });
    expect(autoMatches[0].effectiveFriendship).toBe('forever');
    expect(autoMatches[0].friendshipAutoDetected).toBe(true);
    expect(autoMatches[0].theyCanGiveMe[0].stardustUnregistered).toBe(40_000);

    // Form-aware event cross-matching: 483,//origen does NOT match normal Dialga, DOES match Origin Forme Dialga
    const onlyOriginDialga: CategoryState = {
      ...makeCategory([]),
      filter: {
        ...parsePogoFilter('483,//origen').config,
      },
    };
    expect(isEventEntryWantedInCategory(onlyOriginDialga, 483, '')).toBe(false);
    expect(isEventEntryWantedInCategory(onlyOriginDialga, 483, 'Dialga')).toBe(false);
    expect(isEventEntryWantedInCategory(onlyOriginDialga, 483, 'Dialga (Forma Origen)')).toBe(true);

    const dialgaTestEvent = {
      id: 'test-dialga',
      name: 'Incursiones 5★',
      dateRange: 'Hoy',
      category: 'raidday' as const,
      isTemporaryEvent: true,
      sections: [
        {
          id: 'raids',
          title: 'Incursiones destacadas',
          dexIds: [483],
          customEntries: [
            {
              markKey: '483-origen',
              dexId: 483,
              displayName: 'Dialga (Forma Origen)',
            },
          ],
        },
      ],
    };
    const matchedMarks = autoMatchEventWithLists(dialgaTestEvent, onlyOriginDialga, makeCategory([]));
    expect(matchedMarks['483'].interest).toBe('skip');
    expect(matchedMarks['483-origen'].interest).toBe('interested');

    // Seasonal missions bundle into Rotación activa
    const bundled = groupEventsForPlanner([
      dialgaTestEvent,
      {
        id: 'live-seasonal-field-research',
        name: 'Misiones de temporada',
        dateRange: 'En curso',
        category: 'weekly',
        isTemporaryEvent: true,
        sections: [{ id: 's', title: 'Misiones', dexIds: [] }],
      },
    ]);
    expect(bundled.some((e) => e.id === 'active-rotations-bundle' && e.name.includes('Misiones'))).toBe(true);

    // Magearna #801 forms & Pikachu GO Fest 2022 Shaymin Scarf costume present
    const magearnaForms = FORM_GROUPS_BY_DEX.get(801);
    expect(magearnaForms?.variants.map((v) => v.id)).toEqual(['f-801-normal', 'f-801-vetusto']);
    expect(DEFAULT_COSTUMES.some((c) => c.id === 'c-25-gofest-2022-scarf')).toBe(true);

    // Unreleased & shiny-locked visual availability catalog (purely visual, never blocks filter edits)
    resetLiveAvailabilityPatchForTests();
    expect(getSpeciesUnavailableReason(984, 'hundo')).toBe('unreleased');
    expect(getSpeciesUnavailableReason(984, 'shiny')).toBe('unreleased');
    expect(getSpeciesUnavailableReason(801, 'hundo')).toBe('unreleased');
    expect(getSpeciesUnavailableReason(778, 'hundo')).toBeNull();
    expect(getSpeciesUnavailableReason(778, 'shiny')).toBe('shiny_locked');
    expect(getSpeciesUnavailableReason(807, 'hundo')).toBeNull();
    expect(getSpeciesUnavailableReason(807, 'shiny')).toBe('shiny_locked');
    expect(getSpeciesUnavailableReason(848, 'hundo')).toBeNull();
    expect(getSpeciesUnavailableReason(848, 'shiny')).toBeNull();
    expect(getSpeciesUnavailableReason(866, 'shiny')).toBeNull();
    expect(getSpeciesUnavailableReason(901, 'shiny')).toBeNull();
    expect(getSpeciesUnavailableReason(718, 'hundo')).toBeNull();
    expect(getSpeciesUnavailableReason(718, 'shiny')).toBe('shiny_locked');

    const armoredMewtwo = DEFAULT_COSTUMES.find((c) => c.id === 'c-150-a')!;
    const clonePikachu = DEFAULT_COSTUMES.find((c) => c.id === 'c-25-copy-2019')!;
    expect(getCostumeUnavailableReason(armoredMewtwo, 'hundo')).toBeNull();
    expect(getCostumeUnavailableReason(armoredMewtwo, 'shiny')).toBe('shiny_locked');
    expect(getCostumeUnavailableReason(clonePikachu, 'hundo')).toBeNull();
    expect(getCostumeUnavailableReason(clonePikachu, 'shiny')).toBe('shiny_locked');

    // Live patch automatically unlocks newly released species & shinies
    const baseReleased = Array.from({ length: 500 }, (_, i) => i + 1);
    applyLiveAvailabilityPatch({
      releasedDexIds: [...baseReleased, 984],
      shinyReleasedDexIds: [...baseReleased, 984],
    });
    expect(getSpeciesUnavailableReason(984, 'hundo')).toBeNull();
    expect(getSpeciesUnavailableReason(984, 'shiny')).toBeNull();
    resetLiveAvailabilityPatchForTests();

    // Vivillon dispute parser + friend verification suggestions (exact location > same region > same pattern)
    const friendsWithLocs = attachPostcardVivillonToFriend(
      attachPostcardVivillonToFriend(
        attachPostcardVivillonToFriend(
          [],
          'FriendExact',
          'marine',
          day0,
          'Fuengirola, Andalucía, España'
        ),
        'FriendRegion',
        'marine',
        day0,
        'Sevilla, Andalucía, España'
      ),
      'FriendPattern',
      'continental',
      day0,
      'Berlín, Alemania'
    );
    const parsedDispute = parseVivillonDisputeMessage(
      'Disputa Vivillon para "fuengirola, andalucia, espana": guardado por defecto = marine (votos: 2) · propuesto por @OtherUser = continental'
    );
    expect(parsedDispute?.locationKey).toBe('fuengirola, andalucia, espana');
    expect(parsedDispute?.currentPatternId).toBe('marine');
    expect(parsedDispute?.proposedPatternId).toBe('continental');
    const verifySuggestions = findFriendsToVerifyVivillonDispute(parsedDispute!, friendsWithLocs);
    expect(verifySuggestions.map((s) => [s.trainerName, s.matchKind])).toEqual([
      ['FriendExact', 'exact_location'],
      ['FriendRegion', 'same_region'],
      ['FriendPattern', 'same_pattern'],
    ]);

    // Postcard-before-hearts flow: MUST mark friendshipLevelPending and NOT fake Buena Amistad · 1 pt
    const postcardOnlyList = attachPostcardVivillonToFriend(
      [],
      'TrainerPending',
      'marine',
      day0,
      'Málaga, Andalucía, España'
    );
    expect(postcardOnlyList[0].friendshipLevelPending).toBe(true);
    expect(computeLuckyEggSummary(postcardOnlyList).totalCount).toBe(0);
    expect(groupFriendshipsByTier(postcardOnlyList)).toHaveLength(0);
    expect(resolveKnownFriendshipForFriend(postcardOnlyList, 'TrainerPending')).toBeNull();

    // Scanning hearts afterwards clears pending and preserves Vivillon + location
    const upgraded = upsertFriendshipEntryWithStatus(postcardOnlyList, {
      trainerName: 'TrainerPending',
      targetTier: 'ultra',
      pointsRemaining: 14,
      isLuckyFriend: false,
      updatedAt: day0 + 60_000,
      source: 'ocr_overlay',
    });
    expect(upgraded.entry.friendshipLevelPending).toBeUndefined();
    expect(upgraded.entry.targetTier).toBe('ultra');
    expect(upgraded.entry.pointsRemaining).toBe(14);
    expect(upgraded.entry.vivillonPatternId).toBe('marine');
    expect(upgraded.entry.vivillonLocations).toEqual(['Málaga, Andalucía, España']);
    expect(upgraded.stagnantDays).toBe(0);

    // BONUS cross-check: wrapped "Amistad sin\nIgual!" + "+4 Balls" and "INTERCAMBIO REMOTO"
    const bonusCrossCheck = parseFriendshipOcrText(
      'TrainerBonus\n¡Consigue 45 puntos de amistad más jugando!\nBONUS\nINTERCAMBIO REMOTO\n+4 Balls'
    );
    expect(bonusCrossCheck?.targetTier).toBe('forever');
    expect(bonusCrossCheck?.pointsRemaining).toBe(45);
    expect(bonusCrossCheck?.trainerName).toBe('TrainerBonus');

    // Aomori maps to Tundra, and region/prefecture learned overrides match any city inside that region
    const aomoriMatch = resolveVivillonFromPostcardText('Saludos desde\nHirosaki, Aomori, Japón');
    expect(aomoriMatch?.primary.id).toBe('tundra');
    saveLearnedPostcardOverride('Aomori, Japón', 'tundra');
    const aomoriCityMatch = resolveVivillonFromPostcardText('Saludos desde\nHachinohe, Aomori, Japón');
    expect(aomoriCityMatch?.primary.id).toBe('tundra');
    expect(aomoriCityMatch?.learnedFromCorrection).toBe(true);

    // OCR lookalike fuzzy merge: postcard "CaricasO0" merges into existing heart entry "Caricas00" (no duplicate!)
    const withHeart = upsertFriendshipEntryWithStatus([], {
      trainerName: 'Caricas00',
      targetTier: 'best',
      pointsRemaining: 12,
      isLuckyFriend: false,
      updatedAt: day0,
      source: 'ocr_overlay',
    }).entries;
    const mergedPostcard = attachPostcardVivillonToFriend(
      withHeart,
      'CaricasO0',
      'savanna',
      day0 + 5_000,
      'Rio de Janeiro, Brasil'
    );
    expect(mergedPostcard).toHaveLength(1);
    expect(mergedPostcard[0].trainerName).toBe('Caricas00');
    expect(mergedPostcard[0].targetTier).toBe('best');
    expect(mergedPostcard[0].vivillonPatternId).toBe('savanna');
    expect(mergedPostcard[0].friendshipLevelPending).toBeUndefined();
  });

  it('resolves postcard Vivillon exact vs border possibilities, learns corrections, and respects linked profile precedence', () => {
    const spain = resolveVivillonFromPostcardText(
      'Saludos desde\nMercado Municipal\nFuengirola, Andalucía,\nEspaña\nSenderOne'
    );
    expect(spain?.primary.id).toBe('marine');
    expect(spain?.confidence).toBe('exact');
    expect(spain?.senderName).toBe('SenderOne');

    const bavaria = resolveVivillonFromPostcardText(
      'Saludos desde\nFlurnamen\nBrand, Bayern, Alemania\nSenderTwo'
    );
    expect(bavaria?.primary.id).toBe('continental');
    expect(bavaria?.confidence).toBe('possible');
    expect(bavaria?.alternatives.some((a) => a.id === 'meadow')).toBe(true);

    // Block-order-independent sender matching against known tracked friends (even if ML Kit reorders blocks)
    const reordered = resolveVivillonFromPostcardText(
      'KnownFriend99\nFuengirola, Andalucía,\nEspaña\nABRIR',
      ['KnownFriend99', 'OtherTrainer']
    );
    expect(reordered?.primary.id).toBe('marine');
    expect(reordered?.confidence).toBe('exact');
    expect(reordered?.senderName).toBe('KnownFriend99');

    // Teach the app that Brand, Bayern gave Meadow -> subsequent resolution is exact & learned!
    saveLearnedPostcardOverride('Brand, Bayern, Alemania', 'meadow');
    const bavariaLearned = resolveVivillonFromPostcardText('Brand, Bayern, Alemania');
    expect(bavariaLearned?.primary.id).toBe('meadow');
    expect(bavariaLearned?.confidence).toBe('exact');
    expect(bavariaLearned?.learnedFromCorrection).toBe(true);

    // Postcard Vivillon attaches to internal friendship entry, but linked app profile predominates!
    const list = attachPostcardVivillonToFriend([], 'SenderOne', 'marine');
    expect(list[0].vivillonPatternId).toBe('marine');
    expect(resolveEffectiveFriendshipVivillon(list[0], null)).toEqual({
      patternId: 'marine',
      fromAccountProfile: false,
    });
    expect(resolveEffectiveFriendshipVivillon(list[0], 'meadow')).toEqual({
      patternId: 'meadow',
      fromAccountProfile: true,
    });
  });

  it('supports complete Japanese localization (Pokémon names, Vivillon, PoGO search terms, Bag Cleaner, Bonuses & Tutorials)', () => {
    // Official Japanese Pokémon names & regions
    expect(getLocalizedSpeciesName({ id: 25, name: 'Pikachu' }, 'ja')).toBe('ピカチュウ');
    expect(getLocalizedSpeciesName({ id: 772, name: 'Código Cero' }, 'ja')).toBe('タイプ：ヌル');
    expect(getLocalizedSpeciesName({ id: 1025, name: 'Pecharunt' }, 'ja')).toBe('モモワロウ');
    expect(getLocalizedRegionName('Teselia', 'ja')).toBe('イッシュ');
    expect(getLocalizedRegionName('Paldea', 'ja')).toBe('パルデア');

    // Official Japanese Vivillon names & tags
    const elegant = VIVILLON_PATTERNS.find((p) => p.id === 'elegant')!;
    const icySnow = VIVILLON_PATTERNS.find((p) => p.id === 'icy-snow')!;
    expect(getVivillonLocalizedName(elegant, 'ja')).toBe('みやび');
    expect(getVivillonLocalizedTag(icySnow.id, icySnow.defaultTag, 'ja')).toBe('ひょうせつ');

    // Official Japanese Pokémon GO Bag Cleaner search query
    const jpBag = buildBagCleanerQuery(
      { ...DEFAULT_BAG_CLEANER_OPTIONS, ageFilter: '0-3', excludeTraded: true },
      'ja'
    );
    expect(jpBag).toContain('!色違い');
    expect(jpBag).toContain('!伝説のポケモン');
    expect(jpBag).toContain('!まぼろし');
    expect(jpBag).toContain('!ウルトラビースト');
    expect(jpBag).toContain('!シャドウ');
    expect(jpBag).toContain('!キラ');
    expect(jpBag).toContain('!おきにいり');
    expect(jpBag).toContain('!こうかん');
    expect(jpBag).toContain('日数0-3');

    // UI string & template translation + Daily Bonuses + Tutorials in Japanese
    expect(tr('Cuenta y App', 'Account & App', 'ja')).toBe('アカウント・アプリ');
    expect(tr('Disponible versión 3.5.12', 'Version 3.5.12 available', 'ja')).toContain('3.5.12');
    const jpBonuses = getActiveBonusesForDate(new Date(2026, 2, 10, 12, 0), null, 'ja');
    expect(jpBonuses.length).toBeGreaterThan(0);
    expect(jpBonuses.some((b) => /[\u3040-\u30ff\u4e00-\u9fff]/.test(b.title))).toBe(true);
    const pokedexTut = SECTION_TUTORIALS.find((s) => s.sectionId === 'pokedex')!;
    const jpTut = getLocalizedSectionTutorial(pokedexTut, 'ja');
    expect(jpTut.title).toMatch(/[\u3040-\u30ff\u4e00-\u9fff]/);
    expect(jpTut.steps[0]?.body).toMatch(/[\u3040-\u30ff\u4e00-\u9fff]/);
    // Every single section tutorial and step must have Japanese localization
    for (const sec of SECTION_TUTORIALS) {
      const loc = getLocalizedSectionTutorial(sec, 'ja');
      expect(loc.title).toMatch(/[\u3040-\u30ff\u4e00-\u9fff]/);
      for (const step of loc.steps) {
        expect(step.body).toMatch(/[\u3040-\u30ff\u4e00-\u9fff]/);
      }
    }

    // v3.5.13 audit regressions: missionsCount without tilde, unified JP costume/form translators, shiny-lock event filter
    expect(ES_STRINGS.events.missionsCount(1)).toBe('1 misión');
    expect(ES_STRINGS.events.missionsCount(3)).toBe('3 misiones');
    expect(translateCostumeName('Gorro de fiesta', 'ja')).toBe('パーティーハット');
    expect(translateFormVariantLabel('Forma Origen', 'ja')).toBe('オリジンフォルム');
    // Scraped feeds often omit shiny icons (canBeShiny: false) on active shinies — keep active shinies eligible,
    // while strictly locking confirmed shiny-locked costumes & globally unreleased shinies!
    expect(isEventEntryShinyPossible(25, { displayName: 'Pikachu Ph.D.', canBeShiny: false })).toBe(false);
    expect(isEventEntryShinyPossible(150, { displayName: 'Armored Mewtwo', canBeShiny: false })).toBe(false);
    expect(isEventEntryShinyPossible(25, { canBeShiny: false })).toBe(true);
    expect(isEventEntryShinyPossible(63, { canBeShiny: false })).toBe(true);
    expect(isEventEntryShinyPossible(807, { canBeShiny: true })).toBe(true);
    expect(isEventEntryShinyPossible(807, {})).toBe(false); // Zeraora shiny still locked unless debuting in event

    // Safe OCR duplicate reconciliation: merges lookalikes & truncated prefixes, NEVER merges distinct accounts!
    const now = 1_750_000_000_000;
    const sampleEntries: FriendshipTrackerEntry[] = [
      // Pending postcard lookalikes that should merge into heart-scanned friends
      { id: 'alphatrainer00', trainerName: 'AlphaTrainer00', targetTier: 'forever_repeat', pointsRemaining: 40, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
      { id: 'alphatrainero0', trainerName: 'AlphaTrainerO0', targetTier: 'good', pointsRemaining: 1, isLuckyFriend: false, updatedAt: now + 1000, source: 'ocr_overlay', friendshipLevelPending: true, vivillonPatternId: 'savanna', vivillonLocations: ['Rio de Janeiro, Brasil'] },
      { id: 'jnsample', trainerName: 'jnSample', targetTier: 'best', pointsRemaining: 4, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
      { id: 'insample', trainerName: 'inSample', targetTier: 'good', pointsRemaining: 1, isLuckyFriend: false, updatedAt: now + 1000, source: 'ocr_overlay', friendshipLevelPending: true, vivillonPatternId: 'continental' },
      { id: 'longprefix21286', trainerName: 'LongPrefix21286', targetTier: 'forever_repeat', pointsRemaining: 44, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
      { id: 'longprefx', trainerName: 'LongPrefx', targetTier: 'good', pointsRemaining: 1, isLuckyFriend: false, updatedAt: now + 1000, source: 'ocr_overlay', friendshipLevelPending: true, vivillonPatternId: 'marine' },
      // True heart-scanned OCR duplicate (same tier, same pts, W vs VW)
      { id: 'heroofwar', trainerName: 'HeroOfWar', targetTier: 'best', pointsRemaining: 46, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay', vivillonPatternId: 'polar' },
      { id: 'heroofvwar', trainerName: 'HeroOfVWar', targetTier: 'best', pointsRemaining: 46, isLuckyFriend: false, updatedAt: now + 500, source: 'ocr_overlay' },
      // Distinct real accounts (different points 46 vs 60, and trailing digits 17 vs 18) -> MUST NOT MERGE!
      { id: 'playerhc', trainerName: 'PlayerHc', targetTier: 'best', pointsRemaining: 46, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
      { id: 'playerhcc', trainerName: 'PlayerHcc', targetTier: 'best', pointsRemaining: 60, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
      { id: 'player17', trainerName: 'Player17', targetTier: 'forever', pointsRemaining: 40, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
      { id: 'player18', trainerName: 'Player18', targetTier: 'forever', pointsRemaining: 40, isLuckyFriend: false, updatedAt: now, source: 'ocr_overlay' },
    ];
    const merged = mergeOcrDuplicateFriendships(sampleEntries);
    expect(merged.mergedCount).toBe(4);
    expect(merged.entries.some((e) => e.trainerName === 'AlphaTrainer00' && e.vivillonPatternId === 'savanna')).toBe(true);
    expect(merged.entries.some((e) => e.trainerName === 'jnSample' && e.vivillonPatternId === 'continental')).toBe(true);
    expect(merged.entries.some((e) => e.trainerName === 'LongPrefix21286' && e.vivillonPatternId === 'marine')).toBe(true);
    expect(merged.entries.filter((e) => e.trainerName.startsWith('HeroOf'))).toHaveLength(1);
    // Distinct accounts stay completely intact!
    expect(merged.entries.some((e) => e.trainerName === 'PlayerHc')).toBe(true);
    expect(merged.entries.some((e) => e.trainerName === 'PlayerHcc')).toBe(true);
    expect(merged.entries.some((e) => e.trainerName === 'Player17')).toBe(true);
    expect(merged.entries.some((e) => e.trainerName === 'Player18')).toBe(true);
  });
});
