import { describe, it, expect } from 'vitest';
import {
  compareVersionNames,
  isRemoteNewer,
  normalizeUpdateSource,
  parseUpdateManifest,
  type AppVersionInfo,
} from '../src/services/updaterService';
import {
  evaluatePogoSearch,
  parsePogoFilter,
  serializePogoFilter,
} from '../src/engine/pogoFilterEngine';
import {
  createEmptyHundoState,
  createEmptyShinyState,
  createInitialAppState,
} from '../src/services/storageService';

describe('In-App APK Updater & Error Handling Audit', () => {
  it('normalizes GitHub shorthands, GitHub URLs, custom version.json, direct APK URLs, and rejects invalid inputs', () => {
    expect(normalizeUpdateSource('Blitzex/pogo-trade-sync')).toEqual({
      kind: 'manifest',
      url: 'https://api.github.com/repos/Blitzex/pogo-trade-sync/releases/latest',
    });

    expect(normalizeUpdateSource('https://github.com/Blitzex/pogo-trade-sync')).toEqual({
      kind: 'manifest',
      url: 'https://api.github.com/repos/Blitzex/pogo-trade-sync/releases/latest',
    });

    expect(normalizeUpdateSource('https://example.com/dist/PoGO-Trade-Sync.apk')).toEqual({
      kind: 'direct-apk',
      url: 'https://example.com/dist/PoGO-Trade-Sync.apk',
    });

    expect(normalizeUpdateSource('https://example.com/version.json')).toEqual({
      kind: 'manifest',
      url: 'https://example.com/version.json',
    });

    expect(normalizeUpdateSource('').kind).toBe('invalid');
    expect(normalizeUpdateSource('not a url').kind).toBe('invalid');
  });

  it('parses both GitHub Releases and custom version.json manifests and catches missing APK / malformed payloads', () => {
    const ghRelease = {
      tag_name: 'v1.2.0',
      body: 'Mejoras de disfraces\nversionCode: 3',
      published_at: '2026-12-02T15:00:00Z',
      assets: [
        { name: 'checksums.txt', browser_download_url: 'https://gh/checksums.txt' },
        { name: 'PoGO-Trade-Sync.apk', browser_download_url: 'https://gh/PoGO-Trade-Sync.apk' },
      ],
    };
    const parsedGh = parseUpdateManifest(ghRelease);
    expect(parsedGh.ok).toBe(true);
    if (parsedGh.ok) {
      expect(parsedGh.info.versionName).toBe('1.2.0');
      expect(parsedGh.info.versionCode).toBe(3);
      expect(parsedGh.info.apkUrl).toBe('https://gh/PoGO-Trade-Sync.apk');
    }

    // Missing APK asset -> graceful error
    const ghNoApk = parseUpdateManifest({ tag_name: 'v1.2.0', assets: [] });
    expect(ghNoApk.ok).toBe(false);

    // Custom version.json
    const custom = parseUpdateManifest({
      versionCode: 4,
      versionName: '1.3.0',
      apkUrl: 'https://miweb.com/app.apk',
      changelog: 'Nuevo soporte',
    });
    expect(custom.ok).toBe(true);

    // Malformed payloads
    expect(parseUpdateManifest(null).ok).toBe(false);
    expect(parseUpdateManifest({ hello: 'world' }).ok).toBe(false);
  });

  it('compares semantic versions and versionCodes reliably', () => {
    expect(compareVersionNames('1.2.0', '1.1.0')).toBeGreaterThan(0);
    expect(compareVersionNames('v1.1.0', '1.1.0')).toBe(0);
    expect(compareVersionNames('1.0.9', '1.1.0')).toBeLessThan(0);

    const current: AppVersionInfo = {
      versionCode: 2,
      versionName: '1.1.0',
      packageName: 'com.pogotradesync.app',
    };
    expect(
      isRemoteNewer(current, {
        versionCode: 3,
        versionName: '1.2.0',
        apkUrl: 'https://x/a.apk',
        changelog: '',
      })
    ).toBe(true);
    expect(
      isRemoteNewer(current, {
        versionCode: 2,
        versionName: '1.1.0',
        apkUrl: 'https://x/a.apk',
        changelog: '',
      })
    ).toBe(false);
  });

  it('guarantees fresh installs start with 0 Hundos and 0 Shinies and handles weird/corrupt Pokémon GO strings safely', () => {
    const fresh = createInitialAppState();
    expect(fresh.myHundo.filter.dexEntries).toEqual([]);
    expect(fresh.myShiny.filter.dexEntries).toEqual([]);
    expect(createEmptyHundoState().filter.dexEntries).toEqual([]);
    expect(createEmptyShinyState().filter.dexEntries).toEqual([]);

    // Empty / whitespace / weird semicolons / out-of-range dex numbers don't crash
    const weird = parsePogoFilter('  000 ; 9999 ; ; 025 , //gorra ; & && !4* & !variocolor  ');
    expect(weird.config.dexEntries).toEqual([{ dexId: 25, notes: ['gorra'] }]);
    expect(weird.warnings.some((w) => w.code === 'INVALID_DEX')).toBe(true);

    const serialized = serializePogoFilter(weird.config);
    expect(evaluatePogoSearch(serialized, { dex: 25 })).toBe(true);
    expect(evaluatePogoSearch(serialized, { dex: 25, iv100: true })).toBe(false);
    expect(evaluatePogoSearch(serialized, { dex: 25, shiny: true })).toBe(false);
  });
});
