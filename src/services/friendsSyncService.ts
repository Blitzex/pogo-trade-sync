import { Capacitor } from '@capacitor/core';
import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import { FALLBACK_APP_VERSION } from './updaterService';
import type { MemberSnapshot } from '../types/appTypes';
import type { AccountSession } from './accountAuthService';
import { tr } from '../i18n/es';

export interface ServerFriendRecord {
  normalizedUsername: string;
  username: string;
  profileId: string;
  friendCode: string;
  pogoFriendCode: string;
  lastOnlineAt: number;
  snapshotUpdatedAt: number;
  snapshot: MemberSnapshot | null;
  addedAt: number;
}

export interface IncomingFriendRequest {
  normalizedUsername: string;
  username: string;
  friendCode: string;
  team?: string;
  trainerLevel?: number;
  vivillonPatternId?: string;
  createdAt: number;
}

export interface OutgoingFriendRequest {
  normalizedUsername: string;
  username: string;
  friendCode: string;
  createdAt: number;
}

export interface FriendsStateResponse {
  ok: boolean;
  myFriendCode: string;
  friends: ServerFriendRecord[];
  incomingRequests?: IncomingFriendRequest[];
  outgoingRequests?: OutgoingFriendRequest[];
  /** Temporary admin-controlled v4 bespoke SVG preview flag for this account (sideload/web) */
  v4SpritesEnabled?: boolean;
  /** Admin-controlled classic sprites override for Play Store builds (Play Store defaults to v4 SVGs) */
  classicSpritesEnabled?: boolean;
}

function isTestEnv(): boolean {
  return (
    typeof import.meta !== 'undefined' &&
    Boolean((import.meta as unknown as { env?: { MODE?: string } }).env?.MODE === 'test')
  );
}

function getApiBase(serverUrl?: string): string {
  return (serverUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(/\/+$/, '');
}

/**
 * Returns clean non-invasive client platform, device model label, and installed app version
 * so the Developer Mode accounts view shows which device & APK/PWA version each profile runs on.
 */
export function getClientDeviceMetadata(appVersionName?: string): {
  appVersion: string;
  devicePlatform: 'android' | 'ios' | 'web';
  deviceLabel: string;
} {
  const version = (appVersionName || FALLBACK_APP_VERSION.versionName || '').trim();
  const ua = typeof navigator !== 'undefined' ? navigator.userAgent || '' : '';
  const isStandalonePwa =
    typeof window !== 'undefined' &&
    (Boolean((navigator as unknown as { standalone?: boolean }).standalone) ||
      Boolean(window.matchMedia?.('(display-mode: standalone)')?.matches));

  const nativePlat = Capacitor.getPlatform();
  if (nativePlat === 'android') {
    const modelMatch = ua.match(/Android\s+([\d.]+);\s*([^;)]+?)(?:\s+Build\/|[;)])/i);
    const androidVer = modelMatch?.[1] || '';
    const model = modelMatch?.[2]?.trim() || '';
    const cleanModel = model && model !== 'K' ? model : '';
    const label = cleanModel
      ? `Android ${androidVer ? `${androidVer} - ` : ''}${cleanModel}`
      : androidVer
        ? `Android ${androidVer} (APK)`
        : 'Android (APK)';
    return { appVersion: version, devicePlatform: 'android', deviceLabel: label.slice(0, 64) };
  }

  if (nativePlat === 'ios' || /iPhone|iPad|iPod/i.test(ua)) {
    const isIpad = /iPad/i.test(ua);
    const iosMatch = ua.match(/OS\s+([\d_]+)/i);
    const iosVer = iosMatch ? iosMatch[1].replace(/_/g, '.') : '';
    const dev = isIpad ? 'iPad' : 'iPhone';
    const mode = isStandalonePwa ? 'PWA' : 'Safari';
    const label = `${dev}${iosVer ? ` iOS ${iosVer}` : ''} (${mode})`;
    return { appVersion: version, devicePlatform: 'ios', deviceLabel: label.slice(0, 64) };
  }

  if (/Android/i.test(ua)) {
    return {
      appVersion: version,
      devicePlatform: 'android',
      deviceLabel: isStandalonePwa ? 'Android (PWA)' : 'Android (Web)',
    };
  }

  const os = /Windows/i.test(ua)
    ? 'Windows'
    : /Mac OS X|Macintosh/i.test(ua)
      ? 'macOS'
      : /Linux/i.test(ua)
        ? 'Linux'
        : tr('Navegador', 'Browser');
  return {
    appVersion: version,
    devicePlatform: 'web',
    deviceLabel: `PC / Web (${os})`,
  };
}

function buildAuthHeaders(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  appVersionName?: string;
}): Record<string, string> {
  const meta = getClientDeviceMetadata(params.appVersionName);
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    'X-Trainer-Username': params.username,
    'X-Trainer-Profile-Id': params.profileId,
    'X-App-Version': meta.appVersion,
    'X-Device-Platform': meta.devicePlatform,
    'X-Device-Label': meta.deviceLabel,
  };
  if (params.session?.sessionToken) {
    headers.Authorization = `Bearer ${params.session.sessionToken}`;
  }
  return headers;
}

/**
 * Fetches the user's permanent 8-digit TradeSync Friend Code (XXXX-XXXX), ALL accepted mutual
 * friends with live snapshots, plus pending incoming & outgoing friend requests.
 */
export async function fetchFriendsState(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  appVersionName?: string;
  legacyRoomCode?: string;
  serverUrl?: string;
}): Promise<FriendsStateResponse | null> {
  if (isTestEnv()) return null;
  try {
    const qs = params.legacyRoomCode?.trim()
      ? `?legacyRoom=${encodeURIComponent(params.legacyRoomCode.trim())}`
      : '';
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/state${qs}`, {
      method: 'GET',
      headers: buildAuthHeaders(params),
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const data = (await res.json()) as FriendsStateResponse;
    if (!data?.ok) return null;
    return data;
  } catch {
    return null;
  }
}

/**
 * Publishes the trainer's latest lists & presence directly to their personal Friend Profile on the server
 * so every mutual friend sees updates automatically without sharing a room.
 */
export async function pushMyFriendSnapshot(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  snapshot: MemberSnapshot;
  appVersionName?: string;
  legacyRoomCode?: string;
  serverUrl?: string;
}): Promise<{ ok: boolean; myFriendCode?: string }> {
  if (isTestEnv()) return { ok: true };
  try {
    const meta = getClientDeviceMetadata(params.appVersionName);
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/my-snapshot`, {
      method: 'PUT',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({
        snapshot: params.snapshot,
        legacyRoom: params.legacyRoomCode?.trim() || undefined,
        appVersion: meta.appVersion,
        devicePlatform: meta.devicePlatform,
        deviceLabel: meta.deviceLabel,
      }),
    });
    if (!res.ok) return { ok: false };
    const data = (await res.json()) as { ok?: boolean; myFriendCode?: string };
    return { ok: Boolean(data.ok), myFriendCode: data.myFriendCode };
  } catch {
    return { ok: false };
  }
}

/**
 * Sends a friend request by 8-digit TradeSync Friend Code (XXXX-XXXX), @username,
 * or 12-digit Pokémon GO code. If the other trainer had already requested you, accepts automatically.
 */
export async function addFriendByQuery(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  query: string;
  serverUrl?: string;
}): Promise<{
  ok: boolean;
  status?: 'requested' | 'accepted' | 'already_friends';
  targetUsername?: string;
  friend?: ServerFriendRecord;
  message?: string;
}> {
  if (isTestEnv()) {
    return { ok: false, message: tr('No disponible en modo test.', 'Not available in test mode.') };
  }
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/add`, {
      method: 'POST',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({ query: params.query.trim() }),
    });
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      status?: 'requested' | 'accepted' | 'already_friends';
      targetUsername?: string;
      friend?: ServerFriendRecord;
      message?: string;
    };
    if (!res.ok || !data.ok) {
      return {
        ok: false,
        message:
          data.message ||
          tr(
            'No se pudo enviar la solicitud. Comprueba el código o usuario.',
            'Could not send request. Check the code or username.'
          ),
      };
    }
    return {
      ok: true,
      status: data.status ?? (data.friend ? 'accepted' : 'requested'),
      targetUsername: data.targetUsername,
      friend: data.friend,
      message: data.message,
    };
  } catch {
    return {
      ok: false,
      message: tr(
        'Sin conexión con el servidor. Comprueba tu internet e inténtalo de nuevo.',
        'No connection to server. Check your internet and try again.'
      ),
    };
  }
}

/** Accepts a pending incoming friend request. */
export async function acceptFriendRequest(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  requesterNormalizedUsername: string;
  serverUrl?: string;
}): Promise<boolean> {
  if (isTestEnv()) return true;
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/requests/accept`, {
      method: 'POST',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({ requesterNormalizedUsername: params.requesterNormalizedUsername }),
    });
    return res.ok;
  } catch {
    return false;
  }
}

/** Declines an incoming friend request or cancels an outgoing request. */
export async function declineFriendRequest(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  targetNormalizedUsername: string;
  direction: 'incoming' | 'outgoing';
  serverUrl?: string;
}): Promise<boolean> {
  if (isTestEnv()) return true;
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/requests/decline`, {
      method: 'POST',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({
        username: params.targetNormalizedUsername,
        direction: params.direction,
      }),
    });
    return res.ok;
  } catch {
    return false;
  }
}

/**
 * Removes a friendship symmetrically on the server.
 */
export async function removeServerFriend(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  targetNormalizedUsername: string;
  serverUrl?: string;
}): Promise<boolean> {
  if (isTestEnv()) return true;
  try {
    const res = await fetch(
      `${getApiBase(params.serverUrl)}/api/v1/friends/${encodeURIComponent(params.targetNormalizedUsername)}`,
      {
        method: 'DELETE',
        headers: buildAuthHeaders(params),
      }
    );
    return res.ok;
  } catch {
    return false;
  }
}

export interface DiscoverTrainerItem {
  normalizedUsername: string;
  username: string;
  friendCode: string;
  team?: string;
  trainerLevel?: number;
  vivillonPatternId?: string;
  avatarId?: string;
  lastOnlineAt: number;
  mutualFriendsCount: number;
  mutualFriendNames: string[];
  wantedHundoCount: number;
  wantedShinyCount: number;
  requestPending: boolean;
}

export async function fetchDiscoverTrainers(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  serverUrl?: string;
}): Promise<{
  friendsOfFriends: DiscoverTrainerItem[];
  mostActive: DiscoverTrainerItem[];
} | null> {
  if (isTestEnv() || !params.username.trim()) return null;
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/discover`, {
      method: 'GET',
      headers: buildAuthHeaders(params),
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const data = (await res.json()) as {
      ok?: boolean;
      friendsOfFriends?: DiscoverTrainerItem[];
      mostActive?: DiscoverTrainerItem[];
    };
    if (!data.ok) return null;
    return {
      friendsOfFriends: Array.isArray(data.friendsOfFriends) ? data.friendsOfFriends : [],
      mostActive: Array.isArray(data.mostActive) ? data.mostActive : [],
    };
  } catch {
    return null;
  }
}

export async function fetchRemotePostcardOverrides(
  serverUrl?: string
): Promise<Record<string, string> | null> {
  if (isTestEnv()) return null;
  try {
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/vivillon/overrides`, {
      method: 'GET',
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { ok?: boolean; overrides?: Record<string, string> };
    return data.ok && data.overrides ? data.overrides : null;
  } catch {
    return null;
  }
}

export async function saveRemotePostcardOverride(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  locationKey: string;
  patternId: string;
  appVersion?: string;
  serverUrl?: string;
}): Promise<{
  ok: boolean;
  status?: 'applied' | 'confirmed' | 'disputed';
  currentPatternId?: string;
}> {
  if (isTestEnv()) return { ok: true, status: 'applied', currentPatternId: params.patternId };
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/vivillon/overrides`, {
      method: 'POST',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({
        locationKey: params.locationKey,
        patternId: params.patternId,
        appVersion: params.appVersion ?? '',
      }),
    });
    if (!res.ok) return { ok: false };
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      status?: 'applied' | 'confirmed' | 'disputed';
      patternId?: string;
    };
    return {
      ok: true,
      status: data.status ?? 'applied',
      currentPatternId: data.patternId ?? params.patternId,
    };
  } catch {
    return { ok: false };
  }
}

export interface SharedFriendshipXpItem {
  friendNormalizedUsername: string;
  targetTier: string;
  pointsRemaining: number;
  isLuckyFriend: boolean;
  updatedAt: number;
  updatedBy: string;
}

export async function fetchSharedFriendshipXp(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  serverUrl?: string;
}): Promise<SharedFriendshipXpItem[] | null> {
  if (isTestEnv() || !params.username.trim()) return null;
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/xp-sync`, {
      method: 'GET',
      headers: buildAuthHeaders(params),
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { ok?: boolean; items?: SharedFriendshipXpItem[] };
    return data.ok && Array.isArray(data.items) ? data.items : null;
  } catch {
    return null;
  }
}

export async function pushSharedFriendshipXp(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  friendNormalizedUsername: string;
  targetTier: string;
  pointsRemaining: number;
  isLuckyFriend: boolean;
  updatedAt: number;
  serverUrl?: string;
}): Promise<boolean> {
  if (isTestEnv()) return true;
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/xp-sync`, {
      method: 'PUT',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({
        friendNormalizedUsername: params.friendNormalizedUsername,
        targetTier: params.targetTier,
        pointsRemaining: params.pointsRemaining,
        isLuckyFriend: params.isLuckyFriend,
        updatedAt: params.updatedAt,
      }),
    });
    return res.ok;
  } catch {
    return false;
  }
}
