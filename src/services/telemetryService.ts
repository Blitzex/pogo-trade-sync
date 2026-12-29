import { APP_INFO } from '../config/appInfo';
import { getBackendProvider } from './backend/BackendRegistry';
import { clearNativeTelemetryQueue, getNativeTelemetryQueue } from './floatingOverlayService';
import { isIOSPlatform, isStandalonePwa } from './updaterService';
import type { AppLanguage, BackendMode } from '../types/appTypes';

const LAST_FLUSH_KEY = 'tradesync_telemetry_last_flush_v1';
const WEB_TELEMETRY_QUEUE_KEY = 'tradesync_web_telemetry_queue_v1';
const STORAGE_STATE_KEY = 'pogo_trade_sync_state_v1';
const MAX_WEB_QUEUE_SIZE = 100;
const FLUSH_INTERVAL_MS = 6 * 60 * 60 * 1000; // 6 hours
const FLUSH_MIN_BATCH_SIZE = 5;

export interface WebScreenshotTelemetryInput {
  mode: 'iv' | 'xxl' | 'pvp' | 'friend_text';
  ok: boolean;
  lang: AppLanguage;
  dexId?: number;
  species?: string;
  formId?: string;
  iv?: string;
  h?: number;
  w?: number;
  xxl?: boolean;
  res?: string;
  imgSize?: string;
  filledAfterScan?: boolean;
  errOcr?: string;
}

function isTelemetryOptedOutLocally(): boolean {
  try {
    if (typeof localStorage === 'undefined') return false;
    const raw = localStorage.getItem(STORAGE_STATE_KEY);
    if (!raw) return false;
    const parsed = JSON.parse(raw) as { settings?: { telemetryOptOut?: boolean } };
    return Boolean(parsed?.settings?.telemetryOptOut);
  } catch {
    return false;
  }
}

function readWebTelemetryQueue(): string[] {
  try {
    if (typeof localStorage === 'undefined') return [];
    const raw = localStorage.getItem(WEB_TELEMETRY_QUEUE_KEY);
    if (!raw) return [];
    const arr = JSON.parse(raw);
    return Array.isArray(arr) ? arr.filter((x): x is string => typeof x === 'string') : [];
  } catch {
    return [];
  }
}

function writeWebTelemetryQueue(entries: string[]): void {
  try {
    if (typeof localStorage === 'undefined') return;
    if (entries.length === 0) {
      localStorage.removeItem(WEB_TELEMETRY_QUEUE_KEY);
      return;
    }
    localStorage.setItem(
      WEB_TELEMETRY_QUEUE_KEY,
      JSON.stringify(entries.slice(-MAX_WEB_QUEUE_SIZE))
    );
  } catch {
    // ignore storage quota errors
  }
}

function detectWebPlatformTag(): 'ios_pwa' | 'ios_web' | 'web' {
  if (isIOSPlatform()) {
    return isStandalonePwa() ? 'ios_pwa' : 'ios_web';
  }
  return 'web';
}

/**
 * Records a privacy-safe diagnostic telemetry entry from iPhone/Web screenshot scans
 * and their user-filled fields (species, regional form, height, weight, IVs, language,
 * image aspect ratio & bar metrics — zero images, zero trainer names/locations/PII).
 * Automatically flushes in background so Japanese/iOS samples arrive for parser tuning.
 */
export function recordWebScreenshotTelemetry(input: WebScreenshotTelemetryInput): void {
  if (isTelemetryOptedOutLocally()) return;

  const platform = detectWebPlatformTag();
  const modePrefix = isIOSPlatform() ? 'ios' : 'web';
  const modeTag = input.filledAfterScan
    ? `${modePrefix}_${input.mode}_fill`
    : `${modePrefix}_${input.mode}`;

  const payload: Record<string, unknown> = {
    ts: Date.now(),
    mode: modeTag,
    platform,
    lang: input.lang,
    dexId: input.dexId ?? 0,
    species: (input.species ?? '').slice(0, 64),
    ok: input.ok,
  };
  if (input.formId) payload.formId = input.formId.slice(0, 32);
  if (input.iv) payload.iv = input.iv.slice(0, 16);
  if (typeof input.h === 'number' && input.h > 0) payload.h = Number(input.h.toFixed(2));
  if (typeof input.w === 'number' && input.w > 0) payload.w = Number(input.w.toFixed(2));
  if (input.xxl) payload.xxl = true;
  if (input.res) payload.res = input.res.slice(0, 96);
  if (input.imgSize) payload.imgSize = input.imgSize.slice(0, 24);
  if (input.filledAfterScan) payload.filledAfterScan = true;
  if (input.errOcr) payload.errOcr = input.errOcr.slice(0, 320);

  const line = JSON.stringify(payload);
  const next = [...readWebTelemetryQueue(), line].slice(-MAX_WEB_QUEUE_SIZE);
  writeWebTelemetryQueue(next);

  // Fire-and-forget immediate upload for web/iPhone screenshot scans (keeps queue fresh without polling)
  void flushWebTelemetryQueueBestEffort();
}

async function flushWebTelemetryQueueBestEffort(): Promise<void> {
  if (isTelemetryOptedOutLocally()) return;
  const webEntries = readWebTelemetryQueue();
  if (webEntries.length === 0) return;
  try {
    const provider = getBackendProvider();
    const res = await provider.telemetry.sendBatch({
      appVersion: APP_INFO.versionName,
      sentAt: Date.now(),
      entries: webEntries,
    });
    if (res.uploaded) {
      // Remove only the entries that were sent (preserve any added mid-flight)
      const current = readWebTelemetryQueue();
      const remaining = current.slice(webEntries.length);
      writeWebTelemetryQueue(remaining);
    }
  } catch {
    // Offline or transient network error — stays queued safely in localStorage for next flush
  }
}

export async function getDiagnosticTelemetryCount(): Promise<number> {
  const q = await getNativeTelemetryQueue();
  return q.count + readWebTelemetryQueue().length;
}

export async function exportDiagnosticTelemetryJsonl(): Promise<{ count: number; jsonl: string }> {
  const q = await getNativeTelemetryQueue();
  const webEntries = readWebTelemetryQueue();
  const all = [...q.entries, ...webEntries];
  return {
    count: all.length,
    jsonl: all.join('\n'),
  };
}

export async function clearDiagnosticTelemetry(): Promise<void> {
  await clearNativeTelemetryQueue();
  writeWebTelemetryQueue([]);
}

/**
 * Checks whether the local JSONL scanner telemetry queue (Android native + iPhone/Web)
 * should be flushed in background. Strictly respects telemetryOptOut and routes
 * exclusively through BackendProvider.
 */
export async function maybeFlushDiagnosticTelemetry(options: {
  telemetryOptOut?: boolean;
  backendMode?: BackendMode;
  customBackendUrl?: string;
}): Promise<{ flushed: boolean; count: number }> {
  if (options.telemetryOptOut) return { flushed: false, count: 0 };

  const nativeQueue = await getNativeTelemetryQueue();
  const webEntries = readWebTelemetryQueue();
  const combined = [...nativeQueue.entries, ...webEntries];
  if (combined.length === 0) return { flushed: false, count: 0 };

  let lastFlush = 0;
  try {
    lastFlush = Number(localStorage.getItem(LAST_FLUSH_KEY) || '0');
  } catch {
    // ignore
  }

  const dueByTime = Date.now() - lastFlush >= FLUSH_INTERVAL_MS;
  const dueByCount = combined.length >= FLUSH_MIN_BATCH_SIZE || webEntries.length > 0;
  if (!dueByTime && !dueByCount) {
    return { flushed: false, count: combined.length };
  }

  const provider = getBackendProvider(options.backendMode, options.customBackendUrl);
  const res = await provider.telemetry.sendBatch({
    appVersion: APP_INFO.versionName,
    sentAt: Date.now(),
    entries: combined,
  });

  if (res.uploaded) {
    if (nativeQueue.count > 0) await clearNativeTelemetryQueue();
    if (webEntries.length > 0) {
      const remaining = readWebTelemetryQueue().slice(webEntries.length);
      writeWebTelemetryQueue(remaining);
    }
    try {
      localStorage.setItem(LAST_FLUSH_KEY, String(Date.now()));
    } catch {
      // ignore
    }
    return { flushed: true, count: combined.length };
  }

  return { flushed: false, count: combined.length };
}

export async function flushDiagnosticTelemetryNow(options: {
  backendMode?: BackendMode;
  customBackendUrl?: string;
}): Promise<{ flushed: boolean; count: number; reason?: string }> {
  const nativeQueue = await getNativeTelemetryQueue();
  const webEntries = readWebTelemetryQueue();
  const combined = [...nativeQueue.entries, ...webEntries];
  if (combined.length === 0) return { flushed: false, count: 0, reason: 'empty' };
  const provider = getBackendProvider(options.backendMode, options.customBackendUrl);
  const res = await provider.telemetry.sendBatch({
    appVersion: APP_INFO.versionName,
    sentAt: Date.now(),
    entries: combined,
  });
  if (res.uploaded) {
    if (nativeQueue.count > 0) await clearNativeTelemetryQueue();
    if (webEntries.length > 0) writeWebTelemetryQueue([]);
    try {
      localStorage.setItem(LAST_FLUSH_KEY, String(Date.now()));
    } catch {
      // ignore
    }
    return { flushed: true, count: combined.length };
  }
  return { flushed: false, count: combined.length, reason: res.reason };
}
