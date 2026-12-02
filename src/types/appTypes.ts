import type { CostumeItem, CostumeStatus } from '../data/costumes';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';
import type { IvRenameRules } from '../engine/ivRenameEngine';

export type TrainerTeam = 'valor' | 'mystic' | 'instinct';

export interface TrainerProfile {
  id: string;
  username: string;
  city: string;
  team: TrainerTeam;
  trainerLevel?: number;
  pin?: string; // Optional simple 4-digit PIN for quick local lock / profile switch
  createdAt: number;
}

export interface SavedRoomEntry {
  code: string;
  label: string;
  lastUsedAt: number;
}

export interface CategoryState {
  filter: FilterConfig;
  costumeStatuses: Record<string, CostumeStatus>;
  customCostumes: CostumeItem[];
  /** Visual checklist of obtained Unown letters (A-Z, !, ?) — does not alter PoGO search string */
  unownObtained?: Record<string, boolean>;
  /** Visual checklist of obtained Pokémon forms (regional & multi-form) */
  formsObtained?: Record<string, boolean>;
  updatedAt: number;
  lastChangeNote?: string;
}

export type CompetitionPresetId = 'standard' | 'gofest' | 'gotour' | 'wildarea' | 'custom';
export type CompetitionRuleGroup = 'wild' | 'special' | 'raid' | 'background' | 'mighty' | 'custom';
export type CompetitionDayKey = 'day1' | 'day2';

export interface CompetitionRule {
  id: string;
  label: string;
  group: CompetitionRuleGroup;
  points: number;
  enabled: boolean;
  isPenalty?: boolean;
}

export interface CompetitionGuestPlayer {
  id: string;
  name: string;
  countsByDay: Record<CompetitionDayKey, Record<string, number>>;
}

export interface CompetitionLogItem {
  id: string;
  time: string;
  ruleLabel: string;
  delta: number;
  pointsDelta: number;
  day: CompetitionDayKey;
}

export interface CompetitionState {
  eventId: string;
  eventName: string;
  presetId: CompetitionPresetId;
  activeDay: CompetitionDayKey;
  rules: CompetitionRule[];
  myCountsByDay: Record<CompetitionDayKey, Record<string, number>>;
  guestPlayers: CompetitionGuestPlayer[];
  recentEvents: CompetitionLogItem[];
  updatedAt: number;
}

export interface MemberSnapshot {
  profile: TrainerProfile;
  hundo: CategoryState;
  shiny: CategoryState;
  updatedAt: number;
  version: number;
  /** Optional shared update channel (GitHub repo or version.json / APK URL) so friends auto-receive app updates */
  sharedUpdateSource?: string;
  /** Live 8-hour event competition counts & rules synced across the room */
  competition?: CompetitionState;
}

export type SyncMode = 'instant' | 'offline' | 'firebase' | 'custom';

export interface SyncRoomConfig {
  mode: SyncMode;
  endpointUrl: string;
  roomCode: string;
  authSecret?: string;
  pollIntervalMs?: number;
  customRelays?: string[];
}

export interface ActivityLogEntry {
  id: string;
  timestamp: number;
  username: string;
  category: FilterCategory | 'costume' | 'sync';
  summary: string;
  isRemote?: boolean;
}

export interface AppSettings {
  notificationsEnabled: boolean;
  /** Local protected storage tags appended when copying a friend's filter into MY game */
  protectedStorageTags: string[];
  autoAppendProtectedTags: boolean;
  /** Optional GitHub "usuario/repo", version.json URL, or direct APK URL for in-app updates */
  updateSourceUrl: string;
  /** PokeGenie-style IV renaming hierarchy rules */
  ivRenameRules?: IvRenameRules;
}

export interface PersistedAppState {
  schemaVersion: 1;
  activeProfile: TrainerProfile | null;
  savedProfiles: TrainerProfile[];
  savedRooms?: SavedRoomEntry[];
  myHundo: CategoryState;
  myShiny: CategoryState;
  competition?: CompetitionState;
  roomConfig: SyncRoomConfig;
  remoteMembers: Record<string, MemberSnapshot>;
  settings: AppSettings;
  activityLog: ActivityLogEntry[];
  pendingSync: boolean;
  version: number;
}

export interface AccountBackupPayload {
  app: 'pogo-trade-sync';
  schemaVersion: 1;
  exportedAt: number;
  profile: TrainerProfile;
  hundo: CategoryState;
  shiny: CategoryState;
  roomConfig: SyncRoomConfig;
  settings: AppSettings;
}
