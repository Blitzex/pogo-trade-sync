import React, { useEffect, useState } from 'react';
import {
  X,
  Wifi,
  Share2,
  Download,
  Upload,
  Bell,
  LogOut,
  RefreshCw,
  Shield,
  History,
  Check,
  Copy,
  Plus,
  Lock,
  Sparkles,
  ArrowDownCircle,
  Trash2,
  Sun,
  Moon,
} from 'lucide-react';
import type {
  AccountBackupPayload,
  ActivityLogEntry,
  AppSettings,
  SavedRoomEntry,
  SyncRoomConfig,
  TrainerProfile,
  TrainerTeam,
} from '../types/appTypes';
import { type ConnectionState } from '../sync/syncEngine';
import { generateFriendlyRoomCode, normalizeRoomCode } from '../sync/roomCrypto';
import {
  copyTextToClipboard,
  parseAndValidateBackup,
  shareTextNative,
} from '../services/storageService';
import { sendUpdateNotification } from '../services/notificationService';
import {
  getBackgroundUpdaterStatus,
  openAppBatterySettings,
  runBackgroundUpdaterCheckNow,
  type AppVersionInfo,
  type BackgroundUpdaterStatus,
  type DownloadProgressEvent,
  type RemoteUpdateInfo,
} from '../services/updaterService';
import { TEAM_THEMES } from '../theme/teamTheme';
import { parseChangelogItems } from './UpdateChangelogModal';
import { APP_INFO } from '../config/appInfo';
import { ES_STRINGS } from '../i18n/es';
import { TutorialsSettingsSection } from '../features/tutorials/TutorialsSettingsSection';
import {
  clearDiagnosticTelemetry,
  exportDiagnosticTelemetryJsonl,
  flushDiagnosticTelemetryNow,
  getDiagnosticTelemetryCount,
} from '../services/telemetryService';
import {
  changeAccountPassword,
  isSessionLinkedToProfile,
  type AccountSession,
} from '../services/accountAuthService';

interface SyncAndAccountModalProps {
  open: boolean;
  initialTab: 'sync' | 'account' | 'history';
  profile: TrainerProfile;
  roomConfig: SyncRoomConfig;
  savedRooms: SavedRoomEntry[];
  connectionState: ConnectionState;
  connectionMessage: string;
  settings: AppSettings;
  activityLog: ActivityLogEntry[];
  backupJsonString: string;
  currentBackupPayload?: AccountBackupPayload;
  accountSession?: AccountSession | null;
  onOpenPasswordSetup?: () => void;
  onSyncCloudVaultNow?: () => Promise<void>;
  onAccountSessionUpdated?: (session: AccountSession) => void;
  appVersion: AppVersionInfo;
  availableUpdate: RemoteUpdateInfo | null;
  checkingUpdate: boolean;
  updateProgress: DownloadProgressEvent | null;
  updateStatusMsg: string | null;
  onCheckUpdate: (sourceUrl: string) => void;
  onInstallUpdate: (apkUrl: string) => void;
  onClose: () => void;
  onSelectOrCreateRoom: (code: string, label?: string) => void;
  onDeleteSavedRoom: (code: string) => void;
  onForceSyncNow: () => void;
  onUpdateSettings: (next: AppSettings) => void;
  onUpdateProfile: (next: TrainerProfile) => void;
  onRestoreBackup: (payload: AccountBackupPayload) => void;
  onImportCustomFilter: (category: 'hundo' | 'shiny', rawCode: string) => void;
  onResetTutorials?: () => void;
  onResetCurrentLists: () => void;
  onLogout: () => void;
  onToast: (msg: string) => void;
}

export const SyncAndAccountModal: React.FC<SyncAndAccountModalProps> = ({
  open,
  initialTab,
  profile,
  roomConfig,
  savedRooms,
  connectionState,
  connectionMessage,
  settings,
  activityLog,
  backupJsonString,
  currentBackupPayload,
  accountSession,
  onOpenPasswordSetup,
  onSyncCloudVaultNow,
  onAccountSessionUpdated,
  appVersion,
  availableUpdate,
  checkingUpdate,
  updateProgress,
  updateStatusMsg,
  onCheckUpdate,
  onInstallUpdate,
  onClose,
  onSelectOrCreateRoom,
  onDeleteSavedRoom,
  onForceSyncNow,
  onUpdateSettings,
  onUpdateProfile,
  onRestoreBackup,
  onImportCustomFilter,
  onResetTutorials,
  onResetCurrentLists,
  onLogout,
  onToast,
}) => {
  const [tab, setTab] = useState<'sync' | 'account' | 'history'>(initialTab);
  const [joinCodeInput, setJoinCodeInput] = useState('');
  const [joinLabelInput, setJoinLabelInput] = useState('');
  const [copiedCode, setCopiedCode] = useState(false);
  const [telemetryCount, setTelemetryCount] = useState(0);
  const [sendingTelemetry, setSendingTelemetry] = useState(false);
  const [syncingVault, setSyncingVault] = useState(false);
  const [showChangePassword, setShowChangePassword] = useState(false);
  const [curPassInput, setCurPassInput] = useState('');
  const [newPassInput, setNewPassInput] = useState('');
  const [changingPass, setChangingPass] = useState(false);
  const [bgUpdaterStatus, setBgUpdaterStatus] = useState<BackgroundUpdaterStatus | null>(null);
  const [testingBgUpdater, setTestingBgUpdater] = useState(false);

  useEffect(() => {
    if (!open) return;
    void getDiagnosticTelemetryCount().then(setTelemetryCount);
    void getBackgroundUpdaterStatus().then(setBgUpdaterStatus);
  }, [open]);

  const [editUsername, setEditUsername] = useState(profile.username);
  const [editCity, setEditCity] = useState(profile.city);
  const [editLevel, setEditLevel] = useState(String(profile.trainerLevel ?? 40));
  const [editTeam, setEditTeam] = useState<TrainerTeam>(profile.team);
  const [newProtectedTag, setNewProtectedTag] = useState('');
  const [restoreText, setRestoreText] = useState('');
  const [updateSourceDraft, setUpdateSourceDraft] = useState(settings.updateSourceUrl ?? '');
  const [customFilterCategory, setCustomFilterCategory] = useState<'hundo' | 'shiny'>('hundo');
  const [customFilterCode, setCustomFilterCode] = useState('');

  useEffect(() => {
    setTab(initialTab);
  }, [initialTab, open]);

  useEffect(() => {
    setUpdateSourceDraft(settings.updateSourceUrl ?? '');
  }, [settings.updateSourceUrl]);

  useEffect(() => {
    setEditUsername(profile.username);
    setEditCity(profile.city);
    setEditLevel(String(profile.trainerLevel ?? 40));
    setEditTeam(profile.team);
  }, [profile]);

  if (!open) return null;

  const theme = TEAM_THEMES[profile.team];

  const handleCreateNewRoom = () => {
    const newCode = generateFriendlyRoomCode();
    onSelectOrCreateRoom(newCode, `Sala ${savedRooms.length + 1}`);
    onToast(`Nueva sala creada: ${newCode}`);
  };

  const handleJoinOrCreateByCode = (e: React.FormEvent) => {
    e.preventDefault();
    const norm = normalizeRoomCode(joinCodeInput);
    if (norm.length < 4) {
      onToast('El código de sala debe tener al menos 4 caracteres (ej: PIKA-7K4M).');
      return;
    }
    onSelectOrCreateRoom(norm, joinLabelInput.trim() || norm);
    setJoinCodeInput('');
    setJoinLabelInput('');
    onToast(`Conectado a la sala ${norm}`);
  };

  const handleCopyCode = async (code: string) => {
    await copyTextToClipboard(code);
    setCopiedCode(true);
    setTimeout(() => setCopiedCode(false), 1800);
    onToast(`Código ${code} copiado`);
  };

  const handleShareCode = async (code: string) => {
    const text = `Únete a mi sala de PoGO Trade Sync con el código: ${code}`;
    await copyTextToClipboard(code);
    await shareTextNative('Sala PoGO Trade Sync', text);
    onToast('Código listo para enviar por WhatsApp');
  };

  const handleExportBackupFile = async () => {
    try {
      const blob = new Blob([backupJsonString], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `pogo-trade-sync-${profile.id}-${new Date().toISOString().slice(0, 10)}.json`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    } catch {
      // fallback on WebView
    }
    await copyTextToClipboard(backupJsonString);
    onToast('Copia de seguridad exportada y copiada al portapapeles');
  };

  const handleShareBackup = async () => {
    await shareTextNative(`Respaldo PoGO Trade Sync (${profile.username})`, backupJsonString);
    onToast('Respaldo listo para guardar o enviarte por WhatsApp/Drive');
  };

  const handleRestoreFromText = () => {
    const res = parseAndValidateBackup(restoreText);
    if (!res.ok) {
      onToast(res.error);
      return;
    }
    onRestoreBackup(res.payload);
    setRestoreText('');
    onClose();
  };

  const handleRestoreFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const res = parseAndValidateBackup(String(reader.result ?? ''));
      if (!res.ok) {
        onToast(res.error);
        return;
      }
      onRestoreBackup(res.payload);
      onClose();
    };
    reader.readAsText(file);
  };

  const addProtectedTag = () => {
    const clean = newProtectedTag.replace(/^!+/, '').trim();
    if (!clean) return;
    if (!settings.protectedStorageTags.includes(clean)) {
      onUpdateSettings({
        ...settings,
        protectedStorageTags: [...settings.protectedStorageTags, clean],
      });
    }
    setNewProtectedTag('');
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/80 backdrop-blur-xs flex items-end sm:items-center justify-center p-2 sm:p-4"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg max-h-[90vh] bg-slate-900 border border-slate-700 rounded-2xl flex flex-col overflow-hidden shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className={`p-4 border-b ${theme.headerBorder} ${theme.headerBg} flex items-center justify-between`}>
          <div>
            <h2 className="text-sm font-bold">Salas y Cuenta</h2>
            <p className="text-xs text-slate-300">
              {profile.username} · Nv. {profile.trainerLevel ?? 40} · {theme.label} · {connectionMessage}
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg bg-slate-800/90 text-slate-300"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="grid grid-cols-3 border-b border-slate-800 bg-slate-950/60 text-xs font-semibold">
          <button
            type="button"
            onClick={() => setTab('sync')}
            className={`py-2.5 flex items-center justify-center gap-1.5 border-b-2 transition ${
              tab === 'sync'
                ? `border-current ${theme.accentText}`
                : 'border-transparent text-slate-400'
            }`}
          >
            <Wifi className="w-3.5 h-3.5" /> Mis Salas ({savedRooms.length})
          </button>
          <button
            type="button"
            onClick={() => setTab('account')}
            className={`py-2.5 flex items-center justify-center gap-1.5 border-b-2 transition ${
              tab === 'account'
                ? `border-current ${theme.accentText}`
                : 'border-transparent text-slate-400'
            }`}
          >
            <Shield className="w-3.5 h-3.5" /> Cuenta y App
          </button>
          <button
            type="button"
            onClick={() => setTab('history')}
            className={`py-2.5 flex items-center justify-center gap-1.5 border-b-2 transition ${
              tab === 'history'
                ? `border-current ${theme.accentText}`
                : 'border-transparent text-slate-400'
            }`}
          >
            <History className="w-3.5 h-3.5" /> Historial ({activityLog.length})
          </button>
        </div>

        <div className="p-4 overflow-y-auto space-y-4">
          {tab === 'sync' && (
            <>
              {/* Active Room Card */}
              <div className="p-4 rounded-2xl bg-slate-950/90 border border-slate-700/80 space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold text-slate-300 flex items-center gap-1.5">
                    <Lock className="w-3.5 h-3.5 text-emerald-400" />
                    Sala activa (cifrada por internet)
                  </span>
                  <div className="flex items-center gap-1.5">
                    <span
                      className={`text-[11px] font-bold ${
                        connectionState === 'live'
                          ? 'text-emerald-400'
                          : connectionState === 'connecting' || connectionState === 'polling'
                          ? 'text-amber-300'
                          : 'text-slate-400'
                      }`}
                    >
                      {connectionMessage}
                    </span>
                    <button
                      type="button"
                      onClick={onForceSyncNow}
                      className="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-cyan-300"
                      title="Sincronizar ahora"
                    >
                      <RefreshCw className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>

                <div className="py-2 px-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                  {roomConfig.roomName && roomConfig.roomName !== roomConfig.roomCode && (
                    <div className="text-xs font-extrabold text-slate-200 mb-0.5">
                      {roomConfig.roomName}
                    </div>
                  )}
                  <div className={`font-mono text-2xl font-black tracking-widest select-all ${theme.accentText}`}>
                    {roomConfig.roomCode}
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Pásale este código a tu amigo para sincronizar en tiempo real por Wi-Fi o datos.
                  </p>
                </div>

                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={() => handleCopyCode(roomConfig.roomCode)}
                    className="py-2.5 px-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-white text-xs font-bold flex items-center justify-center gap-1.5"
                  >
                    {copiedCode ? (
                      <Check className="w-4 h-4 text-emerald-400" />
                    ) : (
                      <Copy className="w-4 h-4" />
                    )}
                    {copiedCode ? 'Copiado' : 'Copiar código'}
                  </button>
                  <button
                    type="button"
                    onClick={() => handleShareCode(roomConfig.roomCode)}
                    className={`py-2.5 px-3 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 ${theme.primaryBtn}`}
                  >
                    <Share2 className="w-4 h-4" />
                    Enviar a mi amigo
                  </button>
                </div>
              </div>

              {/* All Saved Rooms List */}
              <div className="space-y-2">
                <div className="flex items-center justify-between">
                  <p className="text-xs font-bold text-slate-200">
                    Todas tus salas guardadas ({savedRooms.length})
                  </p>
                  <button
                    type="button"
                    onClick={handleCreateNewRoom}
                    className="text-xs font-bold text-emerald-300 hover:text-emerald-200 flex items-center gap-1"
                  >
                    <Sparkles className="w-3.5 h-3.5" /> Nueva sala
                  </button>
                </div>

                <div className="space-y-1.5">
                  {savedRooms.map((room) => {
                    const isActive =
                      normalizeRoomCode(room.code) === normalizeRoomCode(roomConfig.roomCode);
                    return (
                      <div
                        key={room.code}
                        className={`p-2.5 rounded-xl border flex items-center justify-between gap-2 transition ${
                          isActive
                            ? 'bg-emerald-950/35 border-emerald-500/55'
                            : 'bg-slate-950/70 border-slate-800'
                        }`}
                      >
                        <button
                          type="button"
                          onClick={() => {
                            if (!isActive) {
                              onSelectOrCreateRoom(room.code, room.label);
                              onToast(`Cambiado a sala ${room.code}`);
                            }
                          }}
                          className="flex-1 text-left min-w-0"
                        >
                          <div className="flex items-center gap-2">
                            <span className="font-bold text-sm text-slate-100 truncate">
                              {room.label || room.code}
                            </span>
                            {room.label && room.label !== room.code && (
                              <span className="font-mono text-[10px] text-slate-400 shrink-0">
                                {room.code}
                              </span>
                            )}
                            {isActive && (
                              <span className="px-1.5 py-0.5 rounded-full bg-emerald-500/25 text-emerald-200 text-[9px] font-bold">
                                Activa
                              </span>
                            )}
                          </div>
                          <div className="text-[11px] text-slate-400 truncate">{room.label}</div>
                        </button>

                        <div className="flex items-center gap-1 shrink-0">
                          <button
                            type="button"
                            onClick={() => handleShareCode(room.code)}
                            title="Compartir sala"
                            className="p-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-slate-300"
                          >
                            <Share2 className="w-3.5 h-3.5" />
                          </button>
                          {savedRooms.length > 1 && !isActive && (
                            <button
                              type="button"
                              onClick={() => onDeleteSavedRoom(room.code)}
                              title="Eliminar sala de la lista"
                              className="p-1.5 rounded-lg bg-slate-900 hover:bg-rose-950 text-slate-400 hover:text-rose-300"
                            >
                              <Trash2 className="w-3.5 h-3.5" />
                            </button>
                          )}
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>

              {/* Join or Create Custom Room Code */}
              <form
                onSubmit={handleJoinOrCreateByCode}
                className="p-3.5 rounded-2xl bg-slate-950/80 border border-slate-800 space-y-2.5"
              >
                <p className="text-xs font-bold text-slate-200">
                  Añadir o unirme a otra sala por código
                </p>
                <div className="grid grid-cols-2 gap-2">
                  <input
                    type="text"
                    value={joinCodeInput}
                    onChange={(e) => setJoinCodeInput(e.target.value.toUpperCase())}
                    placeholder="Código (ej: PIKA-7K4M)"
                    className="px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs font-mono uppercase tracking-wider focus:outline-none focus:border-cyan-400"
                  />
                  <input
                    type="text"
                    value={joinLabelInput}
                    onChange={(e) => setJoinLabelInput(e.target.value)}
                    placeholder="Nombre (ej: Sevilla)"
                    className="px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs focus:outline-none focus:border-cyan-400"
                  />
                </div>
                <button
                  type="submit"
                  className="w-full py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold"
                >
                  Conectar y guardar sala
                </button>
              </form>
            </>
          )}

          {tab === 'account' && (
            <>
              {/* App Visual Theme: Oscuro (Lujo Ball) vs Claro (Pokéball) */}
              <div className="bg-slate-950/70 border luxury-accent-border rounded-xl p-3 space-y-2">
                <div className="flex items-center justify-between gap-2">
                  <p className="text-xs font-bold text-slate-200">
                    {ES_STRINGS.theme.sectionTitle}
                  </p>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      onUpdateSettings({ ...settings, themeMode: 'dark' });
                      onToast('Tema Lujo activado');
                    }}
                    className={`py-2 px-2.5 rounded-xl border text-xs font-extrabold flex items-center justify-center gap-1.5 transition ${
                      (settings.themeMode ?? 'dark') === 'dark'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    <Moon className="w-3.5 h-3.5 shrink-0" />
                    <span>{ES_STRINGS.theme.darkLabel}</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      onUpdateSettings({ ...settings, themeMode: 'light' });
                      onToast('Tema Honor activado');
                    }}
                    className={`py-2 px-2.5 rounded-xl border text-xs font-extrabold flex items-center justify-center gap-1.5 transition ${
                      settings.themeMode === 'light'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    <Sun className="w-3.5 h-3.5 shrink-0" />
                    <span>{ES_STRINGS.theme.lightLabel}</span>
                  </button>
                </div>
                <p className="text-[10.5px] text-slate-400">{ES_STRINGS.theme.subtitle}</p>
              </div>

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <p className="text-xs font-bold text-slate-200">Tu perfil, nivel y equipo</p>
                <div className="grid grid-cols-3 gap-2">
                  <input
                    type="text"
                    value={editUsername}
                    onChange={(e) => setEditUsername(e.target.value)}
                    placeholder="Nombre"
                    className="px-2.5 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                  />
                  <input
                    type="text"
                    value={editCity}
                    onChange={(e) => setEditCity(e.target.value)}
                    placeholder="Ciudad"
                    className="px-2.5 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                  />
                  <input
                    type="number"
                    min={1}
                    max={80}
                    value={editLevel}
                    onChange={(e) => setEditLevel(e.target.value)}
                    placeholder="Nv. 1-80"
                    className="px-2.5 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs font-mono"
                  />
                </div>
                <div className="grid grid-cols-3 gap-1.5">
                  {(['mystic', 'valor', 'instinct'] as TrainerTeam[]).map((t) => {
                    const palette = TEAM_THEMES[t];
                    return (
                      <button
                        key={t}
                        type="button"
                        onClick={() => setEditTeam(t)}
                        className={`py-1.5 rounded-lg text-xs font-bold border transition ${
                          editTeam === t
                            ? palette.activePill
                            : 'bg-slate-900 border-slate-800 text-slate-400'
                        }`}
                      >
                        {palette.label}
                      </button>
                    );
                  })}
                </div>
                <button
                  type="button"
                  onClick={() => {
                    if (editUsername.trim().length < 2) return;
                    const lvl = Math.max(1, Math.min(80, parseInt(editLevel, 10) || 50));
                    onUpdateProfile({
                      ...profile,
                      username: editUsername.trim(),
                      city: editCity.trim() || 'España',
                      trainerLevel: lvl,
                      team: editTeam,
                    });
                    onToast(`Perfil actualizado (Nv. ${lvl} · ${TEAM_THEMES[editTeam].label})`);
                  }}
                  className={`w-full py-2 rounded-lg text-xs font-bold ${theme.primaryBtn}`}
                >
                  Guardar perfil y tema de equipo
                </button>
              </div>

              {/* Paste Custom Pokémon GO Filter Code Anytime */}
              <div className="bg-slate-950/70 border border-purple-500/35 rounded-xl p-3 space-y-2.5">
                <p className="text-xs font-bold text-purple-300">
                  Poner mi código personalizado de Pokémon GO
                </p>
                <div className="grid grid-cols-2 gap-1.5">
                  <button
                    type="button"
                    onClick={() => setCustomFilterCategory('hundo')}
                    className={`py-1.5 rounded-lg text-xs font-bold border ${
                      customFilterCategory === 'hundo'
                        ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                        : 'bg-slate-900 border-slate-800 text-slate-400'
                    }`}
                  >
                    Cienes (100%)
                  </button>
                  <button
                    type="button"
                    onClick={() => setCustomFilterCategory('shiny')}
                    className={`py-1.5 rounded-lg text-xs font-bold border ${
                      customFilterCategory === 'shiny'
                        ? 'bg-amber-500/20 border-amber-400 text-amber-200'
                        : 'bg-slate-900 border-slate-800 text-slate-400'
                    }`}
                  >
                    Shinies
                  </button>
                </div>
                <textarea
                  rows={3}
                  value={customFilterCode}
                  onChange={(e) => setCustomFilterCode(e.target.value)}
                  placeholder="Pega aquí tu código de Pokémon GO (ej: 026,083,//kanto,...&!4*&!variocolor...)"
                  className="w-full p-2.5 rounded-lg bg-slate-900 border border-slate-700 text-xs font-mono focus:outline-none focus:border-purple-400"
                />
                <button
                  type="button"
                  disabled={!customFilterCode.trim()}
                  onClick={() => {
                    if (!customFilterCode.trim()) return;
                    onImportCustomFilter(customFilterCategory, customFilterCode);
                    setCustomFilterCode('');
                    onClose();
                  }}
                  className="w-full py-2 rounded-xl bg-purple-600 hover:bg-purple-500 disabled:opacity-40 text-white text-xs font-bold"
                >
                  Cargar código en {customFilterCategory === 'hundo' ? 'Cienes (100%)' : 'Shinies'}
                </button>
              </div>

              {/* In-App OTA APK Self-Updater */}
              <div className="bg-slate-950/70 border border-cyan-500/30 rounded-xl p-3 space-y-2.5">
                <div className="flex items-center justify-between">
                  <p className="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                    <ArrowDownCircle className="w-4 h-4" />
                    Actualizaciones de la app
                  </p>
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                    v{appVersion.versionName} (#{appVersion.versionCode})
                  </span>
                </div>
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={updateSourceDraft}
                    onChange={(e) => setUpdateSourceDraft(e.target.value)}
                    placeholder="Blitzex/pogo-trade-sync"
                    className="flex-1 px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs font-mono"
                  />
                  <button
                    type="button"
                    disabled={checkingUpdate}
                    onClick={() => {
                      const clean = updateSourceDraft.trim();
                      onUpdateSettings({ ...settings, updateSourceUrl: clean });
                      if (clean) onCheckUpdate(clean);
                    }}
                    className="px-3 py-1.5 rounded-lg bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 text-xs font-bold shrink-0"
                  >
                    {checkingUpdate ? 'Buscando...' : 'Buscar'}
                  </button>
                </div>

                {updateStatusMsg && (
                  <p className="text-[11px] text-slate-300">{updateStatusMsg}</p>
                )}

                {updateProgress && (
                  <div className="space-y-1">
                    <div className="flex justify-between text-[10px] text-cyan-300 font-mono">
                      <span>Descargando actualización...</span>
                      <span>{updateProgress.percent}%</span>
                    </div>
                    <div className="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
                      <div
                        className="h-full bg-cyan-400 transition-all"
                        style={{ width: `${updateProgress.percent}%` }}
                      />
                    </div>
                  </div>
                )}

                {availableUpdate && (
                  <div className="p-2.5 rounded-xl bg-emerald-500/10 border border-emerald-500/35 space-y-2">
                    <div className="text-xs font-bold text-emerald-200">
                      Nueva versión disponible: {availableUpdate.versionName}
                    </div>
                    {availableUpdate.changelog && (() => {
                      const summaryItems = parseChangelogItems(availableUpdate.changelog).slice(0, 4);
                      if (summaryItems.length === 0) return null;
                      return (
                        <ul className="space-y-1 text-[11px] text-slate-300">
                          {summaryItems.map((item, idx) => (
                            <li key={idx} className="leading-snug">
                              <span className="font-bold text-emerald-300">{item.label}:</span>{' '}
                              {item.text}
                            </li>
                          ))}
                        </ul>
                      );
                    })()}
                    <button
                      type="button"
                      disabled={Boolean(updateProgress)}
                      onClick={() => onInstallUpdate(availableUpdate.apkUrl)}
                      className="w-full py-2 rounded-xl bg-emerald-500 hover:bg-emerald-400 disabled:opacity-50 text-slate-950 font-bold text-xs"
                    >
                      {updateProgress
                        ? `Descargando (${updateProgress.percent}%)...`
                        : 'Descargar e instalar ahora'}
                    </button>
                  </div>
                )}

                {bgUpdaterStatus && (
                  <div className="pt-2 border-t border-slate-800/80 space-y-2">
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-[11px] font-bold text-slate-200">
                        {ES_STRINGS.bgUpdater.title}
                      </span>
                      <button
                        type="button"
                        disabled={testingBgUpdater}
                        onClick={async () => {
                          setTestingBgUpdater(true);
                          try {
                            const fresh = await runBackgroundUpdaterCheckNow();
                            if (fresh) {
                              setBgUpdaterStatus(fresh);
                              if (fresh.lastCheckResult === 'notified') {
                                onToast('¡Notificación de actualización enviada!');
                              } else if (fresh.lastCheckResult === 'no_permission' || fresh.lastCheckResult === 'channel_muted') {
                                onToast('Activa las notificaciones de TradeSync PG en Android.');
                              } else if (fresh.lastCheckResult === 'no_network') {
                                onToast('Sin conexión al comprobar el servidor.');
                              } else {
                                onToast(`Chequeo OK (${fresh.lastRemoteVersion ? `v${fresh.lastRemoteVersion}` : 'al día'}).`);
                              }
                            }
                          } finally {
                            setTestingBgUpdater(false);
                          }
                        }}
                        className="px-2 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 disabled:opacity-50 text-[10px] font-semibold text-cyan-200"
                      >
                        {testingBgUpdater ? ES_STRINGS.bgUpdater.testingBtn : ES_STRINGS.bgUpdater.testNowBtn}
                      </button>
                    </div>

                    <div className="flex flex-wrap gap-1.5 text-[10px]">
                      <span
                        className={`px-2 py-0.5 rounded-full font-semibold ${
                          bgUpdaterStatus.notificationsGranted && bgUpdaterStatus.updateChannelEnabled
                            ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                            : 'bg-rose-500/15 text-rose-300 border border-rose-500/30'
                        }`}
                      >
                        {!bgUpdaterStatus.notificationsGranted
                          ? ES_STRINGS.bgUpdater.notifBlocked
                          : !bgUpdaterStatus.updateChannelEnabled
                            ? ES_STRINGS.bgUpdater.channelMuted
                            : ES_STRINGS.bgUpdater.notifOk}
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded-full font-semibold ${
                          bgUpdaterStatus.ignoringBatteryOptimizations
                            ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                            : 'bg-amber-500/15 text-amber-300 border border-amber-500/30'
                        }`}
                      >
                        {bgUpdaterStatus.ignoringBatteryOptimizations
                          ? ES_STRINGS.bgUpdater.batteryOk
                          : ES_STRINGS.bgUpdater.batteryRestricted}
                      </span>
                    </div>

                    <p className="text-[10px] text-slate-400">
                      {bgUpdaterStatus.lastCheckAtMs > 0
                        ? `${ES_STRINGS.bgUpdater.lastCheckPrefix}: ${new Date(
                            bgUpdaterStatus.lastCheckAtMs
                          ).toLocaleTimeString('es-ES', {
                            hour: '2-digit',
                            minute: '2-digit',
                          })} · ${
                            bgUpdaterStatus.lastCheckResult === 'notified'
                              ? 'Aviso enviado'
                              : bgUpdaterStatus.lastCheckResult === 'up_to_date'
                                ? `Al día${bgUpdaterStatus.lastRemoteVersion ? ` (v${bgUpdaterStatus.lastRemoteVersion})` : ''}`
                                : bgUpdaterStatus.lastCheckResult === 'already_notified'
                                  ? `Ya avisado (v${bgUpdaterStatus.lastRemoteVersion})`
                                  : bgUpdaterStatus.lastCheckResult === 'no_permission'
                                    ? 'Sin permiso de notificaciones'
                                    : bgUpdaterStatus.lastCheckResult === 'channel_muted'
                                      ? 'Canal de avisos silenciado'
                                      : 'Sin red'
                          }`
                        : ES_STRINGS.bgUpdater.lastCheckNever}
                    </p>

                    {(!bgUpdaterStatus.ignoringBatteryOptimizations ||
                      !bgUpdaterStatus.notificationsGranted ||
                      !bgUpdaterStatus.updateChannelEnabled) && (
                      <div className="p-2 rounded-lg bg-amber-500/10 border border-amber-500/25 space-y-1.5">
                        <p className="text-[10px] text-amber-200 leading-snug">
                          {ES_STRINGS.bgUpdater.hyperOsHint}
                        </p>
                        <button
                          type="button"
                          onClick={async () => {
                            await openAppBatterySettings();
                            setTimeout(() => {
                              void getBackgroundUpdaterStatus().then(setBgUpdaterStatus);
                            }, 1500);
                          }}
                          className="w-full py-1.5 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 border border-amber-400/40 text-amber-100 text-[11px] font-bold"
                        >
                          {ES_STRINGS.bgUpdater.openBatteryBtn}
                        </button>
                      </div>
                    )}
                  </div>
                )}
              </div>

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold flex items-center gap-1.5">
                    <Bell className="w-4 h-4 text-amber-400" />
                    Notificaciones cuando tu amigo actualice
                  </span>
                  <input
                    type="checkbox"
                    checked={settings.notificationsEnabled}
                    onChange={(e) =>
                      onUpdateSettings({ ...settings, notificationsEnabled: e.target.checked })
                    }
                    className="accent-cyan-500 w-4 h-4"
                  />
                </div>
                <button
                  type="button"
                  onClick={async () => {
                    await sendUpdateNotification(
                      'PoGO Trade Sync — Prueba',
                      '¡Las notificaciones en tiempo real están activas!'
                    );
                    onToast('Notificación de prueba enviada');
                  }}
                  className="text-xs text-amber-300 hover:text-amber-200 font-semibold"
                >
                  Enviar notificación de prueba
                </button>
              </div>

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2">
                <p className="text-xs font-bold text-slate-200">
                  Mis etiquetas protegidas (al copiar el código de mi amigo)
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {settings.protectedStorageTags.map((t) => (
                    <span
                      key={t}
                      className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-indigo-500/15 border border-indigo-400/40 text-[11px] font-mono text-indigo-200"
                    >
                      !{t}
                      <button
                        type="button"
                        onClick={() =>
                          onUpdateSettings({
                            ...settings,
                            protectedStorageTags: settings.protectedStorageTags.filter(
                              (x) => x !== t
                            ),
                          })
                        }
                      >
                        <X className="w-3 h-3" />
                      </button>
                    </span>
                  ))}
                </div>
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={newProtectedTag}
                    onChange={(e) => setNewProtectedTag(e.target.value)}
                    placeholder="Añadir etiqueta protegida..."
                    className="flex-1 px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs font-mono"
                  />
                  <button
                    type="button"
                    onClick={addProtectedTag}
                    className="px-3 py-1.5 rounded-lg bg-indigo-600 text-white text-xs font-bold flex items-center gap-1"
                  >
                    <Plus className="w-3 h-3" /> Añadir
                  </button>
                </div>
              </div>

              {/* Private Account & Encrypted Cloud Vault */}
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                {isSessionLinkedToProfile(accountSession ?? null, profile.username) ? (
                  <>
                    <div className="flex items-center justify-between gap-2">
                      <div className="min-w-0">
                        <p className="text-xs font-bold text-emerald-300 truncate">
                          Cuenta privada protegida (@{profile.username})
                        </p>
                        <p className="text-[10.5px] text-slate-400">
                          {accountSession?.lastVaultSyncAt
                            ? `Copia cifrada en la nube · ${new Date(accountSession.lastVaultSyncAt).toLocaleTimeString('es-ES', { hour: '2-digit', minute: '2-digit' })}`
                            : 'Vinculada con contraseña y cifrado privado'}
                        </p>
                      </div>
                      <button
                        type="button"
                        disabled={syncingVault}
                        onClick={async () => {
                          if (!onSyncCloudVaultNow) return;
                          setSyncingVault(true);
                          try {
                            await onSyncCloudVaultNow();
                          } finally {
                            setSyncingVault(false);
                          }
                        }}
                        className="px-2.5 py-1.5 rounded-lg bg-emerald-600/80 text-white text-[10.5px] font-bold shrink-0 disabled:opacity-50"
                      >
                        {syncingVault ? 'Guardando...' : 'Guardar nube'}
                      </button>
                    </div>

                    <button
                      type="button"
                      onClick={() => setShowChangePassword((v) => !v)}
                      className="text-[11px] font-bold text-indigo-300 underline"
                    >
                      {showChangePassword ? 'Cancelar cambio de contraseña' : 'Cambiar contraseña'}
                    </button>

                    {showChangePassword && (
                      <form
                        onSubmit={async (e) => {
                          e.preventDefault();
                          if (!currentBackupPayload) return;
                          setChangingPass(true);
                          try {
                            const res = await changeAccountPassword({
                              currentPassword: curPassInput,
                              newPassword: newPassInput,
                              currentBackup: currentBackupPayload,
                              serverUrl: settings.customBackendUrl,
                            });
                            if (!res.ok || !res.session) {
                              onToast(res.error || 'No se pudo cambiar la contraseña.');
                              return;
                            }
                            onAccountSessionUpdated?.(res.session);
                            setCurPassInput('');
                            setNewPassInput('');
                            setShowChangePassword(false);
                            onToast('Contraseña actualizada y bóveda re-cifrada.');
                          } finally {
                            setChangingPass(false);
                          }
                        }}
                        className="space-y-2 pt-1"
                      >
                        <input
                          type="password"
                          value={curPassInput}
                          onChange={(e) => setCurPassInput(e.target.value)}
                          placeholder="Contraseña actual"
                          className="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                          required
                        />
                        <input
                          type="password"
                          value={newPassInput}
                          onChange={(e) => setNewPassInput(e.target.value)}
                          placeholder="Nueva contraseña (mín. 6 caracteres)"
                          className="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                          required
                        />
                        <button
                          type="submit"
                          disabled={changingPass}
                          className="w-full py-1.5 rounded-lg bg-indigo-600 text-white text-xs font-bold disabled:opacity-50"
                        >
                          {changingPass ? 'Actualizando...' : 'Guardar nueva contraseña'}
                        </button>
                      </form>
                    )}
                  </>
                ) : (
                  <div className="space-y-2">
                    <p className="text-xs font-bold text-amber-300">
                      Perfil local sin contraseña (@{profile.username})
                    </p>
                    <p className="text-[11px] text-slate-400 leading-snug">
                      Asigna una contraseña para vincular tu perfil al servidor privado y guardar tus listas cifradas en la nube.
                    </p>
                    <button
                      type="button"
                      onClick={() => {
                        onClose();
                        onOpenPasswordSetup?.();
                      }}
                      className="w-full py-2 rounded-xl bg-amber-500 text-zinc-950 text-xs font-black"
                    >
                      Proteger mi cuenta con contraseña
                    </button>
                  </div>
                )}
              </div>

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <p className="text-xs font-bold text-emerald-300">
                  Respaldo local manual (.json)
                </p>
                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={handleExportBackupFile}
                    className="py-2 px-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center justify-center gap-1.5"
                  >
                    <Download className="w-3.5 h-3.5" /> Exportar .JSON
                  </button>
                  <button
                    type="button"
                    onClick={handleShareBackup}
                    className="py-2 px-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-semibold flex items-center justify-center gap-1.5"
                  >
                    <Copy className="w-3.5 h-3.5" /> Compartir
                  </button>
                </div>

                <label className="block text-center py-2 px-3 rounded-xl border border-dashed border-slate-700 hover:border-emerald-400 text-xs text-slate-300 cursor-pointer">
                  <Upload className="w-3.5 h-3.5 inline mr-1.5" />
                  Restaurar desde archivo .json
                  <input
                    type="file"
                    accept=".json,application/json"
                    onChange={handleRestoreFile}
                    className="hidden"
                  />
                </label>

                <div className="flex gap-2">
                  <input
                    type="text"
                    value={restoreText}
                    onChange={(e) => setRestoreText(e.target.value)}
                    placeholder="O pega JSON de respaldo aquí..."
                    className="flex-1 px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs font-mono"
                  />
                  <button
                    type="button"
                    onClick={handleRestoreFromText}
                    className="px-3 py-1.5 rounded-lg bg-slate-800 text-emerald-300 text-xs font-bold"
                  >
                    Restaurar
                  </button>
                </div>
              </div>

              {/* Share TradeSync PG via native Android share sheet */}
              <div className="bg-slate-950/70 border border-indigo-500/30 rounded-xl p-3 flex items-center justify-between gap-2">
                <div className="min-w-0">
                  <p className="text-xs font-bold text-indigo-300">{ES_STRINGS.app.shareButton}</p>
                  <p className="text-[11px] text-slate-400">
                    Envía el enlace de descarga por WhatsApp, Telegram o cualquier app.
                  </p>
                </div>
                <button
                  type="button"
                  onClick={async () => {
                    const shareBody = `${ES_STRINGS.app.shareText}\n${APP_INFO.releasesUrl}`;
                    await shareTextNative(ES_STRINGS.app.shareTitle, shareBody);
                    onToast(ES_STRINGS.app.shareSuccess);
                  }}
                  className="px-3 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold flex items-center gap-1.5 shrink-0"
                >
                  <Share2 className="w-3.5 h-3.5" />
                  Compartir
                </button>
              </div>

              {/* Interactive Tutorials Accordion + Reset */}
              <TutorialsSettingsSection
                onResetTutorials={() => {
                  onResetTutorials?.();
                  onToast(ES_STRINGS.tutorials.resetDone);
                }}
              />

              {/* Diagnostic Scanner Telemetry (JSONL opt-out for GDPR/Play Store) */}
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2">
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <p className="text-xs font-bold text-slate-200">
                      {ES_STRINGS.telemetry.settingsTitle}
                    </p>
                    <p className="text-[10.5px] text-slate-400 leading-snug mt-0.5">
                      {ES_STRINGS.telemetry.settingsSubtitle}
                    </p>
                  </div>
                </div>
                <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
                  <label className="flex items-center gap-2 text-xs text-slate-200 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={!settings.telemetryOptOut}
                      onChange={(e) =>
                        onUpdateSettings({
                          ...settings,
                          telemetryOptOut: !e.target.checked,
                        })
                      }
                      className="accent-emerald-500 w-4 h-4"
                    />
                    {ES_STRINGS.telemetry.enabledLabel}
                  </label>
                  <div className="flex flex-wrap items-center gap-1.5 shrink-0">
                    <button
                      type="button"
                      disabled={telemetryCount === 0 || sendingTelemetry}
                      onClick={async () => {
                        setSendingTelemetry(true);
                        try {
                          const res = await flushDiagnosticTelemetryNow({
                            backendMode: settings.backendMode,
                            customBackendUrl: settings.customBackendUrl,
                          });
                          if (res.flushed) {
                            setTelemetryCount(0);
                            onToast(`Enviados ${res.count} registros técnicos al servidor.`);
                          } else {
                            onToast('No se pudieron enviar ahora; siguen guardados en local.');
                          }
                        } finally {
                          setSendingTelemetry(false);
                        }
                      }}
                      className="px-2.5 py-1 rounded-lg bg-emerald-600/85 disabled:opacity-40 text-[10.5px] font-bold text-white"
                    >
                      {sendingTelemetry ? 'Enviando...' : 'Enviar ahora'}
                    </button>
                    <button
                      type="button"
                      disabled={telemetryCount === 0}
                      onClick={async () => {
                        const { count, jsonl } = await exportDiagnosticTelemetryJsonl();
                        if (count === 0 || !jsonl) {
                          onToast('No hay registros técnicos en cola todavía.');
                          return;
                        }
                        await shareTextNative(
                          `TradeSync PG · Telemetría OCR (${count})`,
                          jsonl
                        );
                        onToast(`Exportados ${count} registros JSONL`);
                      }}
                      className="px-2.5 py-1 rounded-lg bg-indigo-600/80 disabled:opacity-40 text-[10.5px] font-bold text-white"
                    >
                      Exportar JSONL
                    </button>
                    <button
                      type="button"
                      onClick={async () => {
                        await clearDiagnosticTelemetry();
                        setTelemetryCount(0);
                        onToast('Cola local de telemetría vaciada');
                      }}
                      className="px-2.5 py-1 rounded-lg bg-slate-800 text-[10.5px] font-bold text-slate-300"
                    >
                      {ES_STRINGS.telemetry.clearQueue} ({telemetryCount})
                    </button>
                  </div>
                </div>
              </div>

              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => {
                    onResetCurrentLists();
                    onClose();
                  }}
                  className="py-2.5 rounded-xl bg-amber-500/15 hover:bg-amber-500/25 border border-amber-500/40 text-amber-200 text-xs font-bold"
                >
                  Vaciar mis listas
                </button>
                <button
                  type="button"
                  onClick={onLogout}
                  className="py-2.5 rounded-xl bg-rose-500/15 hover:bg-rose-500/25 border border-rose-500/40 text-rose-200 text-xs font-bold flex items-center justify-center gap-1.5"
                >
                  <LogOut className="w-4 h-4" />
                  Cerrar sesión
                </button>
              </div>
            </>
          )}

          {tab === 'history' && (
            <div className="space-y-2">
              {activityLog.length === 0 ? (
                <p className="text-center text-xs text-slate-500 py-8">
                  Aún no hay cambios registrados en el historial.
                </p>
              ) : (
                activityLog.map((entry) => (
                  <div
                    key={entry.id}
                    className={`p-3 rounded-xl border text-xs ${
                      entry.isRemote
                        ? 'bg-cyan-950/30 border-cyan-500/35'
                        : 'bg-slate-950/60 border-slate-800'
                    }`}
                  >
                    <div className="flex items-center justify-between text-[10px] text-slate-400">
                      <span className="font-bold text-slate-200">
                        {entry.username} {entry.isRemote ? '(Remoto)' : '(Tú)'}
                      </span>
                      <span>
                        {new Date(entry.timestamp).toLocaleTimeString('es-ES', {
                          hour: '2-digit',
                          minute: '2-digit',
                        })}
                      </span>
                    </div>
                    <div className="mt-1 text-slate-200">{entry.summary}</div>
                  </div>
                ))
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
