import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import type { MemberSnapshot } from '../types/appTypes';
import type { AccountSession } from './accountAuthService';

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

export interface FriendsStateResponse {
  ok: boolean;
  myFriendCode: string;
  friends: ServerFriendRecord[];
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

function buildAuthHeaders(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
}): Record<string, string> {
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    'X-Trainer-Username': params.username,
    'X-Trainer-Profile-Id': params.profileId,
  };
  if (params.session?.sessionToken) {
    headers.Authorization = `Bearer ${params.session.sessionToken}`;
  }
  return headers;
}

/**
 * Fetches the user's permanent 8-digit TradeSync Friend Code (XXXX-XXXX) and ALL mutual friends
 * with their live synced snapshots in a single request (zero rooms needed).
 */
export async function fetchFriendsState(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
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
  legacyRoomCode?: string;
  serverUrl?: string;
}): Promise<{ ok: boolean; myFriendCode?: string }> {
  if (isTestEnv()) return { ok: true };
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/my-snapshot`, {
      method: 'PUT',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({
        snapshot: params.snapshot,
        legacyRoom: params.legacyRoomCode?.trim() || undefined,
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
 * Adds a mutual friend by their 8-digit TradeSync Friend Code (XXXX-XXXX),
 * their @username, or their 12-digit Pokémon GO friend code.
 */
export async function addFriendByQuery(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  query: string;
  serverUrl?: string;
}): Promise<{ ok: boolean; friend?: ServerFriendRecord; message?: string }> {
  if (isTestEnv()) {
    return { ok: false, message: 'No disponible en modo test.' };
  }
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/friends/add`, {
      method: 'POST',
      headers: buildAuthHeaders(params),
      body: JSON.stringify({ query: params.query.trim() }),
    });
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      friend?: ServerFriendRecord;
      message?: string;
    };
    if (!res.ok || !data.ok) {
      return {
        ok: false,
        message: data.message || 'No se pudo añadir al amigo. Comprueba el código o usuario.',
      };
    }
    return { ok: true, friend: data.friend };
  } catch {
    return {
      ok: false,
      message: 'Sin conexión con el servidor. Comprueba tu internet e inténtalo de nuevo.',
    };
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
