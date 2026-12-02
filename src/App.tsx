import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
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
  Plus,
  Copy,
  Home,
  Check,
  ClipboardPaste,
} from 'lucide-react';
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
  copyTextToClipboard,
  createDefaultHundoState,
  createEmptyHundoState,
  createEmptyShinyState,
  createHundoStateFromCode,
  createInitialAppState,
  loadPersistedState,
  savePersistedState,
} from './services/storageService';
import { initNotifications, sendUpdateNotification } from './services/notificationService';
import { RoomSyncClient, type ConnectionState } from './sync/syncEngine';
import {
  parsePogoFilter,
  serializePogoFilter,
  type FilterCategory,
  type FilterConfig,
} from './engine/pogoFilterEngine';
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
import { PokedexGrid } from './components/PokedexGrid';
import { VivillonPanel } from './components/VivillonPanel';
import { TagsAndFiltersPanel } from './components/TagsAndFiltersPanel';
import { CostumesPanel } from './components/CostumesPanel';
import { UnownPanel } from './components/UnownPanel';
import { FormsPanel } from './components/FormsPanel';
import { CalcyPanel } from './components/CalcyPanel';
import { ShowcasePanel } from './components/ShowcasePanel';
import { CodeBarAndModal } from './components/CodeBarAndModal';
import { SyncAndAccountModal } from './components/SyncAndAccountModal';
import { DEFAULT_IV_RENAME_RULES } from './engine/ivRenameEngine';
import { getTeamTheme } from './theme/teamTheme';
import { normalizeRoomCode } from './sync/roomCrypto';

type SubTab =
  | 'home'
  | 'pokedex'
  | 'vivillon'
  | 'unown'
  | 'forms'
  | 'costumes'
  | 'iv'
  | 'xxl'
  | 'tags';

const SECTION_TITLES: Record<SubTab, string> = {
  home: 'PoGO Trade Sync',
  pokedex: 'Pokédex',
  vivillon: 'Vivillon',
  unown: 'Unown',
  forms: 'Formas',
  costumes: 'Disfraces',
  tags: 'Filtros',
  iv: 'Evaluador IV',
  xxl: 'Exhibiciones XXL',
};

export default function App() {
  const [state, setState] = useState<PersistedAppState>(createInitialAppState);
  const [hydrated, setHydrated] = useState(false);
  const [category, setCategory] = useState<FilterCategory>('hundo');
  const [selectedOwnerId, setSelectedOwnerId] = useState<string>('me');
  const [subTab, setSubTab] = useState<SubTab>('home');
  const [roomMenuOpen, setRoomMenuOpen] = useState(false);
  const [quickRoomInput, setQuickRoomInput] = useState('');
  const [radialMenuOpen, setRadialMenuOpen] = useState(false);
  const [connectionState, setConnectionState] = useState<ConnectionState>('offline');
  const [connectionMessage, setConnectionMessage] = useState('Modo local');
  const [modalOpen, setModalOpen] = useState(false);
  const [modalTab, setModalTab] = useState<'sync' | 'account' | 'history'>('sync');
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

  const syncClientRef = useRef<RoomSyncClient | null>(null);
  const lastAutoUpdateCheckRef = useRef<number>(0);
  const notifiedUpdateVersionRef = useRef<string | null>(null);
  const stateRef = useRef(state);
  stateRef.current = state;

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
              `Actualización PoGO Trade Sync v${res.latest.versionName}`,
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

  // Apply full-app Team Color Theme to <html> and Android native StatusBar
  useEffect(() => {
    const team = state.activeProfile?.team ?? 'mystic';
    document.documentElement.dataset.team = team;
    if (Capacitor.isNativePlatform()) {
      const palette = getTeamTheme(team);
      void StatusBar.setStyle({ style: Style.Dark }).catch(() => {});
      void StatusBar.setBackgroundColor({ color: palette.statusBarHex }).catch(() => {});
    }
  }, [state.activeProfile?.team]);

  // Initialize native notifications once logged in
  useEffect(() => {
    if (hydrated && state.activeProfile && state.settings.notificationsEnabled) {
      void initNotifications();
    }
  }, [hydrated, state.activeProfile, state.settings.notificationsEnabled]);

  const buildMySnapshot = useCallback((s: PersistedAppState): MemberSnapshot | null => {
    if (!s.activeProfile) return null;
    return {
      profile: s.activeProfile,
      hundo: s.myHundo,
      shiny: s.myShiny,
      updatedAt: Math.max(s.myHundo.updatedAt, s.myShiny.updatedAt),
      version: s.version,
      sharedUpdateSource: s.settings.updateSourceUrl?.trim() || undefined,
    };
  }, []);

  // Manage real-time room sync lifecycle
  useEffect(() => {
    if (!hydrated || !state.activeProfile) return;

    const client = new RoomSyncClient(
      state.roomConfig,
      state.activeProfile.id,
      {
        onStatusChange: (st, msg) => {
          setConnectionState(st);
          setConnectionMessage(msg ?? st);
        },
        onMembersSnapshot: (remoteMembers) => {
          setState((prev) => {
            // If a friend shared an update source in the room and we don't have one yet, adopt it automatically
            const friendUpdateSource = Object.values(remoteMembers).find(
              (m) => m.sharedUpdateSource?.trim()
            )?.sharedUpdateSource;
            if (friendUpdateSource && !prev.settings.updateSourceUrl?.trim()) {
              return {
                ...prev,
                remoteMembers,
                settings: { ...prev.settings, updateSourceUrl: friendUpdateSource },
              };
            }
            return { ...prev, remoteMembers };
          });
        },
        onOwnCloudSnapshot: (cloudSelf) => {
          // If user logged into an existing room on a fresh device (version 1), recover their cloud lists automatically!
          setState((prev) => {
            if (prev.version <= 1 && cloudSelf.version > prev.version) {
              showToast('☁️ Tus listas anteriores se han restaurado desde la nube');
              return {
                ...prev,
                myHundo: cloudSelf.hundo,
                myShiny: cloudSelf.shiny,
                version: cloudSelf.version,
              };
            }
            return prev;
          });
        },
        onRemoteUpdate: (ev) => {
          setUnreadRemoteCount((c) => c + 1);
          showToast(`🔔 ${ev.summary}`);
          const logEntry: ActivityLogEntry = {
            id: `rem-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
            timestamp: Date.now(),
            username: ev.snapshot.profile.username,
            category: ev.category,
            summary: ev.summary,
            isRemote: true,
          };
          setState((prev) => ({
            ...prev,
            activityLog: [logEntry, ...prev.activityLog].slice(0, 60),
          }));

          if (stateRef.current.settings.notificationsEnabled) {
            void sendUpdateNotification(
              `PoGO Trade Sync — ${ev.snapshot.profile.username}`,
              ev.summary
            );
          }
        },
      },
      state.remoteMembers
    );

    syncClientRef.current = client;
    client.start();

    // Push our current state on connect so our friend immediately gets our profile/lists
    const snap = buildMySnapshot(stateRef.current);
    const canPush =
      snap &&
      (state.roomConfig.mode === 'instant' ||
        (state.roomConfig.mode !== 'offline' && state.roomConfig.endpointUrl.trim()));
    if (canPush && snap) {
      // Short delay in instant mode so any newer cloud snapshot for ourselves arrives first on a fresh phone
      const delay = state.roomConfig.mode === 'instant' && state.version <= 1 ? 1500 : 250;
      setTimeout(() => {
        const latestSnap = buildMySnapshot(stateRef.current);
        if (latestSnap && syncClientRef.current) {
          void syncClientRef.current.pushSnapshot(latestSnap);
        }
      }, delay);
    }

    const handleResume = () => {
      if (document.visibilityState === 'visible') {
        void syncClientRef.current?.fetchOnce();
      }
    };
    const handleOnline = () => {
      void syncClientRef.current?.fetchOnce();
      const latestSnap = buildMySnapshot(stateRef.current);
      if (latestSnap) void syncClientRef.current?.pushSnapshot(latestSnap);
    };

    document.addEventListener('visibilitychange', handleResume);
    window.addEventListener('online', handleOnline);

    return () => {
      document.removeEventListener('visibilitychange', handleResume);
      window.removeEventListener('online', handleOnline);
      client.stop();
      syncClientRef.current = null;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [
    hydrated,
    state.activeProfile?.id,
    state.roomConfig.mode,
    state.roomConfig.endpointUrl,
    state.roomConfig.roomCode,
    state.roomConfig.authSecret,
  ]);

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

        const snap = buildMySnapshot(finalState);
        if (snap && syncClientRef.current) {
          void syncClientRef.current.pushSnapshot(snap).then((ok) => {
            setState((curr) => ({ ...curr, pendingSync: !ok && curr.roomConfig.mode !== 'offline' }));
          });
        }
        return finalState;
      });
    },
    [buildMySnapshot]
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
      if (snap && syncClientRef.current) {
        void syncClientRef.current.pushSnapshot(snap);
      }
      return next;
    });
    showToast('Último cambio deshecho');
  };

  const handleLogin = (
    profile: TrainerProfile,
    inviteRoom?: SyncRoomConfig,
    initialList?: InitialListChoice
  ) => {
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
        } else if (initialList.kind === 'blitzex-preset') {
          nextHundo = createDefaultHundoState();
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
        : [{ code: roomNorm, label: 'Sala principal', lastUsedAt: Date.now() }, ...prevRooms];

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
    showToast(`¡Bienvenido, ${profile.username}!`);
  };

  const handleRestoreBackup = (payload: AccountBackupPayload) => {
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
        roomConfig: payload.roomConfig,
        settings: payload.settings,
        version: prev.version + 1,
      };
    });
    showToast(`Cuenta de ${payload.profile.username} restaurada correctamente`);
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

  const activeCategoryState: CategoryState = viewingRemote
    ? category === 'hundo'
      ? viewingRemote.hundo
      : viewingRemote.shiny
    : category === 'hundo'
    ? state.myHundo
    : state.myShiny;

  const generatedCode = useMemo(
    () =>
      serializePogoFilter(activeCategoryState.filter, {
        appendProtectedTags:
          isReadOnly && state.settings.autoAppendProtectedTags
            ? state.settings.protectedStorageTags
            : undefined,
      }),
    [
      activeCategoryState.filter,
      isReadOnly,
      state.settings.autoAppendProtectedTags,
      state.settings.protectedStorageTags,
    ]
  );

  const backupJsonString = useMemo(
    () => JSON.stringify(buildBackupPayload(state), null, 2),
    [state]
  );

  if (!hydrated) {
    return (
      <div className="min-h-screen bg-[#0b1020] flex items-center justify-center text-slate-400 text-sm">
        Cargando PoGO Trade Sync...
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
          [key]: {
            ...prev[key],
            filter: nextFilter,
            updatedAt: Date.now(),
            lastChangeNote: changeSummary,
          },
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
  const teamTheme = getTeamTheme(state.activeProfile.team);
  const savedRooms =
    state.savedRooms && state.savedRooms.length > 0
      ? state.savedRooms
      : [{ code: state.roomConfig.roomCode, label: 'Sala principal', lastUsedAt: Date.now() }];

  const handleSelectOrCreateRoom = (rawCode: string, label?: string) => {
    const code = normalizeRoomCode(rawCode);
    if (code.length < 4) return;
    setSelectedOwnerId('me');
    setState((prev) => {
      const existing = prev.savedRooms ?? [];
      const nextRooms = existing.some((r) => normalizeRoomCode(r.code) === code)
        ? existing.map((r) =>
            normalizeRoomCode(r.code) === code
              ? { ...r, label: label || r.label, lastUsedAt: Date.now() }
              : r
          )
        : [{ code, label: label || code, lastUsedAt: Date.now() }, ...existing];
      return {
        ...prev,
        savedRooms: nextRooms,
        roomConfig: {
          mode: 'instant',
          endpointUrl: '',
          roomCode: code,
          authSecret: '',
          pollIntervalMs: 8000,
        },
        remoteMembers: {},
      };
    });
  };

  const handleDeleteSavedRoom = (rawCode: string) => {
    const norm = normalizeRoomCode(rawCode);
    setState((prev) => ({
      ...prev,
      savedRooms: (prev.savedRooms ?? []).filter((r) => normalizeRoomCode(r.code) !== norm),
    }));
  };

  const isToolTab = subTab === 'iv' || subTab === 'xxl';
  const isHome = subTab === 'home';
  const myInitials = (state.activeProfile.username || 'YO').slice(0, 2).toUpperCase();
  const hundoCount = (viewingRemote ? viewingRemote.hundo : state.myHundo).filter.dexEntries.length;
  const shinyCount = (viewingRemote ? viewingRemote.shiny : state.myShiny).filter.dexEntries.length;

  const menuCards = [
    {
      key: 'pokedex' as const,
      title: 'Pokédex',
      subtitle: `${activeCategoryState.filter.dexEntries.length} en lista`,
      icon: Grid,
      pastel: 'bg-sky-100 text-sky-700',
    },
    {
      key: 'vivillon' as const,
      title: 'Vivillon',
      subtitle: `${Object.keys(activeCategoryState.filter.excludedVivillon).length}/20 obtenidos`,
      icon: Bug,
      pastel: 'bg-emerald-100 text-emerald-700',
    },
    {
      key: 'unown' as const,
      title: 'Unown',
      subtitle: `${Object.values(activeCategoryState.unownObtained ?? {}).filter(Boolean).length}/28 letras`,
      icon: HelpCircle,
      pastel: 'bg-violet-100 text-violet-700',
    },
    {
      key: 'forms' as const,
      title: 'Formas',
      subtitle: 'Regionales y formas',
      icon: Layers,
      pastel: 'bg-amber-100 text-amber-700',
    },
    {
      key: 'costumes' as const,
      title: 'Disfraces',
      subtitle: `${DEFAULT_COSTUMES.length} eventos`,
      icon: Shirt,
      pastel: 'bg-rose-100 text-rose-700',
    },
    {
      key: 'tags' as const,
      title: 'Filtros',
      subtitle: `${activeCategoryState.filter.customTags.length} etiquetas`,
      icon: SlidersHorizontal,
      pastel: 'bg-teal-100 text-teal-700',
    },
  ];

  const handleQuickRoomSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const clean = normalizeRoomCode(quickRoomInput);
    if (clean.length < 4) return;
    handleSelectOrCreateRoom(clean, clean);
    setQuickRoomInput('');
    setRoomMenuOpen(false);
    showToast(`Sala cambiada a ${clean}`);
  };

  return (
    <div
      className={`min-h-screen text-zinc-900 ${isToolTab ? 'pb-28' : 'pb-44'}`}
    >
      {/* Clean Playus-style Top Bar */}
      <header
        className={`sticky top-0 z-30 ${teamTheme.headerBg} backdrop-blur-md border-b ${teamTheme.headerBorder} safe-top`}
      >
        <div className="max-w-2xl mx-auto px-4 py-2.5 flex items-center justify-between gap-2">
          {isHome ? (
            /* Room Dropdown Pill */
            <button
              type="button"
              onClick={() => setRoomMenuOpen((v) => !v)}
              className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-white border border-zinc-200/90 shadow-xs text-xs font-bold text-zinc-800 max-w-[60%]"
            >
              <span
                className={`w-2 h-2 rounded-full shrink-0 ${
                  remoteList.length > 0
                    ? 'bg-emerald-500 animate-pulse'
                    : connectionState === 'live'
                    ? 'bg-emerald-400'
                    : connectionState === 'polling'
                    ? 'bg-amber-400'
                    : 'bg-zinc-400'
                }`}
              />
              <span className="truncate font-mono">{state.roomConfig.roomCode}</span>
              <ChevronDown className="w-3.5 h-3.5 text-zinc-500 shrink-0" />
            </button>
          ) : (
            <div className="flex items-center gap-2 min-w-0">
              <button
                type="button"
                onClick={() => setSubTab('home')}
                className="inline-flex items-center gap-1 px-3 py-1.5 rounded-full bg-white border border-zinc-200/90 shadow-xs text-xs font-bold text-zinc-800 shrink-0"
              >
                <ChevronLeft className="w-3.5 h-3.5" />
                Inicio
              </button>
              <h1 className="text-sm font-extrabold tracking-tight text-zinc-900 truncate">
                {SECTION_TITLES[subTab]}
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
              onClick={() => {
                setUnreadRemoteCount(0);
                setModalTab('history');
                setModalOpen(true);
              }}
              title="Historial de notificaciones"
              className="relative p-2 rounded-full bg-white border border-zinc-200/90 text-zinc-700 shadow-xs"
            >
              <BellRing className="w-4 h-4" />
              {unreadRemoteCount > 0 && (
                <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-rose-500" />
              )}
            </button>

            <button
              type="button"
              onClick={() => {
                setModalTab('account');
                setModalOpen(true);
              }}
              title="Cuenta, respaldo y sala"
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white border border-zinc-200/90 shadow-xs text-xs font-bold text-zinc-800"
            >
              <span>@{state.activeProfile.username}</span>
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
                Cienes (100%)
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
                Shinies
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
                Mi lista
              </button>
              {remoteList.map(([id, snap]) => (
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

      {/* Room Quick Dropdown Popover */}
      {roomMenuOpen && (
        <div
          className="fixed inset-0 z-40 bg-zinc-950/25 backdrop-blur-[1px]"
          onClick={() => setRoomMenuOpen(false)}
        >
          <div
            className="max-w-sm mx-4 mt-16 bg-white border border-zinc-200 rounded-3xl p-4 shadow-2xl space-y-3"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <span className="text-xs font-extrabold uppercase tracking-wider text-zinc-400">
                Mis Salas
              </span>
              <button
                type="button"
                onClick={async () => {
                  await copyTextToClipboard(state.roomConfig.roomCode);
                  showToast(`Código ${state.roomConfig.roomCode} copiado`);
                }}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-zinc-100 text-[11px] font-semibold text-zinc-700"
              >
                <Copy className="w-3 h-3" />
                Copiar actual
              </button>
            </div>

            <div className="space-y-1.5 max-h-48 overflow-y-auto">
              {savedRooms.map((r) => {
                const isCurrent =
                  normalizeRoomCode(r.code) === normalizeRoomCode(state.roomConfig.roomCode);
                return (
                  <button
                    key={r.code}
                    type="button"
                    onClick={() => {
                      handleSelectOrCreateRoom(r.code, r.label);
                      setRoomMenuOpen(false);
                      showToast(`Conectando a ${r.code}`);
                    }}
                    className={`w-full px-3 py-2.5 rounded-2xl border flex items-center justify-between text-left transition ${
                      isCurrent
                        ? 'team-pill-active font-bold'
                        : 'bg-zinc-50 border-zinc-200/80 text-zinc-700 hover:bg-zinc-100'
                    }`}
                  >
                    <div className="min-w-0">
                      <div className="text-xs font-mono font-bold truncate">{r.code}</div>
                      {r.label && r.label !== r.code && (
                        <div className="text-[10px] opacity-75 truncate">{r.label}</div>
                      )}
                    </div>
                    {isCurrent && <Check className="w-4 h-4 shrink-0" />}
                  </button>
                );
              })}
            </div>

            <form onSubmit={handleQuickRoomSubmit} className="flex gap-1.5 pt-1 border-t border-zinc-100">
              <input
                type="text"
                value={quickRoomInput}
                onChange={(e) => setQuickRoomInput(e.target.value.toUpperCase())}
                placeholder="Unirse o crear sala..."
                className="flex-1 px-3 py-2 rounded-full bg-zinc-100 text-xs font-mono text-zinc-900 focus:outline-none focus:ring-2 focus:ring-zinc-300"
              />
              <button
                type="submit"
                className="px-3.5 py-2 rounded-full team-btn text-xs font-bold flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5" />
                Ir
              </button>
            </form>
          </div>
        </div>
      )}

      {/* Main Content */}
      <main className="max-w-2xl mx-auto px-4 py-4 space-y-4">
        {availableUpdate && (
          <div className="px-4 py-3 rounded-3xl bg-emerald-50 border border-emerald-200 text-xs flex items-center justify-between gap-2 shadow-xs">
            <div className="min-w-0 flex items-center gap-2">
              <ArrowDownCircle className="w-4 h-4 text-emerald-600 shrink-0" />
              <span className="font-bold text-emerald-900 truncate">
                {updateProgress
                  ? `Descargando v${availableUpdate.versionName}... ${updateProgress.percent}%`
                  : `Actualización v${availableUpdate.versionName} lista`}
              </span>
            </div>
            <button
              type="button"
              disabled={Boolean(updateProgress)}
              onClick={() => void handleInstallUpdate(availableUpdate.apkUrl)}
              className="shrink-0 px-3.5 py-1.5 rounded-full bg-emerald-600 disabled:opacity-50 text-white font-bold text-xs"
            >
              {updateProgress ? `${updateProgress.percent}%` : 'Actualizar'}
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
                  {/* Overlapping Avatars */}
                  <div className="flex -space-x-2.5 shrink-0">
                    <div
                      className={`w-11 h-11 rounded-full border-2 border-white flex items-center justify-center text-xs font-extrabold shadow-xs ${teamTheme.avatarBg}`}
                    >
                      {myInitials}
                    </div>
                    {remoteList.length > 0 ? (
                      remoteList.slice(0, 2).map(([id, snap]) => (
                        <div
                          key={id}
                          className="w-11 h-11 rounded-full border-2 border-white bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs font-extrabold shadow-xs"
                        >
                          {snap.profile.username.slice(0, 2).toUpperCase()}
                        </div>
                      ))
                    ) : (
                      <div className="w-11 h-11 rounded-full border-2 border-white bg-zinc-100 text-zinc-400 flex items-center justify-center">
                        <Users className="w-4 h-4" />
                      </div>
                    )}
                  </div>

                  <div className="min-w-0">
                    <div className="flex items-center gap-1.5">
                      {remoteList.length > 0 ? (
                        <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-bold">
                          <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
                          Conectado en vivo
                        </span>
                      ) : (
                        <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-zinc-100 text-zinc-600 text-[10px] font-bold">
                          {connectionState === 'live' ? (
                            <Wifi className="w-3 h-3 text-emerald-500" />
                          ) : (
                            <WifiOff className="w-3 h-3 text-zinc-400" />
                          )}
                          {connectionState === 'live' ? 'Sala lista' : 'Conectando...'}
                        </span>
                      )}
                    </div>
                    <div className="text-sm font-extrabold text-zinc-900 truncate mt-0.5">
                      {remoteList.length > 0
                        ? `Con ${remoteList.map(([, s]) => s.profile.username).join(', ')}`
                        : `Sala ${state.roomConfig.roomCode}`}
                    </div>
                    <div className="text-[11px] text-zinc-500 truncate">
                      {remoteList.length > 0
                        ? `${remoteList[0][1].profile.city || 'Conectado'} · Sincronizado`
                        : 'Comparte el código para conectar en tiempo real'}
                    </div>
                  </div>
                </div>

                {remoteList.length === 0 && (
                  <button
                    type="button"
                    onClick={async () => {
                      await copyTextToClipboard(state.roomConfig.roomCode);
                      showToast(`Código ${state.roomConfig.roomCode} copiado`);
                    }}
                    className="shrink-0 px-3 py-1.5 rounded-full bg-zinc-100 hover:bg-zinc-200 text-zinc-800 text-xs font-bold flex items-center gap-1"
                  >
                    <Copy className="w-3.5 h-3.5" />
                    Invitar
                  </button>
                )}
              </div>

              {/* Owner Switcher Pills (Mi lista vs Amigo) */}
              <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pt-1">
                <button
                  type="button"
                  onClick={() => setSelectedOwnerId('me')}
                  className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                    selectedOwnerId === 'me'
                      ? 'bg-zinc-900 text-white border-zinc-900'
                      : 'bg-zinc-100 text-zinc-700 border-transparent'
                  }`}
                >
                  Mi lista ({state.activeProfile.username})
                </button>
                {remoteList.map(([id, snap]) => (
                  <button
                    key={id}
                    type="button"
                    onClick={() => {
                      setSelectedOwnerId(id);
                      setUnreadRemoteCount(0);
                    }}
                    className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border flex items-center gap-1.5 transition ${
                      selectedOwnerId === id
                        ? 'bg-emerald-600 text-white border-emerald-600'
                        : 'bg-emerald-50 text-emerald-800 border-emerald-200'
                    }`}
                  >
                    <span className="w-2 h-2 rounded-full bg-emerald-400" />
                    {snap.profile.username} ({snap.profile.city})
                  </button>
                ))}
              </div>
            </div>

            {/* 3 Playus-style Pastel Stat Tiles */}
            <div className="grid grid-cols-3 gap-2.5">
              <button
                type="button"
                onClick={() => {
                  setCategory('hundo');
                  setSubTab('pokedex');
                }}
                className="rounded-3xl bg-indigo-100/80 border border-indigo-200/70 p-3.5 text-center transition active:scale-95"
              >
                <div className="text-2xl font-black text-indigo-700 leading-none">{hundoCount}</div>
                <div className="text-[11px] font-semibold text-indigo-950/75 mt-1.5 leading-tight">
                  Cienes 100%
                </div>
              </button>

              <button
                type="button"
                onClick={() => {
                  setCategory('shiny');
                  setSubTab('pokedex');
                }}
                className="rounded-3xl bg-amber-100/85 border border-amber-200/70 p-3.5 text-center transition active:scale-95"
              >
                <div className="text-2xl font-black text-amber-600 leading-none">{shinyCount}</div>
                <div className="text-[11px] font-semibold text-amber-950/75 mt-1.5 leading-tight">
                  Shinies
                </div>
              </button>

              <button
                type="button"
                onClick={() => setRoomMenuOpen(true)}
                className="rounded-3xl bg-emerald-100/80 border border-emerald-200/70 p-3.5 text-center transition active:scale-95"
              >
                <div className="text-2xl font-black text-emerald-700 leading-none">
                  {remoteList.length + 1}
                </div>
                <div className="text-[11px] font-semibold text-emerald-950/75 mt-1.5 leading-tight">
                  En sala
                </div>
              </button>
            </div>

            {/* Playus-style Centered Segmented Switch (Cienes 100% | Shinies) */}
            <div className="flex justify-center">
              <div className="inline-flex p-1 rounded-full bg-zinc-200/80 border border-zinc-300/40">
                <button
                  type="button"
                  onClick={() => setCategory('hundo')}
                  className={`px-5 py-1.5 rounded-full text-xs font-bold transition ${
                    category === 'hundo'
                      ? 'segmented-active shadow-xs'
                      : 'text-zinc-600'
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
                      : 'text-zinc-600'
                  }`}
                >
                  Shinies
                </button>
              </div>
            </div>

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

            {/* 2-Column Playus Visual Menu Grid */}
            <div className="grid grid-cols-2 gap-3">
              {menuCards.map((card) => {
                const Icon = card.icon;
                return (
                  <button
                    key={card.key}
                    type="button"
                    onClick={() => setSubTab(card.key)}
                    className="soft-card rounded-3xl p-4 text-left flex flex-col gap-3 hover:border-zinc-300 transition active:scale-[0.98]"
                  >
                    <div
                      className={`w-11 h-11 rounded-2xl flex items-center justify-center ${card.pastel}`}
                    >
                      <Icon className="w-5 h-5" />
                    </div>
                    <div>
                      <div className="text-sm font-extrabold text-zinc-900">{card.title}</div>
                      <div className="text-[11px] text-zinc-500 mt-0.5">{card.subtitle}</div>
                    </div>
                  </button>
                );
              })}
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

        {subTab === 'pokedex' && (
          <PokedexGrid
            config={activeCategoryState.filter}
            category={category}
            readOnly={isReadOnly}
            onChange={updateActiveFilter}
            onRequestImportCode={() => setImportModalTrigger((n) => n + 1)}
          />
        )}

        {subTab === 'vivillon' && (
          <VivillonPanel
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
                    [key]: {
                      ...prev[key],
                      formsObtained: {
                        ...(prev[key].formsObtained ?? {}),
                        [formId]: nextObtained,
                      },
                      updatedAt: Date.now(),
                      lastChangeNote: `${label} ${nextObtained ? 'obtenido' : 'marcado como pendiente'}`,
                    },
                  };
                },
                `Forma (${category === 'hundo' ? '100%' : 'Shiny'}): ${label} -> ${nextObtained ? 'Ya lo tengo' : 'Me falta'}`,
                category
              );
            }}
            onChangeFilter={updateActiveFilter}
          />
        )}

        {subTab === 'iv' && (
          <CalcyPanel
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
            onToast={showToast}
          />
        )}

        {subTab === 'tags' && (
          <TagsAndFiltersPanel
            config={activeCategoryState.filter}
            readOnly={isReadOnly}
            onChange={updateActiveFilter}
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
      </main>

      {/* Live Toast */}
      {toast && (
        <div className="fixed top-16 inset-x-4 z-50 flex justify-center pointer-events-none">
          <div className="px-4 py-2 rounded-full bg-zinc-900 text-white text-xs font-semibold shadow-xl">
            {toast}
          </div>
        </div>
      )}

      {/* Pokémon HOME-style Full-Screen Quick Menu Overlay (Dark Team-Tinted) */}
      {radialMenuOpen && (
        <div
          className="fixed inset-0 z-50 bg-black/82 backdrop-blur-md flex flex-col items-center justify-end pb-8 px-6"
          onClick={() => setRadialMenuOpen(false)}
        >
          <div
            className="w-full max-w-sm space-y-6"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="text-center">
              <div className="text-xs font-extrabold uppercase tracking-widest text-zinc-400">
                Menú rápido
              </div>
              <div className="text-lg font-black text-zinc-900 mt-0.5">
                {state.activeProfile.username} · {state.roomConfig.roomCode}
              </div>
            </div>

            <div className="grid grid-cols-3 gap-4">
              {[
                { label: 'Pokédex', icon: Grid, bg: 'bg-sky-100 text-sky-700', onClick: () => setSubTab('pokedex') },
                { label: 'Vivillon', icon: Bug, bg: 'bg-emerald-100 text-emerald-700', onClick: () => setSubTab('vivillon') },
                { label: 'Unown', icon: HelpCircle, bg: 'bg-violet-100 text-violet-700', onClick: () => setSubTab('unown') },
                { label: 'Formas', icon: Layers, bg: 'bg-amber-100 text-amber-700', onClick: () => setSubTab('forms') },
                { label: 'Disfraces', icon: Shirt, bg: 'bg-rose-100 text-rose-700', onClick: () => setSubTab('costumes') },
                { label: 'Filtros', icon: SlidersHorizontal, bg: 'bg-teal-100 text-teal-700', onClick: () => setSubTab('tags') },
                { label: 'IV', icon: Gauge, bg: 'bg-blue-100 text-blue-700', onClick: () => setSubTab('iv') },
                { label: 'XXL', icon: Trophy, bg: 'bg-yellow-100 text-yellow-700', onClick: () => setSubTab('xxl') },
                {
                  label: 'Ajustes',
                  icon: Settings,
                  bg: 'bg-zinc-200 text-zinc-700',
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
                    className="flex flex-col items-center gap-1.5 transition active:scale-95"
                  >
                    <div
                      className={`w-14 h-14 rounded-full flex items-center justify-center shadow-sm border border-white ${item.bg}`}
                    >
                      <Icon className="w-6 h-6" />
                    </div>
                    <span className="text-xs font-bold text-zinc-800">{item.label}</span>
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

      {/* Automatic Update Available Popup Modal */}
      {availableUpdate && dismissedUpdateVersion !== availableUpdate.versionName && (
        <div className="fixed inset-0 z-50 bg-zinc-950/45 backdrop-blur-xs flex items-center justify-center p-4">
          <div className="w-full max-w-sm bg-white border border-zinc-200 rounded-3xl p-5 space-y-4 shadow-2xl">
            <div className="flex items-center gap-3">
              <div className="w-11 h-11 rounded-2xl bg-emerald-100 text-emerald-700 flex items-center justify-center shrink-0">
                <ArrowDownCircle className="w-6 h-6" />
              </div>
              <div>
                <h3 className="text-sm font-extrabold text-zinc-900">
                  Nueva actualización disponible
                </h3>
                <p className="text-xs text-zinc-500 font-mono">
                  v{appVersion.versionName} → v{availableUpdate.versionName}
                </p>
              </div>
            </div>

            {availableUpdate.changelog && (
              <div className="p-3 rounded-2xl bg-zinc-50 border border-zinc-200 text-xs text-zinc-700 max-h-40 overflow-y-auto whitespace-pre-line">
                {availableUpdate.changelog}
              </div>
            )}

            {updateProgress && (
              <div className="space-y-1">
                <div className="flex justify-between text-[11px] font-mono text-emerald-700">
                  <span>Descargando APK...</span>
                  <span>{updateProgress.percent}%</span>
                </div>
                <div className="w-full h-2 rounded-full bg-zinc-200 overflow-hidden">
                  <div
                    className="h-full bg-emerald-500 transition-all"
                    style={{ width: `${updateProgress.percent}%` }}
                  />
                </div>
              </div>
            )}

            <div className="flex gap-2">
              <button
                type="button"
                disabled={Boolean(updateProgress)}
                onClick={() => setDismissedUpdateVersion(availableUpdate.versionName)}
                className="px-4 py-2.5 rounded-full bg-zinc-100 text-zinc-700 text-xs font-semibold"
              >
                Más tarde
              </button>
              <button
                type="button"
                disabled={Boolean(updateProgress)}
                onClick={() => void handleInstallUpdate(availableUpdate.apkUrl)}
                className="flex-1 py-2.5 rounded-full bg-emerald-600 disabled:opacity-50 text-white font-extrabold text-xs"
              >
                {updateProgress
                  ? `Descargando (${updateProgress.percent}%)...`
                  : 'Descargar e instalar'}
              </button>
            </div>
          </div>
        </div>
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
                onImportCode={(nextConfig, warnings) => {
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

          {/* Playus Floating Pill Navigation + Pokémon HOME circular Menu Button */}
          <nav
            aria-label="Navegación principal"
            className="pointer-events-auto flex items-center gap-2 px-3 w-full max-w-md justify-center"
          >
            <div className="flex-1 flex items-center p-1.5 rounded-full bg-zinc-200/90 backdrop-blur-xl border border-white/70 shadow-lg">
              <button
                type="button"
                onClick={() => setSubTab('home')}
                className={`flex-1 py-2 px-3 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 transition ${
                  !isToolTab
                    ? 'segmented-active shadow-sm'
                    : 'text-zinc-600 hover:text-zinc-900'
                }`}
              >
                <Home className="w-4 h-4" />
                <span>Inicio</span>
              </button>

              <button
                type="button"
                onClick={() => setSubTab('iv')}
                className={`flex-1 py-2 px-3 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 transition ${
                  subTab === 'iv'
                    ? 'segmented-active shadow-sm'
                    : 'text-zinc-600 hover:text-zinc-900'
                }`}
              >
                <Gauge className="w-4 h-4" />
                <span>IV</span>
              </button>

              <button
                type="button"
                onClick={() => setSubTab('xxl')}
                className={`flex-1 py-2 px-3 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 transition ${
                  subTab === 'xxl'
                    ? 'segmented-active shadow-sm'
                    : 'text-zinc-600 hover:text-zinc-900'
                }`}
              >
                <Trophy className="w-4 h-4" />
                <span>XXL</span>
              </button>
            </div>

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

      {/* Room Sync, Account, Backup & History Modal */}
      <SyncAndAccountModal
        open={modalOpen}
        initialTab={modalTab}
        profile={state.activeProfile}
        roomConfig={state.roomConfig}
        savedRooms={savedRooms}
        connectionState={connectionState}
        connectionMessage={connectionMessage}
        settings={state.settings}
        activityLog={state.activityLog}
        backupJsonString={backupJsonString}
        appVersion={appVersion}
        availableUpdate={availableUpdate}
        checkingUpdate={checkingUpdate}
        updateProgress={updateProgress}
        updateStatusMsg={updateStatusMsg}
        onCheckUpdate={(src) => void handleCheckUpdate(src, false)}
        onInstallUpdate={(url) => void handleInstallUpdate(url)}
        onClose={() => setModalOpen(false)}
        onSelectOrCreateRoom={handleSelectOrCreateRoom}
        onDeleteSavedRoom={handleDeleteSavedRoom}
        onForceSyncNow={() => {
          const snap = buildMySnapshot(state);
          if (snap && syncClientRef.current) {
            void syncClientRef.current.pushSnapshot(snap);
            void syncClientRef.current.fetchOnce();
            showToast('Sincronizando con la sala...');
          }
        }}
        onUpdateSettings={(next) => {
          setState((prev) => {
            const updated = { ...prev, settings: next };
            // If updateSourceUrl changed, broadcast to room so friend also receives the update channel
            if (next.updateSourceUrl !== prev.settings.updateSourceUrl && syncClientRef.current) {
              const snap = buildMySnapshot(updated);
              if (snap) void syncClientRef.current.pushSnapshot(snap);
            }
            return updated;
          });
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
          setState((prev) => ({ ...prev, activeProfile: null }));
        }}
        onToast={showToast}
      />
    </div>
  );
}
