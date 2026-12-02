/**
 * Zero-config end-to-end encryption & deterministic room key derivation
 * for instant in-app cross-network sync (no external accounts or servers required).
 */

const ROOM_PREFIXES = [
  'PIKA',
  'CHAR',
  'BULB',
  'MEW',
  'EEVEE',
  'SNOR',
  'GENG',
  'LUGIA',
  'RAYQ',
  'LUCA',
  'GARCH',
  'UMBR',
];

// Ambiguity-free alphabet (no 0/O, 1/I/L)
const CODE_ALPHABET = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';

export function generateFriendlyRoomCode(): string {
  const bytes = new Uint8Array(5);
  globalThis.crypto.getRandomValues(bytes);
  const prefix = ROOM_PREFIXES[bytes[0] % ROOM_PREFIXES.length];
  let suffix = '';
  for (let i = 1; i <= 4; i++) {
    suffix += CODE_ALPHABET[bytes[i] % CODE_ALPHABET.length];
  }
  return `${prefix}-${suffix}`;
}

export function normalizeRoomCode(raw: string): string {
  return raw
    .trim()
    .toUpperCase()
    .replace(/\s+/g, '-')
    .replace(/[^A-Z0-9-]/g, '');
}

async function sha256Bytes(input: string): Promise<Uint8Array> {
  const data = new TextEncoder().encode(input);
  const hashBuffer = await globalThis.crypto.subtle.digest('SHA-256', data);
  return new Uint8Array(hashBuffer);
}

function bytesToHex(bytes: Uint8Array): string {
  return Array.from(bytes)
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
}

function bytesToBase64(bytes: Uint8Array): string {
  if (typeof Buffer !== 'undefined') {
    return Buffer.from(bytes).toString('base64');
  }
  let binary = '';
  const chunkSize = 0x8000;
  for (let i = 0; i < bytes.length; i += chunkSize) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunkSize));
  }
  return btoa(binary);
}

function base64ToBytes(b64: string): Uint8Array {
  if (typeof Buffer !== 'undefined') {
    return new Uint8Array(Buffer.from(b64, 'base64'));
  }
  const binary = atob(b64);
  const out = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) {
    out[i] = binary.charCodeAt(i);
  }
  return out;
}

export interface RoomSecrets {
  normalizedCode: string;
  roomTag: string;
  aesKeyBytes: Uint8Array;
  memberSecretKey: Uint8Array;
}

export async function deriveRoomSecrets(
  roomCode: string,
  memberId: string
): Promise<RoomSecrets> {
  const normalizedCode = normalizeRoomCode(roomCode);
  const cleanMember = memberId
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9_-]/g, '-') || 'trainer';

  const [tagHash, aesKeyBytes, memberSecretKey] = await Promise.all([
    sha256Bytes(`pogo-trade-sync:v1:room-tag:${normalizedCode}`),
    sha256Bytes(`pogo-trade-sync:v1:aes-key:${normalizedCode}`),
    sha256Bytes(`pogo-trade-sync:v1:member-sk:${normalizedCode}:${cleanMember}`),
  ]);

  return {
    normalizedCode,
    roomTag: `pts1-${bytesToHex(tagHash).slice(0, 28)}`,
    aesKeyBytes,
    memberSecretKey,
  };
}

export async function encryptRoomPayload(
  plaintext: string,
  aesKeyBytes: Uint8Array
): Promise<string> {
  const iv = new Uint8Array(12);
  globalThis.crypto.getRandomValues(iv);

  const keyBuf = aesKeyBytes.slice().buffer;
  const cryptoKey = await globalThis.crypto.subtle.importKey(
    'raw',
    keyBuf,
    { name: 'AES-GCM' },
    false,
    ['encrypt']
  );

  const encoded = new TextEncoder().encode(plaintext);
  const cipherBuffer = await globalThis.crypto.subtle.encrypt(
    { name: 'AES-GCM', iv },
    cryptoKey,
    encoded
  );

  const cipherBytes = new Uint8Array(cipherBuffer);
  const combined = new Uint8Array(iv.length + cipherBytes.length);
  combined.set(iv, 0);
  combined.set(cipherBytes, iv.length);

  return `v1:${bytesToBase64(combined)}`;
}

export async function decryptRoomPayload(
  ciphertext: string,
  aesKeyBytes: Uint8Array
): Promise<string | null> {
  try {
    if (!ciphertext.startsWith('v1:')) return null;
    const combined = base64ToBytes(ciphertext.slice(3));
    if (combined.length < 13) return null;

    const iv = combined.slice(0, 12);
    const data = combined.slice(12);

    const keyBuf = aesKeyBytes.slice().buffer;
    const cryptoKey = await globalThis.crypto.subtle.importKey(
      'raw',
      keyBuf,
      { name: 'AES-GCM' },
      false,
      ['decrypt']
    );

    const plainBuffer = await globalThis.crypto.subtle.decrypt(
      { name: 'AES-GCM', iv },
      cryptoKey,
      data
    );
    return new TextDecoder().decode(plainBuffer);
  } catch {
    return null;
  }
}
