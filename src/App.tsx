import { lazy, Suspense, useCallback, useEffect, useMemo, useRef, useState, type ComponentType } from 'react';
import { Capacitor } from '@capacitor/core';
import { StatusBar, Style } from '@capacitor/status-bar';
import {
  Wifi,
  WifiOff,
  Users,
  Grid,
  Bug,
  HelpCircle,
  Layers,
  Shirt,
  SlidersHorizontal,
  Undo2,
  Settings,
  BellRing,
  ArrowDownCircle,
  Gauge,
  Trophy,
  Plus,
  ChevronLeft,
  Menu,
  X,
  Home,
  ClipboardPaste,
  Flame,
  ArrowLeftRight,
  Swords,
  Package,
  Calendar,
  Sparkles,
  ShieldAlert,
  Info,
  AlertTriangle,
  Pin,
  Award,
  Sun,
  Moon,
  Share2,
  Shield,
  Activity,
  Inbox,
  ScanLine,
  Flag,
  Terminal,
  Radar,
  MapPin,
  Compass,
} from 'lucide-react';
import { APP_INFO } from './config/appInfo';
import { IosInstallBanner } from './components/IosInstallBanner';
import { TrainerAvatar } from './components/TrainerAvatar';
import {
  detectDeviceLanguage,
  getAppLanguage,
  getStrings,
  getUiCopy,
  setAppLanguage,
  tr,
} from './i18n/es';
import { isDeveloperAccount } from './features/devTools/devAccountGuard';
import {
  hydrateCachedCatalogSync,
  maybeAutoRefreshDataCatalog,
  subscribeDataCatalogUpdates,
} from './services/dataCatalogService';
import { DailyBonusBanner } from './features/bonuses/DailyBonusBanner';
import {
  applyFormToggleToCategoryState,
  syncFilterChangeToCategoryState,
} from './engine/formsPokedexSyncEngine';
import {
  markTutorialCompleted,
  resolveTutorialForSection,
} from './features/tutorials/tutorialEngine';
import { getBackendProvider, setActiveBackendSettings } from './services/backend/BackendRegistry';
import { maybeFlushDiagnosticTelemetry } from './services/telemetryService';
import {
  setPlayStoreClassicSpritesEnabled,
  setV4SpritesEnabled,
  subscribeV4SpritesFlag,
} from './services/v4SpritesFlagService';
import {
  initDistributionChannel,
  isPlayStoreChannel,
} from './services/distributionChannelService';
import {
  consumeOverlayDeepLink,
  syncOverlayQuickData,
} from './services/floatingOverlayService';
import {
  DEFAULT_BAG_CLEANER_OPTIONS,
  buildBagCleanerQuery,
} from './features/bagCleaner/bagCleanerEngine';
import {
  DEFAULT_UPDATE_SOURCE,
  FALLBACK_APP_VERSION,
  checkForAppUpdate,
  downloadAndInstallApk,
  getCurrentAppVersion,
  type AppVersionInfo,
  type DownloadProgressEvent,
  type RemoteUpdateInfo,
} from './services/updaterService';
import {
  buildBackupPayload,
  createEmptyHundoState,
  createEmptyShinyState,
  createHundoStateFromCode,
  createInitialAppState,
  isTrainerProfileIncomplete,
  loadPersistedState,
  savePersistedState,
} from './services/storageService';
import {
  FriendNotificationBatcher,
  type FriendChangeSummary,
} from './engine/friendNotificationEngine';
import { initNotifications, sendUpdateNotification } from './services/notificationService';
import type { ConnectionState } from './types/appTypes';
import {
  serializePogoFilter,
  type FilterCategory,
  type FilterConfig,
} from './engine/pogoFilterEngine';
import {
  applyUnknownTokenResolutions,
  detectUnknownTokensInConfig,
  type UnknownCodeItem,
} from './engine/unknownTokenEngine';
import type {
  AccountBackupPayload,
  ActivityLogEntry,
  CategoryState,
  MemberSnapshot,
  PersistedAppState,
  SyncRoomConfig,
  TrainerProfile,
} from './types/appTypes';
import { DEFAULT_COSTUMES, type CostumeItem, type CostumeStatus } from './data/costumes';
import {
  GIGA_DEX_CATALOG,
  MEGA_DEX_CATALOG,
  countObtainedGigaEntries,
  countObtainedMegaEntries,
} from './data/megaGigaDex';
import type { InitialListChoice } from './components/LoginScreen';
const LoginScreen = lazy(() =>
  import('./components/LoginScreen').then((m) => ({ default: m.LoginScreen }))
);
const ShareAppModal = lazy(() =>
  import('./components/ShareAppModal').then((m) => ({ default: m.ShareAppModal }))
);
import {
  isSessionLinkedToProfile,
  loadAccountSession,
  logoutAccountSession,
  pullNewerEncryptedVaultIfAvailable,
  syncEncryptedVaultNow,
  type AccountSession,
} from './services/accountAuthService';
import {
  acceptFriendRequest,
  addFriendByQuery,
  declineFriendRequest,
  fetchFriendsState,
  fetchRemotePostcardOverrides,
  fetchSharedFriendshipXp,
  pushMyFriendSnapshot,
  removeServerFriend,
  type IncomingFriendRequest,
  type OutgoingFriendRequest,
  type ServerFriendRecord,
} from './services/friendsSyncService';
const PokedexGrid = lazy(() =>
  import('./components/PokedexGrid').then((m) => ({ default: m.PokedexGrid }))
);
const VivillonPanel = lazy(() =>
  import('./components/VivillonPanel').then((m) => ({ default: m.VivillonPanel }))
);
const TagsAndFiltersPanel = lazy(() =>
  import('./components/TagsAndFiltersPanel').then((m) => ({ default: m.TagsAndFiltersPanel }))
);
const UnownPanel = lazy(() =>
  import('./components/UnownPanel').then((m) => ({ default: m.UnownPanel }))
);
const MegaDexPanel = lazy(() =>
  import('./components/MegaDexPanel').then((m) => ({ default: m.MegaDexPanel }))
);
const GigaDexPanel = lazy(() =>
  import('./components/GigaDexPanel').then((m) => ({ default: m.GigaDexPanel }))
);
const CustomMenuPanel = lazy(() =>
  import('./components/CustomMenuPanel').then((m) => ({ default: m.CustomMenuPanel }))
);
import { CodeBarAndModal } from './components/CodeBarAndModal';

// Lazy-loaded heavy secondary panels & modals to slash cold-start JS parse time & RAM on Android WebView
const CostumesPanel = lazy(() =>
  import('./components/CostumesPanel').then((m) => ({ default: m.CostumesPanel }))
);
const FormsPanel = lazy(() =>
  import('./components/FormsPanel').then((m) => ({ default: m.FormsPanel }))
);
const IvScannerPanel = lazy(() =>
  import('./components/IvScannerPanel').then((m) => ({ default: m.IvScannerPanel }))
);
const ShowcasePanel = lazy(() =>
  import('./components/ShowcasePanel').then((m) => ({ default: m.ShowcasePanel }))
);
const CompetitionPanel = lazy(() =>
  import('./components/CompetitionPanel').then((m) => ({ default: m.CompetitionPanel }))
);
const UpdateChangelogModal = lazy(() =>
  import('./components/UpdateChangelogModal').then((m) => ({ default: m.UpdateChangelogModal }))
);
const UnknownCodeResolverModal = lazy(() =>
  import('./components/UnknownCodeResolverModal').then((m) => ({
    default: m.UnknownCodeResolverModal,
  }))
);
const SyncAndAccountModal = lazy(() =>
  import('./components/SyncAndAccountModal').then((m) => ({ default: m.SyncAndAccountModal }))
);
const AccountPasswordSetupModal = lazy(() =>
  import('./components/AccountPasswordSetupModal').then((m) => ({
    default: m.AccountPasswordSetupModal,
  }))
);
import {
  DEFAULT_RADAR_SETTINGS,
  evaluateFriendSightings,
  formatDistanceLabel,
  type FriendSighting,
} from './features/radar/sightingsEngine';
import {
  FRIENDSHIP_TIER_ORDER,
  attachPostcardVivillonToFriend,
  upsertFriendshipEntryWithStatus,
} from './features/friendship/friendshipXpEngine';
import {
  loadLearnedPostcardOverrides,
  mergeRemotePostcardOverrides,
  resolveVivillonFromPostcardText,
} from './features/friendship/postcardVivillonEngine';
import {
  consumePendingFriendshipScansNative,
  consumePendingPostcardScansNative,
} from './services/floatingOverlayService';
import type { AppLanguage, FriendshipTargetTier } from './types/appTypes';
import {
  deleteFriendSighting,
  fetchFriendSightings,
  postFriendSighting,
} from './services/sightingsService';

import type { ProfileSetupMode } from './features/profile/ProfileModal';
const ProfileModal = lazy(() =>
  import('./features/profile/ProfileModal').then((m) => ({ default: m.ProfileModal }))
);
const RoomManagementModal = lazy(() =>
  import('./features/rooms/RoomManagementModal').then((m) => ({ default: m.RoomManagementModal }))
);
const TradeMatchPanel = lazy(() =>
  import('./features/tradeMatch/TradeMatchPanel').then((m) => ({ default: m.TradeMatchPanel }))
);
const PvpEvaluatorPanel = lazy(() =>
  import('./features/pvp/PvpEvaluatorPanel').then((m) => ({ default: m.PvpEvaluatorPanel }))
);
const BoxValuePanel = lazy(() =>
  import('./features/boxValue/BoxValuePanel').then((m) => ({ default: m.BoxValuePanel }))
);
const EventPlannerPanel = lazy(() =>
  import('./features/events/EventPlannerPanel').then((m) => ({ default: m.EventPlannerPanel }))
);
const RadarSightingsPanel = lazy(() =>
  import('./features/radar/RadarSightingsPanel').then((m) => ({
    default: m.RadarSightingsPanel,
  }))
);
const BagCleanerPanel = lazy(() =>
  import('./features/bagCleaner/BagCleanerPanel').then((m) => ({ default: m.BagCleanerPanel }))
);
const RaidCheatsheetPanel = lazy(() =>
  import('./features/raids/RaidCheatsheetPanel').then((m) => ({ default: m.RaidCheatsheetPanel }))
);
const AppInfoModal = lazy(() =>
  import('./features/profile/AppInfoModal').then((m) => ({ default: m.AppInfoModal }))
);
const BugReportModal = lazy(() =>
  import('./features/devTools/BugReportModal').then((m) => ({ default: m.BugReportModal }))
);
const DeveloperModePanel = lazy(() =>
  import('./features/devTools/DeveloperModePanel').then((m) => ({ default: m.DeveloperModePanel }))
);
import type { DeveloperSectionId } from './features/devTools/DeveloperModePanel';
const ShundosPanel = lazy(() =>
  import('./features/shundos/ShundosPanel').then((m) => ({ default: m.ShundosPanel }))
);
const NundosPanel = lazy(() =>
  import('./features/shundos/ShundosPanel').then((m) => ({ default: m.NundosPanel }))
);
const FriendshipsExperiencePanel = lazy(() =>
  import('./features/friendship/FriendshipsExperiencePanel').then((m) => ({
    default: m.FriendshipsExperiencePanel,
  }))
);
const TutorialOverlayModal = lazy(() =>
  import('./features/tutorials/TutorialOverlayModal').then((m) => ({
    default: m.TutorialOverlayModal,
  }))
);
import {
  computePlayerTotals,
  createDefaultCompetitionState,
} from './data/competitionTemplates';
import { DEFAULT_IV_RENAME_RULES } from './engine/ivRenameEngine';
import { APP_THEME_MODES } from './theme/teamTheme';
import {
  UI_STUDIO_CONFIG,
  applyStudioThemeOverrides,
  findCustomPageBySubTab,
  getStudioGridColsClass,
  resolveStudioIcon,
  resolveStudioMenuCards,
} from './config/uiStudioConfig';
import { normalizeRoomCode } from './sync/roomCrypto';
import { getFriendPresenceInfo } from './sync/presenceHelper';

type BuiltinSubTab =
  | 'home'
  | 'dexHub'
  | 'collectionsHub'
  | 'evalHub'
  | 'eventsHub'
  | 'friendsHub'
  | 'pokedex'
  | 'megaDex'
  | 'gigaDex'
  | 'vivillon'
  | 'unown'
  | 'forms'
  | 'costumes'
  | 'competition'
  | 'tradeMatch'
  | 'pvp'
  | 'boxValue'
  | 'events'
  | 'radar'
  | 'bagCleaner'
  | 'raids'
  | 'iv'
  | 'xxl'
  | 'tags'
  | 'shundos'
  | 'nundos'
  | 'friendshipXp'
  | 'postcardVivillon'
  | 'vivillonFinder'
  | 'discoverTrainers'
  | 'devHub'
  | 'devOverview'
  | 'devFeedback'
  | 'devAccounts'
  | 'devTelemetry'
  | 'devBugs'
  | 'devCredits'
  | 'devLogs';

type SubTab = BuiltinSubTab | `custom:${string}`;

const SECTION_TITLES: Record<BuiltinSubTab, string> = {
  home: APP_INFO.appName,
  dexHub: 'Códigos de búsqueda',
  collectionsHub: 'Colecciones',
  evalHub: 'Valoración, PvP y XXL',
  eventsHub: 'Eventos y Competición',
  friendsHub: 'Amistad e Intercambios',
  pokedex: 'Pokédex',
  megaDex: 'MegaDex',
  gigaDex: 'GigaDex',
  vivillon: 'Vivillon',
  unown: 'Unown',
  forms: 'Formas',
  costumes: 'Disfraces',
  competition: 'Competición 8h',
  tradeMatch: 'Intercambios',
  pvp: 'Evaluador PvP',
  boxValue: 'Calculadora de Cajas',
  events: 'Planificador de Eventos',
  radar: 'Radar y Avistamientos',
  bagCleaner: 'Limpiar Inventario',
  raids: 'Chuleta de Raids',
  tags: 'Filtros',
  iv: 'Evaluador IV',
  xxl: 'Exhibiciones XXL',
  shundos: 'Shundos (100% ★)',
  nundos: 'Nundos (0%)',
  friendshipXp: 'XP y Huevo Suerte',
  postcardVivillon: 'Escáner de Postales',
  vivillonFinder: 'Buscador Vivillon',
  discoverTrainers: 'Descubrir Entrenadores',
  devHub: 'Desarrollador',
  devOverview: 'Resumen y Catálogo',
  devFeedback: 'Buzón de comentarios',
  devAccounts: 'Cuentas',
  devTelemetry: 'Escáner OCR',
  devBugs: 'Reportes de Bugs',
  devCredits: 'Perfil y Créditos',
  devLogs: 'Logs locales',
};

const SECTION_TITLES_EN: Record<BuiltinSubTab, string> = {
  home: APP_INFO.appName,
  dexHub: 'Search Codes',
  collectionsHub: 'Collections',
  evalHub: 'IV, PvP & XXL',
  eventsHub: 'Events & Competition',
  friendsHub: 'Friends & Trades',
  pokedex: 'Pokédex',
  megaDex: 'MegaDex',
  gigaDex: 'GigaDex',
  vivillon: 'Vivillon',
  unown: 'Unown',
  forms: 'Forms',
  costumes: 'Costumes',
  competition: '8h Competition',
  tradeMatch: 'Trades',
  pvp: 'PvP Evaluator',
  boxValue: 'Box Calculator',
  events: 'Event Planner',
  radar: 'Sightings Radar',
  bagCleaner: 'Bag Cleaner',
  raids: 'Raid Cheatsheet',
  tags: 'Filters',
  iv: 'IV Evaluator',
  xxl: 'XXL Showcases',
  shundos: 'Shundos (100% ★)',
  nundos: 'Nundos (0%)',
  friendshipXp: 'XP & Lucky Egg',
  postcardVivillon: 'Postcard Scanner',
  vivillonFinder: 'Vivillon Finder',
  discoverTrainers: 'Discover Trainers',
  devHub: 'Developer',
  devOverview: 'Overview & Catalog',
  devFeedback: 'Feedback Mailbox',
  devAccounts: 'Accounts',
  devTelemetry: 'OCR Scanner',
  devBugs: 'Bug Reports',
  devCredits: 'Profile & Credits',
  devLogs: 'Local Logs',
};

const SECTION_TITLES_JA: Record<BuiltinSubTab, string> = {
  home: APP_INFO.appName,
  dexHub: '検索コード',
  collectionsHub: 'コレクション',
  evalHub: '個体値・PvP・XXL',
  eventsHub: 'イベントと大会',
  friendsHub: 'フレンドと交換',
  pokedex: 'ポケモン図鑑',
  megaDex: 'メガ図鑑',
  gigaDex: 'キョダイ図鑑',
  vivillon: 'ビビヨン',
  unown: 'アンノーン',
  forms: 'すがた違い',
  costumes: 'コスチューム',
  competition: '8時間大会',
  tradeMatch: '交換',
  pvp: 'PvP評価',
  boxValue: 'ボックス計算',
  events: 'イベント計画',
  radar: '出現レーダー',
  bagCleaner: 'ボックス整理',
  raids: 'レイド早見表',
  tags: 'フィルター',
  iv: '個体値評価',
  xxl: 'XXLおひろめ',
  shundos: '色違い100%',
  nundos: '個体値0%',
  friendshipXp: '仲良し度XP',
  postcardVivillon: 'ポストカード判定',
  vivillonFinder: 'ビビヨン検索',
  discoverTrainers: 'トレーナー検索',
  devHub: '開発者モード',
  devOverview: '概要とカタログ',
  devFeedback: 'フィードバック',
  devAccounts: 'アカウント',
  devTelemetry: 'OCRスキャナー',
  devBugs: 'バグ報告',
  devCredits: 'プロフィールとクレジット',
  devLogs: 'ローカルログ',
};

function getSectionTitle(tab: SubTab, lang: AppLanguage = 'es'): string {
  if (tab.startsWith('custom:')) {
    return (
      findCustomPageBySubTab(tab)?.title ??
      (lang === 'ja' ? 'カスタムメニュー' : lang === 'en' ? 'Custom menu' : 'Menú personalizado')
    );
  }
  const map =
    lang === 'ja' ? SECTION_TITLES_JA : lang === 'en' ? SECTION_TITLES_EN : SECTION_TITLES;
  return map[tab as BuiltinSubTab] ?? APP_INFO.appName;
}

const PARENT_HUB: Partial<Record<BuiltinSubTab, BuiltinSubTab>> = {
  pokedex: 'dexHub',
  vivillon: 'dexHub',
  unown: 'dexHub',
  forms: 'dexHub',
  costumes: 'dexHub',
  tags: 'dexHub',
  bagCleaner: 'dexHub',
  megaDex: 'collectionsHub',
  gigaDex: 'collectionsHub',
  shundos: 'collectionsHub',
  nundos: 'collectionsHub',
  iv: 'evalHub',
  pvp: 'evalHub',
  xxl: 'evalHub',
  raids: 'evalHub',
  events: 'eventsHub',
  radar: 'eventsHub',
  competition: 'eventsHub',
  friendsHub: 'home',
  tradeMatch: 'friendsHub',
  friendshipXp: 'friendsHub',
  postcardVivillon: 'friendsHub',
  vivillonFinder: 'friendsHub',
  discoverTrainers: 'friendsHub',
  devHub: 'home',
  devOverview: 'devHub',
  devFeedback: 'devHub',
  devAccounts: 'devHub',
  devTelemetry: 'devHub',
  devBugs: 'devHub',
  devCredits: 'devHub',
  devLogs: 'devHub',
};

const DEV_SUBTAB_TO_SECTION: Partial<Record<BuiltinSubTab, DeveloperSectionId>> = {
  devOverview: 'overview',
  devFeedback: 'feedback',
  devAccounts: 'accounts',
  devTelemetry: 'telemetry',
  devBugs: 'bugs',
  devCredits: 'credits',
  devLogs: 'logs',
};

function getParentHub(tab: SubTab): BuiltinSubTab {
  if (tab.startsWith('custom:')) {
    return findCustomPageBySubTab(tab)?.parentMenu ?? 'home';
  }
  return PARENT_HUB[tab as BuiltinSubTab] ?? 'home';
}

const SUBTAB_TO_TUTORIAL_ID: Partial<Record<BuiltinSubTab, string>> = {
  home: 'home',
  dexHub: 'dex_hub',
  collectionsHub: 'collections_hub',
  evalHub: 'eval_hub',
  eventsHub: 'events_hub',
  friendsHub: 'friends_hub',
  pokedex: 'pokedex',
  megaDex: 'mega_dex',
  gigaDex: 'giga_dex',
  forms: 'forms',
  vivillon: 'vivillon',
  unown: 'unown',
  costumes: 'costumes',
  shundos: 'shundos',
  nundos: 'nundos',
  bagCleaner: 'bag_cleaner',
  tags: 'tags',
  tradeMatch: 'trades',
  friendshipXp: 'friendship_xp',
  postcardVivillon: 'postcard_vivillon',
  discoverTrainers: 'discover_trainers',
  vivillonFinder: 'vivillon_finder',
  events: 'events',
  radar: 'radar',
  xxl: 'showcase',
  iv: 'scanner',
  pvp: 'pvp',
  raids: 'raids',
  boxValue: 'box_value',
  competition: 'competition',
};

export default function App() {
  const [state, setState] = useState<PersistedAppState>(createInitialAppState);
  const [hydrated, setHydrated] = useState(false);
  const [catalogTick, setCatalogTick] = useState(0);
  const [category, setCategory] = useState<FilterCategory>('hundo');

  useEffect(() => {
    hydrateCachedCatalogSync();
    const unsub = subscribeDataCatalogUpdates(() => setCatalogTick((t) => t + 1));
    void maybeAutoRefreshDataCatalog();
    return unsub;
  }, []);
  void catalogTick;
  const [selectedOwnerId, setSelectedOwnerId] = useState<string>('me');
  const [subTab, setSubTab] = useState<SubTab>('home');
  const [roomMenuOpen, setRoomMenuOpen] = useState(false);
  const [roomInitialProfileUser, setRoomInitialProfileUser] = useState<string | null>(null);
  const [profileModalOpen, setProfileModalOpen] = useState(false);
  const [profileSetupMode, setProfileSetupMode] = useState<ProfileSetupMode>('edit');
  const [focusLocalRegionalsNonce, setFocusLocalRegionalsNonce] = useState(0);
  const [appInfoOpen, setAppInfoOpen] = useState(false);
  const [shareAppModalOpen, setShareAppModalOpen] = useState(false);
  const [bugReportOpen, setBugReportOpen] = useState(false);
  const [radialMenuOpen, setRadialMenuOpen] = useState(false);
  const [editingHomeStats, setEditingHomeStats] = useState(false);
  const [editingHomePins, setEditingHomePins] = useState(false);
  const [connectionState, setConnectionState] = useState<ConnectionState>('offline');
  const [connectionMessage, setConnectionMessage] = useState('Modo local');
  const [modalOpen, setModalOpen] = useState(false);
  const [modalTab, setModalTab] = useState<'account' | 'history'>('account');
  const [accountSession, setAccountSession] = useState<AccountSession | null>(null);
  const [accountSessionLoaded, setAccountSessionLoaded] = useState(false);
  const [myFriendCode, setMyFriendCode] = useState<string>(() => {
    try {
      return localStorage.getItem('tradesync_my_friend_code_v1') || '';
    } catch {
      return '';
    }
  });
  const [serverFriends, setServerFriends] = useState<ServerFriendRecord[]>([]);
  const [friendSightings, setFriendSightings] = useState<FriendSighting[]>([]);
  const [loadingSightings, setLoadingSightings] = useState(false);
  const [incomingRequests, setIncomingRequests] = useState<IncomingFriendRequest[]>([]);
  const [outgoingRequests, setOutgoingRequests] = useState<OutgoingFriendRequest[]>([]);
  const [passwordSetupOpen, setPasswordSetupOpen] = useState(false);
  const [passwordPromptDismissed, setPasswordPromptDismissed] = useState(false);
  const [toast, setToast] = useState<string | null>(null);
  const [unreadRemoteCount, setUnreadRemoteCount] = useState(0);
  const [undoStack, setUndoStack] = useState<{ hundo: CategoryState; shiny: CategoryState }[]>([]);
  const [appVersion, setAppVersion] = useState<AppVersionInfo>(FALLBACK_APP_VERSION);
  const [availableUpdate, setAvailableUpdate] = useState<RemoteUpdateInfo | null>(null);
  const [checkingUpdate, setCheckingUpdate] = useState(false);
  const [updateProgress, setUpdateProgress] = useState<DownloadProgressEvent | null>(null);
  const [updateStatusMsg, setUpdateStatusMsg] = useState<string | null>(null);
  const [dismissedUpdateVersion, setDismissedUpdateVersion] = useState<string | null>(null);
  const [importModalTrigger, setImportModalTrigger] = useState(0);
  const [v4SpritesTick, setV4SpritesTick] = useState(0);

  useEffect(() => subscribeV4SpritesFlag(() => setV4SpritesTick((n) => n + 1)), []);
  const [pendingUnknownReview, setPendingUnknownReview] = useState<{
    targetCategory: FilterCategory;
    baseConfig: FilterConfig;
    items: UnknownCodeItem[];
    isNewImport: boolean;
  } | null>(null);

  const lastAutoUpdateCheckRef = useRef<number>(0);
  const friendNotifBatcherRef = useRef<FriendNotificationBatcher>(
    new FriendNotificationBatcher(45_000, 120_000)
  );
  const friendPushDebounceRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const notifiedRequestUsersRef = useRef<Set<string>>(new Set());
  const notifiedUpdateVersionRef = useRef<string | null>(null);
  const cloudVaultPulledTokenRef = useRef<string | null>(null);
  const stateRef = useRef(state);
  stateRef.current = state;

  // Navigation history stack for Android Back gesture / tactile Back button
  const tabHistoryRef = useRef<SubTab[]>([]);
  const prevSubTabRef = useRef<SubTab>('home');
  const poppingBackRef = useRef(false);

  useEffect(() => {
    if (poppingBackRef.current) {
      poppingBackRef.current = false;
      prevSubTabRef.current = subTab;
      return;
    }
    if (prevSubTabRef.current !== subTab) {
      if (subTab === 'home') {
        tabHistoryRef.current = [];
      } else {
        tabHistoryRef.current = [...tabHistoryRef.current.slice(-15), prevSubTabRef.current];
      }
      prevSubTabRef.current = subTab;
    }
  }, [subTab]);

  // Expose native Android back handler (closes open modals/menus first, then steps back through menus)
  useEffect(() => {
    const win = window as unknown as { __pogoHandleBack?: () => boolean };
    win.__pogoHandleBack = () => {
      if (radialMenuOpen) {
        setRadialMenuOpen(false);
        return true;
      }
      if (pendingUnknownReview) {
        setPendingUnknownReview(null);
        return true;
      }
      if (roomMenuOpen) {
        setRoomMenuOpen(false);
        return true;
      }
      if (bugReportOpen) {
        setBugReportOpen(false);
        return true;
      }
      if (shareAppModalOpen) {
        setShareAppModalOpen(false);
        return true;
      }
      if (appInfoOpen) {
        setAppInfoOpen(false);
        return true;
      }
      if (profileModalOpen) {
        setProfileModalOpen(false);
        return true;
      }
      if (modalOpen) {
        setModalOpen(false);
        return true;
      }
      if (availableUpdate && dismissedUpdateVersion !== availableUpdate.versionName) {
        setDismissedUpdateVersion(availableUpdate.versionName);
        return true;
      }
      // Close any inner dialog/sheet (e.g. Disfraces/Formas modal or Pegar código modal) across ES/EN/JA
      const openDialog = document.querySelector('[role="dialog"]');
      if (openDialog) {
        const closeBtn = openDialog.querySelector(
          'button[data-dialog-close="true"], button[aria-label*="Cerrar"], button[aria-label*="cerrar"], button[aria-label*="Close"], button[aria-label*="close"], button[aria-label*="閉じる"]'
        ) as HTMLButtonElement | null;
        if (closeBtn) {
          closeBtn.click();
          return true;
        }
      }
      // Step back from an inner sub-view (e.g. an opened event inside Planificador de Eventos)
      const subBackBtn = document.querySelector(
        'button[data-subback="true"]'
      ) as HTMLButtonElement | null;
      if (subBackBtn) {
        subBackBtn.click();
        return true;
      }
      if (subTab !== 'home') {
        const prev = tabHistoryRef.current.pop() ?? 'home';
        poppingBackRef.current = true;
        setSubTab(prev);
        return true;
      }
      return false;
    };
    return () => {
      delete win.__pogoHandleBack;
    };
  }, [
    radialMenuOpen,
    pendingUnknownReview,
    roomMenuOpen,
    bugReportOpen,
    shareAppModalOpen,
    appInfoOpen,
    profileModalOpen,
    modalOpen,
    availableUpdate,
    dismissedUpdateVersion,
    subTab,
  ]);

  const showToast = useCallback((msg: string) => {
    setToast(msg);
  }, []);

  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(null), 3200);
    return () => clearTimeout(t);
  }, [toast]);

  // Initial load from native Preferences / localStorage + native Android app version
  useEffect(() => {
    let active = true;
    void loadPersistedState().then((loaded) => {
      if (!active) return;
      const resolvedLang = loaded.settings.language ?? detectDeviceLanguage();
      setAppLanguage(resolvedLang);
      setState(
        loaded.settings.language
          ? loaded
          : { ...loaded, settings: { ...loaded.settings, language: resolvedLang } }
      );
      setHydrated(true);
    });
    void getCurrentAppVersion().then((v) => {
      if (active) setAppVersion(v);
    });
    void initDistributionChannel().then((ch) => {
      if (!active || ch !== 'playStore') return;
      try {
        if (localStorage.getItem('tradesync_playstore_tutorials_reset_v1') !== '1') {
          localStorage.setItem('tradesync_playstore_tutorials_reset_v1', '1');
          setState((prev) => ({
            ...prev,
            tutorialProgress: {},
            version: prev.version + 1,
          }));
        }
      } catch {
        // ignore restricted storage
      }
    });
    return () => {
      active = false;
    };
  }, []);

  const handleCheckUpdate = useCallback(
    async (sourceUrl: string, silent = false) => {
      if (isPlayStoreChannel()) return;
      if (!sourceUrl.trim()) return;
      const lang = stateRef.current.settings.language ?? 'es';
      setCheckingUpdate(true);
      if (!silent) setUpdateStatusMsg(tr('Buscando nueva versión...', 'Checking for updates...', lang));
      const res = await checkForAppUpdate(sourceUrl);
      setCheckingUpdate(false);
      setAppVersion(res.current);

      if (res.error) {
        if (!silent) {
          setUpdateStatusMsg(res.error);
          showToast(res.error);
        }
        return;
      }

      if (res.hasUpdate && res.latest) {
        setAvailableUpdate(res.latest);
        setUpdateStatusMsg(
          tr(
            `Disponible versión ${res.latest.versionName}`,
            `Version ${res.latest.versionName} available`,
            lang
          )
        );
        if (notifiedUpdateVersionRef.current !== res.latest.versionName) {
          notifiedUpdateVersionRef.current = res.latest.versionName;
          showToast(
            tr(
              `🚀 Nueva actualización disponible: v${res.latest.versionName}`,
              `🚀 New update available: v${res.latest.versionName}`,
              lang
            )
          );
          if (stateRef.current.settings.notificationsEnabled) {
            void sendUpdateNotification(
              tr(
                `Actualización ${APP_INFO.appName} v${res.latest.versionName}`,
                `${APP_INFO.appName} v${res.latest.versionName} update`,
                lang
              ),
              tr(
                'Abre la app y pulsa Actualizar para instalarla en 1 toque.',
                'Open the app and tap Update to install in 1 tap.',
                lang
              )
            );
          }
        } else if (!silent) {
          showToast(
            tr(
              `Nueva actualización disponible: v${res.latest.versionName}`,
              `New update available: v${res.latest.versionName}`,
              lang
            )
          );
        }
      } else {
        setAvailableUpdate(null);
        if (!silent) {
          setUpdateStatusMsg(
            tr(
              `Ya tienes la última versión (v${res.current.versionName})`,
              `You already have the latest version (v${res.current.versionName})`,
              lang
            )
          );
          showToast(
            tr('Ya tienes la última versión instalada', 'You are on the latest version', lang)
          );
        }
      }
    },
    [showToast]
  );

  const handleInstallUpdate = useCallback(
    async (apkUrl: string) => {
      const lang = stateRef.current.settings.language ?? 'es';
      setUpdateProgress({ percent: 0, downloadedBytes: 0, totalBytes: 0 });
      setUpdateStatusMsg(tr('Descargando APK...', 'Downloading APK...', lang));
      const res = await downloadAndInstallApk(apkUrl, (prog) => {
        setUpdateProgress(prog);
      });
      setUpdateProgress(null);
      setUpdateStatusMsg(res.message);
      showToast(res.message);
    },
    [showToast]
  );

  // Automatic update check on startup, on returning to foreground, on network reconnect, and periodically
  useEffect(() => {
    if (!hydrated) return;
    const source = state.settings.updateSourceUrl?.trim() || DEFAULT_UPDATE_SOURCE;

    const triggerCheckIfDue = (force = false) => {
      const now = Date.now();
      // Throttle automatic checks to once every 2 minutes to respect GitHub API limits
      if (!force && now - lastAutoUpdateCheckRef.current < 120_000) return;
      lastAutoUpdateCheckRef.current = now;
      void handleCheckUpdate(source, true);
    };

    triggerCheckIfDue(true);

    const onVisibility = () => {
      if (document.visibilityState === 'visible') {
        triggerCheckIfDue(false);
      }
    };
    const onFocus = () => triggerCheckIfDue(false);
    const onOnline = () => triggerCheckIfDue(true);

    document.addEventListener('visibilitychange', onVisibility);
    window.addEventListener('focus', onFocus);
    window.addEventListener('online', onOnline);
    const interval = setInterval(() => {
      if (!document.hidden) triggerCheckIfDue(false);
    }, 15 * 60_000);

    return () => {
      document.removeEventListener('visibilitychange', onVisibility);
      window.removeEventListener('focus', onFocus);
      window.removeEventListener('online', onOnline);
      clearInterval(interval);
    };
  }, [hydrated, state.settings.updateSourceUrl, handleCheckUpdate]);

  // Persist state with lightweight debounce + immediate flush when backgrounded (saves disk I/O & battery)
  const latestStateRef = useRef(state);
  latestStateRef.current = state;
  useEffect(() => {
    if (!hydrated) return;
    const timer = setTimeout(() => {
      void savePersistedState(latestStateRef.current);
    }, 300);
    return () => clearTimeout(timer);
  }, [state, hydrated]);

  useEffect(() => {
    if (!hydrated) return;
    const flushState = () => {
      void savePersistedState(latestStateRef.current);
    };
    const onVis = () => {
      if (document.hidden) flushState();
    };
    document.addEventListener('visibilitychange', onVis);
    window.addEventListener('pagehide', flushState);
    return () => {
      document.removeEventListener('visibilitychange', onVis);
      window.removeEventListener('pagehide', flushState);
    };
  }, [hydrated]);

  // Apply Lujo Ball (dark) / Honor Ball (light) App Theme + Studio overrides + Android native StatusBar
  useEffect(() => {
    const team = state.activeProfile?.team ?? 'mystic';
    const themeMode = state.settings.themeMode === 'light' ? 'light' : 'dark';
    document.documentElement.dataset.team = team;
    document.documentElement.dataset.theme = themeMode;
    applyStudioThemeOverrides(themeMode);
    if (Capacitor.isNativePlatform()) {
      const modeMeta = APP_THEME_MODES[themeMode];
      void StatusBar.setStyle({
        style: modeMeta.isDark ? Style.Dark : Style.Light,
      }).catch(() => {});
      void StatusBar.setBackgroundColor({ color: modeMeta.statusBarHex }).catch(() => {});
    }
  }, [state.activeProfile?.team, state.settings.themeMode]);

  // Desktop TradeSync PG Studio live preview bridge (strictly localhost web dev, never on Android)
  useEffect(() => {
    if (Capacitor.isNativePlatform() || typeof window === 'undefined') return;
    if (!window.location.search.includes('studioPreview=1')) return;

    // Auto-bootstrap a local preview profile if the desktop browser has none yet
    if (hydrated && !state.activeProfile) {
      setPasswordPromptDismissed(true);
      setState((prev) => ({
        ...prev,
        activeProfile: {
          id: 'studio-preview-local',
          username: 'Vista Studio',
          city: '',
          team: 'mystic',
          createdAt: Date.now(),
        },
        roomConfig: { ...prev.roomConfig, mode: 'offline' },
      }));
    }

    const onStudioMessage = (ev: MessageEvent) => {
      if (
        ev.origin !== 'http://127.0.0.1:4177' &&
        ev.origin !== 'http://localhost:4177'
      ) {
        return;
      }
      const msg = ev.data as {
        type?: string;
        subTab?: string;
        themeMode?: 'dark' | 'light';
        team?: 'mystic' | 'valor' | 'instinct';
        language?: 'es' | 'en';
        modal?: 'friends' | 'profile' | 'info' | 'settings' | 'none';
      };
      if (!msg || typeof msg !== 'object') return;
      if (msg.type === 'studio:navigate' && typeof msg.subTab === 'string') {
        setRoomMenuOpen(false);
        setProfileModalOpen(false);
        setAppInfoOpen(false);
        setModalOpen(false);
        setSubTab(msg.subTab as SubTab);
      } else if (msg.type === 'studio:theme' && (msg.themeMode === 'dark' || msg.themeMode === 'light')) {
        setState((prev) => ({
          ...prev,
          settings: { ...prev.settings, themeMode: msg.themeMode },
        }));
      } else if (
        msg.type === 'studio:language' &&
        (msg.language === 'es' || msg.language === 'en' || msg.language === 'ja')
      ) {
        setState((prev) => ({
          ...prev,
          settings: { ...prev.settings, language: msg.language },
        }));
      } else if (msg.type === 'studio:openModal') {
        setRoomMenuOpen(msg.modal === 'friends');
        setProfileModalOpen(msg.modal === 'profile');
        setAppInfoOpen(msg.modal === 'info');
        setModalOpen(msg.modal === 'settings');
      } else if (
        msg.type === 'studio:team' &&
        (msg.team === 'mystic' || msg.team === 'valor' || msg.team === 'instinct')
      ) {
        setState((prev) =>
          prev.activeProfile
            ? { ...prev, activeProfile: { ...prev.activeProfile, team: msg.team! } }
            : prev
        );
      }
    };

    window.addEventListener('message', onStudioMessage);
    return () => window.removeEventListener('message', onStudioMessage);
  }, [hydrated, state.activeProfile]);

  // Hydrate authenticated cloud account session once on startup
  useEffect(() => {
    void loadAccountSession().then((s) => {
      setAccountSession(s);
      setAccountSessionLoaded(true);
    });
  }, []);

  // Prompt existing legacy users (updated from <= v3.1.4) to set a password & link their profile privately
  useEffect(() => {
    if (!hydrated || !accountSessionLoaded || !state.activeProfile || passwordPromptDismissed) {
      return;
    }
    if (!isSessionLinkedToProfile(accountSession, state.activeProfile.username)) {
      setPasswordSetupOpen(true);
    }
  }, [hydrated, accountSessionLoaded, state.activeProfile?.username, accountSession, passwordPromptDismissed]);

  // Pull a newer encrypted cloud vault automatically on startup if updated from another device
  useEffect(() => {
    if (!hydrated || !accountSessionLoaded || !state.activeProfile || !accountSession) return;
    if (!isSessionLinkedToProfile(accountSession, state.activeProfile.username)) return;
    if (cloudVaultPulledTokenRef.current === accountSession.sessionToken) return;
    cloudVaultPulledTokenRef.current = accountSession.sessionToken;

    const current = stateRef.current;
    const latestFriendshipAt = (current.friendshipEntries ?? []).reduce(
      (max, e) => Math.max(max, e.updatedAt || 0),
      0
    );
    const localLatestAt = Math.max(
      current.myHundo.updatedAt || 0,
      current.myShiny.updatedAt || 0,
      current.competition?.updatedAt || 0,
      latestFriendshipAt,
      accountSession.lastVaultSyncAt || 0
    );
    void pullNewerEncryptedVaultIfAvailable(
      localLatestAt,
      current.settings.customBackendUrl
    ).then((res) => {
      if (!res) return;
      const updatedSession: AccountSession = {
        ...accountSession,
        lastVaultSyncAt: res.vaultUpdatedAt,
      };
      handleRestoreBackup(res.backup, updatedSession, '☁️ Listas actualizadas desde tu copia en la nube');
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [hydrated, accountSessionLoaded, state.activeProfile?.username, accountSession?.sessionToken]);

  // Debounced auto-backup of encrypted private vault to the Cloudflare server (zero spam, 12s debounce)
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    if (!isSessionLinkedToProfile(accountSession, state.activeProfile.username)) return;
    const timer = setTimeout(() => {
      const payload = buildBackupPayload(state);
      void syncEncryptedVaultNow(payload, state.settings.customBackendUrl).then((res) => {
        if (res.ok && res.syncedAt) {
          setAccountSession((prev) => (prev ? { ...prev, lastVaultSyncAt: res.syncedAt! } : prev));
        }
      });
    }, 12_000);
    return () => clearTimeout(timer);
  }, [
    hydrated,
    state.version,
    state.activeProfile?.id,
    state.roomConfig.roomCode,
    state.settings.customBackendUrl,
    state.settings.radarSettings,
    state.friendshipEntries,
    state.luckyTrades,
    state.eventPlans,
    accountSession?.sessionToken,
  ]);

  // Initialize native notifications once logged in + background telemetry flush + Vivillon directory 24h heartbeat
  useEffect(() => {
    setActiveBackendSettings(state.settings.backendMode, state.settings.customBackendUrl);
    if (!hydrated || !state.activeProfile) return;
    if (state.settings.notificationsEnabled) {
      void initNotifications();
    }
    void maybeFlushDiagnosticTelemetry({
      telemetryOptOut: state.settings.telemetryOptOut,
      backendMode: state.settings.backendMode,
      customBackendUrl: state.settings.customBackendUrl,
    });
    if (state.activeProfile.vivillonDirectoryOptIn && state.activeProfile.vivillonPatternId) {
      const provider = getBackendProvider(
        state.settings.backendMode,
        state.settings.customBackendUrl
      );
      void provider.vivillonDirectory.publishEntry(
        {
          profileId: state.activeProfile.id,
          username: state.activeProfile.username,
          vivillonPatternId: state.activeProfile.vivillonPatternId,
          friendCode: state.activeProfile.friendCodes?.[0]?.code ?? '',
          wantedHundoDexIds: state.myHundo.filter.dexEntries.map((e) => e.dexId).slice(0, 120),
          wantedShinyDexIds: state.myShiny.filter.dexEntries.map((e) => e.dexId).slice(0, 120),
          offerDexIds: (state.myOffers ?? []).map((o) => o.dexId).slice(0, 120),
          directRoomCode: state.roomConfig.roomCode,
          lastActiveAt: Date.now(),
        },
        false
      );
    }
  }, [
    hydrated,
    state.activeProfile?.id,
    state.activeProfile?.vivillonDirectoryOptIn,
    state.activeProfile?.vivillonPatternId,
    state.settings.notificationsEnabled,
    state.settings.telemetryOptOut,
    state.settings.backendMode,
    state.settings.customBackendUrl,
  ]);

  // Consume deep-link shortcuts tapped inside the native Android floating quick menu
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    const checkDeepLink = () => {
      void consumeOverlayDeepLink().then((sec) => {
        if (!sec) return;
        if (sec === 'pokedex') setSubTab('pokedex');
        else if (sec === 'trades') setSubTab('tradeMatch');
        else if (sec === 'vivillon') setSubTab('friendsHub');
        else if (sec === 'friendship') setSubTab('friendshipXp');
        else if (sec === 'postcard') setSubTab('postcardVivillon');
        else if (sec === 'cleaner') setSubTab('bagCleaner');
        else if (sec === 'home') setSubTab('home');
      });
    };
    checkDeepLink();
    const onVis = () => {
      if (document.visibilityState === 'visible') checkDeepLink();
    };
    document.addEventListener('visibilitychange', onVis);
    return () => document.removeEventListener('visibilitychange', onVis);
  }, [hydrated, state.activeProfile]);

  const buildMySnapshot = useCallback((s: PersistedAppState): MemberSnapshot | null => {
    if (!s.activeProfile) return null;
    // Strip personal excluded tags (`customTags`) from shared snapshots: each trainer
    // always applies ONLY their own personal excluded tags when copying any search code.
    const stripPersonalTags = (cat: CategoryState): CategoryState => ({
      ...cat,
      filter: {
        ...cat.filter,
        customTags: [],
      },
    });
    return {
      profile: s.activeProfile,
      hundo: stripPersonalTags(s.myHundo),
      shiny: stripPersonalTags(s.myShiny),
      shundos: s.myShundos ?? [],
      shundoForms: s.myShundoForms ?? {},
      nundos: s.myNundos ?? [],
      nundoForms: s.myNundoForms ?? {},
      megaLevels: s.myMegaLevels ?? {},
      offers: s.myOffers ?? [],
      competition: s.competition,
      updatedAt: Math.max(
        s.myHundo.updatedAt,
        s.myShiny.updatedAt,
        s.competition?.updatedAt ?? 0
      ),
      lastOnlineAt: Date.now(),
      version: s.version,
    };
  }, []);

  // Direct Friends Live Sync (100% server-backed via /api/v1/friends/*, zero legacy rooms!)
  const refreshServerFriends = useCallback(
    async (pushOwnToo = false) => {
      const curr = stateRef.current;
      if (!curr.activeProfile || curr.activeProfile.id === 'studio-preview-local') return;
      const serverUrl = curr.settings.customBackendUrl;

      if (pushOwnToo) {
        const snap = buildMySnapshot(curr);
        if (snap) {
          const pushRes = await pushMyFriendSnapshot({
            session: accountSession,
            username: curr.activeProfile.username,
            profileId: curr.activeProfile.id,
            snapshot: snap,
            appVersionName: appVersion.versionName,
            serverUrl,
          });
          if (pushRes.myFriendCode) {
            setMyFriendCode(pushRes.myFriendCode);
            try {
              localStorage.setItem('tradesync_my_friend_code_v1', pushRes.myFriendCode);
            } catch {
              // ignore
            }
          }
        }
      }

      const res = await fetchFriendsState({
        session: accountSession,
        username: curr.activeProfile.username,
        profileId: curr.activeProfile.id,
        appVersionName: appVersion.versionName,
        serverUrl,
      });
      const curLang = curr.settings.language ?? 'es';
      if (!res) {
        setConnectionState('offline');
        setConnectionMessage(tr('Modo local', 'Offline mode', curLang));
        return;
      }

      setConnectionState('live');
      setConnectionMessage(tr('Sincronizado en vivo', 'Synced live', curLang));

      if (typeof res.v4SpritesEnabled === 'boolean') {
        setV4SpritesEnabled(res.v4SpritesEnabled);
      }
      if (typeof res.classicSpritesEnabled === 'boolean') {
        setPlayStoreClassicSpritesEnabled(res.classicSpritesEnabled);
      }

      if (res.myFriendCode) {
        setMyFriendCode(res.myFriendCode);
        try {
          localStorage.setItem('tradesync_my_friend_code_v1', res.myFriendCode);
        } catch {
          // ignore
        }
      }
      setServerFriends(res.friends);
      const nextIncoming = res.incomingRequests ?? [];
      setIncomingRequests(nextIncoming);
      setOutgoingRequests(res.outgoingRequests ?? []);

      // Notify cleanly on brand-new incoming friend requests
      for (const req of nextIncoming) {
        if (!notifiedRequestUsersRef.current.has(req.normalizedUsername)) {
          notifiedRequestUsersRef.current.add(req.normalizedUsername);
          if (curr.settings.notificationsEnabled && nextIncoming.length > 0) {
            const msg = tr(
              `${req.username} te ha enviado una solicitud de amistad`,
              `${req.username} sent you a friend request`,
              curLang
            );
            void sendUpdateNotification(
              tr('TradeSync PG — Solicitud de amistad', 'TradeSync PG — Friend Request', curLang),
              msg,
              `req-${req.normalizedUsername}`
            );
          }
        }
      }

      // Merge all synced accepted friends' snapshots & batch rapid edits into smart anti-spam notifications
      const syncedFromFriends: Record<string, MemberSnapshot> = {};
      for (const f of res.friends) {
        if (f.snapshot && f.snapshot.profile && f.snapshot.hundo && f.snapshot.shiny) {
          const key = f.profileId || f.normalizedUsername;
          const nextSnap: MemberSnapshot = {
            ...f.snapshot,
            lastOnlineAt: Math.max(f.snapshot.lastOnlineAt ?? 0, f.lastOnlineAt ?? 0),
          };
          syncedFromFriends[key] = nextSnap;

          const prevSnap = curr.remoteMembers[key];
          if (prevSnap && nextSnap.updatedAt > prevSnap.updatedAt) {
            try {
              const notifKey = 'tradesync_notified_remote_v1';
              const map = JSON.parse(localStorage.getItem(notifKey) || '{}') as Record<string, string>;
              const fp = `${nextSnap.updatedAt}:${nextSnap.version}`;
              if (map[key] !== fp) {
                map[key] = fp;
                localStorage.setItem(notifKey, JSON.stringify(map));
                // Queue into anti-spam burst batcher (waits until friend finishes rapid edits!)
                friendNotifBatcherRef.current.recordUpdate(key, prevSnap, nextSnap, Date.now());
              }
            } catch {
              // ignore storage errors
            }
          }
        }
      }

      setState((prev) => ({
        ...prev,
        remoteMembers: syncedFromFriends,
      }));

      // Piggyback mutual shared friendship XP progress for linked TradeSync PG friends
      try {
        const sharedXp = await fetchSharedFriendshipXp({
          session: accountSession,
          username: curr.activeProfile.username,
          profileId: curr.activeProfile.id,
          serverUrl: curr.settings.customBackendUrl,
        });
        if (sharedXp && sharedXp.length > 0) {
          setState((prev) => {
            let changed = false;
            const list = [...(prev.friendshipEntries ?? [])];
            for (const item of sharedXp) {
              if (!FRIENDSHIP_TIER_ORDER.includes(item.targetTier as FriendshipTargetTier)) continue;
              const fNorm = item.friendNormalizedUsername.toLowerCase();
              const idx = list.findIndex(
                (e) =>
                  (e.linkedAccountUsername && e.linkedAccountUsername.toLowerCase() === fNorm) ||
                  e.id === fNorm
              );
              const serverMatch = res.friends.find((f) => f.normalizedUsername.toLowerCase() === fNorm);
              if (idx >= 0) {
                if (item.updatedAt > list[idx].updatedAt) {
                  list[idx] = {
                    ...list[idx],
                    targetTier: item.targetTier as FriendshipTargetTier,
                    pointsRemaining: item.pointsRemaining,
                    isLuckyFriend: item.isLuckyFriend,
                    updatedAt: item.updatedAt,
                    linkedAccountUsername: fNorm,
                    lastSyncedBy: item.updatedBy,
                    source: 'shared_sync',
                  };
                  changed = true;
                }
              } else if (serverMatch) {
                list.unshift({
                  id: fNorm,
                  trainerName: serverMatch.username,
                  targetTier: item.targetTier as FriendshipTargetTier,
                  pointsRemaining: item.pointsRemaining,
                  isLuckyFriend: item.isLuckyFriend,
                  updatedAt: item.updatedAt,
                  linkedAccountUsername: fNorm,
                  lastSyncedBy: item.updatedBy,
                  source: 'shared_sync',
                });
                changed = true;
              }
            }
            return changed ? { ...prev, friendshipEntries: list } : prev;
          });
        }
      } catch {
        // Non-fatal
      }

      // Piggyback Android floating overlay friendship + postcard OCR scans atomically
      // (apply postcards first so heart scans always upgrade pending entries without losing Vivillon/location)
      try {
        const [pendingScans, pendingPostcards] = await Promise.all([
          consumePendingFriendshipScansNative(),
          consumePendingPostcardScansNative(),
        ]);
        if (pendingPostcards.length > 0) {
          try {
            sessionStorage.setItem(
              'tradesync_last_overlay_postcard_v1',
              JSON.stringify(pendingPostcards[pendingPostcards.length - 1])
            );
          } catch {
            // ignore storage errors
          }
        }
        if (pendingScans.length > 0 || pendingPostcards.length > 0) {
          const stagnantAlerts: Array<{ name: string; days: number }> = [];
          let attachedCount = 0;
          let nextList = [...(stateRef.current.friendshipEntries ?? [])];
          const knownNames = [
            ...nextList.map((e) => e.trainerName),
            ...pendingScans.map((s) => s.trainerName).filter(Boolean),
          ];
          for (const item of pendingPostcards) {
            const raw = item.rawText || item.locationText || '';
            const match = resolveVivillonFromPostcardText(raw, knownNames);
            const sender = (item.senderName || match?.senderName || '').trim();
            if (match && match.confidence === 'exact' && sender) {
              nextList = attachPostcardVivillonToFriend(
                nextList,
                sender,
                match.primary.id,
                Date.now(),
                item.locationText || match.locationText
              );
              attachedCount++;
            }
          }
          for (const item of pendingScans) {
            if (!item.trainerName) continue;
            const tier = FRIENDSHIP_TIER_ORDER.includes(item.targetTier as FriendshipTargetTier)
              ? (item.targetTier as FriendshipTargetTier)
              : 'good';
            const res = upsertFriendshipEntryWithStatus(nextList, {
              trainerName: item.trainerName,
              targetTier: tier,
              pointsRemaining: item.pointsRemaining,
              isLuckyFriend: item.isLuckyFriend,
              updatedAt: item.updatedAt || Date.now(),
              source: 'ocr_overlay',
            });
            nextList = res.entries;
            if (res.stagnantDays >= 7) {
              stagnantAlerts.push({ name: item.trainerName, days: res.stagnantDays });
            }
          }
          setState((prev) => ({ ...prev, friendshipEntries: nextList }));
          if (stagnantAlerts.length === 1) {
            showToast(
              tr(
                `⏳ Sin avance: ${stagnantAlerts[0].name} lleva ${stagnantAlerts[0].days} días sin subir amistad contigo`,
                `⏳ No progress: ${stagnantAlerts[0].name} hasn't leveled up with you in ${stagnantAlerts[0].days} days`,
                curr.settings.language ?? 'es'
              )
            );
          } else if (stagnantAlerts.length > 1) {
            showToast(
              tr(
                `⏳ ${stagnantAlerts.length} amistades escaneadas llevan +1 semana sin subir contigo`,
                `⏳ ${stagnantAlerts.length} scanned friends have had no progress for 1+ week`,
                curr.settings.language ?? 'es'
              )
            );
          } else if (pendingScans.length > 0 && attachedCount > 0) {
            showToast(
              tr(
                `Importadas ${pendingScans.length} amistades y ${attachedCount} postales Vivillon`,
                `Imported ${pendingScans.length} friendships and ${attachedCount} Vivillon postcards`,
                curr.settings.language ?? 'es'
              )
            );
          } else if (pendingScans.length > 0) {
            showToast(
              tr(
                `Importadas ${pendingScans.length} amistades del escáner flotante`,
                `Imported ${pendingScans.length} friendships from floating scanner`,
                curr.settings.language ?? 'es'
              )
            );
          } else if (attachedCount > 0) {
            showToast(
              tr(
                `Vivillon sincronizado en ${attachedCount} amistad${attachedCount === 1 ? '' : 'es'} desde postal`,
                `Vivillon synced to ${attachedCount} friend${attachedCount === 1 ? '' : 's'} from postcard`,
                curr.settings.language ?? 'es'
              )
            );
          }
        }
      } catch {
        // Non-fatal
      }

      // Piggyback friend sightings refresh on the same foreground sync cycle (zero extra background timers)
      try {
        const list = await fetchFriendSightings({
          session: accountSession,
          username: curr.activeProfile.username,
          profileId: curr.activeProfile.id,
          serverUrl: curr.settings.customBackendUrl,
        });
        if (list) {
          setFriendSightings(list);
          const baseRadarCfg = {
            ...DEFAULT_RADAR_SETTINGS,
            ...(curr.settings.radarSettings ?? {}),
          };
          const radarCfg = {
            ...baseRadarCfg,
            homeLat: curr.settings.privateGeoLocation?.lat ?? baseRadarCfg.homeLat,
            homeLng: curr.settings.privateGeoLocation?.lon ?? baseRadarCfg.homeLng,
          };
          if (radarCfg.notifyMatches && curr.settings.notificationsEnabled) {
            const evalRes = evaluateFriendSightings({
              sightings: list,
              myHundo: curr.myHundo,
              myShiny: curr.myShiny,
              radarSettings: radarCfg,
              myNormalizedUsername: curr.activeProfile.username,
            });
            const seenKey = 'tradesync_notified_sightings_v1';
            const seenIds = new Set<string>(
              JSON.parse(localStorage.getItem(seenKey) || '[]') as string[]
            );
            let added = false;
            const curLang = curr.settings.language ?? 'es';
            const isEnNow = curLang === 'en';
            for (const item of evalRes.matched) {
              if (item.isOwnReport || seenIds.has(item.sighting.id)) continue;
              seenIds.add(item.sighting.id);
              added = true;
              const distTxt = formatDistanceLabel(item.distanceKm, isEnNow);
              const title =
                item.sighting.kind === 'mission'
                  ? tr(
                      `Misión cerca: ${item.sighting.pokemonName}`,
                      `Quest nearby: ${item.sighting.pokemonName}`,
                      curLang
                    )
                  : tr(
                      `¡100% cerca!: ${item.sighting.pokemonName}`,
                      `100% IV nearby: ${item.sighting.pokemonName}`,
                      curLang
                    );
              const body = tr(
                `@${item.sighting.reporterUsername} avisó de ${item.sighting.pokemonName} (${distTxt})`,
                `@${item.sighting.reporterUsername} reported ${item.sighting.pokemonName} (${distTxt})`,
                curLang
              );
              showToast(`📍 ${title} · ${distTxt}`);
              void sendUpdateNotification(title, body, `sighting-${item.sighting.id}`);
            }
            if (added) {
              localStorage.setItem(seenKey, JSON.stringify(Array.from(seenIds).slice(-80)));
            }
          }
        }
      } catch {
        // Non-fatal: keep previous sightings cache
      }
    },
    [accountSession, buildMySnapshot]
  );

  // Flush consolidated friend notifications once a friend pauses editing (45s quiet window / 2min cap)
  const deliverFriendSummaries = useCallback((summaries: FriendChangeSummary[]) => {
    if (summaries.length === 0) return;
    const curr = stateRef.current;
    for (const s of summaries) {
      setUnreadRemoteCount((c) => c + 1);
      showToast(`🔔 ${s.body}`);
      const logEntry: ActivityLogEntry = {
        id: `rem-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        timestamp: Date.now(),
        username: s.username,
        category: s.category,
        summary: s.body,
        isRemote: true,
      };
      setState((prev) => ({
        ...prev,
        activityLog: [logEntry, ...prev.activityLog].slice(0, 60),
      }));
      if (curr.settings.notificationsEnabled) {
        void sendUpdateNotification(s.title, s.body, `friend-${s.friendKey}`);
      }
    }
  }, []);

  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    const flushTimer = setInterval(() => {
      if (!friendNotifBatcherRef.current.hasPending()) return;
      const lang = stateRef.current.settings.language ?? 'es';
      const ready = friendNotifBatcherRef.current.flushReady(Date.now(), lang);
      deliverFriendSummaries(ready);
    }, 5_000);
    return () => clearInterval(flushTimer);
  }, [hydrated, state.activeProfile?.id, deliverFriendSummaries]);

  // Sync real server Friends on startup, foreground resume, online reconnect & 20s foreground-only poll
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    void refreshServerFriends(true);

    const onVis = () => {
      if (document.visibilityState === 'visible') {
        void refreshServerFriends(true);
      }
    };
    const onOnline = () => {
      void refreshServerFriends(true);
    };
    const timer = setInterval(() => {
      if (!document.hidden) {
        void refreshServerFriends(false);
      }
    }, 20_000);

    document.addEventListener('visibilitychange', onVis);
    window.addEventListener('online', onOnline);
    return () => {
      clearInterval(timer);
      document.removeEventListener('visibilitychange', onVis);
      window.removeEventListener('online', onOnline);
    };
  }, [hydrated, state.activeProfile?.id, accountSession?.sessionToken, refreshServerFriends]);

  const pushUpdate = useCallback(
    (updater: (prev: PersistedAppState) => PersistedAppState, logSummary: string, logCat: ActivityLogEntry['category']) => {
      const prevSnap = stateRef.current;
      setUndoStack((stack) =>
        [{ hundo: prevSnap.myHundo, shiny: prevSnap.myShiny }, ...stack].slice(0, 15)
      );
      setState((prev) => {
        const updated = updater(prev);
        const nextVersion = prev.version + 1;
        const entry: ActivityLogEntry = {
          id: `loc-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
          timestamp: Date.now(),
          username: prev.activeProfile?.username ?? 'Yo',
          category: logCat,
          summary: logSummary,
          isRemote: false,
        };
        return {
          ...updated,
          version: nextVersion,
          activityLog: [entry, ...updated.activityLog].slice(0, 60),
        };
      });

      // Debounce outbound friend snapshot upload (2.5s) outside React state updater so StrictMode stays pure
      if (prevSnap.activeProfile) {
        if (friendPushDebounceRef.current) {
          clearTimeout(friendPushDebounceRef.current);
        }
        friendPushDebounceRef.current = setTimeout(() => {
          const latest = stateRef.current;
          const latestSnap = buildMySnapshot(latest);
          if (latestSnap && latest.activeProfile) {
            void pushMyFriendSnapshot({
              session: accountSession,
              username: latest.activeProfile.username,
              profileId: latest.activeProfile.id,
              snapshot: latestSnap,
              appVersionName: appVersion.versionName,
              serverUrl: latest.settings.customBackendUrl,
            }).then((res) => {
              setState((curr) => ({ ...curr, pendingSync: !res.ok }));
            });
          }
        }, 2500);
      }
    },
    [accountSession, appVersion.versionName, buildMySnapshot]
  );

  const handleUndo = () => {
    if (undoStack.length === 0) return;
    const [last, ...rest] = undoStack;
    setUndoStack(rest);
    const curr = stateRef.current;
    const next: PersistedAppState = {
      ...curr,
      myHundo: { ...last.hundo, updatedAt: Date.now() },
      myShiny: { ...last.shiny, updatedAt: Date.now() },
      version: curr.version + 1,
    };
    setState(next);
    const snap = buildMySnapshot(next);
    if (snap && next.activeProfile) {
      void pushMyFriendSnapshot({
        session: accountSession,
        username: next.activeProfile.username,
        profileId: next.activeProfile.id,
        snapshot: snap,
        appVersionName: appVersion.versionName,
        serverUrl: next.settings.customBackendUrl,
      });
    }
    showToast(tr('Último cambio deshecho', 'Last change undone', curr.settings.language));
  };

  const handleLogin = (
    profile: TrainerProfile,
    inviteRoom?: SyncRoomConfig,
    initialList?: InitialListChoice,
    session?: AccountSession
  ) => {
    if (session) {
      setAccountSession(session);
      setPasswordSetupOpen(false);
    }
    setState((prev) => {
      const isReturningProfile = prev.savedProfiles.some((p) => p.id === profile.id);
      const savedProfiles = isReturningProfile
        ? prev.savedProfiles.map((p) => (p.id === profile.id ? profile : p))
        : [profile, ...prev.savedProfiles];

      let nextHundo = prev.myHundo;
      let nextShiny = prev.myShiny;
      let nextVersion = prev.version;

      if (initialList) {
        if (initialList.kind === 'empty') {
          nextHundo = createEmptyHundoState();
          nextShiny = createEmptyShinyState();
          nextVersion = 1;
        } else if (initialList.kind === 'paste') {
          nextHundo = createHundoStateFromCode(initialList.hundoCode, 'Código inicial importado');
          nextShiny = createEmptyShinyState();
          nextVersion = 2;
        }
      }

      const nextRoom = inviteRoom ?? prev.roomConfig;
      const prevRooms = prev.savedRooms ?? [];
      const roomNorm = normalizeRoomCode(nextRoom.roomCode);
      const savedRooms = prevRooms.some((r) => normalizeRoomCode(r.code) === roomNorm)
        ? prevRooms.map((r) =>
            normalizeRoomCode(r.code) === roomNorm ? { ...r, lastUsedAt: Date.now() } : r
          )
        : [{ code: roomNorm, label: 'Amigos', lastUsedAt: Date.now() }, ...prevRooms];

      return {
        ...prev,
        activeProfile: profile,
        savedProfiles,
        savedRooms,
        myHundo: nextHundo,
        myShiny: nextShiny,
        roomConfig: nextRoom,
        remoteMembers: inviteRoom ? {} : prev.remoteMembers,
        settings: {
          ...prev.settings,
          language: getAppLanguage(),
        },
        version: nextVersion,
      };
    });
    if (profile.profileSetupCompleted === false) {
      setProfileSetupMode('register');
      setProfileModalOpen(true);
    } else {
      showToast(tr(`¡Bienvenido, ${profile.username}!`, `Welcome, ${profile.username}!`, stateRef.current.settings.language));
    }
  };

  const handleRestoreBackup = (
    payload: AccountBackupPayload,
    session?: AccountSession,
    customToast?: string
  ) => {
    if (session) {
      setAccountSession(session);
      setPasswordSetupOpen(false);
    }
    setState((prev) => {
      const savedProfiles = prev.savedProfiles.some((p) => p.id === payload.profile.id)
        ? prev.savedProfiles.map((p) => (p.id === payload.profile.id ? payload.profile : p))
        : [payload.profile, ...prev.savedProfiles];
      return {
        ...prev,
        activeProfile: payload.profile,
        savedProfiles,
        myHundo: payload.hundo,
        myShiny: payload.shiny,
        myShundos: payload.shundos ?? prev.myShundos ?? [],
        myShundoForms: payload.shundoForms ?? prev.myShundoForms ?? {},
        myNundos: payload.nundos ?? prev.myNundos ?? [],
        myNundoForms: payload.nundoForms ?? prev.myNundoForms ?? {},
        myMegaLevels: payload.megaLevels ?? prev.myMegaLevels ?? {},
        myOffers: payload.offers ?? prev.myOffers ?? [],
        luckyTrades: payload.luckyTrades ?? prev.luckyTrades ?? [],
        showcaseCandidates: payload.showcaseCandidates ?? prev.showcaseCandidates ?? [],
        savedRooms: payload.savedRooms ?? prev.savedRooms,
        directFriends: [],
        eventPlans: payload.eventPlans ?? prev.eventPlans ?? {},
        playedEvents: payload.playedEvents ?? prev.playedEvents ?? [],
        customEvents: payload.customEvents ?? prev.customEvents ?? [],
        bagCleanerPresets: payload.bagCleanerPresets ?? prev.bagCleanerPresets ?? [],
        friendshipEntries: payload.friendshipEntries ?? prev.friendshipEntries ?? [],
        roomConfig: payload.roomConfig,
        settings: {
          ...prev.settings,
          ...payload.settings,
          backendMode: 'custom_server',
          customBackendUrl:
            payload.settings?.customBackendUrl?.trim() || prev.settings.customBackendUrl,
        },
        version: prev.version + 1,
      };
    });
    showToast(
      customToast ??
        tr(
          `Cuenta de ${payload.profile.username} restaurada correctamente`,
          `${payload.profile.username}'s account restored successfully`,
          payload.settings?.language ?? stateRef.current.settings.language
        )
    );
  };

  const remoteList = useMemo(
    () => Object.entries(state.remoteMembers),
    [state.remoteMembers]
  );

  // Determine which user's data is currently displayed (mine vs a friend's)
  const viewingRemote = selectedOwnerId !== 'me' ? state.remoteMembers[selectedOwnerId] : null;
  const isReadOnly = Boolean(viewingRemote);
  const displayedOwnerName = viewingRemote
    ? viewingRemote.profile.username
    : state.activeProfile?.username ?? 'Mi lista';

  const myOwnCategoryState: CategoryState =
    category === 'hundo' ? state.myHundo : state.myShiny;

  const activeCategoryState: CategoryState = viewingRemote
    ? category === 'hundo'
      ? viewingRemote.hundo
      : viewingRemote.shiny
    : myOwnCategoryState;

  // Always apply MY OWN personal excluded custom tags whether copying my own code or a friend's code
  const effectiveCodeFilter = useMemo<FilterConfig>(() => {
    if (!viewingRemote) return activeCategoryState.filter;
    return {
      ...activeCategoryState.filter,
      customTags: myOwnCategoryState.filter.customTags,
    };
  }, [viewingRemote, activeCategoryState.filter, myOwnCategoryState.filter.customTags]);

  const appLang = state.settings.language ?? 'es';
  const ui = getUiCopy(appLang);
  const strings = getStrings(appLang);
  const t = (es: string, en: string, ja?: string) =>
    appLang === 'ja' ? (ja ?? tr(es, en, appLang)) : tr(es, en, appLang);

  useEffect(() => {
    setAppLanguage(appLang);
  }, [appLang]);

  // First-time prompt after updating for already-registered accounts missing profile details
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    if (
      !Capacitor.isNativePlatform() &&
      typeof window !== 'undefined' &&
      window.location.search.includes('studioPreview=1')
    ) {
      return;
    }
    if (profileModalOpen || passwordSetupOpen) return;
    if (!state.settings.profileSetupPromptedV353) {
      if (state.activeProfile.profileSetupCompleted === false) {
        setProfileSetupMode('register');
        setProfileModalOpen(true);
        return;
      }
      if (isTrainerProfileIncomplete(state.activeProfile)) {
        setProfileSetupMode('complete_existing');
        setProfileModalOpen(true);
        return;
      }
    }
    if (
      !state.settings.level40ReviewPromptedV358 &&
      state.activeProfile.trainerLevel === 40
    ) {
      setProfileSetupMode('review_level');
      setProfileModalOpen(true);
    }
  }, [
    hydrated,
    state.activeProfile,
    state.settings.profileSetupPromptedV353,
    state.settings.level40ReviewPromptedV358,
    profileModalOpen,
    passwordSetupOpen,
  ]);

  // Unified personal excluded !tags from Filtros (Cienes + Shinies) + any legacy protectedStorageTags
  // so Limpiar Inventario and the floating overlay reuse them automatically without duplicating tag editors.
  const unifiedPersonalTags = useMemo(() => {
    const out: string[] = [];
    const seen = new Set<string>();
    const add = (raw: string) => {
      const trimmed = raw.trim();
      if (!trimmed || trimmed.startsWith('=')) return;
      const clean = trimmed.replace(/^!+/, '').trim();
      if (!clean) return;
      const low = clean.toLowerCase();
      if (seen.has(low)) return;
      seen.add(low);
      out.push(clean);
    };
    for (const t of state.myHundo.filter.customTags) add(t);
    for (const t of state.myShiny.filter.customTags) add(t);
    for (const t of state.settings.protectedStorageTags) add(t);
    return out;
  }, [
    state.myHundo.filter.customTags,
    state.myShiny.filter.customTags,
    state.settings.protectedStorageTags,
  ]);

  const generatedCode = useMemo(
    () =>
      serializePogoFilter(effectiveCodeFilter, {
        language: appLang,
      }),
    [effectiveCodeFilter, appLang]
  );

  // Pull community/personal learned postcard overrides ONCE on startup (never on every Pokémon tap!)
  useEffect(() => {
    if (!hydrated || !state.activeProfile?.id) return;
    let active = true;
    void fetchRemotePostcardOverrides(state.settings.customBackendUrl).then((remote) => {
      if (!active) return;
      if (remote) {
        mergeRemotePostcardOverrides(remote);
      }
      void syncOverlayQuickData({
        postcardOverridesJson: JSON.stringify(loadLearnedPostcardOverrides()),
      });
    });
    return () => {
      active = false;
    };
  }, [hydrated, state.activeProfile?.id, state.settings.customBackendUrl]);

  // Debounced sync of quick data (search code, bag cleaner code, Top 5 XXL map, telemetry opt-out) to native overlay
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    const timer = setTimeout(() => {
      const cleanerCode = buildBagCleanerQuery(
        {
          ...DEFAULT_BAG_CLEANER_OPTIONS,
          customProtectedTags: unifiedPersonalTags,
        },
        appLang
      );
      const top5ByDex: Record<string, number[]> = {};
      for (const c of state.showcaseCandidates ?? []) {
        const k = String(c.dexId);
        if (!top5ByDex[k]) top5ByDex[k] = [];
        top5ByDex[k].push(c.maxPoints);
      }
      void syncOverlayQuickData({
        searchCode: generatedCode,
        cleanerCode,
        top5Json: JSON.stringify(top5ByDex),
        telemetryOptOut: Boolean(state.settings.telemetryOptOut),
        postcardOverridesJson: JSON.stringify(loadLearnedPostcardOverrides()),
      });
    }, 350);
    return () => clearTimeout(timer);
  }, [
    hydrated,
    state.activeProfile,
    generatedCode,
    unifiedPersonalTags,
    state.settings.telemetryOptOut,
    state.showcaseCandidates,
    appLang,
  ]);

  // Only serialize the full pretty-printed backup JSON when the Settings modal is actually open!
  const backupJsonString = useMemo(
    () => (modalOpen ? JSON.stringify(buildBackupPayload(state), null, 2) : ''),
    [modalOpen, state]
  );

  const hundoUnknownItems = useMemo(
    () =>
      detectUnknownTokensInConfig(state.myHundo.filter, [], {
        includeRegionAndNegatedPokemon: true,
      }),
    [state.myHundo.filter]
  );
  const shinyUnknownItems = useMemo(
    () =>
      detectUnknownTokensInConfig(state.myShiny.filter, [], {
        includeRegionAndNegatedPokemon: false,
      }),
    [state.myShiny.filter]
  );
  const activeOwnUnknownItems = isReadOnly
    ? []
    : category === 'hundo'
      ? hundoUnknownItems
      : shinyUnknownItems;
  const listEditingBlockedByUnknownCode = !isReadOnly && activeOwnUnknownItems.length > 0;
  const effectiveListReadOnly = isReadOnly || listEditingBlockedByUnknownCode;

  if (!hydrated) {
    return (
      <div className="min-h-screen bg-[#0b1020] flex items-center justify-center text-slate-400 text-sm">
        {t(`Cargando ${APP_INFO.appName}...`, `Loading ${APP_INFO.appName}...`)}
      </div>
    );
  }

  if (!state.activeProfile) {
    return (
      <Suspense
        fallback={
          <div className="min-h-screen bg-[#0b1020] flex items-center justify-center text-slate-400 text-sm">
            {t(`Cargando ${APP_INFO.appName}...`, `Loading ${APP_INFO.appName}...`)}
          </div>
        }
      >
        <LoginScreen
          savedProfiles={state.savedProfiles}
          onLogin={handleLogin}
          onRestoreBackup={handleRestoreBackup}
        />
      </Suspense>
    );
  }

  const guardUnknownCodeBeforeListEdit = (): boolean => {
    if (!listEditingBlockedByUnknownCode) return false;
    setPendingUnknownReview({
      targetCategory: category,
      baseConfig: activeCategoryState.filter,
      items: activeOwnUnknownItems,
      isNewImport: false,
    });
    showToast(
      t(
        'Adapta primero los elementos sin reconocer de tu código para poder editar esta lista.',
        'Adapt the unrecognized items in your code first before editing this list.',
        'リストを編集する前に、まず未認識のコード項目を調整してください。'
      )
    );
    return true;
  };

  const updateActiveFilter = (nextFilter: FilterConfig, changeSummary: string) => {
    if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
    pushUpdate(
      (prev) => {
        const key = category === 'hundo' ? 'myHundo' : 'myShiny';
        const prevTags = prev[key].filter.customTags;
        const nextTags = nextFilter.customTags;
        const removedTagSet = new Set(
          prevTags
            .filter((t) => !nextTags.some((n) => n.toLowerCase() === t.toLowerCase()))
            .map((t) => t.replace(/^!+/, '').trim().toLowerCase())
        );
        const prunedLegacyProtected =
          removedTagSet.size > 0 && prev.settings.protectedStorageTags.length > 0
            ? prev.settings.protectedStorageTags.filter(
                (t) => !removedTagSet.has(t.replace(/^!+/, '').trim().toLowerCase())
              )
            : prev.settings.protectedStorageTags;
        return {
          ...prev,
          ...(prunedLegacyProtected !== prev.settings.protectedStorageTags
            ? {
                settings: {
                  ...prev.settings,
                  protectedStorageTags: prunedLegacyProtected,
                },
              }
            : {}),
          [key]: syncFilterChangeToCategoryState(prev[key], nextFilter, changeSummary),
        };
      },
      changeSummary,
      category
    );
  };

  const updateCostumeStatus = (costumeId: string, status: CostumeStatus, label: string) => {
    if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
    pushUpdate(
      (prev) => {
        const key = category === 'hundo' ? 'myHundo' : 'myShiny';
        return {
          ...prev,
          [key]: {
            ...prev[key],
            costumeStatuses: {
              ...prev[key].costumeStatuses,
              [costumeId]: status,
            },
            updatedAt: Date.now(),
            lastChangeNote: label,
          },
        };
      },
      `Disfraz (${category === 'hundo' ? '100%' : 'Shiny'}): ${label}`,
      'costume'
    );
  };

  const addCustomCostume = (item: CostumeItem) => {
    if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
    pushUpdate(
      (prev) => {
        const now = Date.now();
        const note = `Nuevo disfraz: ${item.pokemonName} (${item.costumeName})`;
        const addToCategory = (cat: CategoryState): CategoryState => ({
          ...cat,
          customCostumes: cat.customCostumes.some((c) => c.id === item.id)
            ? cat.customCostumes
            : [item, ...cat.customCostumes],
          costumeStatuses: {
            ...cat.costumeStatuses,
            [item.id]: cat.costumeStatuses[item.id] ?? 'wanted',
          },
          updatedAt: now,
          lastChangeNote: note,
        });
        return {
          ...prev,
          myHundo: addToCategory(prev.myHundo),
          myShiny: addToCategory(prev.myShiny),
        };
      },
      t(
        `Añadido disfraz ${item.pokemonName} (${item.costumeName}) en 100% y Shinies`,
        `Added costume ${item.pokemonName} (${item.costumeName}) to 100% & Shinies`
      ),
      'costume'
    );
  };

  const deleteCustomCostume = (costumeId: string) => {
    if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
    pushUpdate(
      (prev) => {
        const now = Date.now();
        const removeFromCategory = (cat: CategoryState): CategoryState => {
          const nextStatuses = { ...cat.costumeStatuses };
          delete nextStatuses[costumeId];
          return {
            ...cat,
            customCostumes: cat.customCostumes.filter((c) => c.id !== costumeId),
            costumeStatuses: nextStatuses,
            updatedAt: now,
          };
        };
        return {
          ...prev,
          myHundo: removeFromCategory(prev.myHundo),
          myShiny: removeFromCategory(prev.myShiny),
        };
      },
      'Eliminado disfraz personalizado',
      'costume'
    );
  };

  const categoryLabel = category === 'hundo' ? t('Cienes 100%', 'Hundos 100%') : 'Shinies';

  const pinnedShortcuts: SubTab[] =
    Array.isArray(state.settings.pinnedShortcuts)
      ? (state.settings.pinnedShortcuts.filter((k) => k !== 'home').slice(0, 4) as SubTab[])
      : ((UI_STUDIO_CONFIG.layout?.defaultPinnedShortcuts ?? ['iv', 'xxl']).slice(0, 4) as SubTab[]);

  const togglePinnedShortcut = (key: SubTab) => {
    if (key === 'home') return;
    const exists = pinnedShortcuts.includes(key);
    if (exists) {
      const next = pinnedShortcuts.filter((k) => k !== key);
      setState((prev) => ({
        ...prev,
        settings: { ...prev.settings, pinnedShortcuts: next },
      }));
      showToast(
        t(
          `"${getSectionTitle(key, appLang)}" quitado de la barra inferior`,
          `"${getSectionTitle(key, appLang)}" unpinned from bottom bar`
        )
      );
      return;
    }
    if (pinnedShortcuts.length >= 4) {
      showToast(strings.navigation.maxPinnedReached);
      return;
    }
    const next = [...pinnedShortcuts, key].slice(0, 4);
    setState((prev) => ({
      ...prev,
      settings: { ...prev.settings, pinnedShortcuts: next },
    }));
    showToast(
      t(
        `"${getSectionTitle(key, appLang)}" fijado en la barra inferior`,
        `"${getSectionTitle(key, appLang)}" pinned to bottom bar`
      )
    );
  };

  const homeStatCards: readonly ('hundo' | 'shiny' | 'shundos' | 'nundos')[] =
    Array.isArray(state.settings.homeStatCards) && state.settings.homeStatCards.length > 0
      ? state.settings.homeStatCards.slice(0, 3)
      : ['hundo', 'shiny'];

  const toggleHomeStatCard = (cardId: 'hundo' | 'shiny' | 'shundos' | 'nundos') => {
    const current = [...homeStatCards];
    const exists = current.includes(cardId);
    if (exists) {
      if (current.length <= 1) {
        showToast(t('Debe quedar al menos 1 tarjeta visible en Inicio', 'Keep at least 1 card visible on Home'));
        return;
      }
      const next = current.filter((id) => id !== cardId);
      setState((prev) => ({
        ...prev,
        settings: { ...prev.settings, homeStatCards: next },
      }));
      return;
    }
    if (current.length >= 3) {
      showToast(t('Máximo 3 tarjetas a la vez. Desmarca una primero.', 'Max 3 cards at once. Uncheck one first.'));
      return;
    }
    const next = [...current, cardId];
    setState((prev) => ({
      ...prev,
      settings: { ...prev.settings, homeStatCards: next },
    }));
  };

  const activeTutorialSectionId = subTab.startsWith('custom:')
    ? undefined
    : SUBTAB_TO_TUTORIAL_ID[subTab as BuiltinSubTab];
  const isStudioPreviewMode =
    !Capacitor.isNativePlatform() &&
    typeof window !== 'undefined' &&
    window.location.search.includes('studioPreview=1');
  const anyBlockingModalOpen =
    isStudioPreviewMode ||
    roomMenuOpen ||
    profileModalOpen ||
    appInfoOpen ||
    bugReportOpen ||
    modalOpen ||
    radialMenuOpen ||
    Boolean(pendingUnknownReview) ||
    Boolean(availableUpdate && dismissedUpdateVersion !== availableUpdate.versionName);

  const activeTutorial =
    !anyBlockingModalOpen && activeTutorialSectionId
      ? resolveTutorialForSection(activeTutorialSectionId, state.tutorialProgress)
      : null;

  const isToolTab =
    subTab.startsWith('custom:') ||
    subTab === 'collectionsHub' ||
    subTab === 'megaDex' ||
    subTab === 'gigaDex' ||
    subTab === 'evalHub' ||
    subTab === 'eventsHub' ||
    subTab === 'friendsHub' ||
    subTab === 'iv' ||
    subTab === 'xxl' ||
    subTab === 'competition' ||
    subTab === 'tradeMatch' ||
    subTab === 'pvp' ||
    subTab === 'boxValue' ||
    subTab === 'events' ||
    subTab === 'radar' ||
    subTab === 'bagCleaner' ||
    subTab === 'raids' ||
    subTab === 'shundos' ||
    subTab === 'nundos' ||
    subTab === 'friendshipXp' ||
    subTab === 'postcardVivillon' ||
    subTab === 'vivillonFinder' ||
    subTab === 'discoverTrainers' ||
    subTab === 'devHub' ||
    Boolean(DEV_SUBTAB_TO_SECTION[subTab as BuiltinSubTab]);
  const isHome = subTab === 'home';
  const showCategoryHeaderBar =
    !isHome && (!isToolTab || subTab === 'megaDex' || subTab === 'gigaDex');
  const backTarget: BuiltinSubTab = getParentHub(subTab);
  const SHORT_BACK_LABELS: Partial<Record<BuiltinSubTab, string>> = {
    home: t('Inicio', 'Home', 'ホーム'),
    dexHub: t('Código', 'Code', 'コード'),
    collectionsHub: t('Colecciones', 'Collections', 'コレクション'),
    evalHub: t('Valorar', 'Eval', '評価'),
    eventsHub: t('Eventos', 'Events', 'イベント'),
    friendsHub: t('Amistad', 'Friends', 'フレンド'),
    devHub: 'Dev',
  };
  const backLabel = SHORT_BACK_LABELS[backTarget] ?? getSectionTitle(backTarget, appLang);
  const pinnedFriendSet = new Set(
    (state.settings.pinnedFriendUsernames ?? []).map((u) => u.trim().toLowerCase())
  );
  // Show ALL synced friends in the swipeable Stories carousel & quick bar,
  // with starred favorites first, then online friends, then alphabetical.
  const orderedRemoteList = [...remoteList].sort(([, a], [, b]) => {
    const aPin = pinnedFriendSet.has(a.profile.username.trim().toLowerCase()) ? 0 : 1;
    const bPin = pinnedFriendSet.has(b.profile.username.trim().toLowerCase()) ? 0 : 1;
    if (aPin !== bPin) return aPin - bPin;
    const aOnline = getFriendPresenceInfo(a, Date.now(), appLang).isOnline ? 0 : 1;
    const bOnline = getFriendPresenceInfo(b, Date.now(), appLang).isOnline ? 0 : 1;
    if (aOnline !== bOnline) return aOnline - bOnline;
    return a.profile.username.localeCompare(b.profile.username, appLang);
  });

  const totalFriendsCount = Math.max(serverFriends.length, remoteList.length);

  const togglePinFriend = (normalizedUsername: string, displayName: string) => {
    const norm = normalizedUsername.trim().toLowerCase();
    setState((prev) => {
      const current = Array.isArray(prev.settings.pinnedFriendUsernames)
        ? prev.settings.pinnedFriendUsernames.map((u) => u.trim().toLowerCase())
        : [];
      const exists = current.includes(norm);
      const next = exists ? current.filter((u) => u !== norm) : [...current, norm];
      showToast(
        exists
          ? t(
              `${displayName} quitado de favoritos`,
              `${displayName} removed from favorites`
            )
          : t(
              `★ ${displayName} marcado como favorito (saldrá primero)`,
              `★ ${displayName} marked as favorite (shown first)`
            )
      );
      return {
        ...prev,
        settings: { ...prev.settings, pinnedFriendUsernames: next },
      };
    });
  };
  const hundoCount = (viewingRemote ? viewingRemote.hundo : state.myHundo).filter.dexEntries.length;
  const shinyCount = (viewingRemote ? viewingRemote.shiny : state.myShiny).filter.dexEntries.length;
  const shundoCount = (viewingRemote ? viewingRemote.shundos ?? [] : state.myShundos ?? []).length;
  const nundoCount = (viewingRemote ? viewingRemote.nundos ?? [] : state.myNundos ?? []).length;
  const activeCompetition = state.competition ?? createDefaultCompetitionState();
  const myCompTotals = computePlayerTotals(
    activeCompetition.myCountsByDay,
    activeCompetition.rules
  );

  const isDevUser = isDeveloperAccount(state.activeProfile.username);

  // Core trunk cards shown on the clean Home screen (ordered & customizable via TradeSync PG Studio)
  const homeCoreCards = resolveStudioMenuCards('home', [
    {
      key: 'dexHub',
      title: t('Códigos de búsqueda', 'Search Codes', '検索コード'),
      subtitle: t(
        `${activeCategoryState.filter.dexEntries.length} en lista · Pokédex, Vivillon y Disfraces`,
        `${activeCategoryState.filter.dexEntries.length} in list · Pokédex, Vivillon & Costumes`,
        `${activeCategoryState.filter.dexEntries.length}件 · 図鑑・ビビヨン・衣装`
      ),
      icon: Grid,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'collectionsHub',
      title: t('Colecciones', 'Collections', 'コレクション'),
      subtitle: t(
        'MegaDex, GigaDex, Shundos y 0%',
        'MegaDex, GigaDex, Shundos & 0%',
        'メガ・キョダイ・色100%・0%'
      ),
      icon: Sparkles,
      pastel: 'bg-fuchsia-100 text-fuchsia-700',
    },
    {
      key: 'evalHub',
      title: ui.sections.evalHub,
      subtitle: ui.sections.evalHubSub,
      icon: Gauge,
      pastel: 'bg-indigo-100 text-indigo-700',
    },
    {
      key: 'friendsHub',
      title: ui.sections.vivillonFinder,
      subtitle: ui.sections.vivillonFinderSub,
      icon: Users,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'eventsHub',
      title: ui.sections.eventsHub,
      subtitle: ui.sections.eventsHubSub(myCompTotals.total),
      icon: Flame,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'boxValue',
      title: ui.sections.boxValue,
      subtitle: ui.sections.boxValueSub,
      icon: Package,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    ...(isDevUser
      ? [
          {
            key: 'devHub',
            title: t('Desarrollador', 'Developer'),
            subtitle: t('Métricas, buzón, cuentas y créditos', 'Metrics, mailbox, accounts & credits'),
            icon: Shield,
            pastel: 'bg-indigo-100 text-indigo-700',
          },
        ]
      : []),
  ]);

  const devHubCards = [
    {
      key: 'devOverview' as BuiltinSubTab,
      title: t('Resumen y Catálogo', 'Overview & Catalog'),
      subtitle: t('Métricas en vivo y catálogo', 'Live metrics & catalog'),
      icon: Activity,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'devFeedback' as BuiltinSubTab,
      title: t('Buzón de comentarios', 'Feedback Mailbox'),
      subtitle: t('Errores, ideas y agradecimientos', 'Bugs, ideas & thanks'),
      icon: Inbox,
      pastel: 'bg-indigo-100 text-indigo-700',
    },
    {
      key: 'devAccounts' as BuiltinSubTab,
      title: t('Cuentas', 'Accounts'),
      subtitle: t('Usuarios, sesiones y bóvedas', 'Users, sessions & vaults'),
      icon: Users,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'devTelemetry' as BuiltinSubTab,
      title: t('Escáner OCR', 'OCR Scanner'),
      subtitle: t('Tasa de acierto y purga', 'Accuracy rate & purge'),
      icon: ScanLine,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'devBugs' as BuiltinSubTab,
      title: t('Reportes de Bugs', 'Bug Reports'),
      subtitle: t('Incidencias técnicas enviadas', 'Submitted technical issues'),
      icon: Bug,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'devCredits' as BuiltinSubTab,
      title: t('Perfil y Créditos', 'Profile & Credits'),
      subtitle: t('Bio, redes y vista previa', 'Bio, socials & live preview'),
      icon: Flag,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'devLogs' as BuiltinSubTab,
      title: t('Logs locales', 'Local Logs'),
      subtitle: t('Diagnóstico del dispositivo', 'Device diagnostics'),
      icon: Terminal,
      pastel: 'bg-cyan-100 text-cyan-700',
    },
  ];

  // Sub-menu cards inside "Pokédex y Código" split cleanly into Search Code (3x2) + Collections (2x2)
  const dexCodeCards = resolveStudioMenuCards('dexHub', [
    {
      key: 'pokedex',
      title: t('Pokédex', 'Pokédex', 'ポケモン図鑑'),
      subtitle: t(
        `${activeCategoryState.filter.dexEntries.length} en lista`,
        `${activeCategoryState.filter.dexEntries.length} in list`
      ),
      icon: Grid,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'vivillon',
      title: t('Vivillon', 'Vivillon', 'ビビヨン'),
      subtitle: t(
        `${Object.keys(activeCategoryState.filter.excludedVivillon).length}/20 obtenidos`,
        `${Object.keys(activeCategoryState.filter.excludedVivillon).length}/20 obtained`
      ),
      icon: Bug,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'costumes',
      title: t('Disfraces', 'Costumes'),
      subtitle: t(`${DEFAULT_COSTUMES.length} eventos`, `${DEFAULT_COSTUMES.length} events`),
      icon: Shirt,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'unown',
      title: t('Unown', 'Unown', 'アンノーン'),
      subtitle: t(
        `${Object.values(activeCategoryState.unownObtained ?? {}).filter(Boolean).length}/28 letras`,
        `${Object.values(activeCategoryState.unownObtained ?? {}).filter(Boolean).length}/28 letters`
      ),
      icon: HelpCircle,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'bagCleaner',
      title: t('Limpiar Inventario', 'Bag Cleaner'),
      subtitle: t('Transferir Pokémon seguros', 'Safe transfer strings'),
      icon: Sparkles,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'tags',
      title: t('Filtros', 'Filters'),
      subtitle: t(
        `${activeCategoryState.filter.customTags.length} etiquetas`,
        `${activeCategoryState.filter.customTags.length} tags`
      ),
      icon: SlidersHorizontal,
      pastel: 'bg-teal-100 text-teal-700',
    },
  ]);

  const dexCollectionCards = resolveStudioMenuCards('collectionsHub', [
    {
      key: 'megaDex',
      title: t('MegaDex', 'MegaDex', 'メガ図鑑'),
      subtitle: t(
        `${countObtainedMegaEntries(activeCategoryState.megaObtained ?? {})}/${MEGA_DEX_CATALOG.length} Megas`,
        `${countObtainedMegaEntries(activeCategoryState.megaObtained ?? {})}/${MEGA_DEX_CATALOG.length} Megas`,
        `${countObtainedMegaEntries(activeCategoryState.megaObtained ?? {})}/${MEGA_DEX_CATALOG.length} メガ`
      ),
      icon: Flame,
      pastel: 'bg-fuchsia-100 text-fuchsia-700',
    },
    {
      key: 'gigaDex',
      title: t('GigaDex', 'GigaDex', 'キョダイ図鑑'),
      subtitle: t(
        `${countObtainedGigaEntries(activeCategoryState.gigaObtained ?? {})}/${GIGA_DEX_CATALOG.length} Gigamax`,
        `${countObtainedGigaEntries(activeCategoryState.gigaObtained ?? {})}/${GIGA_DEX_CATALOG.length} Gigantamax`,
        `${countObtainedGigaEntries(activeCategoryState.gigaObtained ?? {})}/${GIGA_DEX_CATALOG.length} キョダイ`
      ),
      icon: Sparkles,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'shundos',
      title: t('Shundos (100% ★)', 'Shundos (100% ★)', '色違い100% (★)'),
      subtitle: t(`${shundoCount} en vitrina`, `${shundoCount} in showcase`),
      icon: Sparkles,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'nundos',
      title: t('Nundos (0%)', 'Nundos (0%)', '個体値0%'),
      subtitle:
        nundoCount > 0
          ? t(`${nundoCount} en colección`, `${nundoCount} collected`)
          : t('Opcional · 0/0/0', 'Optional · 0/0/0'),
      icon: Award,
      pastel: 'bg-rose-100 text-rose-700',
    },
  ]);

  const renderHubCardsGrid = (
    cards: ReadonlyArray<{
      key: string;
      title: string;
      subtitle: string;
      icon: ComponentType<{ className?: string }>;
      pastel: string;
    }>
  ) => (
    <div className={`grid ${hubGridColsClass} gap-3`}>
      {cards.map((card) => {
        const Icon = card.icon;
        const cardKey = card.key as SubTab;
        const isPinned = pinnedShortcuts.includes(cardKey);
        return (
          <div
            key={card.key}
            className="relative soft-card rounded-3xl hover:border-zinc-300 transition"
          >
            <button
              type="button"
              onClick={() => setSubTab(cardKey)}
              className={`w-full text-left flex flex-col active:scale-[0.98] transition ${hubCardPadClass}`}
            >
              <div
                className={`w-11 h-11 rounded-2xl flex items-center justify-center ${card.pastel}`}
              >
                <Icon className="w-5 h-5" />
              </div>
              <div>
                <div className="text-sm font-extrabold text-zinc-900 pr-5">{card.title}</div>
                <div className="text-[11px] text-zinc-500 mt-0.5">{card.subtitle}</div>
              </div>
            </button>
            <button
              type="button"
              aria-label={isPinned ? strings.navigation.unpinAction : strings.navigation.pinAction}
              onClick={() => togglePinnedShortcut(cardKey)}
              title={isPinned ? strings.navigation.unpinAction : strings.navigation.pinAction}
              className={`absolute top-3 right-3 p-1.5 rounded-full transition ${
                isPinned ? 'team-pill-active' : 'text-zinc-400 hover:text-zinc-700'
              }`}
            >
              <Pin className="w-3.5 h-3.5" />
            </button>
          </div>
        );
      })}
    </div>
  );

  const evalHubCards = resolveStudioMenuCards('evalHub', [
    {
      key: 'iv',
      title: t('Evaluador IV', 'IV Evaluator'),
      subtitle: t('Botón flotante y mote', 'Floating scanner & nickname'),
      icon: Gauge,
      pastel: 'bg-blue-100 text-blue-700',
    },
    {
      key: 'pvp',
      title: t('Rangos PvP', 'PvP Ranks'),
      subtitle: t('Chica, Super, Ultra y Máster', 'Little, Great, Ultra & Master'),
      icon: Swords,
      pastel: 'bg-indigo-100 text-indigo-700',
    },
    {
      key: 'xxl',
      title: t('Exhibiciones XXL', 'XXL Showcases'),
      subtitle: t('Escáner y puntos exactos', 'Scanner & exact score'),
      icon: Trophy,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'raids',
      title: t('Chuleta Raids', 'Raid Cheatsheet'),
      subtitle: t('PC 100% y debilidades', '100% CP & weaknesses'),
      icon: ShieldAlert,
      pastel: 'bg-rose-100 text-rose-700',
    },
  ]);

  const eventsHubCards = resolveStudioMenuCards('eventsHub', [
    {
      key: 'events',
      title: t('Planificador de Eventos', 'Event Planner'),
      subtitle: t('Cruce con tus faltantes y PNG', 'Cross-match missing lists & PNG'),
      icon: Calendar,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'radar',
      title: t('Radar y Avistamientos', 'Sightings Radar'),
      subtitle: t('100% y misiones de amigos en tu radio', 'Friend 100% & quests within your radius'),
      icon: Radar,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'competition',
      title: t('Competición 8h', '8h Competition'),
      subtitle: `${myCompTotals.total} pts · ${activeCompetition.eventName}`,
      icon: Flame,
      pastel: 'bg-amber-100 text-amber-700',
    },
  ]);

  const friendsHubCards = resolveStudioMenuCards('friendsHub', [
    {
      key: 'friendshipXp',
      title: t('XP y Huevo Suerte', 'XP & Lucky Egg'),
      subtitle: t('Escáner OCR y sincronización', 'OCR scanner & mutual sync'),
      icon: Sparkles,
      pastel: 'bg-indigo-100 text-indigo-700',
    },
    {
      key: 'tradeMatch',
      title: ui.sections.tradeMatch,
      subtitle: ui.sections.tradeMatchSub(
        (state.myOffers ?? []).length,
        (state.luckyTrades ?? []).length
      ),
      icon: ArrowLeftRight,
      pastel: 'bg-cyan-100 text-cyan-700',
    },
    {
      key: 'vivillonFinder',
      title: t('Buscador Vivillon', 'Vivillon Finder'),
      subtitle: t('Amigos por motivo (sin ubicación)', 'Friends by pattern (no location)'),
      icon: Bug,
      pastel: 'bg-teal-100 text-teal-700',
    },
    {
      key: 'postcardVivillon',
      title: t('Escáner de Postales', 'Postcard Scanner'),
      subtitle: t('Motivo Vivillon por postal', 'Vivillon pattern from postcards'),
      icon: MapPin,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'discoverTrainers',
      title: t('Descubrir Entrenadores', 'Discover Trainers'),
      subtitle: t('Amigos en común y activos', 'Mutual & active trainers'),
      icon: Compass,
      pastel: 'bg-sky-100 text-sky-700',
    },
  ]);

  const activeCustomPage = findCustomPageBySubTab(subTab);
  const homeGridColsClass = getStudioGridColsClass(UI_STUDIO_CONFIG.layout?.homeColumns);
  const hubGridColsClass = getStudioGridColsClass(UI_STUDIO_CONFIG.layout?.hubColumns);
  const hubCardPadClass =
    UI_STUDIO_CONFIG.layout?.cardDensity === 'compact' ? 'p-3 gap-2' : 'p-4 gap-3';

  return (
    <div
      data-v4-tick={v4SpritesTick}
      className={`min-h-screen overflow-x-clip text-zinc-900 ${isToolTab ? 'pb-28' : 'pb-44'}`}
    >
      {/* Clean Lujo Ball / Pokéball Top Bar (decluttered: 3 breathing controls max) */}
      <header
        className="sticky top-0 z-30 bg-white/95 backdrop-blur-md border-b border-zinc-200/80 safe-top"
      >
        <div className="max-w-2xl mx-auto px-3.5 py-2 flex items-center justify-between gap-2 min-w-0">
          {isHome ? (
            <div className="flex items-center gap-1.5 min-w-0 flex-1">
              <button
                type="button"
                onClick={() => {
                  setProfileSetupMode('edit');
                  setProfileModalOpen(true);
                }}
                title={t('Mi perfil de entrenador, avatar y código QR', 'My trainer profile, avatar & QR code')}
                className="inline-flex items-center gap-2 pr-3 pl-1 py-1 rounded-full bg-zinc-100 border border-zinc-200/90 shadow-xs text-xs font-extrabold text-zinc-900 min-w-0 max-w-[72%]"
              >
                <TrainerAvatar
                  username={state.activeProfile.username}
                  avatarId={state.activeProfile.avatarId}
                  team={state.activeProfile.team}
                  size="xs"
                />
                <span className="truncate">@{state.activeProfile.username}</span>
              </button>
              <button
                type="button"
                onClick={() => setShareAppModalOpen(true)}
                aria-label={t('Compartir app', 'Share app')}
                title={t('Compartir app (Android e iPhone)', 'Share app (Android & iPhone)')}
                className="p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs shrink-0"
              >
                <Share2 className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-1.5 min-w-0 flex-1">
              <button
                type="button"
                aria-label={t(`Volver a ${getSectionTitle(backTarget, appLang)}`, `Back to ${getSectionTitle(backTarget, appLang)}`)}
                onClick={() => setSubTab(backTarget)}
                className="inline-flex items-center gap-0.5 px-2.5 py-1.5 rounded-full bg-white border border-zinc-200/90 shadow-xs text-[11px] font-bold text-zinc-800 shrink-0"
              >
                <ChevronLeft className="w-3.5 h-3.5 shrink-0" />
                <span>{backLabel}</span>
              </button>
              <h1 className="text-xs font-extrabold tracking-tight text-zinc-900 truncate min-w-0">
                {getSectionTitle(subTab, appLang)}
              </h1>
            </div>
          )}

          <div className="flex items-center gap-1.5 shrink-0">
            {!isReadOnly && undoStack.length > 0 && (
              <button
                type="button"
                onClick={handleUndo}
                title={t('Deshacer último cambio', 'Undo last change')}
                className="p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs"
              >
                <Undo2 className="w-4 h-4" />
              </button>
            )}

            <button
              type="button"
              onClick={() => setRoomMenuOpen(true)}
              title={t('Sección de Amigos y solicitudes', 'Friends & requests')}
              className="relative inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-zinc-100 border border-zinc-200/90 text-zinc-800 text-[11px] font-extrabold shadow-xs"
            >
              <Users className="w-3.5 h-3.5 team-text shrink-0" />
              <span>{ui.friends}</span>
              {incomingRequests.length > 0 && (
                <span className="px-1.5 py-0.2 rounded-full bg-rose-500 text-white text-[9.5px] font-black leading-tight">
                  {incomingRequests.length}
                </span>
              )}
            </button>

            <button
              type="button"
              onClick={() => {
                setUnreadRemoteCount(0);
                setModalTab('account');
                setModalOpen(true);
              }}
              title={t('Ajustes, cuenta y respaldo', 'Settings, account & backup')}
              className="relative p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs"
            >
              <Settings className="w-4 h-4" />
              {unreadRemoteCount > 0 && (
                <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-rose-500" />
              )}
            </button>
          </div>
        </div>

        {/* Sub-page compact context bar (inside code sections + MegaDex/GigaDex, NOT on Home/IV/XXL) */}
        {showCategoryHeaderBar && (
          <div className="max-w-2xl mx-auto px-4 pb-2.5 flex items-center justify-between gap-2">
            <div className="inline-flex p-0.5 rounded-full bg-zinc-200/80 shrink-0">
              <button
                type="button"
                onClick={() => setCategory('hundo')}
                className={`px-3 py-1 rounded-full text-[11px] font-bold transition ${
                  category === 'hundo'
                    ? 'bg-white text-zinc-900 shadow-xs'
                    : 'text-zinc-600'
                }`}
              >
                {ui.hundos}
              </button>
              <button
                type="button"
                onClick={() => setCategory('shiny')}
                className={`px-3 py-1 rounded-full text-[11px] font-bold transition ${
                  category === 'shiny'
                    ? 'bg-white text-zinc-900 shadow-xs'
                    : 'text-zinc-600'
                }`}
              >
                {ui.shinies}
              </button>
            </div>

            <div className="flex items-center gap-1 overflow-x-auto no-scrollbar">
              <button
                type="button"
                onClick={() => setSelectedOwnerId('me')}
                className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-semibold border transition ${
                  selectedOwnerId === 'me'
                    ? 'team-btn border-transparent'
                    : 'bg-white text-zinc-600 border-zinc-200'
                }`}
              >
                {ui.myList}
              </button>
              {orderedRemoteList.map(([id, snap]) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => {
                    setSelectedOwnerId(id);
                    setUnreadRemoteCount(0);
                  }}
                  className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-semibold border flex items-center gap-1 transition ${
                    selectedOwnerId === id
                      ? 'bg-emerald-600 text-white border-transparent'
                      : 'bg-white text-emerald-700 border-emerald-200'
                  }`}
                >
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                  {snap.profile.username}
                </button>
              ))}
            </div>
          </div>
        )}
      </header>

      {/* Full Dedicated Friends Section Modal */}
      {roomMenuOpen && (
        <Suspense fallback={null}>
          <RoomManagementModal
            open={roomMenuOpen}
            serverFriends={serverFriends}
            incomingRequests={incomingRequests}
            outgoingRequests={outgoingRequests}
            pinnedFriendUsernames={state.settings.pinnedFriendUsernames}
            initialProfileUsername={roomInitialProfileUser}
            activeProfile={state.activeProfile}
            remoteMembers={state.remoteMembers}
            connectionState={connectionState}
            connectionMessage={connectionMessage}
            onTogglePinFriend={togglePinFriend}
            onAddFriendByQuery={async (query) => {
              const res = await addFriendByQuery({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                query,
                serverUrl: state.settings.customBackendUrl,
              });
              if (!res.ok) {
                return { ok: false, message: res.message };
              }
              await refreshServerFriends(false);
              return {
                ok: true,
                status: res.status,
                message:
                  res.message ||
                  (res.status === 'accepted'
                    ? t('¡Ahora sois amigos en TradeSync PG!', 'You are now friends on TradeSync PG!')
                    : t('Solicitud de amistad enviada', 'Friend request sent')),
              };
            }}
            onAcceptFriendRequest={async (requesterNorm) => {
              const ok = await acceptFriendRequest({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                requesterNormalizedUsername: requesterNorm,
                serverUrl: state.settings.customBackendUrl,
              });
              if (ok) {
                await refreshServerFriends(true);
                showToast(t('Solicitud de amistad aceptada', 'Friend request accepted'));
              } else {
                showToast(t('No se pudo aceptar la solicitud', 'Could not accept friend request'));
              }
            }}
            onDeclineFriendRequest={async (targetNorm, direction) => {
              const ok = await declineFriendRequest({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                targetNormalizedUsername: targetNorm,
                direction,
                serverUrl: state.settings.customBackendUrl,
              });
              if (ok) {
                await refreshServerFriends(false);
                showToast(
                  direction === 'outgoing'
                    ? t('Solicitud cancelada', 'Request cancelled')
                    : t('Solicitud rechazada', 'Request declined')
                );
              }
            }}
            onRemoveFriend={async (targetNormalizedUsername, friendId) => {
              await removeServerFriend({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                targetNormalizedUsername,
                serverUrl: state.settings.customBackendUrl,
              });
              setServerFriends((prev) =>
                prev.filter((f) => f.normalizedUsername !== targetNormalizedUsername)
              );
              setState((prev) => {
                const nextRemotes = { ...prev.remoteMembers };
                for (const [k, snap] of Object.entries(nextRemotes)) {
                  if (
                    snap.profile.username.trim().toLowerCase() === targetNormalizedUsername ||
                    k === friendId
                  ) {
                    delete nextRemotes[k];
                  }
                }
                return {
                  ...prev,
                  remoteMembers: nextRemotes,
                  directFriends: (prev.directFriends ?? []).filter(
                    (f) =>
                      f.id !== friendId &&
                      f.username.trim().toLowerCase() !== targetNormalizedUsername
                  ),
                };
              });
              if (
                viewingRemote &&
                viewingRemote.profile.username.trim().toLowerCase() === targetNormalizedUsername
              ) {
                setSelectedOwnerId('me');
              }
              showToast(t('Amigo eliminado de tu lista', 'Friend removed from your list'));
            }}
            onSelectMemberToView={(memberId) => {
              setSelectedOwnerId(memberId);
              setUnreadRemoteCount(0);
              if (memberId !== 'me' && state.remoteMembers[memberId]) {
                showToast(
                  t(
                    `Viendo lista de ${state.remoteMembers[memberId].profile.username}`,
                    `Viewing ${state.remoteMembers[memberId].profile.username}'s list`
                  )
                );
              }
            }}
            onClose={() => {
              setRoomMenuOpen(false);
              setRoomInitialProfileUser(null);
            }}
            onToast={showToast}
          />
        </Suspense>
      )}

      {/* Trainer Profile & Friend Code QR Modal */}
      {profileModalOpen && (
        <Suspense fallback={null}>
          <ProfileModal
            open={profileModalOpen}
            profile={state.activeProfile}
            myFriendCode={myFriendCode}
            privateGeoLocation={state.settings.privateGeoLocation}
            setupMode={profileSetupMode}
            onSave={(nextProfile, nextPrivateGeo) => {
              const wasRegister = profileSetupMode === 'register';
              const savedProfile: TrainerProfile = { ...nextProfile, profileSetupCompleted: true };
              pushUpdate(
                (prev) => ({
                  ...prev,
                  activeProfile: savedProfile,
                  savedProfiles: prev.savedProfiles.map((p) =>
                    p.id === nextProfile.id ? savedProfile : p
                  ),
                  settings: {
                    ...prev.settings,
                    profileSetupPromptedV353: true,
                    level40ReviewPromptedV358: true,
                    ...(nextPrivateGeo !== undefined
                      ? { privateGeoLocation: nextPrivateGeo ?? undefined }
                      : {}),
                  },
                }),
                `Perfil actualizado (${nextProfile.username})`,
                'sync'
              );
              // Push updated profile (level, avatar, team, Vivillon, GO code) immediately to friends
              const immediateSnap = buildMySnapshot({
                ...stateRef.current,
                activeProfile: savedProfile,
              });
              if (immediateSnap && savedProfile.id !== 'studio-preview-local') {
                void pushMyFriendSnapshot({
                  session: accountSession,
                  username: savedProfile.username,
                  profileId: savedProfile.id,
                  snapshot: immediateSnap,
                  appVersionName: appVersion.versionName,
                  serverUrl: stateRef.current.settings.customBackendUrl,
                });
              }
              setProfileSetupMode('edit');
              setProfileModalOpen(false);
              if (wasRegister) {
                setSubTab('home');
              } else {
                showToast(t('Perfil de entrenador guardado', 'Trainer profile saved'));
              }
            }}
            onViewLocalRegionals={() => {
              setProfileModalOpen(false);
              setProfileSetupMode('edit');
              setSelectedOwnerId('me');
              setSubTab('pokedex');
              setFocusLocalRegionalsNonce((n) => n + 1);
            }}
            onClose={() => {
              if (profileSetupMode === 'complete_existing') {
                setState((prev) => ({
                  ...prev,
                  settings: { ...prev.settings, profileSetupPromptedV353: true },
                }));
              } else if (profileSetupMode === 'review_level') {
                setState((prev) => ({
                  ...prev,
                  settings: { ...prev.settings, level40ReviewPromptedV358: true },
                }));
              }
              setProfileSetupMode('edit');
              setProfileModalOpen(false);
            }}
            onToast={showToast}
          />
        </Suspense>
      )}

      {/* Main Content */}
      <main className="max-w-2xl mx-auto px-4 py-4 space-y-4">
        <IosInstallBanner />
        {availableUpdate && (
          <div className="px-4 py-3 rounded-3xl team-pill-active border text-xs flex items-center justify-between gap-2 shadow-xs">
            <button
              type="button"
              onClick={() => setDismissedUpdateVersion(null)}
              className="min-w-0 flex items-center gap-2 text-left flex-1"
            >
              <ArrowDownCircle className="w-4 h-4 team-text shrink-0" />
              <div className="min-w-0">
                <div className="font-extrabold text-zinc-900 truncate">
                  {updateProgress
                    ? t(
                        `Descargando v${availableUpdate.versionName}... ${updateProgress.percent}%`,
                        `Downloading v${availableUpdate.versionName}... ${updateProgress.percent}%`
                      )
                    : t(
                        `Nueva versión v${availableUpdate.versionName} lista`,
                        `New version v${availableUpdate.versionName} ready`
                      )}
                </div>
                <div className="text-[10px] text-zinc-500">
                  {t('Toca para ver todas las novedades', "Tap to see what's new")}
                </div>
              </div>
            </button>
            <button
              type="button"
              disabled={Boolean(updateProgress)}
              onClick={() => setDismissedUpdateVersion(null)}
              className="shrink-0 px-3.5 py-1.5 rounded-full team-btn disabled:opacity-50 font-bold text-xs"
            >
              {updateProgress ? `${updateProgress.percent}%` : t('Ver novedades', "What's new")}
            </button>
          </div>
        )}

        {/* HOME MENU HUB (Playus + Pokémon HOME aesthetic) */}
        {isHome && (
          <div className="space-y-4">
            {/* Stories-Style Scalable Friends Carousel (clean for 1 or 50+ friends) */}
            <div className="soft-card rounded-3xl px-4 py-3.5 space-y-3">
              {/* Compact 1-line header: active list + live status + All Friends CTA */}
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2 min-w-0">
                  {connectionState === 'live' ? (
                    <Wifi className="w-3.5 h-3.5 text-emerald-500 shrink-0" />
                  ) : (
                    <WifiOff className="w-3.5 h-3.5 text-zinc-400 shrink-0" />
                  )}
                  <div className="min-w-0 flex items-baseline gap-1.5">
                    <span className="text-xs font-black text-zinc-900 truncate">
                      {viewingRemote
                        ? t(`Viendo a ${viewingRemote.profile.username}`, `Viewing ${viewingRemote.profile.username}`)
                        : ui.friends}
                    </span>
                    <span className="text-[10.5px] font-semibold text-zinc-500 truncate">
                      {viewingRemote
                        ? t('· Solo lectura', '· Read-only')
                        : totalFriendsCount > 0
                          ? `· ${ui.myList}`
                          : t('· Sin amigos aún', '· No friends yet')}
                    </span>
                  </div>
                </div>

                {viewingRemote ? (
                  <button
                    type="button"
                    onClick={() => {
                      setRoomInitialProfileUser(viewingRemote.profile.username.trim().toLowerCase());
                      setRoomMenuOpen(true);
                    }}
                    className="shrink-0 px-2.5 py-1 rounded-full bg-zinc-100 border border-zinc-200/80 text-[10.5px] font-extrabold text-zinc-800 active:scale-95 transition"
                  >
                    {t('Ver perfil', 'View profile')}
                  </button>
                ) : (
                  <span className="shrink-0 text-[10.5px] font-bold text-zinc-500">
                    {totalFriendsCount > 0
                      ? t(
                          `${totalFriendsCount} amigo${totalFriendsCount === 1 ? '' : 's'}`,
                          `${totalFriendsCount} friend${totalFriendsCount === 1 ? '' : 's'}`
                        )
                      : t('Solo tú', 'Just you')}
                  </span>
                )}
              </div>

              {/* Instagram-Stories-inspired circular avatar strip (fits 5-6 friends comfortably) */}
              <div className="flex items-start gap-3 overflow-x-auto no-scrollbar pb-0.5">
                {/* Own List Avatar */}
                <button
                  type="button"
                  onClick={() => {
                    if (selectedOwnerId !== 'me') {
                      setSelectedOwnerId('me');
                      showToast(
                        t(
                          `Volviendo a tu lista (${state.activeProfile!.username})`,
                          `Back to your list (${state.activeProfile!.username})`
                        )
                      );
                    }
                  }}
                  className="shrink-0 flex flex-col items-center gap-1 w-14 group active:scale-95 transition"
                >
                  <div
                    className={`p-[2.5px] rounded-full transition ${
                      selectedOwnerId === 'me'
                        ? 'team-btn shadow-xs'
                        : 'bg-zinc-200/80 opacity-80 group-hover:opacity-100'
                    }`}
                  >
                    <TrainerAvatar
                      username={state.activeProfile.username}
                      avatarId={state.activeProfile.avatarId}
                      team={state.activeProfile.team}
                      size="md"
                    />
                  </div>
                  <span
                    className={`w-full text-center text-[10.5px] truncate leading-tight ${
                      selectedOwnerId === 'me'
                        ? 'font-black team-text'
                        : 'font-semibold text-zinc-500'
                    }`}
                  >
                    {ui.myList}
                  </span>
                </button>

                {/* All Synced Friends (swipe horizontally; favorites appear first) */}
                {orderedRemoteList.map(([id, snap]) => {
                  const pres = getFriendPresenceInfo(snap, Date.now(), appLang);
                  const isViewingThis = selectedOwnerId === id;
                  return (
                    <button
                      key={id}
                      type="button"
                      onClick={() => {
                        setSelectedOwnerId(id);
                        setUnreadRemoteCount(0);
                        showToast(ui.viewingReadOnly(snap.profile.username));
                      }}
                      title={`${snap.profile.username} · ${pres.label}`}
                      className="shrink-0 flex flex-col items-center gap-1 w-14 group active:scale-95 transition"
                    >
                      <div
                        className={`relative p-[2.5px] rounded-full transition ${
                          isViewingThis
                            ? 'bg-emerald-500 shadow-sm'
                            : pres.isOnline
                              ? 'bg-emerald-500/45'
                              : 'bg-zinc-200/80'
                        }`}
                      >
                        <TrainerAvatar
                          username={snap.profile.username}
                          avatarId={snap.profile.avatarId}
                          team={snap.profile.team}
                          size="md"
                        />
                        {pres.isOnline && (
                          <span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-emerald-500 border-2 border-white" />
                        )}
                      </div>
                      <span
                        className={`w-full text-center text-[10.5px] truncate leading-tight ${
                          isViewingThis
                            ? 'font-black text-emerald-500'
                            : 'font-bold text-zinc-800'
                        }`}
                      >
                        {snap.profile.username}
                      </span>
                    </button>
                  );
                })}

                {/* Accepted Friends who have not uploaded their first list snapshot yet */}
                {serverFriends
                  .filter(
                    (sf) =>
                      !remoteList.some(
                        ([, s]) =>
                          s.profile.id === sf.profileId ||
                          s.profile.username.trim().toLowerCase() === sf.username.trim().toLowerCase()
                      )
                  )
                  .sort((a, b) => {
                    const aPin = pinnedFriendSet.has(a.normalizedUsername.toLowerCase()) ? 0 : 1;
                    const bPin = pinnedFriendSet.has(b.normalizedUsername.toLowerCase()) ? 0 : 1;
                    if (aPin !== bPin) return aPin - bPin;
                    return a.username.localeCompare(b.username, appLang);
                  })
                  .map((sf) => ({ id: sf.normalizedUsername, username: sf.username }))
                  .map((pendingFriend) => (
                  <button
                    key={`pending-${pendingFriend.id}`}
                    type="button"
                    onClick={() => {
                      void refreshServerFriends(true);
                      showToast(
                        t(
                          `${pendingFriend.username} todavía no ha subido su lista de Pokémon. Aparecerá aquí automáticamente en cuanto abra la app.`,
                          `${pendingFriend.username} hasn't uploaded their Pokémon list yet. It will appear here automatically once they open the app.`
                        )
                      );
                    }}
                    title={t('Pendiente de sincronizar', 'Pending sync')}
                    className="shrink-0 flex flex-col items-center gap-1 w-14 opacity-80 active:scale-95 transition"
                  >
                    <div className="relative p-[2.5px] rounded-full bg-amber-500/45">
                      <TrainerAvatar username={pendingFriend.username} size="md" />
                      <span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-amber-400 border-2 border-white" />
                    </div>
                    <span className="w-full text-center text-[10.5px] font-semibold text-amber-400 truncate leading-tight">
                      {pendingFriend.username}
                    </span>
                  </button>
                ))}

                {/* Compact trailing "+" Story circle to open Friends section */}
                <button
                  type="button"
                  onClick={() => setRoomMenuOpen(true)}
                  className="shrink-0 flex flex-col items-center gap-1 w-14 active:scale-95 transition"
                  title={t('Gestionar amigos, favoritos y solicitudes', 'Manage friends, favorites & requests')}
                >
                  <div className="w-[49px] h-[49px] rounded-full bg-zinc-100 border border-dashed border-zinc-300 text-zinc-500 flex items-center justify-center">
                    <Plus className="w-5 h-5" />
                  </div>
                  <span className="w-full text-center text-[10.5px] font-bold text-zinc-500 truncate leading-tight">
                    {t('Añadir', 'Add')}
                  </span>
                </button>
              </div>

              {viewingRemote && (
                <div className="px-3 py-2 rounded-2xl bg-emerald-500/15 border border-emerald-500/40 text-xs flex items-center justify-between gap-2">
                  <span className="font-bold text-emerald-400 truncate">
                    {ui.viewingReadOnly(viewingRemote.profile.username)}
                  </span>
                  <button
                    type="button"
                    onClick={() => setSelectedOwnerId('me')}
                    className="shrink-0 px-2.5 py-1 rounded-full bg-emerald-600 text-white text-[10.5px] font-extrabold"
                  >
                    {ui.backToMyList}
                  </button>
                </div>
              )}
            </div>

            {/* Compact Daily & Seasonal Pokémon GO Bonuses Banner */}
            {UI_STUDIO_CONFIG.layout?.showDailyBonusesBanner !== false && <DailyBonusBanner />}

            {/* Customizable Home Collection Summary Tiles (default: Cienes & Shinies; max 3 among Cienes, Shinies, Shundos, 0%) */}
            {UI_STUDIO_CONFIG.layout?.showHomeStatsBar !== false && (
            <div className="space-y-1.5">
              <div className="flex items-center justify-between px-1">
                <span className="text-[10px] font-extrabold uppercase tracking-wider text-zinc-500">
                  {ui.summaryTitle}
                </span>
                <button
                  type="button"
                  onClick={() => setEditingHomeStats((v) => !v)}
                  className="text-[10px] font-bold text-zinc-500 hover:text-zinc-900 flex items-center gap-1"
                >
                  <SlidersHorizontal className="w-3 h-3" />
                  {editingHomeStats ? ui.done : ui.customize}
                </button>
              </div>

              {editingHomeStats && (
                <div className="p-2.5 rounded-2xl bg-zinc-100 border border-zinc-200 flex flex-wrap items-center gap-1.5">
                  {(
                    [
                      ['hundo', t('Cienes 100%', 'Hundos 100%')],
                      ['shiny', 'Shinies'],
                      ['shundos', 'Shundos ★'],
                      ['nundos', 'Nundos 0%'],
                    ] as const
                  ).map(([id, label]) => {
                    const active = homeStatCards.includes(id);
                    return (
                      <button
                        key={id}
                        type="button"
                        onClick={() => toggleHomeStatCard(id)}
                        className={`px-2.5 py-1 rounded-full text-[10.5px] font-bold border transition ${
                          active
                            ? 'team-pill-active'
                            : 'bg-white border-zinc-200 text-zinc-600'
                        }`}
                      >
                        {active ? '✓ ' : '+ '}
                        {label}
                      </button>
                    );
                  })}
                  <span className="text-[10px] text-zinc-500 ml-auto">{t('Máx. 3', 'Max 3')}</span>
                </div>
              )}

              <div
                className={`grid gap-2.5 ${
                  homeStatCards.length === 1
                    ? 'grid-cols-1'
                    : homeStatCards.length === 2
                      ? 'grid-cols-2'
                      : 'grid-cols-3'
                }`}
              >
                {homeStatCards.map((cardId) => {
                  if (cardId === 'hundo') {
                    return (
                      <button
                        key="stat-hundo"
                        type="button"
                        onClick={() => {
                          setCategory('hundo');
                          setSubTab('pokedex');
                        }}
                        className="rounded-3xl bg-indigo-100/80 border border-indigo-200/70 p-3.5 text-center transition active:scale-95"
                      >
                        <div className="text-2xl font-black text-indigo-700 leading-none">
                          {hundoCount}
                        </div>
                        <div className="text-[11px] font-semibold text-indigo-950/75 mt-1.5 leading-tight">
                          {t('Cienes 100%', 'Hundos 100%')}
                        </div>
                      </button>
                    );
                  }
                  if (cardId === 'shiny') {
                    return (
                      <button
                        key="stat-shiny"
                        type="button"
                        onClick={() => {
                          setCategory('shiny');
                          setSubTab('pokedex');
                        }}
                        className="rounded-3xl bg-amber-100/85 border border-amber-200/70 p-3.5 text-center transition active:scale-95"
                      >
                        <div className="text-2xl font-black text-amber-600 leading-none">
                          {shinyCount}
                        </div>
                        <div className="text-[11px] font-semibold text-amber-950/75 mt-1.5 leading-tight">
                          Shinies
                        </div>
                      </button>
                    );
                  }
                  if (cardId === 'shundos') {
                    return (
                      <button
                        key="stat-shundos"
                        type="button"
                        onClick={() => setSubTab('shundos')}
                        className="rounded-3xl bg-violet-100 border border-violet-200/70 p-3.5 text-center transition active:scale-95"
                      >
                        <div className="text-2xl font-black text-violet-700 leading-none">
                          {shundoCount}
                        </div>
                        <div className="text-[11px] font-semibold text-violet-700 mt-1.5 leading-tight">
                          Shundos ★
                        </div>
                      </button>
                    );
                  }
                  return (
                    <button
                      key="stat-nundos"
                      type="button"
                      onClick={() => setSubTab('nundos')}
                      className="rounded-3xl bg-rose-100 border border-rose-200/70 p-3.5 text-center transition active:scale-95"
                    >
                      <div className="text-2xl font-black text-rose-700 leading-none">
                        {nundoCount}
                      </div>
                      <div className="text-[11px] font-semibold text-rose-700 mt-1.5 leading-tight">
                        Nundos 0%
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>
            )}

            {/* Centered Segmented Switch (strictly Cienes 100% | Shinies in one clean row) */}
            <div className="flex justify-center">
              <div className="inline-flex p-1 rounded-full bg-zinc-200 border border-zinc-300/60">
                <button
                  type="button"
                  onClick={() => setCategory('hundo')}
                  className={`px-5 py-1.5 rounded-full text-xs font-bold transition ${
                    category === 'hundo'
                      ? 'segmented-active shadow-xs'
                      : 'text-zinc-700'
                  }`}
                >
                  {ui.hundos}
                </button>
                <button
                  type="button"
                  onClick={() => setCategory('shiny')}
                  className={`px-5 py-1.5 rounded-full text-xs font-bold transition ${
                    category === 'shiny'
                      ? 'segmented-active shadow-xs'
                      : 'text-zinc-700'
                  }`}
                >
                  {ui.shinies}
                </button>
              </div>
            </div>

            {/* Unknown Tokens Review Banner for Already-Saved Code */}
            {!isReadOnly && (activeOwnUnknownItems.length > 0 || hundoUnknownItems.length + shinyUnknownItems.length > 0) && (() => {
              const targetCat: FilterCategory =
                activeOwnUnknownItems.length > 0
                  ? category
                  : hundoUnknownItems.length > 0
                    ? 'hundo'
                    : 'shiny';
              const targetItems = targetCat === 'hundo' ? hundoUnknownItems : shinyUnknownItems;
              const targetLabel = targetCat === 'hundo' ? ui.hundos : ui.shinies;
              return (
                <div className="rounded-3xl p-3.5 bg-amber-500/12 border border-amber-500/35 flex items-center justify-between gap-3">
                  <div className="flex items-start gap-2.5 min-w-0">
                    <AlertTriangle className="w-4 h-4 text-amber-500 shrink-0 mt-0.5" />
                    <div className="min-w-0">
                      <div className="text-xs font-extrabold text-amber-400">
                        {t(
                          `${targetItems.length} elemento${targetItems.length === 1 ? '' : 's'} sin reconocer en tu código`,
                          `${targetItems.length} unrecognized item${targetItems.length === 1 ? '' : 's'} in your code`
                        )}
                      </div>
                      <div className="text-[11px] text-zinc-500 leading-snug mt-0.5">
                        {t(
                          `Lista de ${targetLabel}: la edición queda bloqueada hasta que adaptes o revises cada elemento.`,
                          `${targetLabel} list: editing stays locked until you adapt or review each item.`,
                          `${targetLabel}リスト：各項目を調整・確認するまで編集がロックされます。`
                        )}
                      </div>
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={() =>
                      setPendingUnknownReview({
                        targetCategory: targetCat,
                        baseConfig:
                          targetCat === 'hundo'
                            ? state.myHundo.filter
                            : state.myShiny.filter,
                        items: targetItems,
                        isNewImport: false,
                      })
                    }
                    className="px-3.5 py-2 rounded-full bg-amber-500 text-zinc-950 font-bold text-xs shrink-0 transition active:scale-95"
                  >
                    {t('Revisar', 'Review')}
                  </button>
                </div>
              );
            })()}

            {/* Empty List Quick CTA */}
            {!isReadOnly && activeCategoryState.filter.dexEntries.length === 0 && (
              <div className="soft-card rounded-3xl p-4 text-center space-y-2.5">
                <div className="text-sm font-bold text-zinc-900">
                  {t('Tu lista está vacía (0 Pokémon)', 'Your list is empty (0 Pokémon)')}
                </div>
                <p className="text-xs text-zinc-500">
                  {t(
                    'Pega tu código de Pokémon GO o entra a Pokédex para ir marcándolos.',
                    'Paste your Pokémon GO search string or open Pokédex to start marking them.'
                  )}
                </p>
                <button
                  type="button"
                  onClick={() => setImportModalTrigger((n) => n + 1)}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full team-btn text-xs font-bold"
                >
                  <ClipboardPaste className="w-3.5 h-3.5" />
                  {t('Pegar mi código personalizado de Pokémon GO', 'Paste my custom Pokémon GO string')}
                </button>
              </div>
            )}

            {/* Core Trunk Hub Grid (clean cards without permanent tiny pin clutter; cohesive toggle matching Resumen) */}
            <div className="space-y-2">
              <div className="flex items-center justify-between px-1">
                <span className="text-[10px] font-extrabold uppercase tracking-wider text-zinc-500">
                  {ui.mainSections}
                </span>
                <button
                  type="button"
                  onClick={() => setEditingHomePins((v) => !v)}
                  className="text-[10px] font-bold text-zinc-500 hover:text-zinc-900 flex items-center gap-1"
                >
                  <Pin className="w-3 h-3" />
                  {editingHomePins ? ui.done : ui.pinShortcuts}
                </button>
              </div>
              <div className={`grid ${homeGridColsClass} gap-3`}>
                {homeCoreCards.map((card) => {
                  const Icon = card.icon;
                  const cardKey = card.key as SubTab;
                  const isPinned = pinnedShortcuts.includes(cardKey);
                  return (
                    <div
                      key={card.key}
                      className="relative soft-card rounded-3xl hover:border-zinc-300 transition"
                    >
                      <button
                        type="button"
                        onClick={() => setSubTab(cardKey)}
                        className={`w-full text-left flex flex-col active:scale-[0.98] transition ${hubCardPadClass}`}
                      >
                        <div
                          className={`w-11 h-11 rounded-2xl flex items-center justify-center ${card.pastel}`}
                        >
                          <Icon className="w-5 h-5" />
                        </div>
                        <div>
                          <div className="text-sm font-extrabold text-zinc-900">
                            {card.title}
                          </div>
                          <div className="text-[11px] text-zinc-500 mt-0.5 leading-snug">
                            {card.subtitle}
                          </div>
                        </div>
                      </button>
                      {editingHomePins && (
                        <button
                          type="button"
                          aria-label={isPinned ? strings.navigation.unpinAction : strings.navigation.pinAction}
                          onClick={() => togglePinnedShortcut(cardKey)}
                          title={isPinned ? strings.navigation.unpinAction : strings.navigation.pinAction}
                          className={`absolute top-3 right-3 p-1.5 rounded-full transition ${
                            isPinned
                              ? 'team-pill-active'
                              : 'bg-zinc-100 text-zinc-400 hover:text-zinc-700'
                          }`}
                        >
                          <Pin className="w-3.5 h-3.5" />
                        </button>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        )}

        {showCategoryHeaderBar && viewingRemote && (
          <div className="px-3.5 py-2 rounded-2xl bg-emerald-50 border border-emerald-200 text-xs flex items-center justify-between gap-2 text-emerald-900">
            <span className="truncate">
              {t('Viendo lista de ', 'Viewing ')}
              <strong>{viewingRemote.profile.username}</strong>
              {t('', "'s list")}
            </span>
            <span className="shrink-0 text-[10px] font-semibold text-emerald-700">
              {t('Solo lectura', 'Read-only')}
            </span>
          </div>
        )}

        {/* Sub-menu: Código de búsqueda (3x2) */}
        {subTab === 'dexHub' && renderHubCardsGrid(dexCodeCards)}

        {/* Sub-menu: Colecciones (2x2) */}
        {subTab === 'collectionsHub' && renderHubCardsGrid(dexCollectionCards)}

        {/* Sub-menu: Valoración IV y Combate */}
        {subTab === 'evalHub' && renderHubCardsGrid(evalHubCards)}

        {/* Sub-menu: Eventos y Competición */}
        {subTab === 'eventsHub' && renderHubCardsGrid(eventsHubCards)}

        {/* Sub-menu: Amistades y Experiencia */}
        {subTab === 'friendsHub' && renderHubCardsGrid(friendsHubCards)}

        {/* Sub-menu: Desarrollador (strictly visible ONLY to Blitzex, structured identically to Pokédex y Código) */}
        {subTab === 'devHub' && isDevUser && (
          <div className={`grid ${hubGridColsClass} gap-3`}>
            {devHubCards.map((card) => {
              const Icon = card.icon;
              const cardKey = card.key as SubTab;
              const isPinned = pinnedShortcuts.includes(cardKey);
              return (
                <div
                  key={card.key}
                  className="relative soft-card rounded-3xl hover:border-zinc-300 transition"
                >
                  <button
                    type="button"
                    onClick={() => setSubTab(cardKey)}
                    className={`w-full text-left flex flex-col active:scale-[0.98] transition ${hubCardPadClass}`}
                  >
                    <div
                      className={`w-11 h-11 rounded-2xl flex items-center justify-center ${card.pastel}`}
                    >
                      <Icon className="w-5 h-5" />
                    </div>
                    <div>
                      <div className="text-sm font-extrabold text-zinc-900 pr-5">{card.title}</div>
                      <div className="text-[11px] text-zinc-500 mt-0.5">{card.subtitle}</div>
                    </div>
                  </button>
                  <button
                    type="button"
                    aria-label={isPinned ? strings.navigation.unpinAction : strings.navigation.pinAction}
                    onClick={() => togglePinnedShortcut(cardKey)}
                    title={isPinned ? strings.navigation.unpinAction : strings.navigation.pinAction}
                    className={`absolute top-3 right-3 p-1.5 rounded-full transition ${
                      isPinned ? 'team-pill-active' : 'text-zinc-400 hover:text-zinc-700'
                    }`}
                  >
                    <Pin className="w-3.5 h-3.5" />
                  </button>
                </div>
              );
            })}
          </div>
        )}

        {/* Full-page Developer Sub-sections (strictly gated to Blitzex) */}
        {isDevUser && DEV_SUBTAB_TO_SECTION[subTab as BuiltinSubTab] && (
          <Suspense fallback={null}>
            <DeveloperModePanel
              section={DEV_SUBTAB_TO_SECTION[subTab as BuiltinSubTab]!}
              username={state.activeProfile.username}
              profileId={state.activeProfile.id}
              friendshipEntries={state.friendshipEntries ?? []}
              settings={state.settings}
              connectionState={connectionState}
              connectionMessage={connectionMessage}
              onUpdateSettings={(next) => setState((prev) => ({ ...prev, settings: next }))}
              onNavigateSection={(sec) => {
                const map: Record<DeveloperSectionId, BuiltinSubTab> = {
                  overview: 'devOverview',
                  feedback: 'devFeedback',
                  accounts: 'devAccounts',
                  telemetry: 'devTelemetry',
                  bugs: 'devBugs',
                  credits: 'devCredits',
                  logs: 'devLogs',
                };
                setSubTab(map[sec]);
              }}
              onToast={showToast}
            />
          </Suspense>
        )}

        {/* User-created Custom Menus from TradeSync PG Studio */}
        {activeCustomPage && (
          <Suspense fallback={null}>
            <CustomMenuPanel
              page={activeCustomPage}
              sectionTitles={SECTION_TITLES}
              onNavigate={(target) => setSubTab(target as SubTab)}
              onToast={showToast}
            />
          </Suspense>
        )}

        {/* Blocking banner inside any list subtab when the active code has unadapted tokens */}
        {listEditingBlockedByUnknownCode &&
          (subTab === 'pokedex' ||
            subTab === 'vivillon' ||
            subTab === 'unown' ||
            subTab === 'forms' ||
            subTab === 'tags' ||
            subTab === 'costumes') && (
            <div className="rounded-3xl p-3.5 bg-amber-500/14 border border-amber-500/45 flex items-center justify-between gap-3">
              <div className="flex items-start gap-2.5 min-w-0">
                <AlertTriangle className="w-4 h-4 text-amber-500 shrink-0 mt-0.5" />
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-amber-400">
                    {t(
                      'Edición bloqueada hasta adaptar tu código',
                      'Editing locked until you adapt your code',
                      'コードを調整するまで編集ロック中'
                    )}
                  </div>
                  <div className="text-[11px] text-zinc-400 leading-snug mt-0.5">
                    {t(
                      `Hay ${activeOwnUnknownItems.length} elemento${activeOwnUnknownItems.length === 1 ? '' : 's'} sin reconocer en tu código de ${category === 'hundo' ? ui.hundos : ui.shinies}. Adáptalos primero para evitar desajustes al editar.`,
                      `${activeOwnUnknownItems.length} unrecognized item${activeOwnUnknownItems.length === 1 ? '' : 's'} in your ${category === 'hundo' ? ui.hundos : ui.shinies} code. Adapt them first before editing.`,
                      `${category === 'hundo' ? ui.hundos : ui.shinies}コードに未認識の項目が${activeOwnUnknownItems.length}件あります。編集前に調整してください。`
                    )}
                  </div>
                </div>
              </div>
              <button
                type="button"
                onClick={() =>
                  setPendingUnknownReview({
                    targetCategory: category,
                    baseConfig: activeCategoryState.filter,
                    items: activeOwnUnknownItems,
                    isNewImport: false,
                  })
                }
                className="px-3.5 py-2 rounded-full bg-amber-500 text-zinc-950 font-extrabold text-xs shrink-0 transition active:scale-95"
              >
                {t('Adaptar', 'Adapt', '調整')}
              </button>
            </div>
          )}

        {subTab === 'pokedex' && (
          <Suspense fallback={<div className="py-12 text-center text-xs text-zinc-500">{t('Cargando Pokédex...', 'Loading Pokédex...')}</div>}>
            <PokedexGrid
              config={activeCategoryState.filter}
              category={category}
              readOnly={effectiveListReadOnly}
              onChange={updateActiveFilter}
              onRequestImportCode={() => setImportModalTrigger((n) => n + 1)}
              privateGeoLocation={state.settings.privateGeoLocation}
              onOpenProfile={() => setProfileModalOpen(true)}
              focusLocalRegionalsNonce={focusLocalRegionalsNonce}
            />
          </Suspense>
        )}

        {subTab === 'vivillon' && (
          <Suspense fallback={null}>
            <VivillonPanel
              category={category}
              config={activeCategoryState.filter}
              readOnly={effectiveListReadOnly}
              onChange={updateActiveFilter}
            />
          </Suspense>
        )}

        {subTab === 'megaDex' && (
          <Suspense fallback={null}>
            <MegaDexPanel
              category={category}
              obtained={activeCategoryState.megaObtained ?? {}}
              megaLevels={viewingRemote ? viewingRemote.megaLevels ?? {} : state.myMegaLevels ?? {}}
              readOnly={isReadOnly}
              onToggleObtained={(megaId, label, nextObtained) => {
                if (isReadOnly) return;
                pushUpdate(
                  (prev) => {
                    const key = category === 'hundo' ? 'myHundo' : 'myShiny';
                    return {
                      ...prev,
                      [key]: {
                        ...prev[key],
                        megaObtained: {
                          ...(prev[key].megaObtained ?? {}),
                          [megaId]: nextObtained,
                        },
                        updatedAt: Date.now(),
                        lastChangeNote: `${label} ${nextObtained ? 'obtenida' : 'marcada como pendiente'}`,
                      },
                    };
                  },
                  `${label} (${category === 'hundo' ? '100%' : 'Shiny'}): ${nextObtained ? 'Ya la tengo' : 'Me falta'}`,
                  category
                );
              }}
              onChangeMegaLevel={(megaId, label, nextLevel) => {
                if (isReadOnly) return;
                pushUpdate(
                  (prev) => ({
                    ...prev,
                    myMegaLevels: {
                      ...(prev.myMegaLevels ?? {}),
                      [megaId]: nextLevel,
                    },
                  }),
                  `${label}: Nivel Mega ${nextLevel}`,
                  category
                );
              }}
            />
          </Suspense>
        )}

        {subTab === 'gigaDex' && (
          <Suspense fallback={null}>
            <GigaDexPanel
              category={category}
              obtained={activeCategoryState.gigaObtained ?? {}}
              readOnly={isReadOnly}
              onToggleObtained={(gigaId, label, nextObtained) => {
                if (isReadOnly) return;
                pushUpdate(
                  (prev) => {
                    const key = category === 'hundo' ? 'myHundo' : 'myShiny';
                    return {
                      ...prev,
                      [key]: {
                        ...prev[key],
                        gigaObtained: {
                          ...(prev[key].gigaObtained ?? {}),
                          [gigaId]: nextObtained,
                        },
                        updatedAt: Date.now(),
                        lastChangeNote: `${label} ${nextObtained ? 'obtenido' : 'marcado como pendiente'}`,
                      },
                    };
                  },
                  `${label} (${category === 'hundo' ? '100%' : 'Shiny'}): ${nextObtained ? 'Ya lo tengo' : 'Me falta'}`,
                  category
                );
              }}
            />
          </Suspense>
        )}

        {subTab === 'unown' && (
          <Suspense fallback={null}>
            <UnownPanel
              category={category}
              obtained={activeCategoryState.unownObtained ?? {}}
              readOnly={effectiveListReadOnly}
              onToggleLetter={(letterId, label, nextObtained) => {
                if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
                pushUpdate(
                  (prev) => {
                    const key = category === 'hundo' ? 'myHundo' : 'myShiny';
                    return {
                      ...prev,
                      [key]: {
                        ...prev[key],
                        unownObtained: {
                          ...(prev[key].unownObtained ?? {}),
                          [letterId]: nextObtained,
                        },
                        updatedAt: Date.now(),
                        lastChangeNote: `Unown ${label} ${nextObtained ? 'obtenido' : 'marcado como pendiente'}`,
                      },
                    };
                  },
                  `Unown ${label} (${category === 'hundo' ? '100%' : 'Shiny'}): ${nextObtained ? 'Ya lo tengo' : 'Me falta'}`,
                  category
                );
              }}
            />
          </Suspense>
        )}

        <Suspense
          fallback={
            <div className="soft-card rounded-3xl p-8 text-center text-xs text-zinc-500">
              {t('Cargando sección...', 'Loading section...')}
            </div>
          }
        >
        {subTab === 'forms' && (
          <FormsPanel
            category={category}
            config={activeCategoryState.filter}
            formsObtained={activeCategoryState.formsObtained ?? {}}
            readOnly={effectiveListReadOnly}
            onToggleFormObtained={(formId, label, nextObtained) => {
              if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
              pushUpdate(
                (prev) => {
                  const key = category === 'hundo' ? 'myHundo' : 'myShiny';
                  return {
                    ...prev,
                    [key]: applyFormToggleToCategoryState(prev[key], formId, label, nextObtained),
                  };
                },
                `Forma (${category === 'hundo' ? '100%' : 'Shiny'}): ${label} -> ${nextObtained ? 'Ya lo tengo' : 'Me falta'}`,
                category
              );
            }}
            onChangeFilter={updateActiveFilter}
          />
        )}

        {subTab === 'shundos' && (
          <ShundosPanel
            shundos={viewingRemote ? viewingRemote.shundos ?? [] : state.myShundos ?? []}
            shundoForms={viewingRemote ? viewingRemote.shundoForms ?? {} : state.myShundoForms ?? {}}
            readOnly={isReadOnly}
            ownerName={viewingRemote?.profile.username}
            onChange={(nextShundos, summary, nextForms) => {
              if (isReadOnly) return;
              pushUpdate(
                (prev) => ({
                  ...prev,
                  myShundos: nextShundos,
                  myShundoForms: nextForms ?? prev.myShundoForms ?? {},
                }),
                summary,
                'shiny'
              );
            }}
          />
        )}

        {subTab === 'nundos' && (
          <NundosPanel
            nundos={viewingRemote ? viewingRemote.nundos ?? [] : state.myNundos ?? []}
            nundoForms={viewingRemote ? viewingRemote.nundoForms ?? {} : state.myNundoForms ?? {}}
            readOnly={isReadOnly}
            ownerName={viewingRemote?.profile.username}
            onChange={(nextNundos, summary, nextForms) => {
              if (isReadOnly) return;
              pushUpdate(
                (prev) => ({
                  ...prev,
                  myNundos: nextNundos,
                  myNundoForms: nextForms ?? prev.myNundoForms ?? {},
                }),
                summary,
                'hundo'
              );
            }}
            onToast={showToast}
          />
        )}

        {(subTab === 'friendshipXp' ||
          subTab === 'postcardVivillon' ||
          subTab === 'vivillonFinder' ||
          subTab === 'discoverTrainers') && (
          <FriendshipsExperiencePanel
            section={
              subTab === 'friendshipXp'
                ? 'xp'
                : subTab === 'postcardVivillon'
                  ? 'postcards'
                  : subTab === 'discoverTrainers'
                    ? 'discover'
                    : 'vivillon'
            }
            profile={state.activeProfile}
            session={accountSession}
            rules={state.settings.ivRenameRules ?? DEFAULT_IV_RENAME_RULES}
            myHundo={state.myHundo}
            myShiny={state.myShiny}
            myOffers={state.myOffers ?? []}
            friendshipEntries={state.friendshipEntries ?? []}
            serverFriends={serverFriends}
            incomingRequests={incomingRequests}
            outgoingRequests={outgoingRequests}
            hiddenUserIds={state.hiddenDirectoryUserIds ?? []}
            activeRoomCode={state.roomConfig.roomCode}
            backendMode={state.settings.backendMode}
            customBackendUrl={state.settings.customBackendUrl}
            onChangeFriendshipEntries={(nextEntriesOrUpdater) =>
              setState((prev) => ({
                ...prev,
                friendshipEntries:
                  typeof nextEntriesOrUpdater === 'function'
                    ? nextEntriesOrUpdater(prev.friendshipEntries ?? [])
                    : nextEntriesOrUpdater,
              }))
            }
            onSendFriendRequest={async (query) => {
              const res = await addFriendByQuery({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                query,
                serverUrl: state.settings.customBackendUrl,
              });
              if (!res.ok) {
                return { ok: false, message: res.message };
              }
              await refreshServerFriends(false);
              return {
                ok: true,
                status: res.status,
                message:
                  res.message ||
                  (res.status === 'accepted'
                    ? t('¡Ahora sois amigos en TradeSync PG!', 'You are now friends on TradeSync PG!')
                    : t('Solicitud de amistad enviada', 'Friend request sent')),
              };
            }}
            onAcceptFriendRequest={async (requesterNorm) => {
              const ok = await acceptFriendRequest({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                requesterNormalizedUsername: requesterNorm,
                serverUrl: state.settings.customBackendUrl,
              });
              if (ok) {
                await refreshServerFriends(true);
                showToast(t('Solicitud de amistad aceptada', 'Friend request accepted'));
              } else {
                showToast(t('No se pudo aceptar la solicitud', 'Could not accept friend request'));
              }
            }}
            onHideUser={(profileId) => {
              setState((prev) => ({
                ...prev,
                hiddenDirectoryUserIds: Array.from(
                  new Set([...(prev.hiddenDirectoryUserIds ?? []), profileId])
                ),
              }));
              showToast(t('Usuario ocultado localmente', 'User hidden locally'));
            }}
            onRestoreHidden={() => {
              setState((prev) => ({ ...prev, hiddenDirectoryUserIds: [] }));
              showToast(t('Usuarios ocultos restaurados', 'Hidden users restored'));
            }}
            onOpenProfile={() => setProfileModalOpen(true)}
            onToast={showToast}
          />
        )}

        {subTab === 'iv' && (
          <IvScannerPanel
            rules={state.settings.ivRenameRules ?? DEFAULT_IV_RENAME_RULES}
            team={state.activeProfile.team}
            onUpdateRules={(nextRules) =>
              setState((prev) => ({
                ...prev,
                settings: { ...prev.settings, ivRenameRules: nextRules },
              }))
            }
            onToast={showToast}
          />
        )}

        {subTab === 'xxl' && (
          <ShowcasePanel
            rules={state.settings.ivRenameRules ?? DEFAULT_IV_RENAME_RULES}
            team={state.activeProfile.team}
            savedCandidates={state.showcaseCandidates ?? []}
            onChangeCandidates={(next) =>
              setState((prev) => ({ ...prev, showcaseCandidates: next }))
            }
            onToast={showToast}
          />
        )}

        {subTab === 'tradeMatch' && (
          <TradeMatchPanel
            profile={state.activeProfile}
            myHundo={state.myHundo}
            myShiny={state.myShiny}
            myOffers={state.myOffers ?? []}
            luckyTrades={state.luckyTrades ?? []}
            friendshipEntries={state.friendshipEntries ?? []}
            selectedOwnerId={selectedOwnerId}
            dailySession={state.dailyTradeSession}
            remoteMembers={state.remoteMembers}
            onChangeOffers={(nextOffers) =>
              pushUpdate(
                (prev) => ({ ...prev, myOffers: nextOffers }),
                `Actualizada lista de Ofrezco (${nextOffers.length} Pokémon)`,
                'sync'
              )
            }
            onChangeLuckyTrades={(nextLucky) =>
              setState((prev) => ({ ...prev, luckyTrades: nextLucky }))
            }
            onChangeDailySession={(nextSession) =>
              setState((prev) => ({ ...prev, dailyTradeSession: nextSession }))
            }
            onOpenVivillonFinder={() => setSubTab('vivillonFinder')}
            onOpenPokedex={() => setSubTab('pokedex')}
            onToast={showToast}
          />
        )}

        {subTab === 'pvp' && (
          <PvpEvaluatorPanel
            rules={state.settings.ivRenameRules ?? DEFAULT_IV_RENAME_RULES}
            team={state.activeProfile.team}
            onToast={showToast}
          />
        )}

        {subTab === 'boxValue' && <BoxValuePanel onToast={showToast} />}

        {subTab === 'events' && (
          <EventPlannerPanel
            profile={state.activeProfile}
            myHundo={state.myHundo}
            myShiny={state.myShiny}
            eventPlans={state.eventPlans ?? {}}
            playedEvents={state.playedEvents ?? []}
            customEvents={state.customEvents ?? []}
            onChangeEventMarks={(eventId, marks) =>
              setState((prev) => ({
                ...prev,
                eventPlans: { ...(prev.eventPlans ?? {}), [eventId]: marks },
              }))
            }
            onMarkObtainedInList={(targetCat, dexId, pokemonName) => {
              pushUpdate(
                (prev) => {
                  const key = targetCat === 'hundo' ? 'myHundo' : 'myShiny';
                  const cur = prev[key];
                  const nextEntries = cur.filter.dexEntries.filter((e) => e.dexId !== dexId);
                  return {
                    ...prev,
                    [key]: {
                      ...cur,
                      filter: {
                        ...cur.filter,
                        dexEntries: nextEntries,
                      },
                      updatedAt: Date.now(),
                      lastChangeNote: `${pokemonName} marcado como obtenido desde Eventos`,
                    },
                  };
                },
                `Obtenido en evento: ${pokemonName} (${targetCat === 'hundo' ? '100%' : 'Shiny'})`,
                targetCat
              );
              showToast(`${pokemonName} quitado de tu lista de ${targetCat === 'hundo' ? '100%' : 'Shinies'}`);
            }}
            onChangePlayedEvents={(next) =>
              setState((prev) => ({ ...prev, playedEvents: next }))
            }
            onChangeCustomEvents={(next) =>
              setState((prev) => ({ ...prev, customEvents: next }))
            }
            onToast={showToast}
          />
        )}

        {subTab === 'radar' && (
          <RadarSightingsPanel
            myUsername={state.activeProfile.username}
            myHundo={state.myHundo}
            myShiny={state.myShiny}
            privateGeoLocation={state.settings.privateGeoLocation}
            radarSettings={state.settings.radarSettings}
            sightings={friendSightings}
            loadingSightings={loadingSightings}
            onOpenProfile={() => setProfileModalOpen(true)}
            onUpdateRadarSettings={(nextRadar) =>
              setState((prev) => ({
                ...prev,
                settings: {
                  ...prev.settings,
                  radarSettings: nextRadar,
                },
              }))
            }
            onRefreshSightings={async () => {
              setLoadingSightings(true);
              try {
                const list = await fetchFriendSightings({
                  session: accountSession,
                  username: state.activeProfile!.username,
                  profileId: state.activeProfile!.id,
                  serverUrl: state.settings.customBackendUrl,
                });
                if (list) {
                  setFriendSightings(list);
                  showToast(t('Avistamientos actualizados', 'Sightings refreshed'));
                } else {
                  showToast(t('No se pudieron cargar los avistamientos', 'Could not load sightings'));
                }
              } finally {
                setLoadingSightings(false);
              }
            }}
            onReportSighting={async (payload) => {
              const res = await postFriendSighting({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                serverUrl: state.settings.customBackendUrl,
                ...payload,
              });
              if (res.ok && res.sighting) {
                setFriendSightings((prev) => [res.sighting!, ...prev]);
                showToast(
                  payload.kind === 'mission'
                    ? t('Misión compartida con tus amigos (hasta las 00:00)', 'Quest shared with friends (until midnight)')
                    : t('100% compartido con tus amigos (~30 min)', '100% shared with friends (~30 min)')
                );
                return true;
              }
              showToast(t('No se pudo publicar el avistamiento', 'Could not publish sighting'));
              return false;
            }}
            onDeleteSighting={async (sightingId) => {
              const ok = await deleteFriendSighting({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                sightingId,
                serverUrl: state.settings.customBackendUrl,
              });
              if (ok) {
                setFriendSightings((prev) => prev.filter((s) => s.id !== sightingId));
                showToast(t('Avistamiento eliminado', 'Sighting deleted'));
              }
            }}
            onToast={showToast}
          />
        )}

        {subTab === 'bagCleaner' && (
          <BagCleanerPanel
            protectedTags={unifiedPersonalTags}
            presets={state.bagCleanerPresets ?? []}
            onOpenFilters={() => setSubTab('tags')}
            onChangePresets={(next) =>
              setState((prev) => ({ ...prev, bagCleanerPresets: next }))
            }
            onToast={showToast}
          />
        )}

        {subTab === 'raids' && <RaidCheatsheetPanel />}

        {subTab === 'competition' && (
          <CompetitionPanel
            competition={activeCompetition}
            activeProfile={state.activeProfile}
            remoteMembers={state.remoteMembers}
            onOpenFriends={() => setRoomMenuOpen(true)}
            onChange={(nextComp) => {
              setState((prev) => {
                const updated: PersistedAppState = {
                  ...prev,
                  competition: nextComp,
                  version: prev.version + 1,
                };
                const snap = buildMySnapshot(updated);
                if (snap && updated.activeProfile) {
                  void pushMyFriendSnapshot({
                    session: accountSession,
                    username: updated.activeProfile.username,
                    profileId: updated.activeProfile.id,
                    snapshot: snap,
                    appVersionName: appVersion.versionName,
                    serverUrl: updated.settings.customBackendUrl,
                  });
                }
                return updated;
              });
            }}
            onToast={showToast}
          />
        )}

        {subTab === 'tags' && (
          <TagsAndFiltersPanel
            config={effectiveCodeFilter}
            readOnly={effectiveListReadOnly}
            viewingOwnerName={viewingRemote?.profile.username}
            unknownItemsCount={activeOwnUnknownItems.length}
            onOpenUnknownResolver={() => {
              if (isReadOnly || activeOwnUnknownItems.length === 0) return;
              setPendingUnknownReview({
                targetCategory: category,
                baseConfig: activeCategoryState.filter,
                items: activeOwnUnknownItems,
                isNewImport: false,
              });
            }}
            onChange={updateActiveFilter}
            onChangeOwnCustomTags={(nextCustomTags, summary) => {
              if (isReadOnly || guardUnknownCodeBeforeListEdit()) return;
              pushUpdate(
                (prev) => {
                  const key = category === 'hundo' ? 'myHundo' : 'myShiny';
                  const prevTags = prev[key].filter.customTags;
                  const removedTagSet = new Set(
                    prevTags
                      .filter((t) => !nextCustomTags.some((n) => n.toLowerCase() === t.toLowerCase()))
                      .map((t) => t.replace(/^!+/, '').trim().toLowerCase())
                  );
                  const prunedLegacyProtected =
                    removedTagSet.size > 0 && prev.settings.protectedStorageTags.length > 0
                      ? prev.settings.protectedStorageTags.filter(
                          (t) => !removedTagSet.has(t.replace(/^!+/, '').trim().toLowerCase())
                        )
                      : prev.settings.protectedStorageTags;
                  return {
                    ...prev,
                    ...(prunedLegacyProtected !== prev.settings.protectedStorageTags
                      ? {
                          settings: {
                            ...prev.settings,
                            protectedStorageTags: prunedLegacyProtected,
                          },
                        }
                      : {}),
                    [key]: {
                      ...prev[key],
                      filter: {
                        ...prev[key].filter,
                        customTags: nextCustomTags,
                      },
                      updatedAt: Date.now(),
                      lastChangeNote: summary,
                    },
                  };
                },
                summary,
                category
              );
            }}
          />
        )}

        {subTab === 'costumes' && (
          <CostumesPanel
            category={category}
            statuses={activeCategoryState.costumeStatuses}
            customCostumes={activeCategoryState.customCostumes}
            readOnly={effectiveListReadOnly}
            onUpdateStatus={updateCostumeStatus}
            onAddCustomCostume={addCustomCostume}
            onDeleteCustomCostume={deleteCustomCostume}
          />
        )}
        </Suspense>
      </main>

      {/* Live Toast */}
      {toast && (
        <div className="fixed top-16 inset-x-4 z-50 flex justify-center pointer-events-none">
          <div className="px-4 py-2 rounded-full team-btn text-xs font-bold shadow-xl">
            {toast}
          </div>
        </div>
      )}

      {/* Pokémon HOME-style Full-Screen Quick Menu Overlay */}
      {radialMenuOpen && (
        <div
          className="fixed inset-0 z-50 bg-black/82 backdrop-blur-md overflow-y-auto flex flex-col items-center px-5 pt-[max(env(safe-area-inset-top),20px)] pb-[max(env(safe-area-inset-bottom),24px)]"
          onClick={() => setRadialMenuOpen(false)}
        >
          <div
            className="my-auto w-full max-w-sm space-y-4 py-2"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex flex-col items-center gap-1">
              <div className="text-[10px] font-extrabold uppercase tracking-widest text-zinc-400">
                {ui.quickMenu}
              </div>
              <TrainerAvatar
                username={state.activeProfile.username}
                avatarId={state.activeProfile.avatarId}
                team={state.activeProfile.team}
                size="md"
              />
              <div className="text-center">
                <div className="text-sm font-black text-white">
                  @{state.activeProfile.username}
                </div>
                <div className="text-[11px] font-bold text-zinc-400">
                  {t(
                    `${totalFriendsCount} amigo${totalFriendsCount === 1 ? '' : 's'}`,
                    `${totalFriendsCount} friend${totalFriendsCount === 1 ? '' : 's'}`
                  )}
                  {incomingRequests.length > 0
                    ? t(
                        ` · ${incomingRequests.length} solicitud${incomingRequests.length === 1 ? '' : 'es'}`,
                        ` · ${incomingRequests.length} request${incomingRequests.length === 1 ? '' : 's'}`
                      )
                    : ''}
                </div>
              </div>
            </div>

            {/* Clean Secondary App Actions (decluttered from top bar) */}
            <div className="grid grid-cols-4 gap-2">
              {[
                {
                  label: ui.friends,
                  icon: Users,
                  badge: incomingRequests.length,
                  onClick: () => setRoomMenuOpen(true),
                },
                {
                  label: ui.share,
                  icon: Share2,
                  badge: 0,
                  onClick: () => setShareAppModalOpen(true),
                },
                {
                  label: ui.info,
                  icon: Info,
                  badge: 0,
                  onClick: () => setAppInfoOpen(true),
                },
                {
                  label: ui.activity,
                  icon: BellRing,
                  badge: unreadRemoteCount,
                  onClick: () => {
                    setUnreadRemoteCount(0);
                    setModalTab('history');
                    setModalOpen(true);
                  },
                },
              ].map((act) => {
                const ActIcon = act.icon;
                return (
                  <button
                    key={act.label}
                    type="button"
                    onClick={() => {
                      act.onClick();
                      setRadialMenuOpen(false);
                    }}
                    className="relative py-2 px-1 rounded-2xl quick-menu-btn border flex flex-col items-center gap-1 active:scale-95 transition"
                  >
                    <ActIcon className="w-4 h-4" />
                    <span className="text-[10px] font-bold">{act.label}</span>
                    {act.badge > 0 && (
                      <span className="absolute -top-1 -right-1 px-1.5 py-0.2 rounded-full bg-rose-500 text-white text-[9px] font-black">
                        {act.badge}
                      </span>
                    )}
                  </button>
                );
              })}
            </div>

            <div className="grid grid-cols-4 gap-x-2 gap-y-3">
              {[
                { label: ui.home, icon: Home, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('home') },
                { label: t('Pokédex', 'Pokédex', '図鑑'), icon: Grid, bg: 'bg-sky-100 text-sky-700', onClick: () => setSubTab('pokedex') },
                { label: t('MegaDex', 'MegaDex', 'メガ図鑑'), icon: Flame, bg: 'bg-fuchsia-100 text-fuchsia-700', onClick: () => setSubTab('megaDex') },
                { label: t('GigaDex', 'GigaDex', 'キョダイ'), icon: Sparkles, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('gigaDex') },
                { label: t('Shundos ★', 'Shundos ★', '色100% ★'), icon: Sparkles, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('shundos') },
                { label: t('Nundos 0%', 'Nundos 0%', '個体値0%'), icon: Award, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('nundos') },
                { label: t('Vivillon', 'Vivillon', 'ビビヨン'), icon: Bug, bg: 'bg-emerald-100 text-emerald-700', onClick: () => setSubTab('vivillon') },
                { label: t('Disfraces', 'Costumes'), icon: Shirt, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('costumes') },
                { label: t('Unown', 'Unown', 'アンノーン'), icon: HelpCircle, bg: 'bg-violet-100 text-violet-700', onClick: () => setSubTab('unown') },
                { label: t('Intercambios', 'Trades'), icon: ArrowLeftRight, bg: 'bg-sky-100 text-sky-700', onClick: () => setSubTab('tradeMatch') },
                { label: t('Eventos', 'Events'), icon: Calendar, bg: 'bg-violet-100 text-violet-700', onClick: () => setSubTab('events') },
                { label: t('Inventario', 'Bag Clean'), icon: Sparkles, bg: 'bg-emerald-100 text-emerald-700', onClick: () => setSubTab('bagCleaner') },
                { label: t('Competición', 'Compete'), icon: Flame, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('competition') },
                { label: t('IV', 'IV', '個体値'), icon: Gauge, bg: 'bg-blue-100 text-blue-700', onClick: () => setSubTab('iv') },
                { label: 'XXL', icon: Trophy, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('xxl') },
                {
                  label: state.settings.themeMode === 'light' ? strings.theme.darkLabel : strings.theme.lightLabel,
                  icon: state.settings.themeMode === 'light' ? Moon : Sun,
                  bg: 'bg-amber-100 text-amber-700',
                  onClick: () => {
                    const nextMode = state.settings.themeMode === 'light' ? 'dark' : 'light';
                    setState((prev) => ({
                      ...prev,
                      settings: { ...prev.settings, themeMode: nextMode },
                    }));
                    showToast(
                      nextMode === 'light'
                        ? t('Tema Honor activado', 'Premier theme enabled')
                        : t('Tema Lujo activado', 'Luxury theme enabled')
                    );
                  },
                },
                {
                  label: ui.settings,
                  icon: Settings,
                  bg: 'bg-zinc-200 text-zinc-900',
                  onClick: () => {
                    setModalTab('account');
                    setModalOpen(true);
                  },
                },
              ].map((item) => {
                const Icon = item.icon;
                return (
                  <button
                    key={item.label}
                    type="button"
                    onClick={() => {
                      item.onClick();
                      setRadialMenuOpen(false);
                    }}
                    className="flex flex-col items-center gap-1 transition active:scale-95"
                  >
                    <div
                      className={`w-11 h-11 rounded-full flex items-center justify-center shadow-sm border border-white/25 ${item.bg}`}
                    >
                      <Icon className="w-4 h-4" />
                    </div>
                    <span className="text-[11px] font-bold text-white">{item.label}</span>
                  </button>
                );
              })}
            </div>

            <div className="flex justify-center pt-2 safe-bottom">
              <button
                type="button"
                aria-label={t('Cerrar menú', 'Close menu')}
                onClick={() => setRadialMenuOpen(false)}
                className="w-13 h-13 rounded-full bg-emerald-600 text-white shadow-lg flex items-center justify-center active:scale-95 transition"
              >
                <X className="w-6 h-6" />
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Interactive Unknown Code Tokens Resolver Modal */}
      {pendingUnknownReview && (
        <Suspense fallback={null}>
          <UnknownCodeResolverModal
            open={true}
            contextLabel={
              pendingUnknownReview.targetCategory === 'hundo'
                ? t('Lista de Cienes (100%)', 'Hundos (100%) List')
                : t('Lista de Shinies', 'Shinies List')
            }
            isNewImport={pendingUnknownReview.isNewImport}
            items={pendingUnknownReview.items}
            onCancel={() => setPendingUnknownReview(null)}
            onApply={(resolutions) => {
              const { config: resolvedConfig, summary } = applyUnknownTokenResolutions(
                pendingUnknownReview.baseConfig,
                pendingUnknownReview.items,
                resolutions
              );
              const targetCat = pendingUnknownReview.targetCategory;
              const isNew = pendingUnknownReview.isNewImport;
              const changeLabel = isNew
                ? t(
                    `Código importado (${resolvedConfig.dexEntries.length} Pokémon) · ${summary}`,
                    `Code imported (${resolvedConfig.dexEntries.length} Pokémon) · ${summary}`
                  )
                : summary;
              pushUpdate(
                (prev) => {
                  const key = targetCat === 'hundo' ? 'myHundo' : 'myShiny';
                  return {
                    ...prev,
                    [key]: syncFilterChangeToCategoryState(prev[key], resolvedConfig, changeLabel),
                  };
                },
                changeLabel,
                targetCat
              );
              setCategory(targetCat);
              setSelectedOwnerId('me');
              setPendingUnknownReview(null);
              showToast(changeLabel);
            }}
          />
        </Suspense>
      )}

      {/* Rich Visual Update & What's New Modal */}
      {availableUpdate && dismissedUpdateVersion !== availableUpdate.versionName && (
        <Suspense fallback={null}>
          <UpdateChangelogModal
            open={true}
            currentVersion={appVersion}
            remoteUpdate={availableUpdate}
            isDownloading={Boolean(updateProgress)}
            downloadProgress={updateProgress}
            onDownloadAndInstall={() => void handleInstallUpdate(availableUpdate.apkUrl)}
            onClose={() => setDismissedUpdateVersion(availableUpdate.versionName)}
          />
        </Suspense>
      )}

      {/* SINGLE UNIFIED BOTTOM STACK (CodeBar + Playus Floating Pill Nav + HOME Menu Btn)
          Never overlaps on 3-button Android nav bars OR gesture bars! */}
      <div className="fixed bottom-0 inset-x-0 z-30 pointer-events-none safe-bottom">
        <div className="flex flex-col items-center gap-2 pt-1 pb-1.5">
          {!isToolTab && (
            <div className="w-full pointer-events-auto">
              <CodeBarAndModal
                code={generatedCode}
                pokemonCount={activeCategoryState.filter.dexEntries.length}
                readOnly={isReadOnly}
                ownerName={displayedOwnerName}
                categoryLabel={categoryLabel}
                openImportTrigger={importModalTrigger}
                onImportCode={(nextConfig, warnings, unknownItems) => {
                  if (unknownItems.length > 0) {
                    setPendingUnknownReview({
                      targetCategory: category,
                      baseConfig: nextConfig,
                      items: unknownItems,
                      isNewImport: true,
                    });
                    return;
                  }
                  updateActiveFilter(
                    nextConfig,
                    t(
                      `Importado filtro (${nextConfig.dexEntries.length} Pokémon)`,
                      `Imported filter (${nextConfig.dexEntries.length} Pokémon)`
                    )
                  );
                  showToast(
                    warnings.length > 0
                      ? t(
                          `Importado (${nextConfig.dexEntries.length} Pokémon) · ${warnings[0]}`,
                          `Imported (${nextConfig.dexEntries.length} Pokémon) · ${warnings[0]}`
                        )
                      : t(
                          `Código importado (${nextConfig.dexEntries.length} Pokémon)`,
                          `Code imported (${nextConfig.dexEntries.length} Pokémon)`
                        )
                  );
                }}
                onToast={showToast}
              />
            </div>
          )}

          {/* Symmetrical 5-Icon Bottom Floating Bar:
              Fixed center House icon (no text) flanked by up to 2 customizable icons on each side (default: IV | 🏠 | XXL) */}
          <nav
            aria-label={t('Navegación principal', 'Main navigation')}
            className="pointer-events-auto flex items-center gap-2 px-3 w-full max-w-md justify-center"
          >
            {(() => {
              const SHORTCUT_META: Record<BuiltinSubTab, { label: string; icon: typeof Home }> = {
                home: { label: getSectionTitle('home', appLang), icon: Home },
                dexHub: { label: getSectionTitle('dexHub', appLang), icon: Grid },
                collectionsHub: { label: getSectionTitle('collectionsHub', appLang), icon: Sparkles },
                evalHub: { label: getSectionTitle('evalHub', appLang), icon: Gauge },
                eventsHub: { label: getSectionTitle('eventsHub', appLang), icon: Flame },
                friendsHub: { label: getSectionTitle('friendsHub', appLang), icon: Users },
                pokedex: { label: getSectionTitle('pokedex', appLang), icon: Grid },
                megaDex: { label: getSectionTitle('megaDex', appLang), icon: Flame },
                gigaDex: { label: getSectionTitle('gigaDex', appLang), icon: Sparkles },
                vivillon: { label: getSectionTitle('vivillon', appLang), icon: Bug },
                unown: { label: getSectionTitle('unown', appLang), icon: HelpCircle },
                forms: { label: getSectionTitle('forms', appLang), icon: Layers },
                costumes: { label: getSectionTitle('costumes', appLang), icon: Shirt },
                competition: { label: getSectionTitle('competition', appLang), icon: Flame },
                tradeMatch: { label: getSectionTitle('tradeMatch', appLang), icon: ArrowLeftRight },
                pvp: { label: getSectionTitle('pvp', appLang), icon: Swords },
                boxValue: { label: getSectionTitle('boxValue', appLang), icon: Package },
                events: { label: getSectionTitle('events', appLang), icon: Calendar },
                radar: { label: getSectionTitle('radar', appLang), icon: Radar },
                bagCleaner: { label: getSectionTitle('bagCleaner', appLang), icon: Sparkles },
                raids: { label: getSectionTitle('raids', appLang), icon: ShieldAlert },
                iv: { label: getSectionTitle('iv', appLang), icon: Gauge },
                xxl: { label: getSectionTitle('xxl', appLang), icon: Trophy },
                tags: { label: getSectionTitle('tags', appLang), icon: SlidersHorizontal },
                shundos: { label: getSectionTitle('shundos', appLang), icon: Sparkles },
                nundos: { label: getSectionTitle('nundos', appLang), icon: Award },
                friendshipXp: { label: getSectionTitle('friendshipXp', appLang), icon: Sparkles },
                postcardVivillon: { label: getSectionTitle('postcardVivillon', appLang), icon: MapPin },
                vivillonFinder: { label: getSectionTitle('vivillonFinder', appLang), icon: Bug },
                discoverTrainers: { label: getSectionTitle('discoverTrainers', appLang), icon: Compass },
                devHub: { label: getSectionTitle('devHub', appLang), icon: Shield },
                devOverview: { label: getSectionTitle('devOverview', appLang), icon: Activity },
                devFeedback: { label: getSectionTitle('devFeedback', appLang), icon: Inbox },
                devAccounts: { label: getSectionTitle('devAccounts', appLang), icon: Users },
                devTelemetry: { label: getSectionTitle('devTelemetry', appLang), icon: ScanLine },
                devBugs: { label: getSectionTitle('devBugs', appLang), icon: Bug },
                devCredits: { label: getSectionTitle('devCredits', appLang), icon: Flag },
                devLogs: { label: getSectionTitle('devLogs', appLang), icon: Terminal },
              };

              // Distribute up to 4 shortcuts evenly: indices 0 & 2 on the LEFT, indices 1 & 3 on the RIGHT
              // Default ['iv', 'xxl'] -> Left: [IV], Center: [🏠], Right: [XXL]
              const leftSlots: SubTab[] = [];
              const rightSlots: SubTab[] = [];
              pinnedShortcuts.forEach((k, idx) => {
                if (idx % 2 === 0) leftSlots.push(k);
                else rightSlots.push(k);
              });

              const renderSideIconBtn = (slotKey: SubTab) => {
                const customPage = findCustomPageBySubTab(slotKey);
                const meta = customPage
                  ? { label: customPage.title, icon: resolveStudioIcon(customPage.icon, Sparkles) }
                  : SHORTCUT_META[slotKey as BuiltinSubTab];
                if (!meta) return null;
                const Icon = meta.icon;
                const isActive = subTab === slotKey;
                return (
                  <button
                    key={`nav-${slotKey}`}
                    type="button"
                    aria-label={meta.label}
                    title={meta.label}
                    onClick={() => setSubTab(slotKey)}
                    className={`flex-1 h-9 rounded-full flex items-center justify-center transition active:scale-95 ${
                      isActive
                        ? 'segmented-active shadow-sm'
                        : 'text-zinc-700 hover:text-zinc-900'
                    }`}
                  >
                    <Icon className="w-[18px] h-[18px]" />
                  </button>
                );
              };

              return (
                <div className="flex-1 flex items-center gap-1 p-1 rounded-full bg-zinc-200 border luxury-accent-border shadow-lg">
                  <div className="flex-1 flex items-center gap-1 justify-evenly">
                    {leftSlots.map(renderSideIconBtn)}
                  </div>

                  {/* Fixed Center Home House Icon (cannot be moved or removed) */}
                  <button
                    type="button"
                    aria-label={ui.home}
                    title={ui.home}
                    onClick={() => setSubTab('home')}
                    className={`w-11 h-9 rounded-full flex items-center justify-center shrink-0 transition active:scale-95 ${
                      isHome
                        ? 'segmented-active shadow-sm'
                        : 'bg-white/80 text-zinc-900 border border-zinc-300/60'
                    }`}
                  >
                    <Home className="w-[19px] h-[19px]" />
                  </button>

                  <div className="flex-1 flex items-center gap-1 justify-evenly">
                    {rightSlots.map(renderSideIconBtn)}
                  </div>
                </div>
              );
            })()}

            <button
              type="button"
              aria-label={t('Abrir menú rápido', 'Open quick menu')}
              onClick={() => setRadialMenuOpen(true)}
              className="w-12 h-12 rounded-full team-btn shadow-lg flex items-center justify-center shrink-0 active:scale-95 transition border-2 border-white"
            >
              <Menu className="w-5 h-5" />
            </button>
          </nav>
        </div>
      </div>

      {/* Contextual Versioned Tutorial & Delta Notice Modal */}
      {activeTutorial && (
        <Suspense fallback={null}>
          <TutorialOverlayModal
            active={activeTutorial}
            onComplete={() =>
              setState((prev) => ({
                ...prev,
                tutorialProgress: markTutorialCompleted(
                  prev.tutorialProgress,
                  activeTutorial.tutorial
                ),
              }))
            }
            onOpenProfile={() => setProfileModalOpen(true)}
          />
        </Suspense>
      )}

      {/* App Info, Legal & Privacy Modal */}
      {appInfoOpen && (
        <Suspense fallback={null}>
          <AppInfoModal
            open={appInfoOpen}
            appVersion={appVersion}
            featureFlags={state.settings.featureFlags}
            customBackendUrl={state.settings.customBackendUrl}
            currentUsername={state.activeProfile.username}
            alreadyFriendWithDev={
              serverFriends.some((f) => f.normalizedUsername === 'blitzex') ||
              remoteList.some(([, s]) => s.profile.username.trim().toLowerCase() === 'blitzex')
            }
            requestSentToDev={outgoingRequests.some((r) => r.normalizedUsername === 'blitzex')}
            onSendFriendRequest={async (query) => {
              const res = await addFriendByQuery({
                session: accountSession,
                username: state.activeProfile!.username,
                profileId: state.activeProfile!.id,
                query,
                serverUrl: state.settings.customBackendUrl,
              });
              if (res.ok) {
                await refreshServerFriends(false);
              }
              return { ok: res.ok, message: res.message };
            }}
            onToast={showToast}
            onOpenBugReport={() => setBugReportOpen(true)}
            onClose={() => setAppInfoOpen(false)}
          />
        </Suspense>
      )}

      {/* In-App Encrypted Bug Report Modal */}
      {bugReportOpen && (
        <Suspense fallback={null}>
          <BugReportModal
            open={bugReportOpen}
            reporterName={state.activeProfile.username}
            currentScreen={getSectionTitle(subTab, appLang)}
            appVersion={appVersion}
            backendMode={state.settings.backendMode}
            customBackendUrl={state.settings.customBackendUrl}
            onClose={() => setBugReportOpen(false)}
            onToast={showToast}
          />
        </Suspense>
      )}

      {/* Room Sync, Account, Backup & History Modal (lazy mounted only when opened) */}
      {modalOpen && (
        <Suspense fallback={null}>
          <SyncAndAccountModal
            open={modalOpen}
            initialTab={modalTab}
            profile={state.activeProfile}
            connectionMessage={connectionMessage}
            settings={state.settings}
        activityLog={state.activityLog}
        backupJsonString={backupJsonString}
        currentBackupPayload={buildBackupPayload(state)}
        accountSession={accountSession}
        onOpenPasswordSetup={() => {
          setPasswordPromptDismissed(false);
          setPasswordSetupOpen(true);
        }}
        onSyncCloudVaultNow={async () => {
          const res = await syncEncryptedVaultNow(
            buildBackupPayload(state),
            state.settings.customBackendUrl
          );
          if (res.ok && res.syncedAt) {
            setAccountSession((prev) =>
              prev ? { ...prev, lastVaultSyncAt: res.syncedAt! } : prev
            );
            showToast(t('Copia privada cifrada guardada en la nube.', 'Encrypted private backup saved to the cloud.'));
          } else {
            showToast(t('No se pudo subir ahora; tu copia local sigue a salvo.', 'Could not upload right now; your local copy is safe.'));
          }
        }}
        onAccountSessionUpdated={(next) => setAccountSession(next)}
        appVersion={appVersion}
        availableUpdate={availableUpdate}
        checkingUpdate={checkingUpdate}
        updateProgress={updateProgress}
        updateStatusMsg={updateStatusMsg}
        onCheckUpdate={(src) => void handleCheckUpdate(src, false)}
        onInstallUpdate={(url) => void handleInstallUpdate(url)}
        onClose={() => setModalOpen(false)}
        onForceSyncNow={() => {
          void refreshServerFriends(true);
          showToast(t('Sincronizando tus listas y amigos...', 'Syncing your lists and friends...'));
        }}
        onUpdateSettings={(next) => {
          setState((prev) => ({ ...prev, settings: next }));
        }}
        onRestoreBackup={handleRestoreBackup}
        onResetTutorials={() =>
          setState((prev) => ({
            ...prev,
            tutorialProgress: {},
          }))
        }
        onOpenAppInfo={() => {
          setModalOpen(false);
          setAppInfoOpen(true);
        }}
        onResetCurrentLists={() => {
          pushUpdate(
            (prev) => ({
              ...prev,
              myHundo: createEmptyHundoState(),
              myShiny: createEmptyShinyState(),
            }),
            t('Listas reiniciadas a vacío (0 Pokémon)', 'Lists reset to empty (0 Pokémon)'),
            'sync'
          );
          showToast(t('Listas vaciadas (0 Pokémon)', 'Lists cleared (0 Pokémon)'));
        }}
        onLogout={() => {
          setModalOpen(false);
          setSelectedOwnerId('me');
          setAccountSession(null);
          void logoutAccountSession(state.settings.customBackendUrl);
          setState((prev) => ({ ...prev, activeProfile: null }));
        }}
        onAccountDeleted={() => {
          const deletedId = state.activeProfile?.id;
          setModalOpen(false);
          setSelectedOwnerId('me');
          setAccountSession(null);
          setState((prev) => ({
            ...prev,
            activeProfile: null,
            savedProfiles: deletedId
              ? prev.savedProfiles.filter((p) => p.id !== deletedId)
              : prev.savedProfiles,
            myHundo: createEmptyHundoState(),
            myShiny: createEmptyShinyState(),
            friendshipEntries: [],
            eventPlans: {},
          }));
          showToast(
            t(
              'Cuenta y todos tus datos eliminados permanentemente.',
              'Account and all your data permanently deleted.',
              'アカウントと全データを完全削除しました。'
            )
          );
        }}
        onToast={showToast}
      />
        </Suspense>
      )}

      {/* Share TradeSync PG Modal (Android APK / iPhone Safari PWA / Both + optional Friend Code) */}
      {shareAppModalOpen && (
        <Suspense fallback={null}>
          <ShareAppModal
            open={shareAppModalOpen}
            myFriendCode={myFriendCode}
            myUsername={state.activeProfile?.username}
            onToast={showToast}
            onClose={() => setShareAppModalOpen(false)}
          />
        </Suspense>
      )}

      {/* Existing-user Password Setup Modal (links legacy local profile to private encrypted cloud account) */}
      {passwordSetupOpen && state.activeProfile && (
        <Suspense fallback={null}>
          <AccountPasswordSetupModal
            open={passwordSetupOpen}
            profile={state.activeProfile}
            currentBackup={buildBackupPayload(state)}
            serverUrl={state.settings.customBackendUrl}
            onSuccess={(session, restoredBackup) => {
              setAccountSession(session);
              setPasswordSetupOpen(false);
              setPasswordPromptDismissed(true);
              if (restoredBackup) {
                handleRestoreBackup(restoredBackup, session);
              } else {
                showToast(
                  t(
                    `Cuenta @${session.username} protegida y cifrada en la nube.`,
                    `Account @${session.username} secured and encrypted in the cloud.`
                  )
                );
              }
            }}
            onDismissForNow={() => {
              setPasswordSetupOpen(false);
              setPasswordPromptDismissed(true);
            }}
          />
        </Suspense>
      )}
    </div>
  );
}
