/**
 * Friendly code generator & normalizer (kept minimal for legacy backup compatibility).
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
