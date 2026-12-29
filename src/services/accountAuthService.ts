import { Capacitor } from '@capacitor/core';
import { Preferences } from '@capacitor/preferences';
import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import { normalizeProfileName, parseAndValidateBackup } from './storageService';
import type { AccountBackupPayload } from '../types/appTypes';
import { tr } from '../i18n/es';

const SESSION_STORAGE_KEY = 'tradesync_pg_auth_session_v1';
const VAULT_PBKDF2_ITERATIONS = 100_000;

export interface AccountSession {
  username: string;
  normalizedUsername: string;
  profileId: string;
  sessionToken: string;
  /** Locally derived AES-256-GCM key (hex). Never transmitted to the server. */
  vaultKeyHex: string;
  lastVaultSyncAt: number;
}

function isTestEnv(): boolean {
  return (
    typeof import.meta !== 'undefined' &&
    (import.meta as unknown as { env?: { MODE?: string } }).env?.MODE === 'test'
  );
}

function getApiBase(customUrl?: string): string {
  return (customUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(/\/+$/, '');
}

function bytesToHex(bytes: Uint8Array): string {
  return Array.from(bytes)
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
}

function hexToBytes(hex: string): Uint8Array<ArrayBuffer> {
  const buf = new ArrayBuffer(hex.length / 2);
  const out = new Uint8Array(buf);
  for (let i = 0; i < out.length; i++) {
    out[i] = parseInt(hex.slice(i * 2, i * 2 + 2), 16);
  }
  return out;
}

function bytesToBase64(bytes: Uint8Array): string {
  let binary = '';
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunk));
  }
  return btoa(binary);
}

function base64ToBytes(b64: string): Uint8Array<ArrayBuffer> {
  const binary = atob(b64);
  const buf = new ArrayBuffer(binary.length);
  const out = new Uint8Array(buf);
  for (let i = 0; i < binary.length; i++) {
    out[i] = binary.charCodeAt(i);
  }
  return out;
}

/**
 * Derives a dedicated 256-bit AES-GCM vault encryption key locally from the user's password + username.
 * This key NEVER leaves the device: the server only ever stores the encrypted vault ciphertext.
 */
export async function deriveVaultKeyHex(password: string, username: string): Promise<string> {
  const norm = normalizeProfileName(username);
  const enc = new TextEncoder();
  const keyMat = await crypto.subtle.importKey(
    'raw',
    enc.encode(password),
    { name: 'PBKDF2' },
    false,
    ['deriveBits']
  );
  const bits = await crypto.subtle.deriveBits(
    {
      name: 'PBKDF2',
      salt: enc.encode(`tradesync-pg-vault-v1:${norm}`),
      iterations: VAULT_PBKDF2_ITERATIONS,
      hash: 'SHA-256',
    },
    keyMat,
    256
  );
  return bytesToHex(new Uint8Array(bits));
}

export async function encryptVaultPayload(plaintextJson: string, vaultKeyHex: string): Promise<string> {
  const key = await crypto.subtle.importKey(
    'raw',
    hexToBytes(vaultKeyHex),
    { name: 'AES-GCM' },
    false,
    ['encrypt']
  );
  const ivBuf = new ArrayBuffer(12);
  const iv = new Uint8Array(ivBuf);
  crypto.getRandomValues(iv);
  const encrypted = await crypto.subtle.encrypt(
    { name: 'AES-GCM', iv },
    key,
    new TextEncoder().encode(plaintextJson)
  );
  return `v1:${bytesToBase64(iv)}:${bytesToBase64(new Uint8Array(encrypted))}`;
}

export async function decryptVaultPayload(cipher: string, vaultKeyHex: string): Promise<string | null> {
  if (!cipher || !cipher.startsWith('v1:')) return null;
  const parts = cipher.split(':');
  if (parts.length !== 3) return null;
  try {
    const iv = base64ToBytes(parts[1]);
    const ct = base64ToBytes(parts[2]);
    const key = await crypto.subtle.importKey(
      'raw',
      hexToBytes(vaultKeyHex),
      { name: 'AES-GCM' },
      false,
      ['decrypt']
    );
    const plainBuf = await crypto.subtle.decrypt({ name: 'AES-GCM', iv }, key, ct);
    return new TextDecoder().decode(plainBuf);
  } catch {
    return null;
  }
}

export function loadAccountSessionSync(): AccountSession | null {
  try {
    if (typeof localStorage === 'undefined') return null;
    const raw = localStorage.getItem(SESSION_STORAGE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as Partial<AccountSession>;
    if (parsed?.username && parsed?.sessionToken && parsed?.vaultKeyHex) {
      return {
        username: parsed.username,
        normalizedUsername: parsed.normalizedUsername || normalizeProfileName(parsed.username),
        profileId: parsed.profileId || '',
        sessionToken: parsed.sessionToken,
        vaultKeyHex: parsed.vaultKeyHex,
        lastVaultSyncAt: Number(parsed.lastVaultSyncAt) || 0,
      };
    }
  } catch {
    // ignore storage errors
  }
  return null;
}

export async function loadAccountSession(): Promise<AccountSession | null> {
  const fromLocal = loadAccountSessionSync();
  if (fromLocal) return fromLocal;
  try {
    if (Capacitor.isNativePlatform()) {
      const { value } = await Preferences.get({ key: SESSION_STORAGE_KEY });
      if (value) {
        try {
          localStorage.setItem(SESSION_STORAGE_KEY, value);
        } catch {
          // ignore
        }
        return JSON.parse(value) as AccountSession;
      }
    }
  } catch {
    // ignore
  }
  return null;
}

export async function saveAccountSession(session: AccountSession): Promise<void> {
  const raw = JSON.stringify(session);
  try {
    if (typeof localStorage !== 'undefined') {
      localStorage.setItem(SESSION_STORAGE_KEY, raw);
    }
  } catch {
    // ignore
  }
  try {
    if (Capacitor.isNativePlatform()) {
      await Preferences.set({ key: SESSION_STORAGE_KEY, value: raw });
    }
  } catch {
    // ignore
  }
}

export async function clearAccountSession(): Promise<void> {
  try {
    if (typeof localStorage !== 'undefined') {
      localStorage.removeItem(SESSION_STORAGE_KEY);
    }
  } catch {
    // ignore
  }
  try {
    if (Capacitor.isNativePlatform()) {
      await Preferences.remove({ key: SESSION_STORAGE_KEY });
    }
  } catch {
    // ignore
  }
}

export function isSessionLinkedToProfile(
  session: AccountSession | null,
  username: string | undefined
): boolean {
  if (!session || !username) return false;
  return normalizeProfileName(session.username) === normalizeProfileName(username);
}

const PENDING_REFERRER_KEY = 'tradesync_pending_referrer_v1';

/**
 * Captures `?ref=<username>` from a shared invite URL and persists it locally until the user registers.
 */
export function captureReferrerFromUrl(): string {
  try {
    if (typeof window === 'undefined') return '';
    const url = new URL(window.location.href);
    const ref = (url.searchParams.get('ref') || '').replace(/^@+/, '').trim().slice(0, 32);
    if (ref.length >= 2) {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(PENDING_REFERRER_KEY, ref);
      }
      url.searchParams.delete('ref');
      try {
        window.history.replaceState({}, '', url.toString());
      } catch {
        // ignore history errors in sandboxed webviews
      }
      return ref;
    }
    if (typeof localStorage !== 'undefined') {
      return (localStorage.getItem(PENDING_REFERRER_KEY) || '').trim();
    }
  } catch {
    // ignore URL/storage errors
  }
  return '';
}

export function clearPendingReferrer(): void {
  try {
    if (typeof localStorage !== 'undefined') {
      localStorage.removeItem(PENDING_REFERRER_KEY);
    }
  } catch {
    // ignore
  }
}

export async function registerAccountWithPassword(params: {
  username: string;
  password: string;
  profileId: string;
  initialBackup?: AccountBackupPayload;
  referrerUsername?: string;
  serverUrl?: string;
}): Promise<{
  ok: boolean;
  session?: AccountSession;
  referredFriend?: string | null;
  error?: string;
  code?: string;
}> {
  const cleanUser = params.username.trim();
  const norm = normalizeProfileName(cleanUser);
  if (norm.length < 2) {
    return {
      ok: false,
      error: tr(
        'El usuario debe tener al menos 2 caracteres.',
        'Username must be at least 2 characters.'
      ),
    };
  }
  if (params.password.length < 6) {
    return {
      ok: false,
      error: tr(
        'La contraseña debe tener al menos 6 caracteres.',
        'Password must be at least 6 characters.'
      ),
    };
  }

  const vaultKeyHex = await deriveVaultKeyHex(params.password, cleanUser);
  const vaultCipher = params.initialBackup
    ? await encryptVaultPayload(JSON.stringify(params.initialBackup), vaultKeyHex)
    : undefined;

  if (isTestEnv()) {
    const testSession: AccountSession = {
      username: cleanUser,
      normalizedUsername: norm,
      profileId: params.profileId,
      sessionToken: `test-token-${norm}`,
      vaultKeyHex,
      lastVaultSyncAt: Date.now(),
    };
    await saveAccountSession(testSession);
    return { ok: true, session: testSession };
  }

  try {
    const cleanRef = (params.referrerUsername || '').replace(/^@+/, '').trim().slice(0, 32);
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: cleanUser,
        password: params.password,
        profileId: params.profileId,
        vaultCipher,
        ...(cleanRef.length >= 2 ? { referrerUsername: cleanRef } : {}),
      }),
    });
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      sessionToken?: string;
      username?: string;
      normalizedUsername?: string;
      profileId?: string;
      vaultUpdatedAt?: number;
      referredFriend?: string | null;
      error?: string;
      message?: string;
    };

    if (!res.ok || !data.ok || !data.sessionToken) {
      return {
        ok: false,
        code: data.error,
        error:
          data.message ||
          tr(
            'No se pudo registrar la cuenta en el servidor.',
            'Could not register account on the server.'
          ),
      };
    }

    const session: AccountSession = {
      username: data.username || cleanUser,
      normalizedUsername: data.normalizedUsername || norm,
      profileId: data.profileId || params.profileId,
      sessionToken: data.sessionToken,
      vaultKeyHex,
      lastVaultSyncAt: data.vaultUpdatedAt || Date.now(),
    };
    await saveAccountSession(session);
    return { ok: true, session, referredFriend: data.referredFriend ?? null };
  } catch {
    return {
      ok: false,
      code: 'network_error',
      error: tr(
        'Sin conexión con el servidor. Comprueba tu internet e inténtalo de nuevo.',
        'No connection to server. Check your internet and try again.'
      ),
    };
  }
}

export async function loginAccountWithPassword(params: {
  username: string;
  password: string;
  serverUrl?: string;
}): Promise<{
  ok: boolean;
  session?: AccountSession;
  restoredBackup?: AccountBackupPayload;
  error?: string;
}> {
  const cleanUser = params.username.trim();
  const norm = normalizeProfileName(cleanUser);
  if (norm.length < 2 || !params.password) {
    return {
      ok: false,
      error: tr('Introduce tu usuario y contraseña.', 'Enter your username and password.'),
    };
  }

  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: cleanUser, password: params.password }),
    });
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      sessionToken?: string;
      username?: string;
      normalizedUsername?: string;
      profileId?: string;
      vaultCipher?: string | null;
      vaultUpdatedAt?: number;
      message?: string;
    };

    if (!res.ok || !data.ok || !data.sessionToken) {
      return {
        ok: false,
        error:
          data.message ||
          tr('Usuario o contraseña incorrectos.', 'Incorrect username or password.'),
      };
    }

    const displayUser = data.username || cleanUser;
    const vaultKeyHex = await deriveVaultKeyHex(params.password, displayUser);

    let restoredBackup: AccountBackupPayload | undefined;
    if (data.vaultCipher) {
      const plain = await decryptVaultPayload(data.vaultCipher, vaultKeyHex);
      if (plain) {
        const parsed = parseAndValidateBackup(plain);
        if (parsed.ok) {
          restoredBackup = parsed.payload;
        }
      }
    }

    const session: AccountSession = {
      username: displayUser,
      normalizedUsername: data.normalizedUsername || norm,
      profileId: data.profileId || restoredBackup?.profile.id || `p-${norm}`,
      sessionToken: data.sessionToken,
      vaultKeyHex,
      lastVaultSyncAt: data.vaultUpdatedAt || 0,
    };
    await saveAccountSession(session);
    return { ok: true, session, restoredBackup };
  } catch {
    return {
      ok: false,
      error: tr(
        'No se pudo conectar con el servidor para iniciar sesión.',
        'Could not connect to the server to sign in.'
      ),
    };
  }
}

export async function syncEncryptedVaultNow(
  backup: AccountBackupPayload,
  serverUrl?: string
): Promise<{ ok: boolean; syncedAt?: number }> {
  if (isTestEnv()) return { ok: true, syncedAt: Date.now() };
  const session = await loadAccountSession();
  if (!session || !isSessionLinkedToProfile(session, backup.profile.username)) {
    return { ok: false };
  }
  try {
    const vaultCipher = await encryptVaultPayload(JSON.stringify(backup), session.vaultKeyHex);
    const updatedAt = Date.now();
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/auth/vault`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${session.sessionToken}`,
      },
      body: JSON.stringify({ vaultCipher, updatedAt }),
    });
    if (!res.ok) return { ok: false };
    const nextSession: AccountSession = { ...session, lastVaultSyncAt: updatedAt };
    await saveAccountSession(nextSession);
    return { ok: true, syncedAt: updatedAt };
  } catch {
    return { ok: false };
  }
}

export async function changeAccountPassword(params: {
  currentPassword: string;
  newPassword: string;
  currentBackup: AccountBackupPayload;
  serverUrl?: string;
}): Promise<{ ok: boolean; session?: AccountSession; error?: string }> {
  const session = await loadAccountSession();
  if (!session) {
    return {
      ok: false,
      error: tr(
        'No hay ninguna cuenta vinculada en este móvil.',
        'No account is linked on this device.'
      ),
    };
  }
  if (params.newPassword.length < 6) {
    return {
      ok: false,
      error: tr(
        'La nueva contraseña debe tener al menos 6 caracteres.',
        'New password must be at least 6 characters.'
      ),
    };
  }
  try {
    const nextVaultKeyHex = await deriveVaultKeyHex(params.newPassword, session.username);
    const newVaultCipher = await encryptVaultPayload(
      JSON.stringify(params.currentBackup),
      nextVaultKeyHex
    );
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/auth/change-password`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${session.sessionToken}`,
      },
      body: JSON.stringify({
        currentPassword: params.currentPassword,
        newPassword: params.newPassword,
        newVaultCipher,
      }),
    });
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      sessionToken?: string;
      message?: string;
    };
    if (!res.ok || !data.ok || !data.sessionToken) {
      return {
        ok: false,
        error:
          data.message ||
          tr('No se pudo cambiar la contraseña.', 'Could not change password.'),
      };
    }
    const nextSession: AccountSession = {
      ...session,
      sessionToken: data.sessionToken,
      vaultKeyHex: nextVaultKeyHex,
      lastVaultSyncAt: Date.now(),
    };
    await saveAccountSession(nextSession);
    return { ok: true, session: nextSession };
  } catch {
    return {
      ok: false,
      error: tr('Sin conexión con el servidor.', 'No connection to server.'),
    };
  }
}

export async function logoutAccountSession(serverUrl?: string): Promise<void> {
  const session = await loadAccountSession();
  await clearAccountSession();
  if (!session || isTestEnv()) return;
  try {
    await fetch(`${getApiBase(serverUrl)}/api/v1/auth/logout`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${session.sessionToken}` },
    });
  } catch {
    // ignore network failures on logout
  }
}

/**
 * Permanently deletes the user's cloud account, encrypted vault, sessions, friendships,
 * Vivillon directory listing, and radar sightings on the server, then clears the local session.
 */
export async function deleteAccountPermanently(params: {
  password?: string;
  serverUrl?: string;
}): Promise<{ ok: boolean; error?: string }> {
  const session = await loadAccountSession();
  if (!session) {
    // Local-only profile without cloud account: clear local session cleanly
    await clearAccountSession();
    return { ok: true };
  }
  if (isTestEnv()) {
    await clearAccountSession();
    return { ok: true };
  }
  try {
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/auth/account`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${session.sessionToken}`,
      },
      body: JSON.stringify({ password: params.password ?? '' }),
    });
    const data = (await res.json().catch(() => ({}))) as {
      ok?: boolean;
      message?: string;
    };
    if (!res.ok || !data.ok) {
      return {
        ok: false,
        error:
          data.message ||
          tr('No se pudo eliminar la cuenta.', 'Could not delete the account.'),
      };
    }
    await clearAccountSession();
    return { ok: true };
  } catch {
    return {
      ok: false,
      error: tr('Sin conexión con el servidor.', 'No connection to server.'),
    };
  }
}

/**
 * Checks if the user's encrypted cloud vault on the server is newer than the local device
 * (e.g. edited from another phone/tablet) and decrypts it automatically on startup.
 */
export async function pullNewerEncryptedVaultIfAvailable(
  localLastSyncedAt: number,
  serverUrl?: string
): Promise<{ backup: AccountBackupPayload; vaultUpdatedAt: number } | null> {
  if (isTestEnv()) return null;
  const session = await loadAccountSession();
  if (!session) return null;
  try {
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/auth/vault`, {
      method: 'GET',
      headers: { Authorization: `Bearer ${session.sessionToken}` },
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const data = (await res.json()) as {
      ok?: boolean;
      vaultCipher?: string | null;
      vaultUpdatedAt?: number;
    };
    const remoteAt = Number(data.vaultUpdatedAt) || 0;
    if (!data.ok || !data.vaultCipher || remoteAt <= Math.max(localLastSyncedAt, session.lastVaultSyncAt)) {
      return null;
    }
    const plain = await decryptVaultPayload(data.vaultCipher, session.vaultKeyHex);
    if (!plain) return null;
    const parsed = parseAndValidateBackup(plain);
    if (!parsed.ok) return null;
    await saveAccountSession({ ...session, lastVaultSyncAt: remoteAt });
    return { backup: parsed.payload, vaultUpdatedAt: remoteAt };
  } catch {
    return null;
  }
}
