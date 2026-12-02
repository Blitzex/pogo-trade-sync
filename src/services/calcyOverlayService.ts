import { Capacitor, registerPlugin } from '@capacitor/core';
import type { IvRenameRules } from '../engine/ivRenameEngine';
import type { TrainerTeam } from '../types/appTypes';

export interface OverlayStatus {
  running: boolean;
  hasOverlayPermission: boolean;
  hasScreenScanPermission: boolean;
}

interface CalcyOverlayNativePlugin {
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
  }): Promise<void>;
}

const CalcyOverlayNative = registerPlugin<CalcyOverlayNativePlugin>('CalcyOverlay');

export async function getOverlayStatus(): Promise<OverlayStatus> {
  if (!Capacitor.isNativePlatform()) {
    return {
      running: false,
      hasOverlayPermission: false,
      hasScreenScanPermission: false,
    };
  }
  try {
    return await CalcyOverlayNative.getStatus();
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
  defaultSpecies = 'Kyurem',
  team: TrainerTeam = 'mystic'
): Promise<{ ok: boolean; running: boolean; message: string }> {
  if (!Capacitor.isNativePlatform()) {
    return {
      ok: false,
      running: false,
      message: 'El botón flotante sobre Pokémon GO funciona en el móvil Android (APK).',
    };
  }
  try {
    const res = await CalcyOverlayNative.startOverlay({
      ivStyle: rules.ivStyle,
      tickSymbol: rules.tickSymbol,
      level40Threshold: rules.level40Threshold,
      level50Threshold: rules.level50Threshold,
      maxLength: rules.maxLength,
      defaultSpecies,
      team,
    });
    if (res.permissionRequired) {
      return {
        ok: false,
        running: false,
        message:
          res.message ??
          'Activa "Mostrar sobre otras aplicaciones" para PoGO Trade Sync y vuelve a pulsar Activar.',
      };
    }
    return {
      ok: true,
      running: res.running,
      message: 'Botón flotante IV activo. Abre Pokémon GO y tócalo para evaluar y copiar nombres.',
    };
  } catch (err) {
    return {
      ok: false,
      running: false,
      message: err instanceof Error ? err.message : 'No se pudo iniciar el botón flotante.',
    };
  }
}

export async function stopFloatingOverlay(): Promise<{ ok: boolean; message: string }> {
  if (!Capacitor.isNativePlatform()) {
    return { ok: true, message: 'Botón flotante desactivado.' };
  }
  try {
    await CalcyOverlayNative.stopOverlay();
    return { ok: true, message: 'Botón flotante desactivado.' };
  } catch (err) {
    return {
      ok: false,
      message: err instanceof Error ? err.message : 'Error al detener el botón flotante.',
    };
  }
}

export async function enableOverlayScreenScan(): Promise<{ ok: boolean; message: string }> {
  if (!Capacitor.isNativePlatform()) {
    return {
      ok: false,
      message: 'El escaneo de valoración en pantalla funciona en la APK Android.',
    };
  }
  try {
    const res = await CalcyOverlayNative.requestScreenScanPermission();
    return {
      ok: res.granted,
      message:
        res.message ??
        (res.granted
          ? 'Escaneo automático de barras de valoración activado.'
          : 'Permiso de captura cancelado; el modo manual flotante sigue activo.'),
    };
  } catch (err) {
    return {
      ok: false,
      message: err instanceof Error ? err.message : 'No se pudo activar el escaneo de pantalla.',
    };
  }
}

export async function syncOverlayConfig(
  rules: IvRenameRules,
  defaultSpecies: string,
  team: TrainerTeam = 'mystic'
): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    await CalcyOverlayNative.updateConfig({
      ivStyle: rules.ivStyle,
      tickSymbol: rules.tickSymbol,
      level40Threshold: rules.level40Threshold,
      level50Threshold: rules.level50Threshold,
      maxLength: rules.maxLength,
      defaultSpecies,
      team,
    });
  } catch {
    // ignore if overlay not started
  }
}
