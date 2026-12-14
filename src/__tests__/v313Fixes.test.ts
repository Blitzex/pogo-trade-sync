import { describe, expect, it, vi } from 'vitest';
import { DEFAULT_IV_RENAME_RULES } from '../engine/ivRenameEngine';
import { parsePogoFilter } from '../engine/pogoFilterEngine';
import {
  applyUnknownTokenResolutions,
  detectUnknownTokensFromParsed,
  findNegatedPokemonSuggestions,
  type UnknownTokenResolution,
} from '../engine/unknownTokenEngine';
import { buildRegionalCollectionGenerations } from '../features/shundos/ShundosPanel';
import { DEFAULT_EVENTS_CATALOG } from '../features/events/eventsCatalog';
import { mergeCatalogEvents, refreshDataCatalog } from '../services/dataCatalogService';
import { toggleFloatingOverlayUnified } from '../services/floatingOverlayService';
import {
  DEFAULT_TRADESYNC_SERVER_URL,
  getBackendProvider,
} from '../services/backend/BackendRegistry';
import { createInitialAppState, migratePersistedState } from '../services/storageService';
import {
  decryptVaultPayload,
  deriveVaultKeyHex,
  encryptVaultPayload,
  isSessionLinkedToProfile,
} from '../services/accountAuthService';

describe('v3.1.3 — Unified Activar / Quitar scanner flow', () => {
  it('starts overlay and automatically requests screen-capture permission only when missing', async () => {
    const start = vi.fn().mockResolvedValue({ ok: true, running: true, message: 'Activo' });
    const stop = vi.fn().mockResolvedValue({ ok: true, message: 'Detenido' });
    const getStatus = vi
      .fn()
      .mockResolvedValueOnce({ running: true, hasOverlayPermission: true, hasScreenScanPermission: false })
      .mockResolvedValueOnce({ running: true, hasOverlayPermission: true, hasScreenScanPermission: true });
    const enableScan = vi.fn().mockResolvedValue({ ok: true, message: 'Escaneo activo' });

    const res = await toggleFloatingOverlayUnified(
      false,
      DEFAULT_IV_RENAME_RULES,
      '',
      'valor',
      { initialTab: 'xxl' },
      { start, stop, getStatus, enableScan }
    );

    expect(start).toHaveBeenCalledTimes(1);
    expect(enableScan).toHaveBeenCalledTimes(1);
    expect(stop).not.toHaveBeenCalled();
    expect(res.status.running).toBe(true);
    expect(res.status.hasScreenScanPermission).toBe(true);
  });

  it('skips screen-capture permission prompt if already granted', async () => {
    const start = vi.fn().mockResolvedValue({ ok: true, running: true, message: 'Activo' });
    const stop = vi.fn();
    const getStatus = vi.fn().mockResolvedValue({
      running: true,
      hasOverlayPermission: true,
      hasScreenScanPermission: true,
    });
    const enableScan = vi.fn();

    const res = await toggleFloatingOverlayUnified(
      false,
      DEFAULT_IV_RENAME_RULES,
      '',
      'mystic',
      { initialTab: 'iv' },
      { start, stop, getStatus, enableScan }
    );

    expect(start).toHaveBeenCalledTimes(1);
    expect(enableScan).not.toHaveBeenCalled();
    expect(res.status.running).toBe(true);
  });

  it('does not prompt screen-capture when overlay permission is missing', async () => {
    const start = vi.fn().mockResolvedValue({
      ok: false,
      running: false,
      message: 'Activa Mostrar sobre otras apps',
    });
    const stop = vi.fn();
    const getStatus = vi.fn().mockResolvedValue({
      running: false,
      hasOverlayPermission: false,
      hasScreenScanPermission: false,
    });
    const enableScan = vi.fn();

    const res = await toggleFloatingOverlayUnified(
      false,
      DEFAULT_IV_RENAME_RULES,
      '',
      'instinct',
      { initialTab: 'iv' },
      { start, stop, getStatus, enableScan }
    );

    expect(enableScan).not.toHaveBeenCalled();
    expect(res.status.running).toBe(false);
  });

  it('stops cleanly when already running', async () => {
    const start = vi.fn();
    const stop = vi.fn().mockResolvedValue({ ok: true, message: 'Botón flotante desactivado.' });
    const getStatus = vi.fn().mockResolvedValue({
      running: false,
      hasOverlayPermission: true,
      hasScreenScanPermission: false,
    });
    const enableScan = vi.fn();

    const res = await toggleFloatingOverlayUnified(
      true,
      DEFAULT_IV_RENAME_RULES,
      '',
      'mystic',
      { initialTab: 'xxl' },
      { start, stop, getStatus, enableScan }
    );

    expect(stop).toHaveBeenCalledTimes(1);
    expect(start).not.toHaveBeenCalled();
    expect(enableScan).not.toHaveBeenCalled();
    expect(res.status.running).toBe(false);
  });
});

describe('v3.1.3 — Code Adapter: Regions first + evolution-family "+" exclusions', () => {
  it('expands Alola first and removes entire Rockruff + Lycanroc family for !+Rockruff', () => {
    const parsed = parsePogoFilter('alola &!+rockruff &!4*');
    const items = detectUnknownTokensFromParsed(parsed);

    const regionItem = items.find((i) => i.suggestions.some((s) => s.kind === 'expand_region'));
    const rockruffItem = items.find((i) => i.displayToken.toLowerCase() === '!+rockruff');

    expect(regionItem).toBeDefined();
    expect(rockruffItem).toBeDefined();
    expect(rockruffItem?.isFamilyPlus).toBe(true);
    expect(items[0].key).toBe(regionItem!.key); // Region expansion sorted first

    const firstRockSug = rockruffItem!.suggestions[0];
    expect(firstRockSug.kind).toBe('mark_family_obtained');
    expect(firstRockSug.dexIds).toContain(744); // Rockruff
    expect(firstRockSug.dexIds).toContain(745); // Lycanroc

    const resolutions: Record<string, UnknownTokenResolution> = {
      [regionItem!.key]: { action: 'convert_to_dex', dexIds: regionItem!.suggestions[0].dexIds! },
      [rockruffItem!.key]: { action: 'mark_obtained', dexIds: firstRockSug.dexIds! },
    };

    const applied = applyUnknownTokenResolutions(parsed.config, items, resolutions);
    const wantedIds = new Set(applied.config.dexEntries.map((e) => e.dexId));
    expect(wantedIds.has(722)).toBe(true); // Rowlet (Alola) kept
    expect(wantedIds.has(744)).toBe(false); // Rockruff removed
    expect(wantedIds.has(745)).toBe(false); // Lycanroc removed too because of `+`!
    expect(applied.config.namedEntries).toHaveLength(0);
    expect(applied.config.customTags).toHaveLength(0);
  });

  it('expands incomplete !+Rock into evolution-family candidates so picking Rockruff removes Lycanroc too', () => {
    const parsed = parsePogoFilter('alola,galar &!+rock');
    const items = detectUnknownTokensFromParsed(parsed);
    const partialItem = items.find((i) => i.displayToken.toLowerCase() === '!+rock');

    expect(partialItem).toBeDefined();
    expect(partialItem?.source).toBe('negated_pokemon_partial');
    expect(partialItem?.isFamilyPlus).toBe(true);

    const rockSug = partialItem!.suggestions.find((s) => s.dexIds?.includes(744));
    expect(rockSug).toBeDefined();
    expect(rockSug?.kind).toBe('mark_family_obtained');
    expect(rockSug?.dexIds).toEqual(expect.arrayContaining([744, 745]));
  });

  it('preserves "+" family expansion on substring matches like !+ruff', () => {
    const res = findNegatedPokemonSuggestions('+ruff');
    expect(res.isFamily).toBe(true);
    const rockruffFamily = res.suggestions.find((s) => s.dexIds?.includes(744));
    const ruffletFamily = res.suggestions.find((s) => s.dexIds?.includes(627));
    expect(rockruffFamily?.dexIds).toEqual(expect.arrayContaining([744, 745]));
    expect(ruffletFamily?.dexIds).toEqual(expect.arrayContaining([627, 628]));
  });
});

describe('v3.1.3 — Shundos & 0% Regional Classification Parity with Pokédex', () => {
  it('places //alola and //galar entries in Alola/Galar (+N reg.) instead of Gen 1 · Kanto', () => {
    const sections = buildRegionalCollectionGenerations({
      ownedIds: [20, 27, 83, 122, 130, 145],
      ownedForms: {
        20: ['alola'], // Raticate de Alola -> Alola only
        27: ['alola'], // Sandshrew de Alola -> Alola only
        83: ['galar'], // Farfetch'd de Galar -> Galar only
        122: ['kanto'], // Mr. Mime de Kanto -> Kanto
        145: ['kanto'], // Zapdos de Kanto -> Kanto
      },
      statusFilter: 'owned',
      search: '',
      sortMode: 'dex',
    });

    const kanto = sections.find((s) => s.id === 'kanto')!;
    const alola = sections.find((s) => s.id === 'alola')!;
    const galar = sections.find((s) => s.id === 'galar')!;

    expect(kanto.ownedNative).toBe(3); // Mr. Mime, Gyarados, Zapdos
    expect(kanto.items.map((i) => i.species.id)).toEqual([122, 130, 145]);

    expect(alola.ownedRegional).toBe(2); // Raticate //alola, Sandshrew //alola
    expect(alola.items.map((i) => [i.species.id, i.regionalContext])).toEqual([
      [20, 'Alola'],
      [27, 'Alola'],
    ]);

    expect(galar.ownedRegional).toBe(1); // Farfetch'd //galar
    expect(galar.items.map((i) => [i.species.id, i.regionalContext])).toEqual([
      [83, 'Galar'],
    ]);
  });
});

describe('v3.1.3 — Live DataCatalogService event & bonus updates', () => {
  it('merges updated official events and appends newly announced events', () => {
    const merged = mergeCatalogEvents(DEFAULT_EVENTS_CATALOG, [
      {
        id: 'go-fest-global-next',
        name: 'Pokémon GO Fest 2027: Global',
        dateRange: '12–13 jun 2027',
        category: 'gofest',
        awaitingOfficialInfo: false,
        sections: [{ id: 'gf-raids', title: 'Incursiones 5★', dexIds: [890] }],
      },
      {
        id: 'community-day-jan-2027',
        name: 'Día de la Comunidad Enero 2027',
        dateRange: '17 ene 2027',
        category: 'community',
        sections: [{ id: 'cd-main', title: 'Destacado', dexIds: [906] }],
      },
    ]);

    const goFest = merged.find((e) => e.id === 'go-fest-global-next')!;
    expect(goFest.awaitingOfficialInfo).toBe(false);
    expect(goFest.name).toBe('Pokémon GO Fest 2027: Global');
    expect(merged.some((e) => e.id === 'community-day-jan-2027')).toBe(true);
    expect(merged.some((e) => e.id === 'go-tour-alola-2027')).toBe(true);
  });

  it('persists validated remote events and daily bonuses on refreshDataCatalog', async () => {
    const res = await refreshDataCatalog('https://example.test/data-version.json', async () => ({
      catalogVersion: '2026.12.14-test',
      updatedAt: '2026-12-14T13:30:00Z',
      datasets: {},
      dailyBonuses: {
        seasonName: 'Temporada Test',
        seasonBonuses: ['Bonus activo'],
        extraSpecialTrades: 1,
      },
      events: [
        {
          id: 'go-tour-alola-2027',
          name: 'Tour de Alola Actualizado',
          dateRange: '27–28 feb 2027',
          category: 'gotour',
          sections: [],
        },
      ],
    }));

    expect(res.ok).toBe(true);
    expect(res.status.source).toBe('cached_remote');
  });
});

describe('v3.1.4 — Mandatory Cloudflare server migration (zero data loss, no relay revert)', () => {
  it('forces legacy relay profiles onto the dedicated Cloudflare server while keeping all data intact', () => {
    const legacy = createInitialAppState();
    legacy.settings.backendMode = 'relay';
    legacy.settings.customBackendUrl = '';
    legacy.settings.protectedStorageTags = ['etiqueta-mia'];
    legacy.roomConfig.roomCode = 'PIKA-7K4M';
    legacy.myHundo.filter.dexEntries = [{ dexId: 25, notes: ['alola'] }];

    const migrated = migratePersistedState(legacy);
    expect(migrated.settings.backendMode).toBe('custom_server');
    expect(migrated.settings.customBackendUrl).toBe(DEFAULT_TRADESYNC_SERVER_URL);
    expect(migrated.settings.protectedStorageTags).toEqual(['etiqueta-mia']);
    expect(migrated.roomConfig.roomCode).toBe('PIKA-7K4M');
    expect(migrated.myHundo.filter.dexEntries).toEqual([{ dexId: 25, notes: ['alola'] }]);
  });

  it('never reverts to legacy relays even if relay mode is requested', () => {
    const provider = getBackendProvider('relay', '');
    expect(provider.mode).toBe('custom_server');
    expect(provider.roomSync.mode).toBe('custom_server');
    expect(provider.vivillonDirectory.mode).toBe('custom_server');
    expect(provider.telemetry.mode).toBe('custom_server');
  });
});

describe('v3.1.5 — Private Account E2EE Vault Crypto & Session Binding', () => {
  it('encrypts and decrypts private vault strictly for the owning user + password', async () => {
    const keyUserA = await deriveVaultKeyHex('MiClaveSegura#26', 'TrainerAlpha');
    const keyWrongPass = await deriveVaultKeyHex('OtraClaveDistinta', 'TrainerAlpha');
    const keyOtherUser = await deriveVaultKeyHex('MiClaveSegura#26', 'TrainerBeta');

    const secretPayload = JSON.stringify({ hundoCount: 42, note: 'privado' });
    const cipher = await encryptVaultPayload(secretPayload, keyUserA);

    expect(cipher.startsWith('v1:')).toBe(true);
    expect(cipher).not.toContain('privado');
    expect(await decryptVaultPayload(cipher, keyUserA)).toBe(secretPayload);
    expect(await decryptVaultPayload(cipher, keyWrongPass)).toBeNull();
    expect(await decryptVaultPayload(cipher, keyOtherUser)).toBeNull();
  });

  it('matches linked sessions case-insensitively only to their bound username', () => {
    const session = {
      username: 'TrainerAlpha',
      normalizedUsername: 'traineralpha',
      profileId: 'p-1',
      sessionToken: 'tok-123',
      vaultKeyHex: 'ab'.repeat(32),
      lastVaultSyncAt: 0,
    };
    expect(isSessionLinkedToProfile(session, 'traineralpha')).toBe(true);
    expect(isSessionLinkedToProfile(session, 'TrainerBeta')).toBe(false);
    expect(isSessionLinkedToProfile(null, 'TrainerAlpha')).toBe(false);
  });
});
