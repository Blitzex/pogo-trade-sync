import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import { loadAccountSession } from './accountAuthService';

export interface DeveloperSocialItem {
  id: string;
  label: string;
  handle: string;
  url: string;
  enabled: boolean;
}

export interface DeveloperCardConfig {
  visible: boolean;
  role: string;
  description: string;
  showTrainerStats: boolean;
  socials: DeveloperSocialItem[];
  updatedAt: number;
}

export interface PublicDeveloperCard {
  username: string;
  role: string;
  description: string;
  appFriendCode: string;
  team: string;
  trainerLevel?: number;
  avatarId?: string;
  vivillonPatternId?: string;
  stats?: {
    hundoMissingCount: number;
    shinyMissingCount: number;
    shundosCount: number;
    nundosCount: number;
  };
  socials: DeveloperSocialItem[];
  updatedAt: number;
}

export type DeveloperFeedbackCategory = 'bug' | 'suggestion' | 'thanks' | 'vivillon_dispute';

export interface DeveloperFeedbackItem {
  id: string;
  senderUsername: string;
  category: DeveloperFeedbackCategory;
  message: string;
  appVersion: string;
  isRead: boolean;
  createdAt: number;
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
 * Public sanitized developer summary card (zero location, zero Pokémon GO code).
 * Returns `{ visible: false, card: null }` when Blitzex keeps credits hidden.
 */
export async function fetchPublicDeveloperCard(
  serverUrl?: string
): Promise<{ visible: boolean; card: PublicDeveloperCard | null }> {
  if (isTestEnv()) return { visible: false, card: null };
  try {
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/public/developer-card`, {
      cache: 'no-store',
    });
    if (!res.ok) return { visible: false, card: null };
    const data = (await res.json()) as {
      ok?: boolean;
      visible?: boolean;
      card?: PublicDeveloperCard | null;
    };
    return {
      visible: Boolean(data.visible),
      card: data.card ?? null,
    };
  } catch {
    return { visible: false, card: null };
  }
}

/** Blitzex-only authenticated fetch of credits config + live preview card. */
export async function fetchDevCreditsEditorState(
  serverUrl?: string
): Promise<{ ok: boolean; config?: DeveloperCardConfig; previewCard?: PublicDeveloperCard }> {
  if (isTestEnv()) return { ok: false };
  try {
    const session = await loadAccountSession();
    if (!session?.sessionToken) return { ok: false };
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/dev/credits`, {
      headers: { Authorization: `Bearer ${session.sessionToken}` },
      cache: 'no-store',
    });
    if (!res.ok) return { ok: false };
    return (await res.json()) as {
      ok: boolean;
      config?: DeveloperCardConfig;
      previewCard?: PublicDeveloperCard;
    };
  } catch {
    return { ok: false };
  }
}

/** Blitzex-only authenticated save of credits config (updates in real time for all users). */
export async function saveDevCreditsConfig(
  config: DeveloperCardConfig,
  serverUrl?: string
): Promise<{ ok: boolean; config?: DeveloperCardConfig; previewCard?: PublicDeveloperCard }> {
  if (isTestEnv()) return { ok: false };
  try {
    const session = await loadAccountSession();
    if (!session?.sessionToken) return { ok: false };
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/dev/credits`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${session.sessionToken}`,
      },
      body: JSON.stringify(config),
    });
    if (!res.ok) return { ok: false };
    return (await res.json()) as {
      ok: boolean;
      config?: DeveloperCardConfig;
      previewCard?: PublicDeveloperCard;
    };
  } catch {
    return { ok: false };
  }
}

/** Sends a private 1-way internal comment to the developer mailbox (NOT a chat). */
export async function submitDeveloperFeedback(params: {
  category: DeveloperFeedbackCategory;
  message: string;
  appVersion?: string;
  senderUsername?: string;
  serverUrl?: string;
}): Promise<{ ok: boolean; error?: string }> {
  if (isTestEnv()) return { ok: true };
  try {
    const session = await loadAccountSession();
    const headers: Record<string, string> = { 'Content-Type': 'application/json' };
    if (session?.sessionToken) {
      headers.Authorization = `Bearer ${session.sessionToken}`;
    }
    const res = await fetch(`${getApiBase(params.serverUrl)}/api/v1/public/developer-feedback`, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        category: params.category,
        message: params.message,
        appVersion: params.appVersion ?? '',
        senderUsername: params.senderUsername ?? '',
      }),
    });
    if (!res.ok) {
      const data = (await res.json().catch(() => null)) as { error?: string } | null;
      return { ok: false, error: data?.error || `HTTP ${res.status}` };
    }
    return { ok: true };
  } catch {
    return { ok: false, error: 'network_error' };
  }
}

/** Blitzex-only authenticated fetch of internal developer feedback comments. */
export async function fetchDevFeedbackList(
  serverUrl?: string
): Promise<{ ok: boolean; items: DeveloperFeedbackItem[] }> {
  if (isTestEnv()) return { ok: false, items: [] };
  try {
    const session = await loadAccountSession();
    if (!session?.sessionToken) return { ok: false, items: [] };
    const res = await fetch(`${getApiBase(serverUrl)}/api/v1/dev/feedback`, {
      headers: { Authorization: `Bearer ${session.sessionToken}` },
      cache: 'no-store',
    });
    if (!res.ok) return { ok: false, items: [] };
    const data = (await res.json()) as { ok?: boolean; items?: DeveloperFeedbackItem[] };
    return { ok: Boolean(data.ok), items: data.items ?? [] };
  } catch {
    return { ok: false, items: [] };
  }
}

/** Blitzex-only toggle read/unread status on a developer feedback message. */
export async function setDevFeedbackRead(
  id: string,
  isRead: boolean,
  serverUrl?: string
): Promise<boolean> {
  if (isTestEnv()) return false;
  try {
    const session = await loadAccountSession();
    if (!session?.sessionToken) return false;
    const res = await fetch(
      `${getApiBase(serverUrl)}/api/v1/dev/feedback/${encodeURIComponent(id)}`,
      {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${session.sessionToken}`,
        },
        body: JSON.stringify({ isRead }),
      }
    );
    return res.ok;
  } catch {
    return false;
  }
}

/** Blitzex-only permanent deletion of a developer feedback message. */
export async function deleteDevFeedbackItem(id: string, serverUrl?: string): Promise<boolean> {
  if (isTestEnv()) return false;
  try {
    const session = await loadAccountSession();
    if (!session?.sessionToken) return false;
    const res = await fetch(
      `${getApiBase(serverUrl)}/api/v1/dev/feedback/${encodeURIComponent(id)}`,
      {
        method: 'DELETE',
        headers: { Authorization: `Bearer ${session.sessionToken}` },
      }
    );
    return res.ok;
  } catch {
    return false;
  }
}
