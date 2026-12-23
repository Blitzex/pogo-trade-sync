import { lazy, Suspense, useCallback, useEffect, useMemo, useRef, useState } from 'react';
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
  ChevronDown,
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
} from 'lucide-react';
import { APP_INFO } from './config/appInfo';
import { IosInstallBanner } from './components/IosInstallBanner';
import { ShareAppModal } from './components/ShareAppModal';
import { TrainerAvatar } from './components/TrainerAvatar';
import { ES_STRINGS, getUiCopy, setAppLanguage } from './i18n/es';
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
import type { ConnectionState } from './sync/syncEngine';
import {
  parsePogoFilter,
  serializePogoFilter,
  type FilterCategory,
  type FilterConfig,
} from './engine/pogoFilterEngine';
import {
  applyUnknownTokenResolutions,
  detectUnknownTokensFromParsed,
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
import { LoginScreen, type InitialListChoice } from './components/LoginScreen';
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
  pushMyFriendSnapshot,
  removeServerFriend,
  type IncomingFriendRequest,
  type OutgoingFriendRequest,
  type ServerFriendRecord,
} from './services/friendsSyncService';
import { PokedexGrid } from './components/PokedexGrid';
import { VivillonPanel } from './components/VivillonPanel';
import { TagsAndFiltersPanel } from './components/TagsAndFiltersPanel';
import { UnownPanel } from './components/UnownPanel';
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
const VivillonFinderPanel = lazy(() =>
  import('./features/vivillonFinder/VivillonFinderPanel').then((m) => ({
    default: m.VivillonFinderPanel,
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
import { CustomMenuPanel } from './components/CustomMenuPanel';
import { normalizeRoomCode } from './sync/roomCrypto';
import { getFriendPresenceInfo } from './sync/presenceHelper';

type BuiltinSubTab =
  | 'home'
  | 'dexHub'
  | 'evalHub'
  | 'eventsHub'
  | 'pokedex'
  | 'vivillon'
  | 'unown'
  | 'forms'
  | 'costumes'
  | 'competition'
  | 'tradeMatch'
  | 'pvp'
  | 'boxValue'
  | 'events'
  | 'bagCleaner'
  | 'raids'
  | 'iv'
  | 'xxl'
  | 'tags'
  | 'shundos'
  | 'nundos'
  | 'vivillonFinder'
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
  dexHub: 'Pokédex y Código',
  evalHub: 'Valoración, PvP y XXL',
  eventsHub: 'Eventos y Competición',
  pokedex: 'Pokédex',
  vivillon: 'Vivillon',
  unown: 'Unown',
  forms: 'Formas',
  costumes: 'Disfraces',
  competition: 'Competición 8h',
  tradeMatch: 'Intercambios',
  pvp: 'Evaluador PvP',
  boxValue: 'Calculadora de Cajas',
  events: 'Planificador de Eventos',
  bagCleaner: 'Limpiar Inventario',
  raids: 'Chuleta de Raids',
  tags: 'Filtros',
  iv: 'Evaluador IV',
  xxl: 'Exhibiciones XXL',
  shundos: 'Shundos (100% ★)',
  nundos: 'Nundos (0%)',
  vivillonFinder: 'Buscador Vivillon',
  devHub: 'Desarrollador',
  devOverview: 'Resumen y Catálogo',
  devFeedback: 'Buzón de comentarios',
  devAccounts: 'Cuentas',
  devTelemetry: 'Escáner OCR',
  devBugs: 'Reportes de Bugs',
  devCredits: 'Perfil y Créditos',
  devLogs: 'Logs locales',
};

function getSectionTitle(tab: SubTab): string {
  if (tab.startsWith('custom:')) {
    return findCustomPageBySubTab(tab)?.title ?? 'Menú personalizado';
  }
  return SECTION_TITLES[tab as BuiltinSubTab] ?? APP_INFO.appName;
}

const PARENT_HUB: Partial<Record<BuiltinSubTab, BuiltinSubTab>> = {
  pokedex: 'dexHub',
  vivillon: 'dexHub',
  unown: 'dexHub',
  forms: 'dexHub',
  costumes: 'dexHub',
  tags: 'dexHub',
  bagCleaner: 'dexHub',
  shundos: 'dexHub',
  nundos: 'dexHub',
  iv: 'evalHub',
  pvp: 'evalHub',
  xxl: 'evalHub',
  raids: 'evalHub',
  events: 'eventsHub',
  competition: 'eventsHub',
  vivillonFinder: 'home',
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
  evalHub: 'eval_hub',
  eventsHub: 'events_hub',
  pokedex: 'pokedex',
  forms: 'forms',
  vivillon: 'vivillon',
  unown: 'unown',
  costumes: 'costumes',
  shundos: 'shundos',
  nundos: 'nundos',
  bagCleaner: 'bag_cleaner',
  tags: 'tags',
  tradeMatch: 'trades',
  vivillonFinder: 'vivillon_finder',
  events: 'events',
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
  const [modalTab, setModalTab] = useState<'sync' | 'account' | 'history'>('sync');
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
      // Close any inner dialog/sheet (e.g. Disfraces/Formas modal or Pegar código modal)
      const openDialog = document.querySelector('[role="dialog"]');
      if (openDialog) {
        const closeBtn = openDialog.querySelector(
          'button[aria-label*="Cerrar"], button[aria-label*="cerrar"]'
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
      setState(loaded);
      setHydrated(true);
    });
    void getCurrentAppVersion().then((v) => {
      if (active) setAppVersion(v);
    });
    return () => {
      active = false;
    };
  }, []);

  const handleCheckUpdate = useCallback(
    async (sourceUrl: string, silent = false) => {
      if (!sourceUrl.trim()) return;
      setCheckingUpdate(true);
      if (!silent) setUpdateStatusMsg('Buscando nueva versión...');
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
        setUpdateStatusMsg(`Disponible versión ${res.latest.versionName}`);
        if (notifiedUpdateVersionRef.current !== res.latest.versionName) {
          notifiedUpdateVersionRef.current = res.latest.versionName;
          showToast(`🚀 Nueva actualización disponible: v${res.latest.versionName}`);
          if (stateRef.current.settings.notificationsEnabled) {
            void sendUpdateNotification(
              `Actualización ${APP_INFO.appName} v${res.latest.versionName}`,
              'Abre la app y pulsa Actualizar para instalarla en 1 toque.'
            );
          }
        } else if (!silent) {
          showToast(`Nueva actualización disponible: v${res.latest.versionName}`);
        }
      } else {
        setAvailableUpdate(null);
        if (!silent) {
          setUpdateStatusMsg(`Ya tienes la última versión (v${res.current.versionName})`);
          showToast('Ya tienes la última versión instalada');
        }
      }
    },
    [showToast]
  );

  const handleInstallUpdate = useCallback(
    async (apkUrl: string) => {
      setUpdateProgress({ percent: 0, downloadedBytes: 0, totalBytes: 0 });
      setUpdateStatusMsg('Descargando APK...');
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
      } else if (msg.type === 'studio:language' && (msg.language === 'es' || msg.language === 'en')) {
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
    const localLatestAt = Math.max(
      current.myHundo.updatedAt || 0,
      current.myShiny.updatedAt || 0,
      current.competition?.updatedAt || 0,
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
        else if (sec === 'vivillon') setSubTab('vivillonFinder');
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
      offers: s.myOffers ?? [],
      competition: s.competition,
      updatedAt: Math.max(
        s.myHundo.updatedAt,
        s.myShiny.updatedAt,
        s.competition?.updatedAt ?? 0
      ),
      lastOnlineAt: Date.now(),
      version: s.version,
      sharedUpdateSource: s.settings.updateSourceUrl?.trim() || undefined,
    };
  }, []);

  // Direct Friends Live Sync (100% server-backed via /api/v1/friends/*, zero legacy rooms!)
  const refreshServerFriends = useCallback(
    async (pushOwnToo = false) => {
      const curr = stateRef.current;
      if (!curr.activeProfile) return;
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
      if (!res) {
        setConnectionState('offline');
        setConnectionMessage('Modo local');
        return;
      }

      setConnectionState('live');
      setConnectionMessage('Sincronizado en vivo');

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
            const msg = `${req.username} te ha enviado una solicitud de amistad`;
            void sendUpdateNotification('TradeSync PG — Solicitud de amistad', msg, `req-${req.normalizedUsername}`);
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
      setState((prev) => {
        setUndoStack((stack) =>
          [{ hundo: prev.myHundo, shiny: prev.myShiny }, ...stack].slice(0, 15)
        );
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
        const finalState: PersistedAppState = {
          ...updated,
          version: nextVersion,
          activityLog: [entry, ...updated.activityLog].slice(0, 60),
        };

        // Debounce outbound friend snapshot upload (2.5s) so rapid multi-taps send 1 clean snapshot
        if (finalState.activeProfile) {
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
        return finalState;
      });
    },
    [accountSession, buildMySnapshot]
  );

  const handleUndo = () => {
    if (undoStack.length === 0) return;
    const [last, ...rest] = undoStack;
    setUndoStack(rest);
    setState((prev) => {
      const next: PersistedAppState = {
        ...prev,
        myHundo: { ...last.hundo, updatedAt: Date.now() },
        myShiny: { ...last.shiny, updatedAt: Date.now() },
        version: prev.version + 1,
      };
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
      return next;
    });
    showToast('Último cambio deshecho');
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
        version: nextVersion,
      };
    });
    if (profile.profileSetupCompleted === false) {
      setProfileSetupMode('register');
      setProfileModalOpen(true);
    } else {
      showToast(`¡Bienvenido, ${profile.username}!`);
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
        myOffers: payload.offers ?? prev.myOffers ?? [],
        luckyTrades: payload.luckyTrades ?? prev.luckyTrades ?? [],
        showcaseCandidates: payload.showcaseCandidates ?? prev.showcaseCandidates ?? [],
        savedRooms: payload.savedRooms ?? prev.savedRooms,
        directFriends: payload.directFriends ?? prev.directFriends ?? [],
        eventPlans: payload.eventPlans ?? prev.eventPlans ?? {},
        playedEvents: payload.playedEvents ?? prev.playedEvents ?? [],
        customEvents: payload.customEvents ?? prev.customEvents ?? [],
        bagCleanerPresets: payload.bagCleanerPresets ?? prev.bagCleanerPresets ?? [],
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
    showToast(customToast ?? `Cuenta de ${payload.profile.username} restaurada correctamente`);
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
    if (state.settings.profileSetupPromptedV353) return;
    if (state.activeProfile.profileSetupCompleted === false) {
      setProfileSetupMode('register');
      setProfileModalOpen(true);
      return;
    }
    if (isTrainerProfileIncomplete(state.activeProfile)) {
      setProfileSetupMode('complete_existing');
      setProfileModalOpen(true);
    }
  }, [
    hydrated,
    state.activeProfile,
    state.settings.profileSetupPromptedV353,
    profileModalOpen,
    passwordSetupOpen,
  ]);

  const generatedCode = useMemo(
    () =>
      serializePogoFilter(effectiveCodeFilter, {
        appendProtectedTags:
          isReadOnly && state.settings.autoAppendProtectedTags
            ? state.settings.protectedStorageTags
            : undefined,
        language: appLang,
      }),
    [
      effectiveCodeFilter,
      isReadOnly,
      state.settings.autoAppendProtectedTags,
      state.settings.protectedStorageTags,
      appLang,
    ]
  );

  // Sync quick data (search code, bag cleaner code, Top 5 XXL map, telemetry opt-out) to native Android overlay
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;
    const cleanerCode = buildBagCleanerQuery(
      {
        ...DEFAULT_BAG_CLEANER_OPTIONS,
        customProtectedTags: state.settings.protectedStorageTags,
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
    });
  }, [
    hydrated,
    state.activeProfile,
    generatedCode,
    state.settings.protectedStorageTags,
    state.settings.telemetryOptOut,
    state.showcaseCandidates,
  ]);

  const backupJsonString = useMemo(
    () => JSON.stringify(buildBackupPayload(state), null, 2),
    [state]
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

  if (!hydrated) {
    return (
      <div className="min-h-screen bg-[#0b1020] flex items-center justify-center text-slate-400 text-sm">
        Cargando {APP_INFO.appName}...
      </div>
    );
  }

  if (!state.activeProfile) {
    return (
      <LoginScreen
        savedProfiles={state.savedProfiles}
        onLogin={handleLogin}
        onRestoreBackup={handleRestoreBackup}
      />
    );
  }

  const updateActiveFilter = (nextFilter: FilterConfig, changeSummary: string) => {
    if (isReadOnly) return;
    pushUpdate(
      (prev) => {
        const key = category === 'hundo' ? 'myHundo' : 'myShiny';
        return {
          ...prev,
          [key]: syncFilterChangeToCategoryState(prev[key], nextFilter, changeSummary),
        };
      },
      changeSummary,
      category
    );
  };

  const updateCostumeStatus = (costumeId: string, status: CostumeStatus, label: string) => {
    if (isReadOnly) return;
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
    if (isReadOnly) return;
    pushUpdate(
      (prev) => {
        const key = category === 'hundo' ? 'myHundo' : 'myShiny';
        return {
          ...prev,
          [key]: {
            ...prev[key],
            customCostumes: [item, ...prev[key].customCostumes],
            costumeStatuses: {
              ...prev[key].costumeStatuses,
              [item.id]: 'wanted',
            },
            updatedAt: Date.now(),
            lastChangeNote: `Nuevo disfraz: ${item.pokemonName} (${item.costumeName})`,
          },
        };
      },
      `Añadido disfraz ${item.pokemonName} (${item.costumeName})`,
      'costume'
    );
  };

  const deleteCustomCostume = (costumeId: string) => {
    if (isReadOnly) return;
    pushUpdate(
      (prev) => {
        const key = category === 'hundo' ? 'myHundo' : 'myShiny';
        const nextStatuses = { ...prev[key].costumeStatuses };
        delete nextStatuses[costumeId];
        return {
          ...prev,
          [key]: {
            ...prev[key],
            customCostumes: prev[key].customCostumes.filter((c) => c.id !== costumeId),
            costumeStatuses: nextStatuses,
            updatedAt: Date.now(),
          },
        };
      },
      'Eliminado disfraz personalizado',
      'costume'
    );
  };

  const categoryLabel = category === 'hundo' ? 'Cienes 100%' : 'Shinies';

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
      showToast(`"${getSectionTitle(key)}" quitado de la barra inferior`);
      return;
    }
    if (pinnedShortcuts.length >= 4) {
      showToast(ES_STRINGS.navigation.maxPinnedReached);
      return;
    }
    const next = [...pinnedShortcuts, key].slice(0, 4);
    setState((prev) => ({
      ...prev,
      settings: { ...prev.settings, pinnedShortcuts: next },
    }));
    showToast(`"${getSectionTitle(key)}" fijado en la barra inferior`);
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
        showToast('Debe quedar al menos 1 tarjeta visible en Inicio');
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
      showToast('Máximo 3 tarjetas a la vez. Desmarca una primero.');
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
    subTab === 'evalHub' ||
    subTab === 'eventsHub' ||
    subTab === 'iv' ||
    subTab === 'xxl' ||
    subTab === 'competition' ||
    subTab === 'tradeMatch' ||
    subTab === 'pvp' ||
    subTab === 'boxValue' ||
    subTab === 'events' ||
    subTab === 'bagCleaner' ||
    subTab === 'raids' ||
    subTab === 'shundos' ||
    subTab === 'nundos' ||
    subTab === 'vivillonFinder' ||
    subTab === 'devHub' ||
    Boolean(DEV_SUBTAB_TO_SECTION[subTab as BuiltinSubTab]);
  const isHome = subTab === 'home';
  const backTarget: BuiltinSubTab = getParentHub(subTab);
  const SHORT_BACK_LABELS: Partial<Record<BuiltinSubTab, string>> = {
    home: 'Inicio',
    dexHub: 'Código',
    evalHub: 'Valorar',
    eventsHub: 'Eventos',
    devHub: 'Dev',
  };
  const backLabel = SHORT_BACK_LABELS[backTarget] ?? getSectionTitle(backTarget);
  const pinnedFriendSet = new Set(
    (state.settings.pinnedFriendUsernames ?? []).map((u) => u.trim().toLowerCase())
  );
  const hasExplicitFriendPins = Array.isArray(state.settings.pinnedFriendUsernames);
  const pinnedRemoteBase = hasExplicitFriendPins
    ? remoteList.filter(([, snap]) =>
        pinnedFriendSet.has(snap.profile.username.trim().toLowerCase())
      )
    : remoteList.slice(0, 3);
  const pinnedRemoteList =
    selectedOwnerId !== 'me' && !pinnedRemoteBase.some(([id]) => id === selectedOwnerId)
      ? (() => {
          const current = remoteList.find(([id]) => id === selectedOwnerId);
          return current ? [...pinnedRemoteBase, current] : pinnedRemoteBase;
        })()
      : pinnedRemoteBase;

  const totalFriendsCount = Math.max(
    serverFriends.length,
    remoteList.length,
    (state.directFriends ?? []).length
  );

  const togglePinFriend = (normalizedUsername: string, displayName: string) => {
    const norm = normalizedUsername.trim().toLowerCase();
    setState((prev) => {
      const current = Array.isArray(prev.settings.pinnedFriendUsernames)
        ? prev.settings.pinnedFriendUsernames.map((u) => u.trim().toLowerCase())
        : remoteList.slice(0, 3).map(([, s]) => s.profile.username.trim().toLowerCase());
      const exists = current.includes(norm);
      const next = exists ? current.filter((u) => u !== norm) : [...current, norm];
      showToast(
        exists
          ? `${displayName} quitado de destacados en Inicio`
          : `★ ${displayName} destacado en Inicio y barra rápida`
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
      title: ui.sections.dexHub,
      subtitle: ui.sections.dexHubSub(activeCategoryState.filter.dexEntries.length),
      icon: Grid,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'evalHub',
      title: ui.sections.evalHub,
      subtitle: ui.sections.evalHubSub,
      icon: Gauge,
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
      title: ui.sections.vivillonFinder,
      subtitle: ui.sections.vivillonFinderSub,
      icon: Bug,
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
            title: 'Desarrollador',
            subtitle: 'Métricas, buzón, cuentas y créditos',
            icon: Shield,
            pastel: 'bg-indigo-100 text-indigo-700',
          },
        ]
      : []),
  ]);

  const devHubCards = [
    {
      key: 'devOverview' as BuiltinSubTab,
      title: 'Resumen y Catálogo',
      subtitle: 'Métricas en vivo y catálogo',
      icon: Activity,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'devFeedback' as BuiltinSubTab,
      title: 'Buzón de comentarios',
      subtitle: 'Errores, ideas y agradecimientos',
      icon: Inbox,
      pastel: 'bg-indigo-100 text-indigo-700',
    },
    {
      key: 'devAccounts' as BuiltinSubTab,
      title: 'Cuentas',
      subtitle: 'Usuarios, sesiones y bóvedas',
      icon: Users,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'devTelemetry' as BuiltinSubTab,
      title: 'Escáner OCR',
      subtitle: 'Tasa de acierto y purga',
      icon: ScanLine,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'devBugs' as BuiltinSubTab,
      title: 'Reportes de Bugs',
      subtitle: 'Incidencias técnicas enviadas',
      icon: Bug,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'devCredits' as BuiltinSubTab,
      title: 'Perfil y Créditos',
      subtitle: 'Bio, redes y vista previa',
      icon: Flag,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'devLogs' as BuiltinSubTab,
      title: 'Logs locales',
      subtitle: 'Diagnóstico del dispositivo',
      icon: Terminal,
      pastel: 'bg-cyan-100 text-cyan-700',
    },
  ];

  // Sub-menu cards inside "Pokédex y Código" (ordered & customizable via TradeSync PG Studio)
  const dexHubCards = resolveStudioMenuCards('dexHub', [
    {
      key: 'pokedex',
      title: 'Pokédex',
      subtitle: `${activeCategoryState.filter.dexEntries.length} en lista`,
      icon: Grid,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'forms',
      title: 'Formas',
      subtitle: 'Sincronizado con Pokédex',
      icon: Layers,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'vivillon',
      title: 'Vivillon',
      subtitle: `${Object.keys(activeCategoryState.filter.excludedVivillon).length}/20 obtenidos`,
      icon: Bug,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'unown',
      title: 'Unown',
      subtitle: `${Object.values(activeCategoryState.unownObtained ?? {}).filter(Boolean).length}/28 letras`,
      icon: HelpCircle,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'costumes',
      title: 'Disfraces',
      subtitle: `${DEFAULT_COSTUMES.length} eventos`,
      icon: Shirt,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'shundos',
      title: 'Shundos (100% ★)',
      subtitle: `${shundoCount} en vitrina`,
      icon: Sparkles,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'nundos',
      title: 'Nundos (0%)',
      subtitle: nundoCount > 0 ? `${nundoCount} en colección` : 'Opcional · 0/0/0',
      icon: Award,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'bagCleaner',
      title: 'Limpiar Inventario',
      subtitle: 'Transferir Pokémon seguros',
      icon: Sparkles,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'tags',
      title: 'Filtros',
      subtitle: `${activeCategoryState.filter.customTags.length} etiquetas`,
      icon: SlidersHorizontal,
      pastel: 'bg-teal-100 text-teal-700',
    },
  ]);

  const evalHubCards = resolveStudioMenuCards('evalHub', [
    {
      key: 'iv',
      title: 'Evaluador IV',
      subtitle: 'Botón flotante y mote',
      icon: Gauge,
      pastel: 'bg-blue-100 text-blue-700',
    },
    {
      key: 'pvp',
      title: 'Rangos PvP',
      subtitle: 'Chica, Super, Ultra y Máster',
      icon: Swords,
      pastel: 'bg-indigo-100 text-indigo-700',
    },
    {
      key: 'xxl',
      title: 'Exhibiciones XXL',
      subtitle: 'Escáner y puntos exactos',
      icon: Trophy,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'raids',
      title: 'Chuleta Raids',
      subtitle: 'PC 100% y debilidades',
      icon: ShieldAlert,
      pastel: 'bg-rose-100 text-rose-700',
    },
  ]);

  const eventsHubCards = resolveStudioMenuCards('eventsHub', [
    {
      key: 'events',
      title: 'Planificador de Eventos',
      subtitle: 'Cruce con tus faltantes y PNG',
      icon: Calendar,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'competition',
      title: 'Competición 8h',
      subtitle: `${myCompTotals.total} pts · ${activeCompetition.eventName}`,
      icon: Flame,
      pastel: 'bg-amber-100 text-amber-700',
    },
  ]);

  const activeCustomPage = findCustomPageBySubTab(subTab);
  const homeGridColsClass = getStudioGridColsClass(UI_STUDIO_CONFIG.layout?.homeColumns);
  const hubGridColsClass = getStudioGridColsClass(UI_STUDIO_CONFIG.layout?.hubColumns);
  const hubCardPadClass =
    UI_STUDIO_CONFIG.layout?.cardDensity === 'compact' ? 'p-3 gap-2' : 'p-4 gap-3';

  return (
    <div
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
                title="Mi perfil de entrenador, avatar y código QR"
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
                aria-label="Compartir app"
                title="Compartir app (Android e iPhone)"
                className="p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs shrink-0"
              >
                <Share2 className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-1.5 min-w-0 flex-1">
              <button
                type="button"
                aria-label={`Volver a ${getSectionTitle(backTarget)}`}
                onClick={() => setSubTab(backTarget)}
                className="inline-flex items-center gap-0.5 px-2.5 py-1.5 rounded-full bg-white border border-zinc-200/90 shadow-xs text-[11px] font-bold text-zinc-800 shrink-0"
              >
                <ChevronLeft className="w-3.5 h-3.5 shrink-0" />
                <span>{backLabel}</span>
              </button>
              <h1 className="text-xs font-extrabold tracking-tight text-zinc-900 truncate min-w-0">
                {getSectionTitle(subTab)}
              </h1>
            </div>
          )}

          <div className="flex items-center gap-1.5 shrink-0">
            {!isReadOnly && undoStack.length > 0 && (
              <button
                type="button"
                onClick={handleUndo}
                title="Deshacer último cambio"
                className="p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs"
              >
                <Undo2 className="w-4 h-4" />
              </button>
            )}

            <button
              type="button"
              onClick={() => setRoomMenuOpen(true)}
              title="Sección de Amigos y solicitudes"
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
              title="Ajustes, cuenta y respaldo"
              className="relative p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs"
            >
              <Settings className="w-4 h-4" />
              {unreadRemoteCount > 0 && (
                <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-rose-500" />
              )}
            </button>
          </div>
        </div>

        {/* Sub-page compact context bar (ONLY inside collection sections, NOT on Home/IV/XXL) */}
        {!isHome && !isToolTab && (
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
              {pinnedRemoteList.map(([id, snap]) => (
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
              {remoteList.length > pinnedRemoteList.length && (
                <button
                  type="button"
                  onClick={() => setRoomMenuOpen(true)}
                  className="shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold bg-zinc-100 text-zinc-700 border border-zinc-200"
                >
                  +{remoteList.length - pinnedRemoteList.length} más
                </button>
              )}
            </div>
          </div>
        )}
      </header>

      {/* Full Dedicated Friends Section Modal */}
      {roomMenuOpen && (
        <Suspense fallback={null}>
          <RoomManagementModal
            open={roomMenuOpen}
            myFriendCode={myFriendCode}
            serverFriends={serverFriends}
            incomingRequests={incomingRequests}
            outgoingRequests={outgoingRequests}
            pinnedFriendUsernames={state.settings.pinnedFriendUsernames}
            directFriends={state.directFriends ?? []}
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
                    ? `¡Ahora sois amigos en TradeSync PG!`
                    : 'Solicitud de amistad enviada'),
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
                showToast('Solicitud de amistad aceptada');
              } else {
                showToast('No se pudo aceptar la solicitud');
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
                  direction === 'outgoing' ? 'Solicitud cancelada' : 'Solicitud rechazada'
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
              showToast('Amigo eliminado de tu lista');
            }}
            onSelectMemberToView={(memberId) => {
              setSelectedOwnerId(memberId);
              setUnreadRemoteCount(0);
              if (memberId !== 'me' && state.remoteMembers[memberId]) {
                showToast(`Viendo lista de ${state.remoteMembers[memberId].profile.username}`);
              }
            }}
            onClose={() => setRoomMenuOpen(false)}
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
              pushUpdate(
                (prev) => ({
                  ...prev,
                  activeProfile: { ...nextProfile, profileSetupCompleted: true },
                  savedProfiles: prev.savedProfiles.map((p) =>
                    p.id === nextProfile.id
                      ? { ...nextProfile, profileSetupCompleted: true }
                      : p
                  ),
                  settings: {
                    ...prev.settings,
                    profileSetupPromptedV353: true,
                    ...(nextPrivateGeo !== undefined
                      ? { privateGeoLocation: nextPrivateGeo ?? undefined }
                      : {}),
                  },
                }),
                `Perfil actualizado (${nextProfile.username})`,
                'sync'
              );
              setProfileSetupMode('edit');
              setProfileModalOpen(false);
              if (wasRegister) {
                setSubTab('home');
              } else {
                showToast('Perfil de entrenador guardado');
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
                    ? `Descargando v${availableUpdate.versionName}... ${updateProgress.percent}%`
                    : `Nueva versión v${availableUpdate.versionName} lista`}
                </div>
                <div className="text-[10px] text-zinc-500">Toca para ver todas las novedades</div>
              </div>
            </button>
            <button
              type="button"
              disabled={Boolean(updateProgress)}
              onClick={() => setDismissedUpdateVersion(null)}
              className="shrink-0 px-3.5 py-1.5 rounded-full team-btn disabled:opacity-50 font-bold text-xs"
            >
              {updateProgress ? `${updateProgress.percent}%` : 'Ver novedades'}
            </button>
          </div>
        )}

        {/* HOME MENU HUB (Playus + Pokémon HOME aesthetic) */}
        {isHome && (
          <div className="space-y-4">
            {/* Live Friend Connection Hero Card */}
            <div className="soft-card rounded-3xl p-4 space-y-3.5">
              <div className="flex items-center justify-between gap-3">
                <div className="flex items-center gap-3 min-w-0">
                  {/* Overlapping Trainer Avatars (Unown initial by default or chosen Trainer sprite) */}
                  <div className="flex -space-x-2.5 shrink-0">
                    <TrainerAvatar
                      username={state.activeProfile.username}
                      avatarId={state.activeProfile.avatarId}
                      team={state.activeProfile.team}
                      size="md"
                      className="shadow-xs"
                    />
                    {pinnedRemoteList.length > 0 ? (
                      pinnedRemoteList.slice(0, 2).map(([id, snap]) => (
                        <TrainerAvatar
                          key={id}
                          username={snap.profile.username}
                          avatarId={snap.profile.avatarId}
                          team={snap.profile.team}
                          size="md"
                          className="shadow-xs"
                        />
                      ))
                    ) : (
                      <div className="w-11 h-11 rounded-full border-2 border-white bg-zinc-100 text-zinc-400 flex items-center justify-center">
                        <Users className="w-4 h-4" />
                      </div>
                    )}
                  </div>

                  <div className="min-w-0">
                    {(() => {
                      const onlineRemotes = remoteList.filter(
                        ([, s]) => getFriendPresenceInfo(s).isOnline
                      );
                      const primaryPresence =
                        remoteList.length > 0 ? getFriendPresenceInfo(remoteList[0][1]) : null;
                      return (
                        <>
                          <div className="flex items-center gap-1.5">
                            {onlineRemotes.length > 0 ? (
                              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-bold">
                                <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
                                En línea ahora
                              </span>
                            ) : primaryPresence ? (
                              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-zinc-100 text-zinc-600 text-[10px] font-bold">
                                <span className="w-1.5 h-1.5 rounded-full bg-zinc-400" />
                                {primaryPresence.label}
                              </span>
                            ) : (
                              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-zinc-100 text-zinc-600 text-[10px] font-bold">
                                {connectionState === 'live' ? (
                                  <Wifi className="w-3 h-3 text-emerald-500" />
                                ) : (
                                  <WifiOff className="w-3 h-3 text-zinc-400" />
                                )}
                                {connectionState === 'live' ? 'Listo para sincronizar' : 'Sin conexión'}
                              </span>
                            )}
                          </div>
                          <div className="text-sm font-extrabold text-zinc-900 truncate mt-0.5">
                            {remoteList.length > 0
                              ? remoteList.length === 1
                                ? remoteList[0][1].profile.username
                                : `${remoteList.length} amigos sincronizados`
                              : 'Mis Amigos'}
                          </div>
                          <div className="text-[11px] text-zinc-500 truncate">
                            {remoteList.length > 0
                              ? 'Listas sincronizadas · Toca un amigo abajo'
                              : 'Agrega amigos para ver sus listas en tiempo real'}
                          </div>
                        </>
                      );
                    })()}
                  </div>
                </div>

                {remoteList.length === 0 && (
                  <button
                    type="button"
                    onClick={() => setRoomMenuOpen(true)}
                    className="shrink-0 px-3 py-1.5 rounded-full bg-zinc-100 hover:bg-zinc-200 text-zinc-900 text-xs font-bold flex items-center gap-1"
                  >
                    <Users className="w-3.5 h-3.5" />
                    Añadir
                  </button>
                )}
              </div>

              {/* Direct Friends Switcher with crystal-clear active state & honest pending feedback */}
              <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pt-1">
                <button
                  type="button"
                  onClick={() => {
                    if (selectedOwnerId !== 'me') {
                      setSelectedOwnerId('me');
                      showToast(`Volviendo a tu lista (${state.activeProfile!.username})`);
                    }
                  }}
                  className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                    selectedOwnerId === 'me'
                      ? 'segmented-active border-transparent shadow-xs'
                      : 'bg-zinc-100 text-zinc-600 border-zinc-200/70 opacity-80'
                  }`}
                >
                  Mi lista ({state.activeProfile.username})
                </button>
                {pinnedRemoteList.map(([id, snap]) => {
                  const pres = getFriendPresenceInfo(snap);
                  const isViewingThis = selectedOwnerId === id;
                  return (
                    <button
                      key={id}
                      type="button"
                      onClick={() => {
                        setSelectedOwnerId(id);
                        setUnreadRemoteCount(0);
                        showToast(`Viendo lista de ${snap.profile.username} (solo lectura)`);
                      }}
                      title={pres.label}
                      className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border flex items-center gap-1.5 transition ${
                        isViewingThis
                          ? 'bg-emerald-600 text-white border-emerald-400 shadow-sm ring-2 ring-emerald-500/35'
                          : 'bg-zinc-100 text-zinc-900 border-zinc-200'
                      }`}
                    >
                      <span
                        className={`w-2 h-2 rounded-full ${
                          isViewingThis
                            ? 'bg-white'
                            : pres.isOnline
                              ? 'bg-emerald-400'
                              : 'bg-zinc-400'
                        }`}
                      />
                      {snap.profile.username}
                    </button>
                  );
                })}
                {[
                  ...serverFriends
                    .filter(
                      (sf) =>
                        !remoteList.some(
                          ([, s]) =>
                            s.profile.id === sf.profileId ||
                            s.profile.username.trim().toLowerCase() === sf.username.trim().toLowerCase()
                        ) &&
                        (!hasExplicitFriendPins ||
                          pinnedFriendSet.has(sf.normalizedUsername.toLowerCase()))
                    )
                    .slice(0, 2)
                    .map((sf) => ({ id: sf.normalizedUsername, username: sf.username })),
                  ...(state.directFriends ?? [])
                    .filter(
                      (df) =>
                        !remoteList.some(
                          ([, s]) =>
                            s.profile.id === df.id ||
                            s.profile.username.trim().toLowerCase() === df.username.trim().toLowerCase()
                        ) &&
                        !serverFriends.some(
                          (sf) => sf.username.trim().toLowerCase() === df.username.trim().toLowerCase()
                        )
                    )
                    .slice(0, 2)
                    .map((df) => ({ id: df.id, username: df.username })),
                ].map((pendingFriend) => (
                  <button
                    key={`pending-${pendingFriend.id}`}
                    type="button"
                    onClick={() => {
                      void refreshServerFriends(true);
                      showToast(
                        `${pendingFriend.username} aún no ha actualizado la app al servidor nuevo. Su lista aparecerá aquí automáticamente en cuanto la abra.`
                      );
                    }}
                    className="shrink-0 px-3 py-1.5 rounded-full text-xs font-bold border bg-amber-500/12 text-amber-400 border-amber-500/35 flex items-center gap-1.5"
                    title="Pendiente de actualizar TradeSync PG"
                  >
                    <span className="w-2 h-2 rounded-full bg-amber-400" />
                    {pendingFriend.username}
                  </button>
                ))}
                <button
                  type="button"
                  onClick={() => setRoomMenuOpen(true)}
                  className="shrink-0 px-3 py-1.5 rounded-full text-xs font-bold bg-zinc-100 text-zinc-700 border border-zinc-200/80 flex items-center gap-1"
                >
                  <span>
                    {remoteList.length > pinnedRemoteList.length
                      ? ui.allFriends(totalFriendsCount)
                      : ui.manage}
                  </span>
                  <ChevronDown className="w-3 h-3" />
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
                      ['hundo', 'Cienes 100%'],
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
                  <span className="text-[10px] text-zinc-500 ml-auto">Máx. 3</span>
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
                          Cienes 100%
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
                  Cienes (100%)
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
                  Shinies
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
              const targetLabel = targetCat === 'hundo' ? 'Cienes (100%)' : 'Shinies';
              return (
                <div className="rounded-3xl p-3.5 bg-amber-500/12 border border-amber-500/35 flex items-center justify-between gap-3">
                  <div className="flex items-start gap-2.5 min-w-0">
                    <AlertTriangle className="w-4 h-4 text-amber-500 shrink-0 mt-0.5" />
                    <div className="min-w-0">
                      <div className="text-xs font-extrabold text-amber-400">
                        {targetItems.length} elemento{targetItems.length === 1 ? '' : 's'} sin reconocer en tu código
                      </div>
                      <div className="text-[11px] text-zinc-500 leading-snug mt-0.5">
                        Lista de {targetLabel}: revisa cada caso y elige qué hacer.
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
                    Revisar
                  </button>
                </div>
              );
            })()}

            {/* Empty List Quick CTA */}
            {!isReadOnly && activeCategoryState.filter.dexEntries.length === 0 && (
              <div className="soft-card rounded-3xl p-4 text-center space-y-2.5">
                <div className="text-sm font-bold text-zinc-900">
                  Tu lista está vacía (0 Pokémon)
                </div>
                <p className="text-xs text-zinc-500">
                  Pega tu código de Pokémon GO o entra a Pokédex para ir marcándolos.
                </p>
                <button
                  type="button"
                  onClick={() => setImportModalTrigger((n) => n + 1)}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full team-btn text-xs font-bold"
                >
                  <ClipboardPaste className="w-3.5 h-3.5" />
                  Pegar mi código personalizado de Pokémon GO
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
                          aria-label={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
                          onClick={() => togglePinnedShortcut(cardKey)}
                          title={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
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

        {!isHome && !isToolTab && viewingRemote && (
          <div className="px-3.5 py-2 rounded-2xl bg-emerald-50 border border-emerald-200 text-xs flex items-center justify-between gap-2 text-emerald-900">
            <span className="truncate">
              Viendo lista de <strong>{viewingRemote.profile.username}</strong>
            </span>
            <span className="shrink-0 text-[10px] font-semibold text-emerald-700">
              Solo lectura
            </span>
          </div>
        )}

        {/* Sub-menu: Pokédex y Código (all 6 features that affect the Pokémon GO code / collection) */}
        {subTab === 'dexHub' && (
          <div className="space-y-4">
            <div className="flex justify-center">
              <div className="inline-flex p-1 rounded-full bg-zinc-200/80 border border-zinc-300/40">
                <button
                  type="button"
                  onClick={() => setCategory('hundo')}
                  className={`px-5 py-1.5 rounded-full text-xs font-bold transition ${
                    category === 'hundo' ? 'segmented-active shadow-xs' : 'text-zinc-600'
                  }`}
                >
                  Cienes (100%)
                </button>
                <button
                  type="button"
                  onClick={() => setCategory('shiny')}
                  className={`px-5 py-1.5 rounded-full text-xs font-bold transition ${
                    category === 'shiny' ? 'segmented-active shadow-xs' : 'text-zinc-600'
                  }`}
                >
                  Shinies
                </button>
              </div>
            </div>

            <div className={`grid ${hubGridColsClass} gap-3`}>
              {dexHubCards.map((card) => {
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
                      aria-label={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
                      onClick={() => togglePinnedShortcut(cardKey)}
                      title={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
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

          </div>
        )}

        {/* Sub-menu: Valoración IV y Combate */}
        {subTab === 'evalHub' && (
          <div className={`grid ${hubGridColsClass} gap-3`}>
            {evalHubCards.map((card) => {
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
                    aria-label={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
                    onClick={() => togglePinnedShortcut(cardKey)}
                    title={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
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

        {/* Sub-menu: Eventos y Competición */}
        {subTab === 'eventsHub' && (
          <div className={`grid ${hubGridColsClass} gap-3`}>
            {eventsHubCards.map((card) => {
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
                    aria-label={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
                    onClick={() => togglePinnedShortcut(cardKey)}
                    title={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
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
                    aria-label={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
                    onClick={() => togglePinnedShortcut(cardKey)}
                    title={isPinned ? ES_STRINGS.navigation.unpinAction : ES_STRINGS.navigation.pinAction}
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
          <CustomMenuPanel
            page={activeCustomPage}
            sectionTitles={SECTION_TITLES}
            onNavigate={(target) => setSubTab(target as SubTab)}
            onToast={showToast}
          />
        )}

        {subTab === 'pokedex' && (
          <PokedexGrid
            config={activeCategoryState.filter}
            category={category}
            readOnly={isReadOnly}
            onChange={updateActiveFilter}
            onRequestImportCode={() => setImportModalTrigger((n) => n + 1)}
            privateGeoLocation={state.settings.privateGeoLocation}
            onOpenProfile={() => setProfileModalOpen(true)}
            focusLocalRegionalsNonce={focusLocalRegionalsNonce}
          />
        )}

        {subTab === 'vivillon' && (
          <VivillonPanel
            category={category}
            config={activeCategoryState.filter}
            readOnly={isReadOnly}
            onChange={updateActiveFilter}
          />
        )}

        {subTab === 'unown' && (
          <UnownPanel
            category={category}
            obtained={activeCategoryState.unownObtained ?? {}}
            readOnly={isReadOnly}
            onToggleLetter={(letterId, label, nextObtained) => {
              if (isReadOnly) return;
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
        )}

        <Suspense
          fallback={
            <div className="soft-card rounded-3xl p-8 text-center text-xs text-zinc-500">
              Cargando sección...
            </div>
          }
        >
        {subTab === 'forms' && (
          <FormsPanel
            category={category}
            config={activeCategoryState.filter}
            formsObtained={activeCategoryState.formsObtained ?? {}}
            readOnly={isReadOnly}
            onToggleFormObtained={(formId, label, nextObtained) => {
              if (isReadOnly) return;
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

        {subTab === 'vivillonFinder' && (
          <VivillonFinderPanel
            profile={state.activeProfile}
            myHundo={state.myHundo}
            myShiny={state.myShiny}
            myOffers={state.myOffers ?? []}
            directFriends={state.directFriends ?? []}
            hiddenUserIds={state.hiddenDirectoryUserIds ?? []}
            activeRoomCode={state.roomConfig.roomCode}
            backendMode={state.settings.backendMode}
            customBackendUrl={state.settings.customBackendUrl}
            onAddDirectFriend={(friend) => {
              setState((prev) => {
                const existing = prev.directFriends ?? [];
                if (existing.some((f) => f.id === friend.id)) return prev;
                return { ...prev, directFriends: [friend, ...existing] };
              });
            }}
            onHideUser={(profileId) => {
              setState((prev) => ({
                ...prev,
                hiddenDirectoryUserIds: Array.from(
                  new Set([...(prev.hiddenDirectoryUserIds ?? []), profileId])
                ),
              }));
              showToast('Usuario ocultado localmente');
            }}
            onRestoreHidden={() => {
              setState((prev) => ({ ...prev, hiddenDirectoryUserIds: [] }));
              showToast('Usuarios ocultos restaurados');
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

        {subTab === 'pvp' && <PvpEvaluatorPanel />}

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

        {subTab === 'bagCleaner' && (
          <BagCleanerPanel
            protectedTags={state.settings.protectedStorageTags}
            presets={state.bagCleanerPresets ?? []}
            onChangeProtectedTags={(nextTags) =>
              setState((prev) => ({
                ...prev,
                settings: { ...prev.settings, protectedStorageTags: nextTags },
              }))
            }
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
            readOnly={isReadOnly}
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
              pushUpdate(
                (prev) => {
                  const key = category === 'hundo' ? 'myHundo' : 'myShiny';
                  return {
                    ...prev,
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
            readOnly={isReadOnly}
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
                Menú rápido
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
                  {totalFriendsCount} amigo{totalFriendsCount === 1 ? '' : 's'}
                  {incomingRequests.length > 0
                    ? ` · ${incomingRequests.length} solicitud${incomingRequests.length === 1 ? '' : 'es'}`
                    : ''}
                </div>
              </div>
            </div>

            {/* Clean Secondary App Actions (decluttered from top bar) */}
            <div className="grid grid-cols-4 gap-2">
              {[
                {
                  label: 'Amigos',
                  icon: Users,
                  badge: incomingRequests.length,
                  onClick: () => setRoomMenuOpen(true),
                },
                {
                  label: 'Compartir',
                  icon: Share2,
                  badge: 0,
                  onClick: () => setShareAppModalOpen(true),
                },
                {
                  label: 'Info',
                  icon: Info,
                  badge: 0,
                  onClick: () => setAppInfoOpen(true),
                },
                {
                  label: 'Actividad',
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
                    className="relative py-2 px-1 rounded-2xl bg-white/10 border border-white/15 text-white flex flex-col items-center gap-1 active:scale-95 transition"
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
                { label: 'Inicio', icon: Home, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('home') },
                { label: 'Pokédex', icon: Grid, bg: 'bg-sky-100 text-sky-700', onClick: () => setSubTab('pokedex') },
                { label: 'Shundos ★', icon: Sparkles, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('shundos') },
                { label: 'Nundos 0%', icon: Award, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('nundos') },
                { label: 'Vivillon', icon: Bug, bg: 'bg-emerald-100 text-emerald-700', onClick: () => setSubTab('vivillon') },
                { label: 'Unown', icon: HelpCircle, bg: 'bg-violet-100 text-violet-700', onClick: () => setSubTab('unown') },
                { label: 'Formas', icon: Layers, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('forms') },
                { label: 'Disfraces', icon: Shirt, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('costumes') },
                { label: 'Intercambios', icon: ArrowLeftRight, bg: 'bg-sky-100 text-sky-700', onClick: () => setSubTab('tradeMatch') },
                { label: 'Eventos', icon: Calendar, bg: 'bg-violet-100 text-violet-700', onClick: () => setSubTab('events') },
                { label: 'Inventario', icon: Sparkles, bg: 'bg-emerald-100 text-emerald-700', onClick: () => setSubTab('bagCleaner') },
                { label: 'Competición', icon: Flame, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('competition') },
                { label: 'IV', icon: Gauge, bg: 'bg-blue-100 text-blue-700', onClick: () => setSubTab('iv') },
                { label: 'XXL', icon: Trophy, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('xxl') },
                {
                  label: state.settings.themeMode === 'light' ? 'Lujo' : 'Honor',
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
                        ? 'Tema Honor activado'
                        : 'Tema Lujo activado'
                    );
                  },
                },
                {
                  label: 'Ajustes',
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
                aria-label="Cerrar menú"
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
                ? 'Lista de Cienes (100%)'
                : 'Lista de Shinies'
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
                ? `Código importado (${resolvedConfig.dexEntries.length} Pokémon) · ${summary}`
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
                protectedTagsCount={state.settings.protectedStorageTags.length}
                autoAppendProtected={state.settings.autoAppendProtectedTags}
                openImportTrigger={importModalTrigger}
                onToggleAutoAppendProtected={() =>
                  setState((prev) => ({
                    ...prev,
                    settings: {
                      ...prev.settings,
                      autoAppendProtectedTags: !prev.settings.autoAppendProtectedTags,
                    },
                  }))
                }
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
                    `Importado filtro (${nextConfig.dexEntries.length} Pokémon)`
                  );
                  showToast(
                    warnings.length > 0
                      ? `Importado (${nextConfig.dexEntries.length} Pokémon) · ${warnings[0]}`
                      : `Código importado (${nextConfig.dexEntries.length} Pokémon)`
                  );
                }}
                onToast={showToast}
              />
            </div>
          )}

          {/* Symmetrical 5-Icon Bottom Floating Bar:
              Fixed center House icon (no text) flanked by up to 2 customizable icons on each side (default: IV | 🏠 | XXL) */}
          <nav
            aria-label="Navegación principal"
            className="pointer-events-auto flex items-center gap-2 px-3 w-full max-w-md justify-center"
          >
            {(() => {
              const SHORTCUT_META: Record<BuiltinSubTab, { label: string; icon: typeof Home }> = {
                home: { label: 'Inicio', icon: Home },
                dexHub: { label: 'Pokédex y Código', icon: Grid },
                evalHub: { label: 'Valoración, PvP y XXL', icon: Gauge },
                eventsHub: { label: 'Eventos y Competición', icon: Flame },
                pokedex: { label: 'Pokédex', icon: Grid },
                vivillon: { label: 'Vivillon', icon: Bug },
                unown: { label: 'Unown', icon: HelpCircle },
                forms: { label: 'Formas', icon: Layers },
                costumes: { label: 'Disfraces', icon: Shirt },
                competition: { label: 'Competición 8h', icon: Flame },
                tradeMatch: { label: 'Intercambios', icon: ArrowLeftRight },
                pvp: { label: 'Rangos PvP', icon: Swords },
                boxValue: { label: 'Cajas Tienda', icon: Package },
                events: { label: 'Planificador de Eventos', icon: Calendar },
                bagCleaner: { label: 'Limpiar Inventario', icon: Sparkles },
                raids: { label: 'Chuleta Raids', icon: ShieldAlert },
                iv: { label: 'Evaluador IV', icon: Gauge },
                xxl: { label: 'Exhibiciones XXL', icon: Trophy },
                tags: { label: 'Filtros', icon: SlidersHorizontal },
                shundos: { label: 'Shundos (100% ★)', icon: Sparkles },
                nundos: { label: 'Nundos (0%)', icon: Award },
                vivillonFinder: { label: 'Buscador Vivillon', icon: Bug },
                devHub: { label: 'Desarrollador', icon: Shield },
                devOverview: { label: 'Resumen Dev', icon: Activity },
                devFeedback: { label: 'Buzón Dev', icon: Inbox },
                devAccounts: { label: 'Cuentas Dev', icon: Users },
                devTelemetry: { label: 'Escáner OCR', icon: ScanLine },
                devBugs: { label: 'Bugs Dev', icon: Bug },
                devCredits: { label: 'Créditos Dev', icon: Flag },
                devLogs: { label: 'Logs Dev', icon: Terminal },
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
                    aria-label="Inicio"
                    title="Inicio"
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
              aria-label="Abrir menú rápido"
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
            checkingUpdate={checkingUpdate}
            isDeveloperProfile={isDeveloperAccount(state.activeProfile.username)}
            onCheckUpdate={() =>
              void handleCheckUpdate(
                state.settings.updateSourceUrl?.trim() || DEFAULT_UPDATE_SOURCE,
                false
              )
            }
            onOpenBugReport={() => setBugReportOpen(true)}
            onOpenDevMode={() => setSubTab('devHub')}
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
            currentScreen={getSectionTitle(subTab)}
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
        myFriendCode={myFriendCode}
        connectionState={connectionState}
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
            showToast('Copia privada cifrada guardada en la nube.');
          } else {
            showToast('No se pudo subir ahora; tu copia local sigue a salvo.');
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
          showToast('Sincronizando tus listas y amigos...');
        }}
        onUpdateSettings={(next) => {
          setState((prev) => ({ ...prev, settings: next }));
        }}
        onUpdateProfile={(nextProfile) =>
          pushUpdate(
            (prev) => ({
              ...prev,
              activeProfile: nextProfile,
              savedProfiles: prev.savedProfiles.map((p) =>
                p.id === nextProfile.id ? nextProfile : p
              ),
            }),
            `Perfil actualizado (${nextProfile.username})`,
            'sync'
          )
        }
        onRestoreBackup={handleRestoreBackup}
        onImportCustomFilter={(targetCategory, rawCode) => {
          const parsed = parsePogoFilter(rawCode);
          const unknownItems = detectUnknownTokensFromParsed(parsed);
          if (unknownItems.length > 0) {
            setModalOpen(false);
            setPendingUnknownReview({
              targetCategory,
              baseConfig: parsed.config,
              items: unknownItems,
              isNewImport: true,
            });
            return;
          }
          pushUpdate(
            (prev) => {
              const key = targetCategory === 'hundo' ? 'myHundo' : 'myShiny';
              return {
                ...prev,
                [key]: {
                  ...prev[key],
                  filter: parsed.config,
                  updatedAt: Date.now(),
                  lastChangeNote: `Código personalizado importado (${parsed.config.dexEntries.length} Pokémon)`,
                },
              };
            },
            `Importado código personalizado en ${targetCategory === 'hundo' ? 'Cienes' : 'Shinies'} (${parsed.config.dexEntries.length} Pokémon)`,
            targetCategory
          );
          setCategory(targetCategory);
          setSelectedOwnerId('me');
          showToast(
            `Código cargado en ${targetCategory === 'hundo' ? 'Cienes (100%)' : 'Shinies'} (${parsed.config.dexEntries.length} Pokémon)`
          );
        }}
        onResetTutorials={() =>
          setState((prev) => ({
            ...prev,
            tutorialProgress: {},
          }))
        }
        onOpenShareApp={() => {
          setModalOpen(false);
          setShareAppModalOpen(true);
        }}
        onResetCurrentLists={() => {
          pushUpdate(
            (prev) => ({
              ...prev,
              myHundo: createEmptyHundoState(),
              myShiny: createEmptyShinyState(),
            }),
            'Listas reiniciadas a vacío (0 Pokémon)',
            'sync'
          );
          showToast('Listas vaciadas (0 Pokémon)');
        }}
        onLogout={() => {
          setModalOpen(false);
          setSelectedOwnerId('me');
          setAccountSession(null);
          void logoutAccountSession(state.settings.customBackendUrl);
          setState((prev) => ({ ...prev, activeProfile: null }));
        }}
        onToast={showToast}
      />
        </Suspense>
      )}

      {/* Share TradeSync PG Modal (Android APK / iPhone Safari PWA / Both + optional Friend Code) */}
      <ShareAppModal
        open={shareAppModalOpen}
        myFriendCode={myFriendCode}
        myUsername={state.activeProfile?.username}
        onToast={showToast}
        onClose={() => setShareAppModalOpen(false)}
      />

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
                showToast(`Cuenta @${session.username} protegida y cifrada en la nube.`);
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
