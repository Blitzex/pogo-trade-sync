import { Capacitor, registerPlugin } from '@capacitor/core';
import type { IvRenameRules } from '../engine/ivRenameEngine';
import type { TrainerTeam } from '../types/appTypes';
import { tr } from '../i18n/es';

export type OverlayTabMode = 'iv' | 'pvp' | 'xxl' | 'catch' | 'friendship' | 'postcard';

export interface OverlayStatus {
  running: boolean;
  hasOverlayPermission: boolean;
  hasScreenScanPermission: boolean;
}

export interface OverlayLaunchExtras {
  initialTab?: OverlayTabMode;
  defaultHeightM?: number;
  defaultWeightKg?: number;
  defaultIsXxl?: boolean;
}

interface FloatingOverlayNativePlugin {
  getStatus(): Promise<OverlayStatus>;
  requestOverlayPermission(): Promise<{ granted: boolean }>;
  startOverlay(options: {
    ivStyle: string;
    tickSymbol: string;
    level40Threshold: number;
    level50Threshold: number;
    maxLength: number;
    defaultSpecies: string;
    team: TrainerTeam;
    initialTab?: OverlayTabMode;
    defaultHeightM?: number;
    defaultWeightKg?: number;
    defaultIsXxl?: boolean;
  }): Promise<{ running: boolean; permissionRequired?: boolean; message?: string }>;
  stopOverlay(): Promise<{ running: boolean }>;
  requestScreenScanPermission(): Promise<{ granted: boolean; message?: string }>;
  updateConfig(options: {
    ivStyle: string;
    tickSymbol: string;
    level40Threshold: number;
    level50Threshold: number;
    maxLength: number;
    defaultSpecies: string;
    team: TrainerTeam;
    initialTab?: OverlayTabMode;
    defaultHeightM?: number;
    defaultWeightKg?: number;
    defaultIsXxl?: boolean;
  }): Promise<void>;
  syncOverlayQuickData(options: {
    searchCode?: string;
    cleanerCode?: string;
    top5Json?: string;
    telemetryOptOut?: boolean;
    postcardOverridesJson?: string;
  }): Promise<void>;
  getTelemetryQueue(): Promise<{ entries: string[]; count: number }>;
  clearTelemetryQueue(): Promise<void>;
  consumePendingDeepLink(): Promise<{ section: string }>;
  recognizeFriendshipImage(options: { base64: string }): Promise<{
    found: boolean;
    trainerName?: string;
    targetTier?: string;
    pointsRemaining?: number;
    isLuckyFriend?: boolean;
    rawText?: string;
  }>;
  consumePendingFriendshipScans(): Promise<{ scansJson: string }>;
  consumePendingPostcardScans(): Promise<{ scansJson: string }>;
  recognizePostcardImage(options: { base64: string }): Promise<{
    found: boolean;
    locationText?: string;
    senderName?: string;
    rawText?: string;
  }>;
}

const FloatingOverlayNative = registerPlugin<FloatingOverlayNativePlugin>('FloatingOverlay');

export async function getOverlayStatus(): Promise<OverlayStatus> {
  if (!Capacitor.isNativePlatform()) {
    return {
      running: false,
      hasOverlayPermission: false,
      hasScreenScanPermission: false,
    };
  }
  try {
    return await FloatingOverlayNative.getStatus();
  } catch {
    return {
      running: false,
      hasOverlayPermission: false,
      hasScreenScanPermission: false,
    };
  }
}

export async function startFloatingOverlay(
  rules: IvRenameRules,
  defaultSpecies = '',
  team: TrainerTeam = 'mystic',
  extras?: OverlayLaunchExtras
): Promise<{ ok: boolean; running: boolean; message: string }> {
  if (!Capacitor.isNativePlatform()) {
    return {
      ok: false,
      running: false,
      message: tr(
        'El botón flotante sobre Pokémon GO funciona en el móvil Android (APK).',
        'The floating bubble over Pokémon GO works on Android (APK).'
      ),
    };
  }
  try {
    const res = await FloatingOverlayNative.startOverlay({
      ivStyle: rules.ivStyle,
      tickSymbol: rules.tickSymbol,
      level40Threshold: rules.level40Threshold,
      level50Threshold: rules.level50Threshold,
      maxLength: rules.maxLength,
      defaultSpecies,
      team,
      ...extras,
    });
    if (res.permissionRequired) {
      return {
        ok: false,
        running: false,
        message:
          res.message ??
          tr(
            'Activa "Mostrar sobre otras aplicaciones" para TradeSync PG y vuelve a pulsar Activar.',
            'Enable "Display over other apps" for TradeSync PG and tap Enable again.'
          ),
      };
    }
    const modeLabel =
      extras?.initialTab === 'postcard'
        ? tr('Postales Vivillon', 'Vivillon Postcards')
        : extras?.initialTab === 'friendship'
          ? tr('Amistad XP + Postales', 'Friendship XP + Postcards')
        : extras?.initialTab === 'pvp'
          ? 'PvP (IV + Meta)'
          : extras?.initialTab === 'xxl'
            ? tr('XXL (Exhibiciones)', 'XXL (Showcases)')
            : extras?.initialTab === 'catch'
              ? tr('Captura β', 'Catch β')
              : 'IV + PvP + XXL';
    const actionTarget =
      extras?.initialTab === 'postcard'
        ? tr('una postal de regalo', 'a gift postcard')
        : extras?.initialTab === 'friendship'
          ? tr('los corazones de amistad o una postal', 'friendship hearts or a postcard')
          : tr('cualquier Pokémon', 'any Pokémon');
    return {
      ok: true,
      running: res.running,
      message: tr(
        `Botón flotante ${modeLabel} activo. Abre Pokémon GO y tócalo sobre ${actionTarget}.`,
        `Floating ${modeLabel} bubble active. Open Pokémon GO and tap it on ${actionTarget}.`
      ),
    };
  } catch (err) {
    return {
      ok: false,
      running: false,
      message:
        err instanceof Error
          ? err.message
          : tr('No se pudo iniciar el botón flotante.', 'Could not start the floating bubble.'),
    };
  }
}

export async function stopFloatingOverlay(): Promise<{ ok: boolean; message: string }> {
  if (!Capacitor.isNativePlatform()) {
    return {
      ok: true,
      message: tr('Botón flotante desactivado.', 'Floating bubble disabled.'),
    };
  }
  try {
    await FloatingOverlayNative.stopOverlay();
    return {
      ok: true,
      message: tr('Botón flotante desactivado.', 'Floating bubble disabled.'),
    };
  } catch (err) {
    return {
      ok: false,
      message:
        err instanceof Error
          ? err.message
          : tr('Error al detener el botón flotante.', 'Error stopping the floating bubble.'),
    };
  }
}

export async function enableOverlayScreenScan(): Promise<{ ok: boolean; message: string }> {
  if (!Capacitor.isNativePlatform()) {
    return {
      ok: false,
      message: tr(
        'El escaneo en pantalla (IV + altura/peso XXL) funciona en la app Android.',
        'On-screen scanning (IV + XXL height/weight) works in the Android app.'
      ),
    };
  }
  try {
    const res = await FloatingOverlayNative.requestScreenScanPermission();
    return {
      ok: res.granted,
      message:
        res.message ??
        (res.granted
          ? tr(
              'Escaneo automático (IV + XXL + Captura β) activado.',
              'Auto-scan (IV + XXL + Catch β) enabled.'
            )
          : tr(
              'Permiso de captura cancelado; el modo manual flotante sigue activo.',
              'Screen capture permission cancelled; manual floating mode remains active.'
            )),
    };
  } catch (err) {
    return {
      ok: false,
      message:
        err instanceof Error
          ? err.message
          : tr('No se pudo activar el escaneo de pantalla.', 'Could not enable screen scanning.'),
    };
  }
}

export interface UnifiedOverlayDeps {
  start: typeof startFloatingOverlay;
  stop: typeof stopFloatingOverlay;
  getStatus: typeof getOverlayStatus;
  enableScan: typeof enableOverlayScreenScan;
}

/**
 * Single-button "Activar / Quitar" flow for IV & XXL scanners.
 * - When running: stops overlay cleanly.
 * - When stopped: starts overlay (prompting overlay permission if missing) and,
 *   if screen-capture permission is not yet active, requests it automatically
 *   in the same tap without needing a second "Escaneo"/"OCR" button.
 */
export async function toggleFloatingOverlayUnified(
  isCurrentlyRunning: boolean,
  rules: IvRenameRules,
  defaultSpecies = '',
  team: TrainerTeam = 'mystic',
  extras?: OverlayLaunchExtras,
  deps: UnifiedOverlayDeps = {
    start: startFloatingOverlay,
    stop: stopFloatingOverlay,
    getStatus: getOverlayStatus,
    enableScan: enableOverlayScreenScan,
  }
): Promise<{ status: OverlayStatus; message: string }> {
  if (isCurrentlyRunning) {
    const stopRes = await deps.stop();
    const afterStop = await deps.getStatus();
    return {
      status: { ...afterStop, running: false },
      message: stopRes.message,
    };
  }

  const startRes = await deps.start(rules, defaultSpecies, team, extras);
  if (!startRes.running) {
    const afterFail = await deps.getStatus();
    return {
      status: { ...afterFail, running: false },
      message: startRes.message,
    };
  }

  const afterStart = await deps.getStatus();
  if (afterStart.hasScreenScanPermission) {
    return {
      status: { ...afterStart, running: true },
      message: startRes.message,
    };
  }

  const scanRes = await deps.enableScan();
  const afterScan = await deps.getStatus();
  const modeLabel =
    extras?.initialTab === 'postcard'
      ? tr('Postales Vivillon', 'Vivillon Postcards')
      : extras?.initialTab === 'friendship'
        ? tr('Amistad + Postales', 'Friendship + Postcards')
      : extras?.initialTab === 'pvp'
        ? 'PvP'
        : extras?.initialTab === 'xxl'
          ? tr('XXL (Exhibiciones)', 'XXL (Showcases)')
          : extras?.initialTab === 'catch'
            ? tr('Captura β', 'Catch β')
            : 'IV + PvP';

  return {
    status: {
      ...afterScan,
      running: true,
      hasScreenScanPermission: afterScan.hasScreenScanPermission || scanRes.ok,
    },
    message: scanRes.ok
      ? tr(`Escáner ${modeLabel} activo sobre Pokémon GO.`, `${modeLabel} scanner active over Pokémon GO.`)
      : scanRes.message,
  };
}

export async function syncOverlayConfig(
  rules: IvRenameRules,
  defaultSpecies: string,
  team: TrainerTeam = 'mystic',
  extras?: OverlayLaunchExtras
): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    await FloatingOverlayNative.updateConfig({
      ivStyle: rules.ivStyle,
      tickSymbol: rules.tickSymbol,
      level40Threshold: rules.level40Threshold,
      level50Threshold: rules.level50Threshold,
      maxLength: rules.maxLength,
      defaultSpecies,
      team,
      ...extras,
    });
  } catch {
    // ignore if overlay not started
  }
}

export async function syncOverlayQuickData(options: {
  searchCode?: string;
  cleanerCode?: string;
  top5Json?: string;
  telemetryOptOut?: boolean;
  postcardOverridesJson?: string;
}): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    await FloatingOverlayNative.syncOverlayQuickData(options);
  } catch {
    // ignore
  }
}

export async function getNativeTelemetryQueue(): Promise<{ entries: string[]; count: number }> {
  if (!Capacitor.isNativePlatform()) return { entries: [], count: 0 };
  try {
    return await FloatingOverlayNative.getTelemetryQueue();
  } catch {
    return { entries: [], count: 0 };
  }
}

export async function clearNativeTelemetryQueue(): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    await FloatingOverlayNative.clearTelemetryQueue();
  } catch {
    // ignore
  }
}

export async function consumeOverlayDeepLink(): Promise<string> {
  if (!Capacitor.isNativePlatform()) return '';
  try {
    const res = await FloatingOverlayNative.consumePendingDeepLink();
    return res?.section ?? '';
  } catch {
    return '';
  }
}

export async function recognizeFriendshipImageNative(base64: string): Promise<{
  found: boolean;
  trainerName?: string;
  targetTier?: string;
  pointsRemaining?: number;
  isLuckyFriend?: boolean;
  rawText?: string;
} | null> {
  if (!Capacitor.isNativePlatform()) return null;
  try {
    return await FloatingOverlayNative.recognizeFriendshipImage({ base64 });
  } catch {
    return null;
  }
}

export async function recognizePostcardImageNative(base64: string): Promise<{
  found: boolean;
  locationText?: string;
  senderName?: string;
  rawText?: string;
} | null> {
  if (!Capacitor.isNativePlatform()) return null;
  try {
    return await FloatingOverlayNative.recognizePostcardImage({ base64 });
  } catch {
    return null;
  }
}

export async function consumePendingFriendshipScansNative(): Promise<
  Array<{
    trainerName: string;
    targetTier: string;
    pointsRemaining: number;
    isLuckyFriend: boolean;
    updatedAt: number;
  }>
> {
  if (!Capacitor.isNativePlatform()) return [];
  try {
    const res = await FloatingOverlayNative.consumePendingFriendshipScans();
    if (!res?.scansJson) return [];
    const parsed = JSON.parse(res.scansJson) as unknown;
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export async function consumePendingPostcardScansNative(): Promise<
  Array<{
    locationText: string;
    senderName?: string;
    primaryPatternId?: string;
    exact?: boolean;
    rawText?: string;
    scannedAt?: number;
  }>
> {
  if (!Capacitor.isNativePlatform()) return [];
  try {
    const res = await FloatingOverlayNative.consumePendingPostcardScans();
    if (!res?.scansJson) return [];
    const parsed = JSON.parse(res.scansJson) as unknown;
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}
