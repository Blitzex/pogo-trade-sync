import { describe, it, expect, afterEach } from 'vitest';
import type { AddressInfo } from 'node:net';
import {
  RoomSyncClient,
  decodeRoomInviteCode,
  encodeRoomInviteCode,
  type RemoteUpdateEvent,
} from '../src/sync/syncEngine';
import {
  buildBackupPayload,
  createDefaultShinyState,
  createHundoStateFromCode,
  createInitialAppState,
  parseAndValidateBackup,
} from '../src/services/storageService';
import type { MemberSnapshot, SyncRoomConfig } from '../src/types/appTypes';
import { createSyncRelayServer } from '../server/sync-relay.mjs';

describe('Room Invite Codes & Account Backup Migration', () => {
  it('encodes and decodes POGO-SYNC room invite codes cleanly', () => {
    const cfg: SyncRoomConfig = {
      mode: 'firebase',
      endpointUrl: 'https://mi-proyecto-rtdb.europe-west1.firebasedatabase.app/',
      roomCode: 'MADRID-SEVILLA',
      authSecret: 'clave123',
    };
    const code = encodeRoomInviteCode(cfg);
    expect(code.startsWith('POGO-SYNC:')).toBe(true);

    const decoded = decodeRoomInviteCode(code);
    expect(decoded.ok).toBe(true);
    if (decoded.ok) {
      expect(decoded.config.mode).toBe('firebase');
      expect(decoded.config.endpointUrl).toBe('https://mi-proyecto-rtdb.europe-west1.firebasedatabase.app');
      expect(decoded.config.roomCode).toBe('MADRID-SEVILLA');
      expect(decoded.config.authSecret).toBe('clave123');
    }

    expect(decodeRoomInviteCode('POGO-SYNC:not-base64!!!').ok).toBe(false);
    expect(decodeRoomInviteCode('ab').ok).toBe(false);
    const shortDecoded = decodeRoomInviteCode('pika-7k4m');
    expect(shortDecoded.ok).toBe(true);
    if (shortDecoded.ok) {
      expect(shortDecoded.config.mode).toBe('instant');
      expect(shortDecoded.config.roomCode).toBe('PIKA-7K4M');
    }
  });

  it('builds, validates, and restores full account JSON backups across devices', () => {
    const state = createInitialAppState();
    state.activeProfile = {
      id: 'blitzex',
      username: 'Blitzex',
      city: 'Madrid',
      team: 'mystic',
      createdAt: 1700000000000,
    };
    state.myHundo = createHundoStateFromCode('025,026,133,150,664,665,666&!4*&!variocolor');
    state.myHundo.costumeStatuses['snorlax-chaqueta'] = 'obtained';

    const payload = buildBackupPayload(state);
    const json = JSON.stringify(payload);

    const restored = parseAndValidateBackup(json);
    expect(restored.ok).toBe(true);
    if (restored.ok) {
      expect(restored.payload.profile.username).toBe('Blitzex');
      expect(restored.payload.hundo.costumeStatuses['snorlax-chaqueta']).toBe('obtained');
      expect(restored.payload.hundo.filter.dexEntries.length).toBe(7);
    }

    expect(parseAndValidateBackup('{not json').ok).toBe(false);
    expect(parseAndValidateBackup(JSON.stringify({ app: 'other' })).ok).toBe(false);
  });
});

describe('Two-Device Cross-Network Real-Time Sync (Madrid <-> Sevilla)', () => {
  let activeCleanup: (() => Promise<void>) | null = null;

  afterEach(async () => {
    if (activeCleanup) {
      await activeCleanup();
      activeCleanup = null;
    }
  });

  it('syncs filter, Vivillon, and costume changes between Blitzex (Madrid) and ElSirEscopeta (Sevilla) and recovers from network outage', async () => {
    const relay = createSyncRelayServer();
    await new Promise<void>((resolve) => relay.server.listen(0, '127.0.0.1', resolve));
    const { port } = relay.server.address() as AddressInfo;
    const baseUrl = `http://127.0.0.1:${port}`;

    const roomConfig: SyncRoomConfig = {
      mode: 'custom',
      endpointUrl: baseUrl,
      roomCode: 'MADRID-SEVILLA',
      pollIntervalMs: 3000,
    };

    const madridUpdates: RemoteUpdateEvent[] = [];
    let madridRemoteMap: Record<string, MemberSnapshot> = {};
    let sevillaRemoteMap: Record<string, MemberSnapshot> = {};

    const madridClient = new RoomSyncClient(roomConfig, 'blitzex', {
      onStatusChange: () => {},
      onMembersSnapshot: (m) => {
        madridRemoteMap = m;
      },
      onRemoteUpdate: (ev) => {
        madridUpdates.push(ev);
      },
    });

    const sevillaClient = new RoomSyncClient(roomConfig, 'elsirescopeta', {
      onStatusChange: () => {},
      onMembersSnapshot: (m) => {
        sevillaRemoteMap = m;
      },
      onRemoteUpdate: () => {},
    });

    activeCleanup = async () => {
      madridClient.stop();
      sevillaClient.stop();
      relay.closeAllSse();
      await new Promise<void>((resolve) => relay.server.close(() => resolve()));
    };

    // 1. Both devices start and push initial state
    const blitzexSnap: MemberSnapshot = {
      profile: { id: 'trainer-a', username: 'TrainerA', city: 'CiudadA', team: 'mystic', createdAt: 1000 },
      hundo: createHundoStateFromCode('025,026,133,664,665,666&!4*&!variocolor'),
      shiny: createDefaultShinyState(),
      updatedAt: 1000,
      version: 1,
    };
    const escopetaSnap: MemberSnapshot = {
      profile: { id: 'trainer-b', username: 'TrainerB', city: 'CiudadB', team: 'valor', createdAt: 1000 },
      hundo: createHundoStateFromCode('025,026,133,664,665,666&!4*&!variocolor'),
      shiny: createDefaultShinyState(),
      updatedAt: 1000,
      version: 1,
    };

    expect(await madridClient.pushSnapshot(blitzexSnap)).toBe(true);
    expect(await sevillaClient.pushSnapshot(escopetaSnap)).toBe(true);

    // Fetch initial room snapshots on both phones
    await madridClient.fetchOnce();
    await sevillaClient.fetchOnce();

    expect(madridRemoteMap['elsirescopeta']?.profile.username).toBe('TrainerB');
    expect(sevillaRemoteMap['blitzex']?.profile.username).toBe('TrainerA');

    // 2. Device B updates Hundo list (gets Floral Vivillon & removes #026 Raichu)
    const updatedEscopeta: MemberSnapshot = {
      ...escopetaSnap,
      hundo: {
        ...escopetaSnap.hundo,
        filter: {
          ...escopetaSnap.hundo.filter,
          dexEntries: escopetaSnap.hundo.filter.dexEntries.filter((e) => e.dexId !== 26),
          excludedVivillon: {
            ...escopetaSnap.hundo.filter.excludedVivillon,
            meadow: 'Floral',
          },
        },
        updatedAt: 2000,
      },
      updatedAt: 2000,
      version: 2,
    };
    expect(await sevillaClient.pushSnapshot(updatedEscopeta)).toBe(true);

    // Madrid receives the remote update with a human-readable notification summary!
    await madridClient.fetchOnce();
    expect(madridUpdates.length).toBe(1);
    expect(madridUpdates[0].summary).toContain('TrainerB');
    expect(madridUpdates[0].summary).toContain('Cienes');
    expect(madridRemoteMap['elsirescopeta'].hundo.filter.excludedVivillon['meadow']).toBe('Floral');

    // 3. Simulate network outage while Madrid edits a costume exception -> queued offline -> auto-flushed on reconnect
    relay.setOutage(true);
    const updatedBlitzex: MemberSnapshot = {
      ...blitzexSnap,
      hundo: {
        ...blitzexSnap.hundo,
        costumeStatuses: {
          ...blitzexSnap.hundo.costumeStatuses,
          'snorlax-cowboy': 'ignored',
        },
        updatedAt: 3000,
      },
      updatedAt: 3000,
      version: 2,
    };
    expect(await madridClient.pushSnapshot(updatedBlitzex)).toBe(false);

    // Network comes back -> Madrid fetches & automatically flushes queued write!
    relay.setOutage(false);
    await madridClient.fetchOnce();
    await sevillaClient.fetchOnce();

    expect(sevillaRemoteMap['blitzex'].hundo.costumeStatuses['snorlax-cowboy']).toBe('ignored');
  });
});
