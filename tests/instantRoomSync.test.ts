import { describe, it, expect, afterEach } from 'vitest';
import {
  decryptRoomPayload,
  deriveRoomSecrets,
  encryptRoomPayload,
  generateFriendlyRoomCode,
  normalizeRoomCode,
} from '../src/sync/roomCrypto';
import { InstantRoomSyncClient } from '../src/sync/instantRoomSync';
import {
  createHundoStateFromCode,
  createDefaultShinyState,
} from '../src/services/storageService';
import type { MemberSnapshot } from '../src/types/appTypes';

describe('Zero-Config Instant Room Crypto & End-to-End Live Relay Sync', () => {
  const cleanups: (() => void)[] = [];

  afterEach(() => {
    for (const fn of cleanups) fn();
    cleanups.length = 0;
  });

  it('generates clean typo-free room codes and encrypts/decrypts payloads with AES-256-GCM', async () => {
    const code = generateFriendlyRoomCode();
    expect(code).toMatch(/^[A-Z]+-[23456789ABCDEFGHJKMNPQRSTUVWXYZ]{4}$/);
    expect(normalizeRoomCode(`  ${code.toLowerCase()}  `)).toBe(code);

    const secretsA = await deriveRoomSecrets(code, 'blitzex');
    const secretsSameRoomFriend = await deriveRoomSecrets(code, 'elsirescopeta');
    const secretsWrongRoom = await deriveRoomSecrets('OTRA-9999', 'intruso');

    // Same room derives same AES key & room tag, but different member signing keys
    expect(secretsA.roomTag).toBe(secretsSameRoomFriend.roomTag);
    expect(Array.from(secretsA.aesKeyBytes)).toEqual(Array.from(secretsSameRoomFriend.aesKeyBytes));
    expect(Array.from(secretsA.memberSecretKey)).not.toEqual(
      Array.from(secretsSameRoomFriend.memberSecretKey)
    );

    const secretJson = JSON.stringify({ pokemon: [26, 83, 664], note: 'secreto-madrid' });
    const encrypted = await encryptRoomPayload(secretJson, secretsA.aesKeyBytes);

    // Ciphertext hides plaintext completely
    expect(encrypted.startsWith('v1:')).toBe(true);
    expect(encrypted).not.toContain('secreto-madrid');

    // Friend in same room decrypts cleanly
    const decrypted = await decryptRoomPayload(encrypted, secretsSameRoomFriend.aesKeyBytes);
    expect(decrypted).toBe(secretJson);

    // Wrong room cannot decrypt
    const wrongDecrypt = await decryptRoomPayload(encrypted, secretsWrongRoom.aesKeyBytes);
    expect(wrongDecrypt).toBeNull();
  });

  it('syncs Blitzex (Madrid) and ElSirEscopeta (Sevilla) in real time over live encrypted relays with ZERO external setup', async () => {
    const roomCode = generateFriendlyRoomCode();
    const relays = ['wss://relay.damus.io', 'wss://nos.lol'];

    let sevillaSawBlitzex: MemberSnapshot | null = null;
    let madridSawSevilla: MemberSnapshot | null = null;
    let madridConnected = false;
    let sevillaConnected = false;

    const madrid = new InstantRoomSyncClient(
      roomCode,
      'blitzex',
      {
        onStatusChange: (st) => {
          if (st === 'live') madridConnected = true;
        },
        onSnapshotReceived: (memberId, snap, isOwn) => {
          if (!isOwn && memberId === 'elsirescopeta') {
            madridSawSevilla = snap;
          }
        },
      },
      relays
    );

    const sevilla = new InstantRoomSyncClient(
      roomCode,
      'elsirescopeta',
      {
        onStatusChange: (st) => {
          if (st === 'live') sevillaConnected = true;
        },
        onSnapshotReceived: (memberId, snap, isOwn) => {
          if (!isOwn && memberId === 'blitzex') {
            sevillaSawBlitzex = snap;
          }
        },
      },
      relays
    );

    cleanups.push(() => madrid.stop(), () => sevilla.stop());

    await Promise.all([madrid.start(), sevilla.start()]);

    // Wait for WebSocket connection on both devices
    await new Promise<void>((resolve, reject) => {
      const deadline = Date.now() + 8000;
      const timer = setInterval(() => {
        if (madridConnected && sevillaConnected) {
          clearInterval(timer);
          resolve();
        } else if (Date.now() > deadline) {
          clearInterval(timer);
          reject(new Error('Timed out connecting to live relays'));
        }
      }, 100);
    });

    // Madrid publishes his list
    const blitzexSnap: MemberSnapshot = {
      profile: { id: 'blitzex', username: 'Blitzex', city: 'Madrid', team: 'mystic', createdAt: Date.now() },
      hundo: createHundoStateFromCode('025,026,133,664,665,666'),
      shiny: createDefaultShinyState(),
      updatedAt: Date.now(),
      version: 2,
    };
    blitzexSnap.hundo.costumeStatuses['snorlax-chaqueta'] = 'obtained';
    expect(await madrid.pushSnapshot(blitzexSnap)).toBe(true);

    // Sevilla publishes his list with Floral Vivillon excluded
    const escopetaSnap: MemberSnapshot = {
      profile: { id: 'elsirescopeta', username: 'ElSirEscopeta', city: 'Sevilla', team: 'valor', createdAt: Date.now() },
      hundo: createHundoStateFromCode('025,026,133,664,665,666'),
      shiny: createDefaultShinyState(),
      updatedAt: Date.now(),
      version: 2,
    };
    escopetaSnap.hundo.filter.excludedVivillon['meadow'] = 'Floral';
    expect(await sevilla.pushSnapshot(escopetaSnap)).toBe(true);

    // Verify both devices receive each other's encrypted updates in real time!
    await new Promise<void>((resolve, reject) => {
      const deadline = Date.now() + 8000;
      const timer = setInterval(() => {
        if (sevillaSawBlitzex && madridSawSevilla) {
          clearInterval(timer);
          resolve();
        } else if (Date.now() > deadline) {
          clearInterval(timer);
          reject(
            new Error(
              `Timed out waiting for live cross-device sync (sevillaSawBlitzex=${Boolean(
                sevillaSawBlitzex
              )}, madridSawSevilla=${Boolean(madridSawSevilla)})`
            )
          );
        }
      }, 100);
    });

    expect(sevillaSawBlitzex!.profile.username).toBe('Blitzex');
    expect(sevillaSawBlitzex!.hundo.costumeStatuses['snorlax-chaqueta']).toBe('obtained');
    expect(madridSawSevilla!.profile.username).toBe('ElSirEscopeta');
    expect(madridSawSevilla!.hundo.filter.excludedVivillon['meadow']).toBe('Floral');
  }, 20000);
});
