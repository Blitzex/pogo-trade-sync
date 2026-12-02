import { Capacitor } from '@capacitor/core';
import { Preferences } from '@capacitor/preferences';
import { Clipboard } from '@capacitor/clipboard';
import { Share } from '@capacitor/share';
import type {
  AccountBackupPayload,
  CategoryState,
  PersistedAppState,
  TrainerProfile,
} from '../types/appTypes';
import { parsePogoFilter } from '../engine/pogoFilterEngine';
import { USER_DEFAULT_HUNDO_CODE } from '../data/defaultUserFilter';
import { generateFriendlyRoomCode } from '../sync/roomCrypto';
import { DEFAULT_UPDATE_SOURCE } from './updaterService';
import { createDefaultCompetitionState } from '../data/competitionTemplates';
import { DEFAULT_IV_RENAME_RULES } from '../engine/ivRenameEngine';

const STORAGE_KEY = 'pogo_trade_sync_state_v1';

const EMPTY_HUNDO_BASE_CODE =
  '!legendario&!mítico&!singular&!variocolor&!oscuro&!purificado&!intercambiados&!4*&!ultraente';
const EMPTY_SHINY_BASE_CODE =
  'variocolor&!legendario&!mítico&!singular&!oscuro&!purificado&!intercambiados&!4*';

export function createEmptyHundoState(): CategoryState {
  const parsed = parsePogoFilter(EMPTY_HUNDO_BASE_CODE);
  return {
    filter: parsed.config,
    costumeStatuses: {},
    customCostumes: [],
    updatedAt: Date.now(),
    lastChangeNote: 'Lista vacía iniciada',
  };
}

export function createHundoStateFromCode(rawCode: string, note = 'Código inicial importado'): CategoryState {
  const parsed = parsePogoFilter(rawCode);
  return {
    filter: parsed.config,
    costumeStatuses: {},
    customCostumes: [],
    updatedAt: Date.now(),
    lastChangeNote: note,
  };
}

export function createDefaultHundoState(): CategoryState {
  const parsed = parsePogoFilter(USER_DEFAULT_HUNDO_CODE);
  return {
    filter: parsed.config,
    costumeStatuses: {
      'snorlax-chaqueta': 'wanted',
      'snorlax-cowboy': 'wanted',
      'decidueye-halloween': 'wanted',
    },
    customCostumes: [],
    updatedAt: Date.now(),
    lastChangeNote: 'Plantilla de Blitzex cargada',
  };
}

export function createEmptyShinyState(): CategoryState {
  const parsed = parsePogoFilter(EMPTY_SHINY_BASE_CODE);
  return {
    filter: parsed.config,
    costumeStatuses: {},
    customCostumes: [],
    updatedAt: Date.now(),
    lastChangeNote: 'Lista vacía de Shinies',
  };
}

export function createDefaultShinyState(): CategoryState {
  return createEmptyShinyState();
}

export function createInitialAppState(): PersistedAppState {
  const initialRoomCode = generateFriendlyRoomCode();
  return {
    schemaVersion: 1,
    activeProfile: null,
    savedProfiles: [],
    savedRooms: [{ code: initialRoomCode, label: 'Sala principal', lastUsedAt: Date.now() }],
    myHundo: createEmptyHundoState(),
    myShiny: createEmptyShinyState(),
    competition: createDefaultCompetitionState(),
    roomConfig: {
      mode: 'instant',
      endpointUrl: '',
      roomCode: initialRoomCode,
      authSecret: '',
      pollIntervalMs: 8000,
    },
    remoteMembers: {},
    settings: {
      notificationsEnabled: true,
      protectedStorageTags: ['pvp', '+favoritos'],
      autoAppendProtectedTags: false,
      updateSourceUrl: DEFAULT_UPDATE_SOURCE,
      ivRenameRules: DEFAULT_IV_RENAME_RULES,
    },
    activityLog: [],
    pendingSync: false,
    version: 1,
  };
}

export function createProfileId(username: string): string {
  const slug = username
    .trim()
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
  return slug || `trainer-${Math.random().toString(36).slice(2, 8)}`;
}

export async function loadPersistedState(): Promise<PersistedAppState> {
  try {
    let raw: string | null = null;
    if (Capacitor.isNativePlatform()) {
      const res = await Preferences.get({ key: STORAGE_KEY });
      raw = res.value;
    } else if (typeof window !== 'undefined' && window.localStorage) {
      raw = window.localStorage.getItem(STORAGE_KEY);
    }

    if (!raw) return createInitialAppState();
    const parsed = JSON.parse(raw) as Partial<PersistedAppState>;
    const base = createInitialAppState();
    const mergedSettings = {
      ...base.settings,
      ...(parsed.settings ?? {}),
      ivRenameRules: {
        ...DEFAULT_IV_RENAME_RULES,
        ...(parsed.settings?.ivRenameRules ?? {}),
      },
    };
    if (!mergedSettings.updateSourceUrl?.trim()) {
      mergedSettings.updateSourceUrl = DEFAULT_UPDATE_SOURCE;
    }
    const roomCfg = { ...base.roomConfig, ...(parsed.roomConfig ?? {}) };
    const existingSavedRooms = parsed.savedRooms ?? [];
    const savedRooms =
      existingSavedRooms.length > 0
        ? existingSavedRooms
        : [{ code: roomCfg.roomCode, label: 'Sala principal', lastUsedAt: Date.now() }];

    return {
      ...base,
      ...parsed,
      settings: mergedSettings,
      roomConfig: roomCfg,
      savedRooms,
      myHundo: parsed.myHundo ?? base.myHundo,
      myShiny: parsed.myShiny ?? base.myShiny,
      competition: parsed.competition ?? base.competition,
      remoteMembers: parsed.remoteMembers ?? {},
      savedProfiles: parsed.savedProfiles ?? [],
      activityLog: parsed.activityLog ?? [],
    };
  } catch {
    return createInitialAppState();
  }
}

export async function savePersistedState(state: PersistedAppState): Promise<void> {
  const serialized = JSON.stringify(state);
  try {
    if (Capacitor.isNativePlatform()) {
      await Preferences.set({ key: STORAGE_KEY, value: serialized });
    }
  } catch {
    // fallback below
  }
  try {
    if (typeof window !== 'undefined' && window.localStorage) {
      window.localStorage.setItem(STORAGE_KEY, serialized);
    }
  } catch {
    // ignore quota errors in restricted test environments
  }
}

export function buildBackupPayload(state: PersistedAppState): AccountBackupPayload {
  const fallbackProfile: TrainerProfile = state.activeProfile ?? {
    id: 'blitzex',
    username: 'Blitzex',
    city: 'Madrid',
    team: 'mystic',
    createdAt: Date.now(),
  };

  return {
    app: 'pogo-trade-sync',
    schemaVersion: 1,
    exportedAt: Date.now(),
    profile: fallbackProfile,
    hundo: state.myHundo,
    shiny: state.myShiny,
    roomConfig: state.roomConfig,
    settings: state.settings,
  };
}

export function parseAndValidateBackup(rawJson: string): {
  ok: true;
  payload: AccountBackupPayload;
} | {
  ok: false;
  error: string;
} {
  try {
    const data = JSON.parse(rawJson) as Partial<AccountBackupPayload>;
    if (data.app !== 'pogo-trade-sync' || data.schemaVersion !== 1) {
      return { ok: false, error: 'El archivo no corresponde a una copia de seguridad válida de PoGO Trade Sync.' };
    }
    if (!data.profile?.username || !data.hundo?.filter || !data.shiny?.filter) {
      return { ok: false, error: 'La copia de seguridad está incompleta o dañada.' };
    }
    if (!Array.isArray(data.hundo.filter.dexEntries) || !Array.isArray(data.shiny.filter.dexEntries)) {
      return { ok: false, error: 'Formato de listas de Pokémon inválido en la copia de seguridad.' };
    }
    return { ok: true, payload: data as AccountBackupPayload };
  } catch {
    return { ok: false, error: 'JSON inválido. Asegúrate de pegar o seleccionar el respaldo completo.' };
  }
}

export async function copyTextToClipboard(text: string): Promise<boolean> {
  try {
    if (Capacitor.isNativePlatform()) {
      await Clipboard.write({ string: text });
      return true;
    }
    if (typeof navigator !== 'undefined' && navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(text);
      return true;
    }
  } catch {
    // fallback below
  }
  try {
    const textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    const ok = document.execCommand('copy');
    document.body.removeChild(textarea);
    return ok;
  } catch {
    return false;
  }
}

export async function shareTextNative(title: string, text: string): Promise<boolean> {
  try {
    if (Capacitor.isNativePlatform()) {
      await Share.share({ title, text, dialogTitle: title });
      return true;
    }
    if (typeof navigator !== 'undefined' && typeof navigator.share === 'function') {
      await navigator.share({ title, text });
      return true;
    }
  } catch {
    // user cancelled or unavailable
  }
  return copyTextToClipboard(text);
}
