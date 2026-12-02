import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Capacitor } from '@capacitor/core';
import { StatusBar } from '@capacitor/status-bar';
import {
  Sparkles,
  Award,
  Wifi,
  WifiOff,
  Users,
  Grid,
  Bug,
  SlidersHorizontal,
  Shirt,
  Undo2,
  Settings,
  BellRing,
  ArrowDownCircle,
  HelpCircle,
  Layers,
  Gauge,
  Trophy,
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
import type { CostumeItem, CostumeStatus } from './data/costumes';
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

type SubTab = 'pokedex' | 'vivillon' | 'unown' | 'forms' | 'costumes' | 'iv' | 'xxl' | 'tags';

export default function App() {
  const [state, setState] = useState<PersistedAppState>(createInitialAppState);
  const [hydrated, setHydrated] = useState(false);
  const [category, setCategory] = useState<FilterCategory>('hundo');
  const [selectedOwnerId, setSelectedOwnerId] = useState<string>('me');
  const [subTab, setSubTab] = useState<SubTab>('pokedex');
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
    const interval = setInterval(() => triggerCheckIfDue(false), 15 * 60_000);

    return () => {
      document.removeEventListener('visibilitychange', onVisibility);
      window.removeEventListener('focus', onFocus);
      window.removeEventListener('online', onOnline);
      clearInterval(interval);
    };
  }, [hydrated, state.settings.updateSourceUrl, handleCheckUpdate]);

  // Persist every state change automatically
  useEffect(() => {
    if (!hydrated) return;
    void savePersistedState(state);
  }, [state, hydrated]);

  // Apply full-app Team Color Theme to <html> and Android native StatusBar
  useEffect(() => {
    const team = state.activeProfile?.team ?? 'mystic';
    document.documentElement.dataset.team = team;
    if (Capacitor.isNativePlatform()) {
      const palette = getTeamTheme(team);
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

  return (
    <div className="min-h-screen bg-[#0b1020] text-slate-100 pb-36">
      {/* Top Header (tinted with user's Team Theme) */}
      <header
        className={`sticky top-0 z-30 ${teamTheme.headerBg} backdrop-blur-md border-b ${teamTheme.headerBorder} safe-top`}
      >
        <div className="max-w-3xl mx-auto px-3 pb-2.5 space-y-2.5">
          <div className="flex items-center justify-between gap-2">
            <div className="min-w-0">
              <div className="flex items-center gap-2">
                <h1 className="text-base font-extrabold tracking-tight truncate">
                  PoGO Trade Sync
                </h1>
                <button
                  type="button"
                  onClick={() => {
                    setModalTab('sync');
                    setModalOpen(true);
                  }}
                  className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold border ${
                    connectionState === 'live'
                      ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300'
                      : connectionState === 'polling'
                      ? 'bg-amber-500/15 border-amber-500/40 text-amber-200'
                      : connectionState === 'error'
                      ? 'bg-rose-500/15 border-rose-500/40 text-rose-200'
                      : 'bg-slate-800 border-slate-700 text-slate-300'
                  }`}
                >
                  {connectionState === 'live' || connectionState === 'polling' ? (
                    <Wifi className="w-3 h-3" />
                  ) : (
                    <WifiOff className="w-3 h-3" />
                  )}
                  {connectionState === 'live'
                    ? 'En vivo'
                    : connectionState === 'polling'
                    ? 'Sync'
                    : connectionState === 'error'
                    ? 'Reintentando'
                    : 'Conectar sala'}
                </button>
              </div>
              <p className="text-[11px] text-slate-300 truncate flex items-center gap-1.5">
                <span className="truncate">
                  {state.activeProfile.username} · Nv.{state.activeProfile.trainerLevel ?? 40} ·{' '}
                  {teamTheme.label} · Sala:
                </span>
                <button
                  type="button"
                  onClick={async () => {
                    await copyTextToClipboard(state.roomConfig.roomCode);
                    showToast(`Código de sala ${state.roomConfig.roomCode} copiado`);
                  }}
                  className={`font-mono font-bold ${teamTheme.accentText} underline decoration-dotted shrink-0`}
                  title="Toca para copiar el código de sala"
                >
                  {state.roomConfig.roomCode}
                </button>
              </p>
            </div>

            <div className="flex items-center gap-1.5 shrink-0">
              {!isReadOnly && undoStack.length > 0 && (
                <button
                  type="button"
                  onClick={handleUndo}
                  title="Deshacer último cambio"
                  className="p-2 rounded-xl bg-slate-900 border border-slate-800 text-slate-300 hover:text-white"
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
                className="relative p-2 rounded-xl bg-slate-900 border border-slate-800 text-slate-300 hover:text-white"
              >
                <BellRing className="w-4 h-4" />
                {unreadRemoteCount > 0 && (
                  <span className="absolute -top-1 -right-1 w-4 h-4 rounded-full bg-rose-500 text-white text-[9px] font-bold flex items-center justify-center">
                    {unreadRemoteCount}
                  </span>
                )}
              </button>

              <button
                type="button"
                onClick={() => {
                  setModalTab('account');
                  setModalOpen(true);
                }}
                title="Cuenta, respaldo y sala"
                className="p-2 rounded-xl bg-slate-900 border border-slate-800 text-slate-300 hover:text-white"
              >
                <Settings className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Primary Category Switch: Cienes (100%) vs Shinies */}
          <div className="grid grid-cols-2 gap-2">
            <button
              type="button"
              onClick={() => setCategory('hundo')}
              className={`py-2 px-3 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 border transition ${
                category === 'hundo'
                  ? teamTheme.activePill
                  : 'bg-slate-900 border-slate-800 text-slate-400 hover:text-slate-200'
              }`}
            >
              <Award className="w-4 h-4" />
              Cienes (100%)
            </button>
            <button
              type="button"
              onClick={() => setCategory('shiny')}
              className={`py-2 px-3 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 border transition ${
                category === 'shiny'
                  ? 'bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 border-transparent shadow-md shadow-amber-500/20'
                  : 'bg-slate-900 border-slate-800 text-slate-400 hover:text-slate-200'
              }`}
            >
              <Sparkles className="w-4 h-4" />
              Shinies
            </button>
          </div>

          {/* User Switcher: Mi Lista vs Amigos en Tiempo Real */}
          <div className="flex items-center gap-1.5 overflow-x-auto pb-0.5">
            <button
              type="button"
              onClick={() => setSelectedOwnerId('me')}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-bold border transition ${
                selectedOwnerId === 'me'
                  ? 'bg-slate-100 text-slate-950 border-white'
                  : 'bg-slate-900 text-slate-300 border-slate-800'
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
                className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-bold border flex items-center gap-1.5 transition ${
                  selectedOwnerId === id
                    ? 'bg-emerald-400 text-slate-950 border-emerald-300'
                    : 'bg-emerald-950/35 text-emerald-200 border-emerald-500/40'
                }`}
              >
                <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                {snap.profile.username} ({snap.profile.city})
              </button>
            ))}

            {remoteList.length === 0 && (
              <button
                type="button"
                onClick={() => {
                  setModalTab('sync');
                  setModalOpen(true);
                }}
                className="shrink-0 px-3 py-1.5 rounded-full text-xs font-medium bg-slate-900/70 border border-dashed border-slate-700 text-slate-400 hover:text-cyan-300 flex items-center gap-1"
              >
                <Users className="w-3.5 h-3.5" />
                Invitar amigo ({state.roomConfig.roomCode})
              </button>
            )}
          </div>

          {/* Sub-navigation */}
          <div className="flex gap-1 overflow-x-auto bg-slate-900/90 p-1 rounded-xl border border-slate-800">
            {([
              ['pokedex', 'Pokédex', Grid],
              ['vivillon', 'Vivillon', Bug],
              ['unown', 'Unown', HelpCircle],
              ['forms', 'Formas', Layers],
              ['costumes', 'Disfraces', Shirt],
              ['iv', 'IV Genie', Gauge],
              ['xxl', 'XXL', Trophy],
              ['tags', 'Filtros', SlidersHorizontal],
            ] as const).map(([key, label, Icon]) => (
              <button
                key={key}
                type="button"
                onClick={() => setSubTab(key)}
                className={`shrink-0 flex-1 min-w-[68px] py-1.5 px-2 rounded-lg text-[11px] font-bold flex items-center justify-center gap-1 transition ${
                  subTab === key
                    ? 'bg-slate-800 text-white shadow'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                {label}
              </button>
            ))}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-3xl mx-auto px-3 py-3 space-y-3">
        {availableUpdate && (
          <div className="p-3 rounded-2xl bg-gradient-to-r from-emerald-950/80 to-cyan-950/70 border border-emerald-400/50 text-xs flex items-center justify-between gap-2">
            <div className="min-w-0">
              <div className="font-bold text-emerald-200 flex items-center gap-1.5">
                <ArrowDownCircle className="w-4 h-4 shrink-0" />
                Actualización disponible ({availableUpdate.versionName})
              </div>
              <div className="text-[11px] text-slate-300 truncate">
                {updateProgress
                  ? `Descargando APK... ${updateProgress.percent}%`
                  : availableUpdate.changelog || 'Nueva versión lista para instalar desde la app'}
              </div>
            </div>
            <button
              type="button"
              disabled={Boolean(updateProgress)}
              onClick={() => void handleInstallUpdate(availableUpdate.apkUrl)}
              className="shrink-0 px-3 py-1.5 rounded-xl bg-emerald-400 hover:bg-emerald-300 disabled:opacity-50 text-slate-950 font-bold text-xs"
            >
              {updateProgress ? `${updateProgress.percent}%` : 'Actualizar'}
            </button>
          </div>
        )}

        {viewingRemote && (
          <div className="p-3 rounded-2xl bg-emerald-950/35 border border-emerald-500/40 text-xs flex items-center justify-between gap-2">
            <div>
              <div className="font-bold text-emerald-200">
                Viendo la lista en tiempo real de {viewingRemote.profile.username}
              </div>
              <div className="text-[11px] text-emerald-300/80">
                Última actualización:{' '}
                {new Date(activeCategoryState.updatedAt).toLocaleString('es-ES')}
                {activeCategoryState.lastChangeNote ? ` · ${activeCategoryState.lastChangeNote}` : ''}
              </div>
            </div>
            <span className="shrink-0 px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-200 text-[10px] font-bold">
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
        <div className="fixed top-20 inset-x-3 z-50 flex justify-center pointer-events-none">
          <div className="px-4 py-2.5 rounded-full bg-slate-900/95 border border-cyan-500/50 text-xs font-semibold text-cyan-100 shadow-2xl">
            {toast}
          </div>
        </div>
      )}

      {/* Automatic Update Available Popup Modal (unmissable when a newer GitHub release exists) */}
      {availableUpdate && dismissedUpdateVersion !== availableUpdate.versionName && (
        <div className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-center justify-center p-4">
          <div className="w-full max-w-sm bg-slate-900 border border-emerald-400/60 rounded-2xl p-5 space-y-4 shadow-2xl">
            <div className="flex items-center gap-3">
              <div className="w-11 h-11 rounded-2xl bg-emerald-500/20 border border-emerald-400/50 flex items-center justify-center text-emerald-300 shrink-0">
                <ArrowDownCircle className="w-6 h-6" />
              </div>
              <div>
                <h3 className="text-sm font-extrabold text-emerald-200">
                  Nueva actualización disponible
                </h3>
                <p className="text-xs text-slate-400 font-mono">
                  v{appVersion.versionName} → v{availableUpdate.versionName}
                </p>
              </div>
            </div>

            {availableUpdate.changelog && (
              <div className="p-3 rounded-xl bg-slate-950/90 border border-slate-800 text-xs text-slate-300 max-h-40 overflow-y-auto whitespace-pre-line">
                {availableUpdate.changelog}
              </div>
            )}

            {updateProgress && (
              <div className="space-y-1">
                <div className="flex justify-between text-[11px] font-mono text-emerald-300">
                  <span>Descargando APK...</span>
                  <span>{updateProgress.percent}%</span>
                </div>
                <div className="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
                  <div
                    className="h-full bg-emerald-400 transition-all"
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
                className="px-3.5 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-semibold"
              >
                Más tarde
              </button>
              <button
                type="button"
                disabled={Boolean(updateProgress)}
                onClick={() => void handleInstallUpdate(availableUpdate.apkUrl)}
                className="flex-1 py-2.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 disabled:opacity-50 text-slate-950 font-extrabold text-xs"
              >
                {updateProgress
                  ? `Descargando (${updateProgress.percent}%)...`
                  : 'Descargar e instalar ahora'}
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Sticky Bottom Export/Import Bar */}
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
          updateActiveFilter(nextConfig, `Importado filtro (${nextConfig.dexEntries.length} Pokémon)`);
          showToast(
            warnings.length > 0
              ? `Importado (${nextConfig.dexEntries.length} Pokémon) · ${warnings[0]}`
              : `Código importado (${nextConfig.dexEntries.length} Pokémon)`
          );
        }}
        onToast={showToast}
      />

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
