import { describe, expect, it } from 'vitest';
import { APP_INFO } from '../src/config/appInfo';
import {
  invertPogoSearch,
  migrateDexEntries,
  parsePogoFilter,
} from '../src/engine/pogoFilterEngine';
import { calculateShowcaseScore } from '../src/engine/showcaseEngine';
import {
  createEmptyHundoState,
  createEmptyShinyState,
  formatFriendCode,
  parseAndValidateBackup,
} from '../src/services/storageService';
import { getBackendProvider } from '../src/services/backend/BackendRegistry';
import {
  FRIENDSHIP_LABELS,
  calculateTradeStardust,
  computeRoomTradeMatches,
} from '../src/features/tradeMatch/TradeMatchEngine';
import { VIVILLON_PATTERNS, getVivillonSpriteUrl } from '../src/data/vivillon';
import {
  evaluateEvolutionFamilyPvp,
  evaluatePvpSpread,
} from '../src/features/pvp/pvpRankEngine';
import { calculatePowerUpCost } from '../src/features/pvp/pvpCpmTable';
import {
  evaluateShopBox,
  parseBoxTextHelper,
} from '../src/features/boxValue/boxValueEngine';
import { DEFAULT_EVENTS_CATALOG } from '../src/features/events/eventsCatalog';
import {
  autoMatchEventWithLists,
  buildEventSearchString,
  countEventMissionTasks,
  groupSectionMissions,
  summarizeEventMarks,
} from '../src/features/events/eventPlannerEngine';
import {
  DEFAULT_BAG_CLEANER_OPTIONS,
  buildBagCleanerQuery,
} from '../src/features/bagCleaner/bagCleanerEngine';
import { analyzeRaidBoss } from '../src/features/raids/raidEngine';
import { refreshDataCatalog } from '../src/services/dataCatalogService';
import { isDeveloperAccount } from '../src/features/devTools/DeveloperModePanel';
import { computeCompetitionRulesHash } from '../src/components/CompetitionPanel';
import { DEFAULT_COMPETITION_RULES } from '../src/data/competitionTemplates';
import { getCombatStats } from '../src/data/pokemonCombatStats';
import {
  POKEMON_FORM_GROUPS,
  POKEAPI_FORM_SPRITE_PATH,
  classifyDexEntryRegionalStatus,
  getFormVariantSpriteUrl,
  getSpeciesFormTagSpriteUrl,
  getSpeciesSpriteForNotes,
} from '../src/data/pokemonForms';
import { POKEDEX_BY_ID } from '../src/data/pokedex';
import {
  GENERATIONS,
  REGION_VISUAL_THEMES,
  getFormTagSuggestionsForSpecies,
} from '../src/components/PokedexGrid';
import { detectUnknownTokensFromParsed } from '../src/engine/unknownTokenEngine';
import {
  isSnapshotStrictlyNewer,
  summarizeMemberDiff,
} from '../src/sync/syncEngine';
import type { MemberSnapshot } from '../src/types/appTypes';

describe('TradeSync PG v3.0 — Comprehensive Feature & Regression Suite', () => {
  it('migrates legacy { dex } entries and v1/v2 backup payloads without data loss', () => {
    const migrated = migrateDexEntries([{ dex: 25, notes: ['kanto'] }, { dexId: 133, notes: [] }]);
    expect(migrated).toEqual([
      { dexId: 25, notes: ['kanto'] },
      { dexId: 133, notes: [] },
    ]);

    const legacyBackup = JSON.stringify({
      app: 'pogo-trade-sync',
      schemaVersion: 1,
      exportedAt: Date.now(),
      profile: { id: 'p1', username: 'Entrenador1', city: 'Valencia', team: 'mystic', createdAt: 1 },
      hundo: {
        filter: {
          dexEntries: [{ dex: 1, notes: [] }, { dex: 25, notes: ['disfraz'] }],
          namedEntries: [],
          excludedVivillon: {},
          customTags: ['!4*'],
        },
        costumeStatuses: {},
        customCostumes: [],
        updatedAt: 100,
      },
      shiny: {
        filter: {
          dexEntries: [{ dex: 150, notes: [] }],
          namedEntries: [],
          excludedVivillon: {},
          customTags: ['!variocolor'],
        },
        costumeStatuses: {},
        customCostumes: [],
        updatedAt: 100,
      },
      roomConfig: { mode: 'instant', endpointUrl: '', roomCode: 'TEST-1234' },
      settings: {
        notificationsEnabled: true,
        protectedStorageTags: [],
        autoAppendProtectedTags: true,
        updateSourceUrl: '',
      },
    });

    const parsed = parseAndValidateBackup(legacyBackup);
    expect(parsed.ok).toBe(true);
    if (parsed.ok) {
      expect(parsed.payload.hundo.filter.dexEntries[0].dexId).toBe(1);
      expect(parsed.payload.hundo.filter.dexEntries[1].dexId).toBe(25);
      expect(parsed.payload.shiny.filter.dexEntries[0].dexId).toBe(150);
    }
  });

  it('enforces unique profile names and blocks impersonating reserved or existing nicks', async () => {
    const backend = getBackendProvider('relay');
    const localProfiles = [{ username: 'AlexGo', ownerPublicKey: 'pk-alex-1' }];

    const dup = await backend.profileRegistry.checkUsernameAvailability('  alex go ', localProfiles);
    expect(dup.available).toBe(false);

    const reserved = await backend.profileRegistry.checkUsernameAvailability('BLITZEX', []);
    expect(reserved.available).toBe(false);

    const fresh = await backend.profileRegistry.checkUsernameAvailability('NuevoEntrenador', localProfiles);
    expect(fresh.available).toBe(true);
  });

  it('formats 12-digit friend codes cleanly', () => {
    expect(formatFriendCode('123456789012')).toBe('1234 5678 9012');
    expect(formatFriendCode('1234-5678-9012-999')).toBe('1234 5678 9012');
  });

  it('computes official Stardust trade costs and automatic bidirectional room trade matches', () => {
    expect(
      calculateTradeStardust({
        friendship: 'good',
        isShiny: false,
        isLegendaryOrSpecial: false,
        isRegistered: true,
      })
    ).toBe(100);
    expect(
      calculateTradeStardust({
        friendship: 'good',
        isShiny: true,
        isLegendaryOrSpecial: true,
        isRegistered: false,
      })
    ).toBe(1_000_000);
    expect(
      calculateTradeStardust({
        friendship: 'best',
        isShiny: true,
        isLegendaryOrSpecial: false,
        isRegistered: false,
      })
    ).toBe(40_000);
    expect(
      calculateTradeStardust({
        friendship: 'best',
        isShiny: true,
        isLegendaryOrSpecial: false,
        isRegistered: true,
      })
    ).toBe(800);
    // 5th friendship level: Forever Friends (Amistad Inquebrantable 5★)
    expect(Object.keys(FRIENDSHIP_LABELS)).toEqual(['good', 'great', 'ultra', 'best', 'forever']);
    expect(
      calculateTradeStardust({
        friendship: 'forever',
        isShiny: true,
        isLegendaryOrSpecial: false,
        isRegistered: false,
      })
    ).toBe(40_000);
    expect(
      calculateTradeStardust({
        friendship: 'forever',
        isShiny: false,
        isLegendaryOrSpecial: false,
        isRegistered: true,
      })
    ).toBe(100);

    const myHundo = createEmptyHundoState();
    myHundo.filter = parsePogoFilter('150,384').config;
    const myShiny = createEmptyShinyState();
    myShiny.filter = parsePogoFilter('25').config;

    const friendHundo = createEmptyHundoState();
    friendHundo.filter = parsePogoFilter('443').config;
    const friendShiny = createEmptyShinyState();

    const remoteMembers: Record<string, MemberSnapshot> = {
      friend1: {
        profile: { id: 'f1', username: 'Compa', city: 'Bilbao', team: 'valor', createdAt: 1 },
        hundo: friendHundo,
        shiny: friendShiny,
        offers: [{ dexId: 150, shiny: false }, { dexId: 25, shiny: true }],
        updatedAt: Date.now(),
        version: 2,
      },
    };

    const matches = computeRoomTradeMatches({
      myHundo,
      myShiny,
      myOffers: [{ dexId: 443, shiny: false }],
      remoteMembers,
      friendship: 'best',
    });

    expect(matches.length).toBe(1);
    expect(matches[0].totalMatches).toBe(3);
    expect(matches[0].theyCanGiveMe.some((m) => m.dexId === 150 && !m.shiny)).toBe(true);
    expect(matches[0].theyCanGiveMe.some((m) => m.dexId === 25 && m.shiny)).toBe(true);
    expect(matches[0].iCanGiveThem.some((m) => m.dexId === 443)).toBe(true);
  });

  it('verifies repaired dataset integrity (#902 Basculegion + corrected Legendary BCRs)', () => {
    const basc = getCombatStats(902);
    expect(basc).toBeDefined();
    expect(basc?.baseAtk).toBe(217);
    expect(basc?.baseSta).toBe(260);

    expect(getCombatStats(487)?.bcr).toBe(0.02); // Giratina
    expect(getCombatStats(641)?.bcr).toBe(0.02); // Tornadus
    expect(getCombatStats(642)?.bcr).toBe(0.02); // Thundurus
    expect(getCombatStats(645)?.bcr).toBe(0.02); // Landorus
  });

  it('evaluates PvP ranks accurately (Azumarill #1, Eevee full family, and power-up costs)', () => {
    const azu = evaluatePvpSpread({
      dexId: 184,
      atkIv: 0,
      defIv: 15,
      staIv: 15,
      league: 'great',
      levelCap: 50,
      ivFloor: 0,
      currentLevel: 20,
    });
    expect(azu).not.toBeNull();
    expect(azu!.spread.rank).toBe(1);
    expect(azu!.spread.cp).toBeLessThanOrEqual(1500);
    expect(azu!.spread.statProductPct).toBe(100);
    expect(azu!.powerUpCost.stardust).toBeGreaterThan(200_000);
    expect(azu!.powerUpCost.xlCandy).toBeGreaterThan(0);

    const eeveeFamily = evaluateEvolutionFamilyPvp({
      dexId: 133,
      atkIv: 0,
      defIv: 15,
      staIv: 15,
      league: 'great',
    });
    expect(eeveeFamily.length).toBeGreaterThanOrEqual(8); // Eevee + Eeveelutions

    const cost = calculatePowerUpCost(20, 40);
    expect(cost.stardust).toBe(225_000);
    expect(cost.candy).toBe(248);
    expect(cost.xlCandy).toBe(0);
  });

  it('evaluates shop boxes accurately (Chollo vs Timo, presets, filler ignore, and text helper)', () => {
    const chollo = evaluateShopBox({
      boxPriceCoins: 5425,
      counts: { premium_pass: 99, super_incubator: 10 },
      preset: 'all',
      ignoreFarmableFiller: true,
    });
    expect(chollo.verdict).toBe('buena');
    expect(chollo.realMarketValueCoins).toBeGreaterThan(5425);

    const timo = evaluateShopBox({
      boxPriceCoins: 2000,
      counts: { premium_pass: 3, filler_items: 50 },
      preset: 'all',
      ignoreFarmableFiller: true,
    });
    expect(timo.verdict).toBe('timo');

    const parsed = parseBoxTextHelper('5425 monedas: 99 pases premium, 2 superincubadoras y 5 huevos suerte');
    expect(parsed.priceCoins).toBe(5425);
    expect(parsed.counts.premium_pass).toBe(99);
    expect(parsed.counts.super_incubator).toBe(2);
    expect(parsed.counts.lucky_egg).toBe(5);
  });

  it('plans events by auto cross-matching missing 100% and Shiny lists to Interesa while preserving manual Prioridad/Paso', () => {
    const evt = DEFAULT_EVENTS_CATALOG[0]; // Tour de Pokémon GO: Alola (Global)
    const hundo = createEmptyHundoState();
    hundo.filter = parsePogoFilter('785,791').config;
    const shiny = createEmptyShinyState();
    shiny.filter = parsePogoFilter('25,785').config;

    const marks = autoMatchEventWithLists(evt, hundo, shiny);
    expect(marks['785']?.interest).toBe('interested');
    expect(marks['785']?.tags).toEqual(expect.arrayContaining(['100%', 'Shiny']));
    // 4 new Alola Tour Pikachu costume hats + Dusk Form Rockruff default to Interesa even if base dex is owned
    expect(marks['25-alola-elio-cap']?.interest).toBe('interested');
    expect(marks['25-alola-selene-beanie']?.interest).toBe('interested');
    expect(marks['25-alola-elio-hat']?.interest).toBe('interested');
    expect(marks['25-alola-selene-hat']?.interest).toBe('interested');
    expect(marks['744-dusk']?.interest).toBe('interested');

    const summary = summarizeEventMarks(evt, marks);
    expect(summary.priority).toBe(0);
    // 2 base species (785, 791) + 7 individual Unown letters (A,L,M,N,O,S,U) + 4 Alola Pikachus + 1 Dusk Rockruff = 14
    expect(summary.interested).toBe(14);

    // Manual override to priority or skip must NEVER be clobbered by autoMatchEventWithLists
    const manualMarks = autoMatchEventWithLists(evt, hundo, shiny, {
      '785': { dexId: 785, interest: 'priority', tags: ['100%', 'Shiny'] },
      '25-alola-elio-cap': { dexId: 25, interest: 'skip', tags: ['Shiny'] },
    });
    expect(manualMarks['785']?.interest).toBe('priority');
    expect(manualMarks['25-alola-elio-cap']?.interest).toBe('skip');
    const summaryManual = summarizeEventMarks(evt, manualMarks);
    expect(summaryManual.priority).toBe(1);
    expect(buildEventSearchString(summaryManual.priorityDexIds)).toBe('785');
  });

  it('groups event Field Research missions by task, keeps item rewards, and avoids double-counting shared species', () => {
    const evt = {
      id: 'test-missions-evt',
      name: 'Evento de prueba con misiones',
      dateRange: '22–28 dic',
      category: 'weekly' as const,
      sections: [
        {
          id: 'wild',
          title: 'Salvaje',
          dexIds: [220],
        },
        {
          id: 'research',
          title: 'Investigación de campo',
          dexIds: [],
          customEntries: [
            {
              markKey: '220',
              dexId: 220,
              displayName: 'Swinub',
              missionTask: 'Captura 10 Pokémon de tipo Hielo',
              maxCp100: 317,
            },
            {
              markKey: '554-galarian-darumaka',
              dexId: 554,
              displayName: 'Darumaka de Galar',
              missionTask: 'Captura 10 Pokémon de tipo Hielo',
              maxCp100: 618,
            },
            {
              markKey: '225-holiday-delibird',
              dexId: 225,
              displayName: 'Delibird (Atuendo festivo)',
              missionTask: 'Envía 5 regalos a amigos',
              defaultInterested: true,
              defaultTags: ['100%' as const, 'Shiny' as const],
            },
          ],
          missionItemRewards: [
            {
              task: 'Da más poder a un Pokémon 15 veces',
              rewards: ['Megaenergía de Glalie ×25'],
            },
          ],
        },
      ],
    };

    expect(countEventMissionTasks(evt)).toBe(3);
    const { groups, nonMissionCustomEntries } = groupSectionMissions(evt.sections[1]);
    expect(nonMissionCustomEntries).toHaveLength(0);
    expect(groups).toHaveLength(3);
    expect(groups[0].task).toBe('Captura 10 Pokémon de tipo Hielo');
    expect(groups[0].entries.map((e) => e.displayName)).toEqual(['Swinub', 'Darumaka de Galar']);
    expect(groups[2].task).toBe('Da más poder a un Pokémon 15 veces');
    expect(groups[2].entries).toHaveLength(0);
    expect(groups[2].itemRewards).toEqual(['Megaenergía de Glalie ×25']);

    const hundo = createEmptyHundoState();
    hundo.filter = parsePogoFilter('220').config;
    const shiny = createEmptyShinyState();
    const marks = autoMatchEventWithLists(evt, hundo, shiny);
    // Swinub shared between Salvaje and Field Research must count ONCE (3 unique entries total)
    const sum = summarizeEventMarks(evt, marks);
    expect(sum.total).toBe(3);
    expect(sum.interested).toBe(2); // Swinub (missing hundo) + Holiday Delibird (defaultInterested)
    expect(sum.skip).toBe(1); // Galarian Darumaka (owned)
  });

  it('builds safe Inventory Cleaner queries (!#, edad, optional stars, multi-word tags) and inverts search strings', () => {
    const query = buildBagCleanerQuery({
      ...DEFAULT_BAG_CLEANER_OPTIONS,
      customProtectedTags: ['PvP', 'Intercambio'],
    });
    expect(query).toContain('0*,1*,2*');
    expect(query).toContain('!4*');
    expect(query).toContain('!variocolor');
    expect(query).toContain('!PvP');
    expect(query).toContain('!Intercambio');

    const advancedQuery = buildBagCleanerQuery({
      ...DEFAULT_BAG_CLEANER_OPTIONS,
      include0Star: false,
      include1Star: false,
      include2Star: false,
      include3Star: false,
      excludeTagged: true,
      excludeTraded: true,
      excludeBuddy: true,
      excludeMega: true,
      excludeFarDistance: true,
      ageFilter: 'edad0',
      customProtectedTags: ['purificar 1k'],
    });
    expect(advancedQuery).not.toContain('0*');
    expect(advancedQuery).toContain('!#');
    expect(advancedQuery).toContain('!purificar 1k');
    expect(advancedQuery).toContain('&edad0');
    expect(advancedQuery).toContain('!compañero1-5');
    expect(advancedQuery).toContain('!megaevolucion1-3');
    expect(advancedQuery).toContain('!distancia100-');

    // `!#` is recognized as an official built-in filter (never flagged as unknown)
    const parsedUntagged = parsePogoFilter('025&!#&!4*');
    expect(parsedUntagged.config.builtInFilters).toContain('!#');
    expect(detectUnknownTokensFromParsed(parsedUntagged)).toHaveLength(0);

    const inverted = invertPogoSearch('025,133,150');
    expect(inverted).toBe('!025&!133&!150');
  });

  it('computes exact Raid Boss Lv 20 / Lv 25 Hundo CP and double weaknesses', () => {
    const ray = analyzeRaidBoss(384); // Rayquaza (Dragon / Flying)
    expect(ray).not.toBeNull();
    expect(ray!.lv20HundoCp).toBe(2191);
    expect(ray!.lv25HundoCp).toBe(2739);
    expect(ray!.doubleWeaknesses).toContain('ice');
    expect(ray!.weaknesses).toEqual(expect.arrayContaining(['dragon', 'rock', 'fairy']));
  });

  it('calculates regional form Showcase scores (Exeggutor Alola vs Kanto)', () => {
    const alola = calculateShowcaseScore({
      dexId: 103,
      formId: 'alola',
      heightM: 16.5,
      weightKg: 600,
      atk: 15,
      def: 15,
      sta: 15,
      isXxl: true,
      mode: 'species',
    });
    expect(alola.speciesBase.heightM).toBe(10.9);
    expect(alola.exactPoints).toBeGreaterThan(880);
    expect(alola.exactPoints).toBeLessThan(1200);
  });

  it('preserves offline fallback when remote catalog manifest is corrupt or unreachable', async () => {
    const badRes = await refreshDataCatalog('https://invalid.local/manifest.json', async () => ({
      garbage: true,
    }));
    expect(badRes.ok).toBe(false);
    expect(badRes.status.speciesCount).toBe(1025);
  });

  it('keeps Developer Credits hidden by default and gates Developer Mode strictly to Blitzex', () => {
    expect(APP_INFO.appName).toBe('TradeSync PG');
    expect(APP_INFO.versionName).toBe('3.5.10');
    expect(APP_INFO.showDeveloperCredits).toBe(false);
    expect(isDeveloperAccount('Blitzex')).toBe(true);
    expect(isDeveloperAccount('  blitz ex ')).toBe(true);
    expect(isDeveloperAccount('OtroEntrenador')).toBe(false);

    const hashA = computeCompetitionRulesHash(DEFAULT_COMPETITION_RULES);
    const modified = DEFAULT_COMPETITION_RULES.map((r, i) =>
      i === 0 ? { ...r, points: r.points + 5 } : r
    );
    const hashB = computeCompetitionRulesHash(modified);
    expect(hashA).not.toBe(hashB);
  });

  it('prevents relay notification loops and includes Dialga/Palkia Origin in Forms', () => {
    const baseHundo = createEmptyHundoState();
    baseHundo.lastChangeNote = 'Vivillon Estepa marcado';
    const baseShiny = createEmptyShinyState();

    const snapA: MemberSnapshot = {
      profile: { id: 'p2', username: 'Amigo', city: 'Sevilla', team: 'valor', createdAt: 1 },
      hundo: baseHundo,
      shiny: baseShiny,
      updatedAt: 2000,
      version: 5,
    };
    const snapB: MemberSnapshot = {
      ...snapA,
      updatedAt: 1500,
      version: 6,
    };

    // Anti-symmetric freshness prevents A <-> B ping-pong across relays
    expect(isSnapshotStrictlyNewer(snapA, snapB)).toBe(false);
    expect(isSnapshotStrictlyNewer(snapB, snapA)).toBe(true);

    // Zero real diff returns null instead of repeating stale lastChangeNote
    expect(summarizeMemberDiff(snapA, { ...snapA, updatedAt: 2500, version: 7 })).toBeNull();

    // Dialga Origin, Palkia Origin, Rockruff Dusk, Urshifu & all 63 Alcremie variants present in Forms catalog
    const dialga = POKEMON_FORM_GROUPS.find((g) => g.dexId === 483);
    const palkia = POKEMON_FORM_GROUPS.find((g) => g.dexId === 484);
    const rockruff = POKEMON_FORM_GROUPS.find((g) => g.dexId === 744);
    const alcremie = POKEMON_FORM_GROUPS.find((g) => g.dexId === 869);
    const urshifu = POKEMON_FORM_GROUPS.find((g) => g.dexId === 892);
    expect(dialga?.variants.some((v) => v.id === 'f-483-origen')).toBe(true);
    expect(palkia?.variants.some((v) => v.id === 'f-484-origen')).toBe(true);
    expect(rockruff?.variants.some((v) => v.id === 'f-744-crepuscular')).toBe(true);
    expect(alcremie?.variants.length).toBe(63);
    expect(urshifu?.variants.map((v) => v.id)).toEqual(['f-892-brusco', 'f-892-fluido']);

    // Pokédex tag suggestions: zero fake forms on plain species (Bulbasaur #1), real forms on Rockruff (#744) & gender tags on Frillish (#592) / Basculegion (#902)
    expect(getFormTagSuggestionsForSpecies(POKEDEX_BY_ID.get(1)!)).toEqual([]);
    expect(getFormTagSuggestionsForSpecies(POKEDEX_BY_ID.get(744)!)).toEqual(
      expect.arrayContaining(['normal', 'crepuscular'])
    );
    expect(getFormTagSuggestionsForSpecies(POKEDEX_BY_ID.get(592)!)).toEqual(
      expect.arrayContaining(['macho', 'hembra'])
    );
    expect(getFormTagSuggestionsForSpecies(POKEDEX_BY_ID.get(902)!)).toEqual(
      expect.arrayContaining(['macho', 'hembra'])
    );
  });

  it('resolves verified regional & alternate form sprites, 11 Pokédex sections (Hisui + Meltan Dex), and game-version color gradients', () => {
    expect(GENERATIONS.map((g) => g.id)).toEqual([
      'kanto',
      'johto',
      'hoenn',
      'sinnoh',
      'teselia',
      'kalos',
      'alola',
      'desconocida',
      'galar',
      'hisui',
      'paldea',
    ]);
    expect(POKEDEX_BY_ID.get(808)?.region).toBe('Desconocida');
    expect(POKEDEX_BY_ID.get(809)?.region).toBe('Desconocida');
    expect(POKEDEX_BY_ID.get(899)?.region).toBe('Hisui');
    for (const g of GENERATIONS) {
      expect(REGION_VISUAL_THEMES[g.primaryRegion].barGradient).toContain('linear-gradient');
    }

    // Regional form sprites via Pokédex //notes (Alola, Galar, Hisui, Paldea)
    expect(getSpeciesSpriteForNotes(26, ['alola'], false)).toContain('/pokemon/10100.png');
    expect(getSpeciesSpriteForNotes(26, ['alola'], true)).toContain('/pokemon/shiny/10100.png');
    expect(getSpeciesSpriteForNotes(52, ['galar'], false)).toContain('/pokemon/10161.png');
    expect(getSpeciesSpriteForNotes(58, ['hisui'], false)).toContain('/pokemon/10229.png');
    expect(getSpeciesSpriteForNotes(194, ['paldea'], false)).toContain('/pokemon/10253.png');
    expect(getSpeciesSpriteForNotes(128, ['ardiente'], false)).toContain('/pokemon/10251.png');
    expect(getSpeciesSpriteForNotes(555, ['galar'], false)).toContain('/pokemon/10177.png');
    expect(getSpeciesFormTagSpriteUrl(774, 'azul', false)).toContain('/pokemon/10140.png');
    expect(getSpeciesFormTagSpriteUrl(592, 'hembra', false)).toContain('/pokemon/female/592.png');

    // Every single regional variant (all 57 Alola/Galar/Hisui/Paldea) has a verified PokéAPI fallback path
    const regionalGroups = POKEMON_FORM_GROUPS.filter((g) => g.kind === 'regional');
    const nonBaseRegional = regionalGroups.flatMap((g) => g.variants.slice(1));
    expect(nonBaseRegional.length).toBeGreaterThanOrEqual(57);
    for (const v of nonBaseRegional) {
      expect(POKEAPI_FORM_SPRITE_PATH[v.id]).toBeTruthy();
      expect(getFormVariantSpriteUrl(v, 19, false)).toMatch(/^https:\/\//);
    }

    // Darmanitan Galar (previously null icon) now resolves directly to PokéAPI 10177
    const darmanitan = POKEMON_FORM_GROUPS.find((g) => g.dexId === 555)!;
    const galarDarm = darmanitan.variants.find((v) => v.id === 'f-555-galar')!;
    expect(getFormVariantSpriteUrl(galarDarm, 555, false)).toContain('/pokemon/10177.png');

    // Regional-only notes (e.g. 122,//galar or 026,//alola) do NOT penalize Kanto completion
    expect(classifyDexEntryRegionalStatus(122, 'Kanto', ['galar'])).toEqual({
      missingBaseForm: false,
      missingAlternateRegions: ['Galar'],
    });
    expect(classifyDexEntryRegionalStatus(26, 'Kanto', ['alola'])).toEqual({
      missingBaseForm: false,
      missingAlternateRegions: ['Alola'],
    });
    expect(classifyDexEntryRegionalStatus(122, 'Kanto', ['kanto', 'galar'])).toEqual({
      missingBaseForm: true,
      missingAlternateRegions: ['Galar'],
    });
    expect(classifyDexEntryRegionalStatus(122, 'Kanto', [])).toEqual({
      missingBaseForm: true,
      missingAlternateRegions: [],
    });
    expect(classifyDexEntryRegionalStatus(52, 'Kanto', ['alola', 'galar'])).toEqual({
      missingBaseForm: false,
      missingAlternateRegions: ['Alola', 'Galar'],
    });
    expect(classifyDexEntryRegionalStatus(128, 'Kanto', ['ardiente'])).toEqual({
      missingBaseForm: false,
      missingAlternateRegions: ['Paldea'],
    });
    expect(classifyDexEntryRegionalStatus(25, 'Kanto', ['gorra'])).toEqual({
      missingBaseForm: true,
      missingAlternateRegions: [],
    });

    // All 20 Vivillon patterns resolve to official normal & shiny sprite URLs
    expect(VIVILLON_PATTERNS.length).toBe(20);
    for (const pat of VIVILLON_PATTERNS) {
      expect(getVivillonSpriteUrl(pat, false)).toMatch(/pm666\.f[A-Z_]+\.icon\.png$/);
      expect(getVivillonSpriteUrl(pat, true)).toMatch(/pm666\.f[A-Z_]+\.s\.icon\.png$/);
    }
  });
});
