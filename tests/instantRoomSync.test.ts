import { describe, it, expect, vi } from 'vitest';
import {
  decryptRoomPayload,
  deriveRoomSecrets,
  encryptRoomPayload,
  generateFriendlyRoomCode,
  normalizeRoomCode,
} from '../src/sync/roomCrypto';
import { RoomSyncClient } from '../src/sync/syncEngine';

describe('Room Code Generation, AES-256-GCM Crypto & Dedicated Server Sync', () => {
  it('generates clean typo-free room codes and encrypts/decrypts payloads with AES-256-GCM', async () => {
    const code = generateFriendlyRoomCode();
    expect(code).toMatch(/^[A-Z]+-[23456789ABCDEFGHJKMNPQRSTUVWXYZ]{4}$/);
    expect(normalizeRoomCode(`  ${code.toLowerCase()}  `)).toBe(code);

    const secretsA = await deriveRoomSecrets(code, 'trainer-a');
    const secretsSameRoomFriend = await deriveRoomSecrets(code, 'trainer-b');
    const secretsWrongRoom = await deriveRoomSecrets('OTRA-9999', 'intruso');

    expect(secretsA.roomTag).toBe(secretsSameRoomFriend.roomTag);
    expect(Array.from(secretsA.aesKeyBytes)).toEqual(Array.from(secretsSameRoomFriend.aesKeyBytes));
    expect(Array.from(secretsA.memberSecretKey)).not.toEqual(
      Array.from(secretsSameRoomFriend.memberSecretKey)
    );

    const secretJson = JSON.stringify({ pokemon: [26, 83, 664], note: 'privado' });
    const encrypted = await encryptRoomPayload(secretJson, secretsA.aesKeyBytes);

    expect(encrypted.startsWith('v1:')).toBe(true);
    expect(encrypted).not.toContain('privado');

    const decrypted = await decryptRoomPayload(encrypted, secretsSameRoomFriend.aesKeyBytes);
    expect(decrypted).toBe(secretJson);

    const wrongDecrypt = await decryptRoomPayload(encrypted, secretsWrongRoom.aesKeyBytes);
    expect(wrongDecrypt).toBeNull();
  });

  it('automatically routes legacy instant room configs to the dedicated server and refreshes on foreground return', async () => {
    const fetchMock = vi.fn().mockResolvedValue({
      ok: true,
      json: async () => ({}),
    });
    vi.stubGlobal('fetch', fetchMock);

    const statuses: string[] = [];
    const client = new RoomSyncClient(
      {
        mode: 'instant',
        endpointUrl: '',
        roomCode: 'PIKA-7K4M',
        authSecret: '',
        pollIntervalMs: 60_000,
      },
      'trainer-a',
      {
        onStatusChange: (st) => statuses.push(st),
        onMembersSnapshot: () => {},
        onRemoteUpdate: () => {},
      }
    );

    client.start();
    await new Promise((r) => setTimeout(r, 30));

    expect(fetchMock).toHaveBeenCalledTimes(1);
    expect(String(fetchMock.mock.calls[0][0])).toContain(
      'tradesync-pg-api.tradesync-pg-server.workers.dev/rooms/pika-7k4m/members.json'
    );
    expect(statuses).toContain('live');

    // Simulate returning from Pokémon GO to foreground -> immediate refresh
    Object.defineProperty(document, 'hidden', { value: false, configurable: true });
    document.dispatchEvent(new Event('visibilitychange'));
    await new Promise((r) => setTimeout(r, 30));
    expect(fetchMock.mock.calls.length).toBeGreaterThanOrEqual(2);

    client.stop();
    vi.unstubAllGlobals();
  });
});
