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
  ChevronDown,
  Lock,
  Sparkles,
  ArrowDownCircle,
} from 'lucide-react';
import type {
  AccountBackupPayload,
  ActivityLogEntry,
  AppSettings,
  SyncMode,
  SyncRoomConfig,
  TrainerProfile,
} from '../types/appTypes';
import {
  decodeRoomInviteCode,
  encodeRoomInviteCode,
  type ConnectionState,
} from '../sync/syncEngine';
import { generateFriendlyRoomCode, normalizeRoomCode } from '../sync/roomCrypto';
import {
  copyTextToClipboard,
  parseAndValidateBackup,
  shareTextNative,
} from '../services/storageService';
import { sendUpdateNotification } from '../services/notificationService';
import type {
  AppVersionInfo,
  DownloadProgressEvent,
  RemoteUpdateInfo,
} from '../services/updaterService';

interface SyncAndAccountModalProps {
  open: boolean;
  initialTab: 'sync' | 'account' | 'history';
  profile: TrainerProfile;
  roomConfig: SyncRoomConfig;
  connectionState: ConnectionState;
  connectionMessage: string;
  settings: AppSettings;
  activityLog: ActivityLogEntry[];
  backupJsonString: string;
  appVersion: AppVersionInfo;
  availableUpdate: RemoteUpdateInfo | null;
  checkingUpdate: boolean;
  updateProgress: DownloadProgressEvent | null;
  updateStatusMsg: string | null;
  onCheckUpdate: (sourceUrl: string) => void;
  onInstallUpdate: (apkUrl: string) => void;
  onClose: () => void;
  onSaveRoomConfig: (cfg: SyncRoomConfig) => void;
  onForceSyncNow: () => void;
  onUpdateSettings: (next: AppSettings) => void;
  onUpdateProfile: (next: TrainerProfile) => void;
  onRestoreBackup: (payload: AccountBackupPayload) => void;
  onImportCustomFilter: (category: 'hundo' | 'shiny', rawCode: string) => void;
  onResetCurrentLists: () => void;
  onLogout: () => void;
  onToast: (msg: string) => void;
}

export const SyncAndAccountModal: React.FC<SyncAndAccountModalProps> = ({
  open,
  initialTab,
  profile,
  roomConfig,
  connectionState,
  connectionMessage,
  settings,
  activityLog,
  backupJsonString,
  appVersion,
  availableUpdate,
  checkingUpdate,
  updateProgress,
  updateStatusMsg,
  onCheckUpdate,
  onInstallUpdate,
  onClose,
  onSaveRoomConfig,
  onForceSyncNow,
  onUpdateSettings,
  onUpdateProfile,
  onRestoreBackup,
  onImportCustomFilter,
  onResetCurrentLists,
  onLogout,
  onToast,
}) => {
  const [tab, setTab] = useState<'sync' | 'account' | 'history'>(initialTab);
  const [joinCodeInput, setJoinCodeInput] = useState('');
  const [copiedCode, setCopiedCode] = useState(false);

  const [showAdvanced, setShowAdvanced] = useState(
    roomConfig.mode === 'firebase' || roomConfig.mode === 'custom'
  );
  const [advMode, setAdvMode] = useState<SyncMode>(roomConfig.mode);
  const [endpointUrl, setEndpointUrl] = useState(roomConfig.endpointUrl);
  const [advRoomCode, setAdvRoomCode] = useState(roomConfig.roomCode);
  const [authSecret, setAuthSecret] = useState(roomConfig.authSecret ?? '');

  const [editUsername, setEditUsername] = useState(profile.username);
  const [editCity, setEditCity] = useState(profile.city);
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

  if (!open) return null;

  const currentInviteCode = encodeRoomInviteCode(roomConfig);

  const handleCreateNewInstantRoom = () => {
    const newCode = generateFriendlyRoomCode();
    onSaveRoomConfig({
      mode: 'instant',
      endpointUrl: '',
      roomCode: newCode,
      authSecret: '',
      pollIntervalMs: 8000,
    });
    setAdvMode('instant');
    setAdvRoomCode(newCode);
    onToast(`Nueva sala creada: ${newCode}`);
  };

  const handleJoinByCode = (e: React.FormEvent) => {
    e.preventDefault();
    const decoded = decodeRoomInviteCode(joinCodeInput);
    if (!decoded.ok) {
      onToast(decoded.error);
      return;
    }
    onSaveRoomConfig(decoded.config);
    setAdvMode(decoded.config.mode);
    setAdvRoomCode(decoded.config.roomCode);
    setEndpointUrl(decoded.config.endpointUrl);
    setJoinCodeInput('');
    onToast(`Conectado a la sala ${decoded.config.roomCode}`);
  };

  const handleCopyCode = async () => {
    await copyTextToClipboard(currentInviteCode);
    setCopiedCode(true);
    setTimeout(() => setCopiedCode(false), 1800);
    onToast(`Código ${currentInviteCode} copiado`);
  };

  const handleShareCode = async () => {
    const text =
      roomConfig.mode === 'instant'
        ? `Únete a mi sala de PoGO Trade Sync con el código: ${currentInviteCode}`
        : currentInviteCode;
    await copyTextToClipboard(currentInviteCode);
    await shareTextNative('Sala PoGO Trade Sync', text);
    onToast('Código listo para enviar por WhatsApp');
  };

  const handleSaveAdvanced = (e: React.FormEvent) => {
    e.preventDefault();
    onSaveRoomConfig({
      mode: advMode,
      endpointUrl: endpointUrl.trim(),
      roomCode:
        advMode === 'instant'
          ? normalizeRoomCode(advRoomCode) || generateFriendlyRoomCode()
          : advRoomCode.trim() || 'MADRID-SEVILLA',
      authSecret: authSecret.trim(),
      pollIntervalMs: 8000,
    });
    onToast('Modo de conexión actualizado');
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
        <div className="p-4 border-b border-slate-800 flex items-center justify-between">
          <div>
            <h2 className="text-sm font-bold">Sala en Tiempo Real y Cuenta</h2>
            <p className="text-xs text-slate-400">
              {profile.username} ({profile.city}) · {connectionMessage}
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg bg-slate-800 text-slate-300"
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
                ? 'border-cyan-400 text-cyan-300'
                : 'border-transparent text-slate-400'
            }`}
          >
            <Wifi className="w-3.5 h-3.5" /> Sala
          </button>
          <button
            type="button"
            onClick={() => setTab('account')}
            className={`py-2.5 flex items-center justify-center gap-1.5 border-b-2 transition ${
              tab === 'account'
                ? 'border-cyan-400 text-cyan-300'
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
                ? 'border-cyan-400 text-cyan-300'
                : 'border-transparent text-slate-400'
            }`}
          >
            <History className="w-3.5 h-3.5" /> Historial ({activityLog.length})
          </button>
        </div>

        <div className="p-4 overflow-y-auto space-y-4">
          {tab === 'sync' && (
            <>
              <div className="p-4 rounded-2xl bg-gradient-to-br from-slate-950 via-slate-900 to-cyan-950/40 border border-cyan-500/35 space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold text-slate-300 flex items-center gap-1.5">
                    <Lock className="w-3.5 h-3.5 text-emerald-400" />
                    Tu sala actual (cifrada)
                  </span>
                  <div className="flex items-center gap-1.5">
                    <span
                      className={`text-[11px] font-bold ${
                        connectionState === 'live'
                          ? 'text-emerald-400'
                          : connectionState === 'connecting' || connectionState === 'polling'
                          ? 'text-amber-300'
                          : connectionState === 'error'
                          ? 'text-rose-400'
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

                <div className="py-2 px-3 rounded-xl bg-slate-950/90 border border-slate-800 text-center">
                  <div className="font-mono text-2xl font-black tracking-widest text-cyan-300 select-all">
                    {roomConfig.roomCode}
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Pásale este código a tu amigo para conectar Madrid ↔ Sevilla sin crear cuentas ni salir de la app.
                  </p>
                </div>

                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={handleCopyCode}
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
                    onClick={handleShareCode}
                    className="py-2.5 px-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white text-xs font-bold flex items-center justify-center gap-1.5"
                  >
                    <Share2 className="w-4 h-4" />
                    Enviar a mi amigo
                  </button>
                </div>
              </div>

              <form
                onSubmit={handleJoinByCode}
                className="p-3.5 rounded-2xl bg-slate-950/80 border border-slate-800 space-y-2.5"
              >
                <p className="text-xs font-bold text-slate-200">
                  Unirme a una sala o escribir mi propio código de sala
                </p>
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={joinCodeInput}
                    onChange={(e) => setJoinCodeInput(e.target.value.toUpperCase())}
                    placeholder="Ej: PIKA-7K4M o MADRID-SEVILLA"
                    className="flex-1 px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-sm font-mono uppercase tracking-wider focus:outline-none focus:border-cyan-400"
                  />
                  <button
                    type="submit"
                    className="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold"
                  >
                    Conectar
                  </button>
                </div>
              </form>

              <button
                type="button"
                onClick={handleCreateNewInstantRoom}
                className="w-full py-2.5 px-3 rounded-xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700 text-xs font-semibold text-slate-200 flex items-center justify-center gap-2"
              >
                <Sparkles className="w-3.5 h-3.5 text-amber-400" />
                Crear una sala nueva con otro código
              </button>

              <div className="border-t border-slate-800 pt-2">
                <button
                  type="button"
                  onClick={() => setShowAdvanced((v) => !v)}
                  className="w-full flex items-center justify-between text-[11px] font-semibold text-slate-400 hover:text-slate-200 py-1"
                >
                  <span>Opciones avanzadas (Modo local / Servidor propio)</span>
                  <ChevronDown
                    className={`w-4 h-4 transition ${showAdvanced ? 'rotate-180' : ''}`}
                  />
                </button>

                {showAdvanced && (
                  <form onSubmit={handleSaveAdvanced} className="mt-3 space-y-2.5">
                    <div className="grid grid-cols-2 gap-1.5">
                      {([
                        ['instant', 'Instantánea (Recomendado)'],
                        ['offline', 'Solo Local (Sin red)'],
                        ['firebase', 'Firebase RTDB'],
                        ['custom', 'Servidor Custom'],
                      ] as [SyncMode, string][]).map(([m, label]) => (
                        <button
                          key={m}
                          type="button"
                          onClick={() => setAdvMode(m)}
                          className={`py-1.5 px-2 rounded-lg text-[11px] font-semibold border ${
                            advMode === m
                              ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                              : 'bg-slate-950 border-slate-800 text-slate-400'
                          }`}
                        >
                          {label}
                        </button>
                      ))}
                    </div>

                    {(advMode === 'firebase' || advMode === 'custom') && (
                      <>
                        <input
                          type="url"
                          value={endpointUrl}
                          onChange={(e) => setEndpointUrl(e.target.value)}
                          placeholder="https://..."
                          className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono"
                          required
                        />
                        <div className="grid grid-cols-2 gap-2">
                          <input
                            type="text"
                            value={advRoomCode}
                            onChange={(e) => setAdvRoomCode(e.target.value)}
                            placeholder="Nombre de sala"
                            className="px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono"
                          />
                          <input
                            type="password"
                            value={authSecret}
                            onChange={(e) => setAuthSecret(e.target.value)}
                            placeholder="Token (opcional)"
                            className="px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono"
                          />
                        </div>
                      </>
                    )}

                    <button
                      type="submit"
                      className="w-full py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-cyan-300 font-bold text-xs"
                    >
                      Aplicar modo avanzado
                    </button>
                  </form>
                )}
              </div>
            </>
          )}

          {tab === 'account' && (
            <>
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <p className="text-xs font-bold text-slate-200">Tu perfil de entrenador</p>
                <div className="grid grid-cols-2 gap-2">
                  <input
                    type="text"
                    value={editUsername}
                    onChange={(e) => setEditUsername(e.target.value)}
                    placeholder="Nombre"
                    className="px-3 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                  />
                  <input
                    type="text"
                    value={editCity}
                    onChange={(e) => setEditCity(e.target.value)}
                    placeholder="Ciudad"
                    className="px-3 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                  />
                </div>
                <button
                  type="button"
                  onClick={() => {
                    if (editUsername.trim().length < 2) return;
                    onUpdateProfile({
                      ...profile,
                      username: editUsername.trim(),
                      city: editCity.trim() || 'España',
                    });
                    onToast('Perfil actualizado');
                  }}
                  className="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-cyan-300"
                >
                  Guardar cambios de perfil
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
                    Actualizar APK desde la app
                  </p>
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                    v{appVersion.versionName} (#{appVersion.versionCode})
                  </span>
                </div>
                <p className="text-[11px] text-slate-400">
                  Pon un repo de GitHub (<code>usuario/repo</code>), una URL a <code>version.json</code> o un enlace directo <code>.apk</code>. Al guardarlo se comparte automáticamente en la sala para que tu amigo también reciba el aviso y actualice en 1 toque.
                </p>
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={updateSourceDraft}
                    onChange={(e) => setUpdateSourceDraft(e.target.value)}
                    placeholder="usuario/repo o https://.../PoGO-Trade-Sync.apk"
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
                    {availableUpdate.changelog && (
                      <p className="text-[11px] text-slate-300 whitespace-pre-line line-clamp-3">
                        {availableUpdate.changelog}
                      </p>
                    )}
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

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <p className="text-xs font-bold text-emerald-300">
                  Respaldo de cuenta (para cambiar de móvil sin perder nada)
                </p>
                <p className="text-[11px] text-slate-400">
                  En tu móvil nuevo también se restauran tus listas automáticamente al entrar con tu mismo nombre y código de sala.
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
