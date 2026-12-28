import type { CostumeItem, CostumeStatus } from '../data/costumes';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';
import type { IvRenameRules } from '../engine/ivRenameEngine';
import type { MegaLevel } from '../data/megaGigaDex';

export type TrainerTeam = 'valor' | 'mystic' | 'instinct';
export type ThemeMode = 'dark' | 'light'; // 'dark' = Lujo Ball, 'light' = Pokéball
export type AppLanguage = 'es' | 'en' | 'ja';
export type ConnectionState = 'offline' | 'connecting' | 'live' | 'online' | 'error';
export type HomeStatCardId = 'hundo' | 'shiny' | 'shundos' | 'nundos';
export type BackendMode = 'relay' | 'custom_server';
export type FriendshipLevel = 'good' | 'great' | 'ultra' | 'best' | 'forever';

export interface FriendCodeEntry {
  id: string;
  code: string; // Formatted 12 digits: "0000 0000 0000"
  label?: string;
}

export interface TrainerProfile {
  id: string;
  username: string;
  city: string;
  team: TrainerTeam;
  /** Optional profile icon id (e.g. 'trainer:red'). Empty/undefined defaults to the Unown sprite of the username initial. */
  avatarId?: string;
  trainerLevel?: number;
  vivillonPatternId?: string;
  /** Opt-in visibility in the privacy-strict Vivillon Friend Finder (zero location/country) */
  vivillonDirectoryOptIn?: boolean;
  /** Primary + optional extra friend codes (by default 1 entry shown) */
  friendCodes?: FriendCodeEntry[];
  /** Cryptographic profile ownership key (public hex + local recovery key for nick protection) */
  ownerPublicKey?: string;
  recoveryKey?: string;
  pin?: string;
  /** True once the trainer has completed the post-registration profile setup screen */
  profileSetupCompleted?: boolean;
  createdAt: number;
}

export interface SavedRoomEntry {
  code: string;
  label: string;
  maxMembers?: number; // 0 or undefined = unlimited
  hasPassword?: boolean;
  lastUsedAt: number;
}

export interface DirectFriendEntry {
  id: string;
  username: string;
  roomCode: string;
  vivillonPatternId?: string;
  friendCode?: string;
  addedAt: number;
}

export interface DailyTradeSessionState {
  dateKey: string; // YYYY-MM-DD local date
  specialTradesDone: number;
  dailyLimitCompleted: boolean;
  luckyCount: number;
}

export interface TutorialCompletionRecord {
  completedVersion: string;
  seenStepIds: string[];
  updatedAt: number;
}

export interface CategoryState {
  filter: FilterConfig;
  costumeStatuses: Record<string, CostumeStatus>;
  customCostumes: CostumeItem[];
  unownObtained?: Record<string, boolean>;
  formsObtained?: Record<string, boolean>;
  megaObtained?: Record<string, boolean>;
  gigaObtained?: Record<string, boolean>;
  updatedAt: number;
  lastChangeNote?: string;
}

export interface TradeOfferEntry {
  dexId: number;
  shiny?: boolean;
  costumeNote?: string;
  quantity?: number;
}

export interface LuckyTradeEntry {
  id: string;
  friendName: string;
  friendMemberId?: string;
  myOffer: string;
  theirOffer: string;
  notes?: string;
  completed?: boolean;
  updatedAt: number;
}

export interface SavedShowcaseCandidate {
  id: string;
  dexId: number;
  formId?: string;
  name: string;
  heightM: number;
  weightKg: number;
  isXxl: boolean;
  minPoints: number;
  maxPoints: number;
  savedAt: number;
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
  ruleId: string;
  ruleLabel: string;
  delta: number;
  pointsDelta: number;
  day: CompetitionDayKey;
  targetId?: string; // 'me' or guestId
}

export interface CompetitionState {
  eventId: string;
  eventName: string;
  presetId: CompetitionPresetId;
  activeDay: CompetitionDayKey;
  scheduleStart?: string; // e.g. "10:00"
  scheduleEnd?: string;   // e.g. "18:00"
  rulesHash?: string;
  rules: CompetitionRule[];
  myCountsByDay: Record<CompetitionDayKey, Record<string, number>>;
  guestPlayers: CompetitionGuestPlayer[];
  recentEvents: CompetitionLogItem[];
  updatedAt: number;
}

export interface RoomMetadata {
  roomName: string;
  maxMembers: number; // 0 = unlimited
  createdBy: string;
  createdAt: number;
  hasPassword?: boolean;
  competitionRules?: CompetitionRule[];
  competitionRulesHash?: string;
}

export interface MemberSnapshot {
  profile: TrainerProfile;
  hundo: CategoryState;
  shiny: CategoryState;
  /** Optional visual showcase of Shundos (100% ★), independent of search codes */
  shundos?: number[];
  /** Optional form/regional tags per Shundo dexId */
  shundoForms?: Record<number, string[]>;
  /** Optional visual collection of 0% Nundos, independent of search codes */
  nundos?: number[];
  /** Optional form/regional tags per 0% Nundo dexId */
  nundoForms?: Record<number, string[]>;
  /** Optional Mega Evolution levels (0-4) per megaId */
  megaLevels?: Record<string, MegaLevel>;
  /** Optional list of Pokémon offered for trade (used by TradeMatchEngine) */
  offers?: TradeOfferEntry[];
  /** Room-wide metadata broadcast by creator/members */
  roomMeta?: RoomMetadata;
  updatedAt: number;
  /** Timestamp of the trainer's most recent active presence heartbeat (used for honest online indicator) */
  lastOnlineAt?: number;
  version: number;
  sharedUpdateSource?: string;
  competition?: CompetitionState;
}

export type SyncMode = 'instant' | 'offline' | 'firebase' | 'custom';

export interface SyncRoomConfig {
  mode: SyncMode;
  endpointUrl: string;
  roomCode: string;
  roomName?: string;
  maxMembers?: number; // 0 = unlimited
  roomPassword?: string;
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

export interface FeatureFlags {
  showDeveloperCredits: boolean;
}

export interface BagCleanerPreset {
  id: string;
  name: string;
  query: string;
  createdAt: number;
}

export type EventInterestLevel = 'priority' | 'interested' | 'skip';

export interface EventTargetMark {
  dexId: number;
  interest: EventInterestLevel;
  tags: ('100%' | 'Shiny' | 'Shundo' | 'PvP' | 'XXL')[];
}

export interface CustomEventPlan {
  id: string;
  name: string;
  dateRange: string;
  sections: {
    id: string;
    title: string;
    dexIds: number[];
  }[];
  marks: Record<number, EventTargetMark>;
  isCustom?: boolean;
  updatedAt: number;
}

export interface PlayedEventRecord {
  id: string;
  eventId: string;
  eventName: string;
  dateRange: string;
  playedAt: number;
  hasTicket: boolean;
  priorityCount: number;
  shiniesCaught: number;
  hundosCaught: number;
  shundosCaught: number;
  notes?: string;
}

export interface BugReportItem {
  id: string;
  createdAt: number;
  reporterName: string;
  screen: string;
  description: string;
  appVersion: string;
  platform: string;
  recentLogs: string[];
  resolved?: boolean;
}

export interface PrivateGeoLocation {
  label: string;
  lat: number;
  lon: number;
  countryCode?: string;
  admin1?: string;
  updatedAt?: number;
}

export type FriendshipTargetTier =
  | 'good'
  | 'great'
  | 'ultra'
  | 'best'
  | 'forever'
  | 'forever_repeat';

export interface FriendshipTrackerEntry {
  id: string;
  trainerName: string;
  targetTier: FriendshipTargetTier;
  pointsRemaining: number;
  isLuckyFriend: boolean;
  updatedAt: number;
  source: 'ocr_screenshot' | 'ocr_overlay' | 'manual' | 'shared_sync';
  /** Learned Vivillon pattern from scanned gift postcards (used only when no linked app profile specifies one) */
  vivillonPatternId?: string;
  /** Recent postcard location strings seen from this friend (used to match Vivillon disputes to check gifts) */
  vivillonLocations?: string[];
  /** True when the entry was created only from a gift postcard scan and real friendship hearts haven't been scanned yet */
  friendshipLevelPending?: boolean;
  /** Optional normalized username of a TradeSync PG friend account linked to this PoGO friend for mutual XP sync */
  linkedAccountUsername?: string;
  /** Display name of who last synced this mutual progress (if linked) */
  lastSyncedBy?: string;
  /** Whether the Remote Trade for the current Level 5 (forever_repeat) iteration is available (true) or already used (false) */
  remoteTradeAvailable?: boolean;
  /** Timestamp of the last time this friendship progressed (tier advanced or pointsRemaining decreased) */
  lastProgressChangedAt?: number;
  /** Set when a newer scan (>= 7 days after lastProgressChangedAt) confirmed zero progress on tier & points */
  stagnantConfirmedSince?: number;
}

export interface RadarSettings {
  /** Strictly local reference coordinates (never uploaded to server) */
  homeLat?: number;
  homeLng?: number;
  homeLabel?: string;
  /** Maximum distance in km for matching alerts & notifications */
  radiusKm: number;
  /** Also match sightings whose species is missing from the Shiny list */
  includeShinyWanted: boolean;
  /** Send local notification when a friend reports a matching sighting within radius */
  notifyMatches: boolean;
}

export interface AppSettings {
  notificationsEnabled: boolean;
  protectedStorageTags: string[];
  autoAppendProtectedTags: boolean;
  updateSourceUrl: string;
  ivRenameRules?: IvRenameRules;
  backendMode?: BackendMode;
  customBackendUrl?: string;
  featureFlags?: FeatureFlags;
  /** Opt-out toggle for local/background JSONL scanner diagnostic telemetry (GDPR/Play Store) */
  telemetryOptOut?: boolean;
  /** Visual theme mode: 'dark' (Lujo Ball) or 'light' (Pokéball) */
  themeMode?: ThemeMode;
  /** UI and Pokémon GO search-code language (auto-detected from device, supports 'es' | 'en' | 'ja') */
  language?: AppLanguage;
  /** Up to 3 visible collection summary cards on Home (default: ['hundo', 'shiny']) */
  homeStatCards?: HomeStatCardId[];
  /** Up to 3 pinned favorite shortcut IDs displayed in the bottom floating bar (default: ['home', 'iv', 'xxl']) */
  pinnedShortcuts?: string[];
  /** Strictly private geographic location (NEVER shared with friends/directory) used to list local regionals */
  privateGeoLocation?: PrivateGeoLocation;
  /** Normalized usernames of friends pinned/starred to appear in Home & quick list switcher */
  pinnedFriendUsernames?: string[];
  /** One-time flag marking that existing accounts were prompted to complete missing profile data */
  profileSetupPromptedV353?: boolean;
  /** One-time flag marking that accounts with legacy default Lv. 40 were asked to confirm/update their real level */
  level40ReviewPromptedV358?: boolean;
  /** Strictly local privacy-first sightings radar settings */
  radarSettings?: RadarSettings;
}

export interface PersistedAppState {
  schemaVersion: 1 | 2 | 3;
  activeProfile: TrainerProfile | null;
  savedProfiles: TrainerProfile[];
  savedRooms?: SavedRoomEntry[];
  directFriends?: DirectFriendEntry[];
  myHundo: CategoryState;
  myShiny: CategoryState;
  myMegaLevels?: Record<string, MegaLevel>;
  myShundos?: number[];
  myShundoForms?: Record<number, string[]>;
  myNundos?: number[];
  myNundoForms?: Record<number, string[]>;
  myOffers?: TradeOfferEntry[];
  luckyTrades?: LuckyTradeEntry[];
  dailyTradeSession?: DailyTradeSessionState;
  showcaseCandidates?: SavedShowcaseCandidate[];
  bagCleanerPresets?: BagCleanerPreset[];
  eventPlans?: Record<string, Record<string, EventTargetMark>>;
  playedEvents?: PlayedEventRecord[];
  customEvents?: CustomEventPlan[];
  competition?: CompetitionState;
  friendshipEntries?: FriendshipTrackerEntry[];
  hiddenDirectoryUserIds?: string[];
  tutorialProgress?: Record<string, TutorialCompletionRecord>;
  formsSyncMigratedV310?: boolean;
  roomConfig: SyncRoomConfig;
  remoteMembers: Record<string, MemberSnapshot>;
  settings: AppSettings;
  activityLog: ActivityLogEntry[];
  pendingSync: boolean;
  version: number;
}

export interface AccountBackupPayload {
  app: 'pogo-trade-sync' | 'tradesync-pg';
  schemaVersion: 1 | 2 | 3;
  exportedAt: number;
  profile: TrainerProfile;
  hundo: CategoryState;
  shiny: CategoryState;
  megaLevels?: Record<string, MegaLevel>;
  shundos?: number[];
  shundoForms?: Record<number, string[]>;
  nundos?: number[];
  nundoForms?: Record<number, string[]>;
  offers?: TradeOfferEntry[];
  luckyTrades?: LuckyTradeEntry[];
  showcaseCandidates?: SavedShowcaseCandidate[];
  savedRooms?: SavedRoomEntry[];
  directFriends?: DirectFriendEntry[];
  eventPlans?: Record<string, Record<string, EventTargetMark>>;
  playedEvents?: PlayedEventRecord[];
  customEvents?: CustomEventPlan[];
  bagCleanerPresets?: BagCleanerPreset[];
  friendshipEntries?: FriendshipTrackerEntry[];
  roomConfig: SyncRoomConfig;
  settings: AppSettings;
}
