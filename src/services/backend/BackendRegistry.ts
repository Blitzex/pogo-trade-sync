import type { BackendMode } from '../../types/appTypes';
import type { BackendProviderBundle } from './BackendTypes';
import { createCustomServerBackendProvider } from './CustomServerBackendProvider';

/** Official free-tier Cloudflare Workers + D1 backend for TradeSync PG (mandatory from v3.1.4+) */
export const DEFAULT_TRADESYNC_SERVER_URL =
  'https://tradesync-pg-api.tradesync-pg-server.workers.dev';

let activeCustomUrl: string = DEFAULT_TRADESYNC_SERVER_URL;

export function setActiveBackendSettings(_mode?: BackendMode, customServerUrl?: string): void {
  activeCustomUrl = customServerUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL;
}

/**
 * Always resolves to TradeSync PG's dedicated Cloudflare Workers + D1 server.
 * Legacy public relays have been permanently retired in v3.1.4 so every trainer shares
 * the exact same reliable backend without being able to revert to obsolete relays.
 */
export function getBackendProvider(
  _mode?: BackendMode,
  customServerUrl?: string
): BackendProviderBundle {
  const effectiveUrl = (
    customServerUrl !== undefined && customServerUrl.trim()
      ? customServerUrl
      : activeCustomUrl
  ).trim() || DEFAULT_TRADESYNC_SERVER_URL;
  return createCustomServerBackendProvider(effectiveUrl);
}
