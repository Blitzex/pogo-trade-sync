import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import type { AccountSession } from './accountAuthService';
import type { FriendSighting, SightingKind } from '../features/radar/sightingsEngine';

function isTestEnv(): boolean {
  return (
    typeof import.meta !== 'undefined' &&
    Boolean((import.meta as unknown as { env?: { MODE?: string } }).env?.MODE === 'test')
  );
}

function getApiBase(serverUrl?: string): string {
  return (serverUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(/\/+$/, '');
}

function buildHeaders(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
}): Record<string, string> {
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    'X-Profile-Name': params.username,
    'X-Profile-Id': params.profileId,
  };
  if (params.session?.sessionToken) {
    headers['Authorization'] = `Bearer ${params.session.sessionToken}`;
  }
  return headers;
}

export async function fetchFriendSightings(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  serverUrl?: string;
}): Promise<FriendSighting[] | null> {
  if (isTestEnv() || !params.username.trim()) return null;
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/sightings`, {
      method: 'GET',
      headers: buildHeaders(params),
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { ok?: boolean; sightings?: FriendSighting[] };
    if (!data.ok || !Array.isArray(data.sightings)) return null;
    return data.sightings;
  } catch {
    return null;
  }
}

export async function postFriendSighting(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  kind: SightingKind;
  dexId: number;
  pokemonName: string;
  lat: number;
  lng: number;
  taskText?: string;
  stopName?: string;
  note?: string;
  expiresAt?: number;
  serverUrl?: string;
}): Promise<{ ok: boolean; sighting?: FriendSighting; error?: string }> {
  if (isTestEnv()) return { ok: false, error: 'test_env' };
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/sightings`, {
      method: 'POST',
      headers: buildHeaders(params),
      body: JSON.stringify({
        kind: params.kind,
        dexId: params.dexId,
        pokemonName: params.pokemonName,
        lat: params.lat,
        lng: params.lng,
        taskText: params.taskText ?? '',
        stopName: params.stopName ?? '',
        note: params.note ?? '',
        expiresAt: params.expiresAt,
      }),
    });
    const data = (await res.json()) as {
      ok?: boolean;
      sighting?: FriendSighting;
      error?: string;
    };
    if (!res.ok || !data.ok) {
      return { ok: false, error: data.error || `HTTP ${res.status}` };
    }
    return { ok: true, sighting: data.sighting };
  } catch {
    return { ok: false, error: 'network_error' };
  }
}

export async function deleteFriendSighting(params: {
  session: AccountSession | null;
  username: string;
  profileId: string;
  sightingId: string;
  serverUrl?: string;
}): Promise<boolean> {
  if (isTestEnv()) return false;
  try {
    const res = await fetch(
      `${getApiBase(params.serverUrl)}/api/v1/sightings/${encodeURIComponent(params.sightingId)}`,
      {
        method: 'DELETE',
        headers: buildHeaders(params),
      }
    );
    return res.ok;
  } catch {
    return false;
  }
}
