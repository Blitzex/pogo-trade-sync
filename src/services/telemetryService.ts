import { APP_INFO } from '../config/appInfo';
import { getBackendProvider } from './backend/BackendRegistry';
import { clearNativeTelemetryQueue, getNativeTelemetryQueue } from './floatingOverlayService';
import type { BackendMode } from '../types/appTypes';

const LAST_FLUSH_KEY = 'tradesync_telemetry_last_flush_v1';
const FLUSH_INTERVAL_MS = 6 * 60 * 60 * 1000; // 6 hours
const FLUSH_MIN_BATCH_SIZE = 5;

export async function getDiagnosticTelemetryCount(): Promise<number> {
  const q = await getNativeTelemetryQueue();
  return q.count;
}

export async function exportDiagnosticTelemetryJsonl(): Promise<{ count: number; jsonl: string }> {
  const q = await getNativeTelemetryQueue();
  return {
    count: q.count,
    jsonl: q.entries.join('\n'),
  };
}

export async function clearDiagnosticTelemetry(): Promise<void> {
  await clearNativeTelemetryQueue();
}

/**
 * Checks whether the local JSONL scanner telemetry queue should be flushed in background
 * (every 24h or when >= 25 scans are queued). Strictly respects telemetryOptOut and routes
 * exclusively through BackendProvider (never sends plaintext to public relays).
 */
export async function maybeFlushDiagnosticTelemetry(options: {
  telemetryOptOut?: boolean;
  backendMode?: BackendMode;
  customBackendUrl?: string;
}): Promise<{ flushed: boolean; count: number }> {
  if (options.telemetryOptOut) return { flushed: false, count: 0 };

  const queue = await getNativeTelemetryQueue();
  if (queue.count === 0) return { flushed: false, count: 0 };

  let lastFlush = 0;
  try {
    lastFlush = Number(localStorage.getItem(LAST_FLUSH_KEY) || '0');
  } catch {
    // ignore
  }

  const dueByTime = Date.now() - lastFlush >= FLUSH_INTERVAL_MS;
  const dueByCount = queue.count >= FLUSH_MIN_BATCH_SIZE;
  if (!dueByTime && !dueByCount) {
    return { flushed: false, count: queue.count };
  }

  const provider = getBackendProvider(options.backendMode, options.customBackendUrl);
  const res = await provider.telemetry.sendBatch({
    appVersion: APP_INFO.versionName,
    sentAt: Date.now(),
    entries: queue.entries,
  });

  if (res.uploaded) {
    await clearNativeTelemetryQueue();
    try {
      localStorage.setItem(LAST_FLUSH_KEY, String(Date.now()));
    } catch {
      // ignore
    }
    return { flushed: true, count: queue.count };
  }

  return { flushed: false, count: queue.count };
}

export async function flushDiagnosticTelemetryNow(options: {
  backendMode?: BackendMode;
  customBackendUrl?: string;
}): Promise<{ flushed: boolean; count: number; reason?: string }> {
  const queue = await getNativeTelemetryQueue();
  if (queue.count === 0) return { flushed: false, count: 0, reason: 'empty' };
  const provider = getBackendProvider(options.backendMode, options.customBackendUrl);
  const res = await provider.telemetry.sendBatch({
    appVersion: APP_INFO.versionName,
    sentAt: Date.now(),
    entries: queue.entries,
  });
  if (res.uploaded) {
    await clearNativeTelemetryQueue();
    try {
      localStorage.setItem(LAST_FLUSH_KEY, String(Date.now()));
    } catch {
      // ignore
    }
    return { flushed: true, count: queue.count };
  }
  return { flushed: false, count: queue.count, reason: res.reason };
}
