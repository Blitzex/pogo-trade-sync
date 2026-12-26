import { Capacitor, registerPlugin, type PluginListenerHandle } from '@capacitor/core';
import { APP_INFO } from '../config/appInfo';
import { tr } from '../i18n/es';

export interface AppVersionInfo {
  versionCode: number;
  versionName: string;
  packageName: string;
}

export interface RemoteUpdateInfo {
  versionCode: number;
  versionName: string;
  apkUrl: string;
  changelog: string;
  publishedAt?: string;
  isDirectApk?: boolean;
}

export interface UpdateCheckResult {
  hasUpdate: boolean;
  current: AppVersionInfo;
  latest?: RemoteUpdateInfo;
  error?: string;
}

export interface DownloadProgressEvent {
  percent: number;
  downloadedBytes: number;
  totalBytes: number;
}

export interface BackgroundUpdaterStatus {
  notificationsGranted: boolean;
  updateChannelEnabled: boolean;
  ignoringBatteryOptimizations: boolean;
  jobScheduled: boolean;
  lastCheckAtMs: number;
  lastCheckSource: string;
  lastCheckResult: string;
  lastRemoteVersion: string;
  checkCount: number;
}

interface ApkUpdaterNativePlugin {
  getAppVersion(): Promise<AppVersionInfo>;
  canRequestPackageInstalls(): Promise<{ allowed: boolean }>;
  openInstallPermissionSettings(): Promise<void>;
  openAppBatterySettings(): Promise<void>;
  getBackgroundUpdaterStatus(): Promise<BackgroundUpdaterStatus>;
  runBackgroundCheckNow(): Promise<BackgroundUpdaterStatus>;
  downloadAndInstall(options: {
    apkUrl: string;
    fileName?: string;
  }): Promise<{ status: 'permission_required' | 'installer_launched'; message?: string; bytes?: number }>;
  addListener(
    eventName: 'downloadProgress',
    listenerFunc: (event: DownloadProgressEvent) => void
  ): Promise<PluginListenerHandle>;
}

const ApkUpdaterNative = registerPlugin<ApkUpdaterNativePlugin>('ApkUpdater');

export const DEFAULT_UPDATE_SOURCE = 'Blitzex/pogo-trade-sync';

export const FALLBACK_APP_VERSION: AppVersionInfo = {
  versionCode: APP_INFO.versionCode,
  versionName: APP_INFO.versionName,
  packageName: 'com.pogotradesync.app',
};

export function isIOSPlatform(): boolean {
  if (Capacitor.getPlatform() === 'ios') return true;
  if (typeof navigator !== 'undefined') {
    if (/iPad|iPhone|iPod/.test(navigator.userAgent)) return true;
    // Modern iPadOS reports MacIntel with multi-touch screen
    if (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1) return true;
  }
  return false;
}

export function isStandalonePwa(): boolean {
  if (Capacitor.isNativePlatform()) return true;
  if (typeof window === 'undefined') return false;
  const nav = window.navigator as Navigator & { standalone?: boolean };
  if (nav.standalone === true) return true;
  return Boolean(window.matchMedia?.('(display-mode: standalone)').matches);
}

export async function refreshPwaServiceWorker(): Promise<boolean> {
  if (typeof navigator === 'undefined' || !('serviceWorker' in navigator)) return false;
  try {
    const reg = await navigator.serviceWorker.getRegistration();
    if (!reg) return false;
    await reg.update();
    if (reg.waiting) {
      reg.waiting.postMessage({ type: 'SKIP_WAITING' });
    }
    return true;
  } catch {
    return false;
  }
}

export async function getBackgroundUpdaterStatus(): Promise<BackgroundUpdaterStatus | null> {
  if (!Capacitor.isNativePlatform()) return null;
  try {
    return await ApkUpdaterNative.getBackgroundUpdaterStatus();
  } catch {
    return null;
  }
}

export async function runBackgroundUpdaterCheckNow(): Promise<BackgroundUpdaterStatus | null> {
  if (!Capacitor.isNativePlatform()) return null;
  try {
    return await ApkUpdaterNative.runBackgroundCheckNow();
  } catch {
    return null;
  }
}

export async function openAppBatterySettings(): Promise<boolean> {
  if (!Capacitor.isNativePlatform()) return false;
  try {
    await ApkUpdaterNative.openAppBatterySettings();
    return true;
  } catch {
    return false;
  }
}

export async function getCurrentAppVersion(): Promise<AppVersionInfo> {
  if (Capacitor.isNativePlatform()) {
    try {
      return await ApkUpdaterNative.getAppVersion();
    } catch {
      return FALLBACK_APP_VERSION;
    }
  }
  return FALLBACK_APP_VERSION;
}

/**
 * Compares semver strings like "1.2.0" vs "1.1.0" (handles optional leading "v").
 * Returns >0 if a > b, <0 if a < b, 0 if equal.
 */
export function compareVersionNames(a: string, b: string): number {
  const parse = (v: string) =>
    v
      .trim()
      .replace(/^v/i, '')
      .split('.')
      .map((part) => parseInt(part.replace(/[^0-9].*$/, ''), 10) || 0);
  const pa = parse(a);
  const pb = parse(b);
  const len = Math.max(pa.length, pb.length);
  for (let i = 0; i < len; i++) {
    const diff = (pa[i] ?? 0) - (pb[i] ?? 0);
    if (diff !== 0) return diff;
  }
  return 0;
}

/**
 * Normalizes flexible user input into a fetchable update source:
 * - "usuario/repo" -> GitHub Releases API latest endpoint
 * - "https://github.com/usuario/repo" -> GitHub Releases API latest endpoint
 * - "https://.../PoGO-Trade-Sync.apk" -> Direct APK download
 * - "https://.../version.json" -> Custom JSON manifest
 */
export function normalizeUpdateSource(rawInput: string):
  | { kind: 'manifest'; url: string }
  | { kind: 'direct-apk'; url: string }
  | { kind: 'invalid'; error: string } {
  const trimmed = rawInput.trim();
  if (!trimmed) {
    return {
      kind: 'invalid',
      error: tr(
        'Introduce un repositorio (usuario/repo) o una URL.',
        'Enter a repository (user/repo) or URL.'
      ),
    };
  }

  // Shorthand GitHub "owner/repo"
  if (/^[a-zA-Z0-9_.-]+\/[a-zA-Z0-9_.-]+$/.test(trimmed)) {
    return {
      kind: 'manifest',
      url: `https://api.github.com/repos/${trimmed}/releases/latest`,
    };
  }

  // Full GitHub repo URL
  const ghMatch = trimmed.match(
    /^https?:\/\/github\.com\/([a-zA-Z0-9_.-]+)\/([a-zA-Z0-9_.-]+)(?:\/releases.*)?\/?$/i
  );
  if (ghMatch) {
    return {
      kind: 'manifest',
      url: `https://api.github.com/repos/${ghMatch[1]}/${ghMatch[2]}/releases/latest`,
    };
  }

  if (!/^https?:\/\//i.test(trimmed)) {
    return {
      kind: 'invalid',
      error: tr(
        'Escribe usuario/repositorio de GitHub o una URL que empiece por https://',
        'Enter a GitHub user/repo or a URL starting with https://'
      ),
    };
  }

  if (/\.apk(\?.*)?$/i.test(trimmed)) {
    return { kind: 'direct-apk', url: trimmed };
  }

  return { kind: 'manifest', url: trimmed };
}

/**
 * Parses either a GitHub Releases API JSON response OR a simple custom version.json manifest.
 */
export function parseUpdateManifest(
  data: unknown
): { ok: true; info: RemoteUpdateInfo } | { ok: false; error: string } {
  if (!data || typeof data !== 'object') {
    return {
      ok: false,
      error: tr(
        'El servidor no devolvió un JSON de versión válido.',
        'Server did not return a valid version JSON.'
      ),
    };
  }

  const obj = data as Record<string, unknown>;

  // Format 1: Custom version.json -> { versionCode, versionName, apkUrl, changelog }
  if (typeof obj.apkUrl === 'string' && obj.apkUrl.trim()) {
    const versionCode = Number(obj.versionCode) || 0;
    const versionName =
      typeof obj.versionName === 'string' && obj.versionName.trim()
        ? obj.versionName.trim()
        : `v${versionCode}`;
    const highlights = Array.isArray(obj.highlights)
      ? obj.highlights
          .filter((h): h is string => typeof h === 'string' && h.trim().length > 0)
          .map((h) => `- ${h.trim()}`)
      : [];
    const changelog =
      highlights.length > 0
        ? highlights.join('\n')
        : typeof obj.changelog === 'string' && obj.changelog.trim()
          ? obj.changelog.trim()
          : typeof obj.releaseNotes === 'string' && obj.releaseNotes.trim()
            ? obj.releaseNotes.trim()
            : '';
    return {
      ok: true,
      info: {
        versionCode,
        versionName,
        apkUrl: obj.apkUrl.trim(),
        changelog,
        publishedAt: typeof obj.publishedAt === 'string' ? obj.publishedAt : undefined,
      },
    };
  }

  // Format 2: GitHub Releases latest JSON
  if (typeof obj.tag_name === 'string' && Array.isArray(obj.assets)) {
    const apkAsset = (obj.assets as Array<Record<string, unknown>>).find(
      (a) =>
        typeof a.name === 'string' &&
        a.name.toLowerCase().endsWith('.apk') &&
        typeof a.browser_download_url === 'string'
    );
    if (!apkAsset) {
      return {
        ok: false,
        error: tr(
          `La release ${obj.tag_name} no contiene ningún archivo .apk adjunto.`,
          `Release ${obj.tag_name} has no attached .apk file.`
        ),
      };
    }

    const cleanName = obj.tag_name.replace(/^v/i, '');
    const codeMatch =
      typeof obj.body === 'string' ? obj.body.match(/versionCode[:\s]+(\d+)/i) : null;
    const versionCode = codeMatch ? parseInt(codeMatch[1], 10) : 0;

    return {
      ok: true,
      info: {
        versionCode,
        versionName: cleanName,
        apkUrl: String(apkAsset.browser_download_url),
        changelog: typeof obj.body === 'string' ? obj.body : `Release ${obj.tag_name}`,
        publishedAt: typeof obj.published_at === 'string' ? obj.published_at : undefined,
      },
    };
  }

  return {
    ok: false,
    error: tr(
      'Formato de manifiesto no reconocido (se esperaba version.json o GitHub Releases).',
      'Unrecognized manifest format (expected version.json or GitHub Releases).'
    ),
  };
}

export function isRemoteNewer(current: AppVersionInfo, remote: RemoteUpdateInfo): boolean {
  if (remote.isDirectApk) return true;
  if (remote.versionCode > 0 && current.versionCode > 0 && remote.versionCode !== current.versionCode) {
    return remote.versionCode > current.versionCode;
  }
  return compareVersionNames(remote.versionName, current.versionName) > 0;
}

export async function checkForAppUpdate(sourceInput: string): Promise<UpdateCheckResult> {
  const current = await getCurrentAppVersion();
  const normalized = normalizeUpdateSource(sourceInput);

  if (normalized.kind === 'invalid') {
    return { hasUpdate: false, current, error: normalized.error };
  }

  if (normalized.kind === 'direct-apk') {
    return {
      hasUpdate: true,
      current,
      latest: {
        versionCode: current.versionCode + 1,
        versionName: tr('APK directa', 'Direct APK'),
        apkUrl: normalized.url,
        changelog: tr('Descarga directa desde enlace APK.', 'Direct download from APK link.'),
        isDirectApk: true,
      },
    };
  }

  try {
    const res = await fetch(normalized.url, {
      headers: { Accept: 'application/json' },
      cache: 'no-store',
    });
    if (!res.ok) {
      return {
        hasUpdate: false,
        current,
        error:
          res.status === 404
            ? tr(
                'No se encontró ninguna release o archivo version.json en esa ruta (404).',
                'No release or version.json found at that path (404).'
              )
            : tr(
                `Error HTTP ${res.status} al comprobar actualizaciones.`,
                `HTTP error ${res.status} while checking for updates.`
              ),
      };
    }

    const json: unknown = await res.json();
    const parsed = parseUpdateManifest(json);
    if (!parsed.ok) {
      return { hasUpdate: false, current, error: parsed.error };
    }

    const hasUpdate = isRemoteNewer(current, parsed.info);
    return { hasUpdate, current, latest: parsed.info };
  } catch (err) {
    return {
      hasUpdate: false,
      current,
      error: tr(
        `No se pudo comprobar la actualización: ${err instanceof Error ? err.message : 'Error de red'}`,
        `Could not check for updates: ${err instanceof Error ? err.message : 'Network error'}`
      ),
    };
  }
}

export async function downloadAndInstallApk(
  apkUrl: string,
  onProgress?: (event: DownloadProgressEvent) => void
): Promise<{ ok: boolean; status?: string; message: string }> {
  if (isIOSPlatform()) {
    await refreshPwaServiceWorker();
    return {
      ok: true,
      status: 'ios_pwa_refresh',
      message: tr(
        'En iPhone la app se actualiza automáticamente desde Safari al recargar.',
        'On iPhone, the app updates automatically from Safari when reloaded.'
      ),
    };
  }
  if (!Capacitor.isNativePlatform()) {
    // Browser preview fallback: open download URL in new tab
    if (typeof window !== 'undefined') {
      window.open(apkUrl, '_blank', 'noopener,noreferrer');
    }
    return {
      ok: true,
      status: 'browser_download',
      message: tr('Descarga iniciada en el navegador.', 'Download started in browser.'),
    };
  }

  let listener: PluginListenerHandle | null = null;
  try {
    if (onProgress) {
      listener = await ApkUpdaterNative.addListener('downloadProgress', onProgress);
    }
    const result = await ApkUpdaterNative.downloadAndInstall({
      apkUrl,
      fileName: 'PoGO-Trade-Sync-update.apk',
    });

    if (result.status === 'permission_required') {
      return {
        ok: false,
        status: 'permission_required',
        message:
          result.message ??
          tr(
            'Activa el permiso "Permitir desde esta fuente" en Android y vuelve a pulsar Actualizar.',
            'Enable "Allow from this source" in Android settings and tap Update again.'
          ),
      };
    }

    return {
      ok: true,
      status: result.status,
      message: tr(
        'Instalador de Android abierto. Pulsa "Actualizar" para aplicar la nueva versión.',
        'Android installer opened. Tap "Update" to apply the new version.'
      ),
    };
  } catch (err) {
    return {
      ok: false,
      message:
        err instanceof Error
          ? err.message
          : tr('Error al descargar o instalar la APK.', 'Error downloading or installing APK.'),
    };
  } finally {
    if (listener) {
      await listener.remove().catch(() => {});
    }
  }
}
