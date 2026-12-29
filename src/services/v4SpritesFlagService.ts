/**
 * Temporary Developer-Controlled v4 Bespoke SVG Preview Flag.
 *
 * - Defaults to OFF (false) for every user so all players continue seeing the standard sprites.
 * - Controlled exclusively from Developer Mode (@Blitzex) on the server per account:
 *   turning an account ON or OFF updates that account automatically on their next sync/open.
 * - Intentionally isolated in this single module so when v4.0 ships we can cleanly replace
 *   it with the hidden user toggle button.
 */
import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import type { AccountSession } from './accountAuthService';
import { isPlayStoreChannel, subscribeDistributionChannel } from './distributionChannelService';

const STORAGE_KEY = 'tradesync_v4_sprites_enabled_v1';
const PLAYSTORE_CLASSIC_KEY = 'tradesync_playstore_classic_sprites_v1';

/**
 * Relative asset base URL for the bundled v4.3 bespoke SVG pack.
 * - On Android (Play Store .aab & sideload .apk): loaded directly from local compressed app assets (0 ms, 100% offline).
 * - On iPhone / Web PWA: loaded from the same origin and cached offline by the Service Worker.
 */
export const V4_SPRITES_CDN_BASE = './pg-sprites';

type FlagListener = (enabled: boolean) => void;
const listeners = new Set<FlagListener>();

let cachedSideloadV4: boolean | null = null;
let cachedPlayStoreClassic: boolean | null = null;

function notifyListeners(): void {
  const effective = isV4SpritesEnabled();
  for (const fn of listeners) {
    try {
      fn(effective);
    } catch {
      // isolate subscriber errors
    }
  }
}

subscribeDistributionChannel(() => {
  notifyListeners();
});

function readStoredFlag(key: string): boolean {
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      return window.localStorage.getItem(key) === '1';
    }
  } catch {
    // ignore restricted storage
  }
  return false;
}

export function isPlayStoreClassicSpritesEnabled(): boolean {
  if (cachedPlayStoreClassic === null) {
    cachedPlayStoreClassic = readStoredFlag(PLAYSTORE_CLASSIC_KEY);
  }
  return cachedPlayStoreClassic;
}

export function setPlayStoreClassicSpritesEnabled(enabled: boolean): void {
  const next = Boolean(enabled);
  const changed = cachedPlayStoreClassic !== next;
  cachedPlayStoreClassic = next;
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      if (next) {
        window.localStorage.setItem(PLAYSTORE_CLASSIC_KEY, '1');
      } else {
        window.localStorage.removeItem(PLAYSTORE_CLASSIC_KEY);
      }
    }
  } catch {
    // ignore storage errors
  }
  if (changed) notifyListeners();
}

export function isV4SpritesEnabled(): boolean {
  // On Google Play Store builds, bespoke v4.3 SVGs are ON by default for every user;
  // only accounts explicitly enabled by @Blitzex switch to classic sprites.
  if (isPlayStoreChannel()) {
    return !isPlayStoreClassicSpritesEnabled();
  }
  if (cachedSideloadV4 === null) {
    cachedSideloadV4 = readStoredFlag(STORAGE_KEY);
  }
  return cachedSideloadV4;
}

export function setV4SpritesEnabled(enabled: boolean): void {
  const next = Boolean(enabled);
  const changed = cachedSideloadV4 !== next;
  cachedSideloadV4 = next;
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      if (next) {
        window.localStorage.setItem(STORAGE_KEY, '1');
      } else {
        window.localStorage.removeItem(STORAGE_KEY);
      }
    }
  } catch {
    // ignore storage errors
  }
  if (changed) notifyListeners();
}

export function subscribeV4SpritesFlag(listener: FlagListener): () => void {
  listeners.add(listener);
  return () => {
    listeners.delete(listener);
  };
}

function variantSuffix(shiny: boolean): 'shiny' | 'normal' {
  return shiny ? 'shiny' : 'normal';
}

export function getV4BaseSpriteUrl(dexId: number, shiny = false): string {
  return `${V4_SPRITES_CDN_BASE}/svg/${String(dexId).padStart(4, '0')}-${variantSuffix(shiny)}.svg`;
}

export function getV4FormSpriteUrl(formId: string, shiny = false): string {
  return `${V4_SPRITES_CDN_BASE}/forms/${encodeURIComponent(formId)}-${variantSuffix(shiny)}.svg`;
}

export function getV4UnownSpriteUrl(letterId: string, shiny = false): string {
  const key = letterId.trim().toUpperCase();
  const slug = key === '!' ? 'EXCLAMATION' : key === '?' ? 'QUESTION' : key;
  return `${V4_SPRITES_CDN_BASE}/forms/f-201-${encodeURIComponent(slug)}-${variantSuffix(shiny)}.svg`;
}

export function getV4VivillonSpriteUrl(patternId: string, shiny = false): string {
  return `${V4_SPRITES_CDN_BASE}/forms/f-666-${encodeURIComponent(patternId)}-${variantSuffix(shiny)}.svg`;
}

export function getV4CostumeSpriteUrl(costumeId: string, shiny = false): string {
  return `${V4_SPRITES_CDN_BASE}/costumes/${encodeURIComponent(costumeId)}-${variantSuffix(shiny)}.svg`;
}

export function getV4MegaSpriteUrl(megaId: string, shiny = false): string {
  return `${V4_SPRITES_CDN_BASE}/megas/${encodeURIComponent(megaId)}-${variantSuffix(shiny)}.svg`;
}

export function getV4GigaSpriteUrl(gigaId: string, shiny = false): string {
  return `${V4_SPRITES_CDN_BASE}/gigamax/${encodeURIComponent(gigaId)}-${variantSuffix(shiny)}.svg`;
}

export function getV4TrainerAvatarUrl(avatarIdOrSlug: string): string {
  const slug = avatarIdOrSlug.replace(/^trainer:/, '').trim().toLowerCase();
  return `${V4_SPRITES_CDN_BASE}/trainers/${encodeURIComponent(slug)}.svg`;
}

/**
 * Admin-only server call (@Blitzex) to enable or disable v4 SVG preview for any account.
 */
export async function toggleAccountV4SpritesRemote(params: {
  session: AccountSession | null;
  targetNormalizedUsername: string;
  enabled: boolean;
  serverUrl?: string;
}): Promise<{ ok: boolean; testers?: string[]; error?: string }> {
  const base = (params.serverUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(/\/+$/, '');
  const headers: Record<string, string> = { 'Content-Type': 'application/json' };
  if (params.session?.sessionToken) {
    headers.Authorization = `Bearer ${params.session.sessionToken}`;
  }
  try {
    const res = await fetch(`${base}/api/v1/dev/v4-sprites/toggle`, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        normalizedUsername: params.targetNormalizedUsername.trim().toLowerCase(),
        enabled: Boolean(params.enabled),
      }),
    });
    const data = (await res.json().catch(() => null)) as
      | { ok?: boolean; testers?: string[]; error?: string }
      | null;
    if (!res.ok || !data?.ok) {
      return { ok: false, error: data?.error || `HTTP ${res.status}` };
    }
    return { ok: true, testers: Array.isArray(data.testers) ? data.testers : [] };
  } catch (err) {
    return { ok: false, error: err instanceof Error ? err.message : 'network_error' };
  }
}

/**
 * Admin-only server call (@Blitzex) to enable or disable classic sprites on Google Play Store builds
 * for any specific account (inverted: Play Store defaults to v4 bespoke SVGs).
 */
export async function toggleAccountClassicSpritesRemote(params: {
  session: AccountSession | null;
  targetNormalizedUsername: string;
  enabled: boolean;
  serverUrl?: string;
}): Promise<{ ok: boolean; testers?: string[]; error?: string }> {
  const base = (params.serverUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(/\/+$/, '');
  const headers: Record<string, string> = { 'Content-Type': 'application/json' };
  if (params.session?.sessionToken) {
    headers.Authorization = `Bearer ${params.session.sessionToken}`;
  }
  try {
    const res = await fetch(`${base}/api/v1/dev/classic-sprites/toggle`, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        normalizedUsername: params.targetNormalizedUsername.trim().toLowerCase(),
        enabled: Boolean(params.enabled),
      }),
    });
    const data = (await res.json().catch(() => null)) as
      | { ok?: boolean; testers?: string[]; error?: string }
      | null;
    if (!res.ok || !data?.ok) {
      return { ok: false, error: data?.error || `HTTP ${res.status}` };
    }
    return { ok: true, testers: Array.isArray(data.testers) ? data.testers : [] };
  } catch (err) {
    return { ok: false, error: err instanceof Error ? err.message : 'network_error' };
  }
}
