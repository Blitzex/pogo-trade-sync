import type { BackendMode } from '../../types/appTypes';
import type { BackendProviderBundle } from './BackendTypes';
import { RelayBackendProvider } from './RelayBackendProvider';
import { createCustomServerBackendProvider } from './CustomServerBackendProvider';

export function getBackendProvider(
  mode: BackendMode = 'relay',
  customServerUrl = ''
): BackendProviderBundle {
  if (mode === 'custom_server' && customServerUrl.trim()) {
    return createCustomServerBackendProvider(customServerUrl);
  }
  return RelayBackendProvider;
}
