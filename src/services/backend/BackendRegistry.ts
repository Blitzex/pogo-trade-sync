import type { BackendMode } from '../../types/appTypes';
import type { BackendProviderBundle } from './BackendTypes';
import { RelayBackendProvider } from './RelayBackendProvider';
import { createCustomServerBackendProvider } from './CustomServerBackendProvider';

/** Official free-tier Cloudflare Workers + D1 backend for TradeSync PG */
export const DEFAULT_TRADESYNC_SERVER_URL =
  'https://tradesync-pg-api.tradesync-pg-server.workers.dev';

let activeMode: BackendMode = 'custom_server';
let activeCustomUrl: string = DEFAULT_TRADESYNC_SERVER_URL;

export function setActiveBackendSettings(mode?: BackendMode, customServerUrl?: string): void {
  activeMode = mode ?? 'custom_server';
  activeCustomUrl = customServerUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL;
}

export function getBackendProvider(
  mode?: BackendMode,
  customServerUrl?: string
): BackendProviderBundle {
  const effectiveMode = mode ?? activeMode;
  const effectiveUrl = (customServerUrl !== undefined ? customServerUrl : activeCustomUrl).trim();
  if (effectiveMode === 'custom_server' && effectiveUrl) {
    return createCustomServerBackendProvider(effectiveUrl);
  }
  return RelayBackendProvider;
}
