import { Capacitor } from '@capacitor/core';
import { Preferences } from '@capacitor/preferences';
import { Clipboard } from '@capacitor/clipboard';
import { Share } from '@capacitor/share';
import type {
  AccountBackupPayload,
  CategoryState,
  MemberSnapshot,
  PersistedAppState,
  TrainerProfile,
} from '../types/appTypes';
import { migrateDexEntries, parsePogoFilter } from '../engine/pogoFilterEngine';
import { migrateCategoryFormsFromPokedexV310 } from '../engine/formsPokedexSyncEngine';
import { generateFriendlyRoomCode } from '../sync/roomCrypto';
import { DEFAULT_UPDATE_SOURCE } from './updaterService';
import { createDefaultCompetitionState } from '../data/competitionTemplates';
import { DEFAULT_IV_RENAME_RULES } from '../engine/ivRenameEngine';
import { DEFAULT_TRADESYNC_SERVER_URL } from './backend/BackendRegistry';
import { APP_INFO } from '../config/appInfo';
import { tr } from '../i18n/es';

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

export function createHundoStateFromCode(
  rawCode: string,
  note = 'Código inicial importado'
): CategoryState {
  const parsed = parsePogoFilter(rawCode);
  return {
    filter: parsed.config,
    costumeStatuses: {},
    customCostumes: [],
    updatedAt: Date.now(),
    lastChangeNote: note,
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

export function normalizeProfileName(username: string): string {
  return username
    .trim()
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/\s+/g, '');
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

export function formatFriendCode(raw: string): string {
  const digits = raw.replace(/\D/g, '').slice(0, 12);
  return digits.replace(/(\d{4})(?=\d)/g, '$1 ').trim();
}

/** Migrates any legacy v1/v2 CategoryState (where dex entries used `{ dex }` instead of `{ dexId }`) */
export function migrateCategoryState(
  raw: Partial<CategoryState> | undefined,
  fallback: CategoryState
): CategoryState {
  if (!raw || !raw.filter) return fallback;
  return {
    filter: {
      ...fallback.filter,
      ...raw.filter,
      dexEntries: migrateDexEntries(raw.filter.dexEntries),
      namedEntries: Array.isArray(raw.filter.namedEntries) ? raw.filter.namedEntries : [],
      builtInFilters: Array.isArray(raw.filter.builtInFilters)
        ? raw.filter.builtInFilters
        : fallback.filter.builtInFilters,
      customTags: Array.isArray(raw.filter.customTags) ? raw.filter.customTags : [],
      excludedVivillon:
        raw.filter.excludedVivillon && typeof raw.filter.excludedVivillon === 'object'
          ? raw.filter.excludedVivillon
          : {},
      optimizeNamedPlacement: Boolean(raw.filter.optimizeNamedPlacement),
      acknowledgedRawTokens: Array.isArray(raw.filter.acknowledgedRawTokens)
        ? raw.filter.acknowledgedRawTokens.filter((t): t is string => typeof t === 'string' && t.trim().length > 0)
        : [],
    },
    costumeStatuses:
      raw.costumeStatuses && typeof raw.costumeStatuses === 'object' ? raw.costumeStatuses : {},
    customCostumes: Array.isArray(raw.customCostumes) ? raw.customCostumes : [],
    unownObtained: raw.unownObtained ?? {},
    formsObtained: raw.formsObtained ?? {},
    megaObtained: raw.megaObtained ?? {},
    gigaObtained: raw.gigaObtained ?? {},
    updatedAt: typeof raw.updatedAt === 'number' ? raw.updatedAt : Date.now(),
    lastChangeNote: raw.lastChangeNote,
  };
}

export function migrateProfile(raw: Partial<TrainerProfile> | null | undefined): TrainerProfile | null {
  if (!raw || !raw.username) return null;
  const friendCodes = Array.isArray(raw.friendCodes)
    ? raw.friendCodes
        .filter((f) => f && typeof f.code === 'string')
        .map((f, idx) => ({
          id: f.id || `fc-${idx}`,
          code: formatFriendCode(f.code),
          label: f.label,
        }))
    : [];
  return {
    id: raw.id || createProfileId(raw.username),
    username: raw.username.trim(),
    city: raw.city?.trim() || '',
    team: raw.team === 'valor' || raw.team === 'instinct' || raw.team === 'mystic' ? raw.team : 'mystic',
    avatarId: typeof raw.avatarId === 'string' && raw.avatarId.trim() ? raw.avatarId.trim() : undefined,
    trainerLevel:
      typeof raw.trainerLevel === 'number' && raw.trainerLevel >= 1
        ? Math.min(80, Math.round(raw.trainerLevel))
        : undefined,
    vivillonPatternId: raw.vivillonPatternId,
    vivillonDirectoryOptIn: Boolean(raw.vivillonDirectoryOptIn),
    friendCodes,
    ownerPublicKey: raw.ownerPublicKey,
    recoveryKey: raw.recoveryKey,
    pin: raw.pin,
    profileSetupCompleted:
      typeof raw.profileSetupCompleted === 'boolean' ? raw.profileSetupCompleted : undefined,
    createdAt: typeof raw.createdAt === 'number' ? raw.createdAt : Date.now(),
  };
}

/**
 * Returns true if a trainer profile is missing essential setup details (team, level, Vivillon pattern,
 * or has never completed the initial profile configuration screen).
 */
export function isTrainerProfileIncomplete(profile: TrainerProfile): boolean {
  return (
    !profile.profileSetupCompleted ||
    !profile.team ||
    !profile.trainerLevel ||
    profile.trainerLevel < 1 ||
    !profile.vivillonPatternId
  );
}

export function createInitialAppState(): PersistedAppState {
  const initialRoomCode = generateFriendlyRoomCode();
  return {
    schemaVersion: 3,
    activeProfile: null,
    savedProfiles: [],
    savedRooms: [{ code: initialRoomCode, label: 'Sala principal', maxMembers: 0, lastUsedAt: Date.now() }],
    directFriends: [],
    myHundo: createEmptyHundoState(),
    myShiny: createEmptyShinyState(),
    myShundos: [],
    myShundoForms: {},
    myNundos: [],
    myNundoForms: {},
    myMegaLevels: {},
    myOffers: [],
    luckyTrades: [],
    dailyTradeSession: undefined,
    showcaseCandidates: [],
    bagCleanerPresets: [],
    eventPlans: {},
    playedEvents: [],
    customEvents: [],
    competition: createDefaultCompetitionState(),
    friendshipEntries: [],
    hiddenDirectoryUserIds: [],
    tutorialProgress: {},
    formsSyncMigratedV310: true,
    roomConfig: {
      mode: 'instant',
      endpointUrl: '',
      roomCode: initialRoomCode,
      roomName: 'Sala principal',
      maxMembers: 0,
      authSecret: '',
      pollIntervalMs: 8000,
    },
    remoteMembers: {},
    settings: {
      notificationsEnabled: true,
      // Neutral by default for new installs/profiles (existing users' saved tags are never touched)
      protectedStorageTags: [],
      autoAppendProtectedTags: false,
      updateSourceUrl: DEFAULT_UPDATE_SOURCE,
      ivRenameRules: DEFAULT_IV_RENAME_RULES,
      backendMode: 'custom_server',
      customBackendUrl: DEFAULT_TRADESYNC_SERVER_URL,
      telemetryOptOut: false,
      themeMode: 'dark',
      homeStatCards: ['hundo', 'shiny'],
      // Up to 4 icon shortcuts flanking the fixed center Home icon (default: IV on left, XXL on right)
      pinnedShortcuts: ['iv', 'xxl'],
      featureFlags: {
        showDeveloperCredits: APP_INFO.showDeveloperCredits,
      },
    },
    activityLog: [],
    pendingSync: false,
    version: 1,
  };
}

/**
 * Automatic schema migration layer (v1/v2 -> v3):
 * Preserves every existing profile, Pokémon list, Vivillon, costume, and room seamlessly.
 */
export function migratePersistedState(parsed: Partial<PersistedAppState>): PersistedAppState {
  const base = createInitialAppState();
  const mergedSettings = {
    ...base.settings,
    ...(parsed.settings ?? {}),
    ivRenameRules: {
      ...DEFAULT_IV_RENAME_RULES,
      ...(parsed.settings?.ivRenameRules ?? {}),
    },
    // Mandatory server migration (v3.1.4+): all profiles migrate automatically to the dedicated
    // Cloudflare Workers + D1 backend with zero data loss; legacy public relays cannot be re-enabled.
    backendMode: 'custom_server' as const,
    customBackendUrl:
      parsed.settings?.customBackendUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL,
    featureFlags: {
      showDeveloperCredits:
        parsed.settings?.featureFlags?.showDeveloperCredits ?? APP_INFO.showDeveloperCredits,
    },
  };
  if (!mergedSettings.updateSourceUrl?.trim()) {
    mergedSettings.updateSourceUrl = DEFAULT_UPDATE_SOURCE;
  }

  const roomCfg = {
    ...base.roomConfig,
    ...(parsed.roomConfig ?? {}),
    roomName: parsed.roomConfig?.roomName || parsed.roomConfig?.roomCode || 'Sala principal',
    maxMembers: typeof parsed.roomConfig?.maxMembers === 'number' ? parsed.roomConfig.maxMembers : 0,
  };

  const existingSavedRooms = Array.isArray(parsed.savedRooms) ? parsed.savedRooms : [];
  const savedRooms =
    existingSavedRooms.length > 0
      ? existingSavedRooms
      : [{ code: roomCfg.roomCode, label: roomCfg.roomName || 'Sala principal', maxMembers: roomCfg.maxMembers, lastUsedAt: Date.now() }];

  const migratedRemotes: Record<string, MemberSnapshot> = {};
  if (parsed.remoteMembers && typeof parsed.remoteMembers === 'object') {
    for (const [key, snap] of Object.entries(parsed.remoteMembers)) {
      if (!snap || !snap.profile) continue;
      const mp = migrateProfile(snap.profile);
      if (!mp) continue;
      migratedRemotes[key] = {
        ...snap,
        profile: mp,
        hundo: migrateCategoryState(snap.hundo, createEmptyHundoState()),
        shiny: migrateCategoryState(snap.shiny, createEmptyShinyState()),
      };
    }
  }

  const savedProfiles = Array.isArray(parsed.savedProfiles)
    ? parsed.savedProfiles
        .map((p) => migrateProfile(p))
        .filter((p): p is TrainerProfile => p !== null)
    : [];

  const migratedHundoRaw = migrateCategoryState(parsed.myHundo, base.myHundo);
  const migratedShinyRaw = migrateCategoryState(parsed.myShiny, base.myShiny);

  // Strict v3.1.0 migration rule: Pokédex/Código ALWAYS prevails over legacy independent Formas state
  const needsFormsSyncMigration = !parsed.formsSyncMigratedV310;
  const migratedHundo = needsFormsSyncMigration
    ? migrateCategoryFormsFromPokedexV310(migratedHundoRaw)
    : migratedHundoRaw;
  const migratedShiny = needsFormsSyncMigration
    ? migrateCategoryFormsFromPokedexV310(migratedShinyRaw)
    : migratedShinyRaw;

  return {
    ...base,
    ...parsed,
    schemaVersion: 3,
    activeProfile: migrateProfile(parsed.activeProfile),
    savedProfiles,
    settings: {
      ...mergedSettings,
      // Explicitly preserve existing users' saved protectedStorageTags untouched
      protectedStorageTags: Array.isArray(parsed.settings?.protectedStorageTags)
        ? parsed.settings.protectedStorageTags
        : base.settings.protectedStorageTags,
      telemetryOptOut: Boolean(parsed.settings?.telemetryOptOut),
      themeMode: parsed.settings?.themeMode === 'light' ? 'light' : 'dark',
      homeStatCards:
        Array.isArray(parsed.settings?.homeStatCards) && parsed.settings.homeStatCards.length > 0
          ? parsed.settings.homeStatCards.slice(0, 3)
          : ['hundo', 'shiny'],
      pinnedShortcuts:
        Array.isArray(parsed.settings?.pinnedShortcuts)
          ? (() => {
              const cleaned = parsed.settings!.pinnedShortcuts.filter(
                (k): k is string => typeof k === 'string' && k !== 'home'
              );
              // Legacy empty or default ['home','iv','xxl'] maps cleanly to ['iv','xxl'] (max 4 side shortcuts)
              return cleaned.length > 0 ? cleaned.slice(0, 4) : ['iv', 'xxl'];
            })()
          : ['iv', 'xxl'],
    },
    roomConfig: roomCfg,
    savedRooms,
    directFriends: Array.isArray(parsed.directFriends) ? parsed.directFriends : [],
    myHundo: migratedHundo,
    myShiny: migratedShiny,
    myShundos: Array.isArray(parsed.myShundos) ? parsed.myShundos : [],
    myShundoForms:
      parsed.myShundoForms && typeof parsed.myShundoForms === 'object' ? parsed.myShundoForms : {},
    myNundos: Array.isArray(parsed.myNundos) ? parsed.myNundos : [],
    myNundoForms:
      parsed.myNundoForms && typeof parsed.myNundoForms === 'object' ? parsed.myNundoForms : {},
    myMegaLevels:
      parsed.myMegaLevels && typeof parsed.myMegaLevels === 'object' ? parsed.myMegaLevels : {},
    myOffers: Array.isArray(parsed.myOffers) ? parsed.myOffers : [],
    luckyTrades: Array.isArray(parsed.luckyTrades) ? parsed.luckyTrades : [],
    dailyTradeSession: parsed.dailyTradeSession,
    showcaseCandidates: Array.isArray(parsed.showcaseCandidates) ? parsed.showcaseCandidates : [],
    bagCleanerPresets: Array.isArray(parsed.bagCleanerPresets) ? parsed.bagCleanerPresets : [],
    eventPlans: parsed.eventPlans && typeof parsed.eventPlans === 'object' ? parsed.eventPlans : {},
    playedEvents: Array.isArray(parsed.playedEvents) ? parsed.playedEvents : [],
    customEvents: Array.isArray(parsed.customEvents) ? parsed.customEvents : [],
    competition: parsed.competition ?? base.competition,
    friendshipEntries: Array.isArray(parsed.friendshipEntries) ? parsed.friendshipEntries : [],
    hiddenDirectoryUserIds: Array.isArray(parsed.hiddenDirectoryUserIds) ? parsed.hiddenDirectoryUserIds : [],
    tutorialProgress:
      parsed.tutorialProgress && typeof parsed.tutorialProgress === 'object'
        ? parsed.tutorialProgress
        : {},
    formsSyncMigratedV310: true,
    remoteMembers: migratedRemotes,
    activityLog: Array.isArray(parsed.activityLog) ? parsed.activityLog : [],
  };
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
    return migratePersistedState(parsed);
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
    id: 'trainer',
    username: 'Entrenador',
    city: '',
    team: 'mystic',
    createdAt: Date.now(),
  };

  return {
    app: 'tradesync-pg',
    schemaVersion: 3,
    exportedAt: Date.now(),
    profile: fallbackProfile,
    hundo: state.myHundo,
    shiny: state.myShiny,
    shundos: state.myShundos ?? [],
    shundoForms: state.myShundoForms ?? {},
    nundos: state.myNundos ?? [],
    nundoForms: state.myNundoForms ?? {},
    megaLevels: state.myMegaLevels ?? {},
    offers: state.myOffers ?? [],
    luckyTrades: state.luckyTrades ?? [],
    showcaseCandidates: state.showcaseCandidates ?? [],
    savedRooms: state.savedRooms ?? [],
    directFriends: state.directFriends ?? [],
    eventPlans: state.eventPlans ?? {},
    playedEvents: state.playedEvents ?? [],
    customEvents: state.customEvents ?? [],
    bagCleanerPresets: state.bagCleanerPresets ?? [],
    friendshipEntries: state.friendshipEntries ?? [],
    roomConfig: state.roomConfig,
    settings: state.settings,
  };
}

export function parseAndValidateBackup(rawJson: string):
  | {
      ok: true;
      payload: AccountBackupPayload;
    }
  | {
      ok: false;
      error: string;
    } {
  try {
    const data = JSON.parse(rawJson) as Partial<AccountBackupPayload>;
    const validApp = data.app === 'pogo-trade-sync' || data.app === 'tradesync-pg';
    const validSchema = data.schemaVersion === 1 || data.schemaVersion === 2 || data.schemaVersion === 3;
    if (!validApp || !validSchema) {
      return {
        ok: false,
        error: tr(
          'El archivo no corresponde a una copia de seguridad válida de TradeSync PG.',
          'This file is not a valid TradeSync PG backup.'
        ),
      };
    }
    if (!data.profile?.username || !data.hundo?.filter || !data.shiny?.filter) {
      return {
        ok: false,
        error: tr(
          'La copia de seguridad está incompleta o dañada.',
          'The backup file is incomplete or corrupted.'
        ),
      };
    }
    if (!Array.isArray(data.hundo.filter.dexEntries) || !Array.isArray(data.shiny.filter.dexEntries)) {
      return {
        ok: false,
        error: tr(
          'Formato de listas de Pokémon inválido en la copia de seguridad.',
          'Invalid Pokémon list format in the backup file.'
        ),
      };
    }
    const migratedProfile = migrateProfile(data.profile);
    if (!migratedProfile) {
      return {
        ok: false,
        error: tr('Perfil inválido en la copia de seguridad.', 'Invalid profile in backup.'),
      };
    }
    return {
      ok: true,
      payload: {
        ...data,
        app: 'tradesync-pg',
        schemaVersion: 3,
        profile: migratedProfile,
        hundo: migrateCategoryState(data.hundo, createEmptyHundoState()),
        shiny: migrateCategoryState(data.shiny, createEmptyShinyState()),
      } as AccountBackupPayload,
    };
  } catch {
    return {
      ok: false,
      error: tr(
        'JSON inválido. Asegúrate de pegar o seleccionar el respaldo completo.',
        'Invalid JSON. Make sure to paste or select the complete backup.'
      ),
    };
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
