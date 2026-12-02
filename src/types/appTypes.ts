import type { CostumeItem, CostumeStatus } from '../data/costumes';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';

export type TrainerTeam = 'valor' | 'mystic' | 'instinct';

export interface TrainerProfile {
  id: string;
  username: string;
  city: string;
  team: TrainerTeam;
  pin?: string; // Optional simple 4-digit PIN for quick local lock / profile switch
  createdAt: number;
}

export interface CategoryState {
  filter: FilterConfig;
  costumeStatuses: Record<string, CostumeStatus>;
  customCostumes: CostumeItem[];
  updatedAt: number;
  lastChangeNote?: string;
}

export interface MemberSnapshot {
  profile: TrainerProfile;
  hundo: CategoryState;
  shiny: CategoryState;
  updatedAt: number;
  version: number;
  /** Optional shared update channel (GitHub repo or version.json / APK URL) so friends auto-receive app updates */
  sharedUpdateSource?: string;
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
}

export interface PersistedAppState {
  schemaVersion: 1;
  activeProfile: TrainerProfile | null;
  savedProfiles: TrainerProfile[];
  myHundo: CategoryState;
  myShiny: CategoryState;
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
