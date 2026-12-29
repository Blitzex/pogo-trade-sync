import { Capacitor } from '@capacitor/core';
import { getPlayBillingStatus } from './playBillingService';

export type DistributionChannel = 'playStore' | 'sideload' | 'web';

const CHANNEL_CACHE_KEY = 'tradesync_distribution_channel_v1';

type ChannelListener = (channel: DistributionChannel) => void;
const listeners = new Set<ChannelListener>();

let cachedChannel: DistributionChannel | null = null;
let initPromise: Promise<DistributionChannel> | null = null;

function readInitialChannel(): DistributionChannel {
  if (!Capacitor.isNativePlatform() || Capacitor.getPlatform() !== 'android') {
    return 'web';
  }
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      const saved = window.localStorage.getItem(CHANNEL_CACHE_KEY);
      if (saved === 'playStore' || saved === 'sideload') {
        return saved;
      }
    }
  } catch {
    // ignore restricted storage
  }
  return 'sideload';
}

export function getDistributionChannel(): DistributionChannel {
  if (cachedChannel === null) {
    cachedChannel = readInitialChannel();
  }
  return cachedChannel;
}

export function isPlayStoreChannel(): boolean {
  return getDistributionChannel() === 'playStore';
}

export function subscribeDistributionChannel(listener: ChannelListener): () => void {
  listeners.add(listener);
  return () => {
    listeners.delete(listener);
  };
}

/**
 * Resolves the active native Android distribution channel (`playStore` vs `sideload`)
 * via the flavor-scoped PlayBilling plugin at app startup and caches it synchronously.
 */
export function initDistributionChannel(): Promise<DistributionChannel> {
  if (initPromise) return initPromise;
  initPromise = (async () => {
    if (!Capacitor.isNativePlatform() || Capacitor.getPlatform() !== 'android') {
      cachedChannel = 'web';
      return 'web';
    }
    try {
      const st = await getPlayBillingStatus();
      const next: DistributionChannel =
        st.channel === 'playStore' || st.available ? 'playStore' : 'sideload';
      const changed = cachedChannel !== next;
      cachedChannel = next;
      try {
        if (typeof window !== 'undefined' && window.localStorage) {
          window.localStorage.setItem(CHANNEL_CACHE_KEY, next);
        }
      } catch {
        // ignore storage errors
      }
      if (changed) {
        for (const fn of listeners) {
          try {
            fn(next);
          } catch {
            // isolate subscriber errors
          }
        }
      }
      return next;
    } catch {
      return getDistributionChannel();
    }
  })();
  return initPromise;
}
