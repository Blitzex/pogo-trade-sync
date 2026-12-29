import React, { useEffect, useState } from 'react';
import {
  X,
  Download,
  Upload,
  Bell,
  LogOut,
  RefreshCw,
  Shield,
  History,
  Copy,
  ArrowDownCircle,
  Sun,
  Moon,
  Scale,
  Trash2,
} from 'lucide-react';
import type {
  AccountBackupPayload,
  ActivityLogEntry,
  AppSettings,
  TrainerProfile,
} from '../types/appTypes';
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
import { TEAM_THEMES, getTeamLabel } from '../theme/teamTheme';
import { parseChangelogItems } from './UpdateChangelogModal';
import { APP_INFO } from '../config/appInfo';
import { setAppLanguage } from '../i18n/es';
import { getDateLocale, useI18n } from '../i18n/useI18n';
import { TutorialsSettingsSection } from '../features/tutorials/TutorialsSettingsSection';
import {
  getEmbeddedCatalogStatus,
  loadCachedCatalogStatus,
  refreshDataCatalog,
  type CatalogStatus,
} from '../services/dataCatalogService';
import {
  clearDiagnosticTelemetry,
  exportDiagnosticTelemetryJsonl,
  flushDiagnosticTelemetryNow,
  getDiagnosticTelemetryCount,
} from '../services/telemetryService';
import { isPlayStoreChannel } from '../services/distributionChannelService';
import {
  changeAccountPassword,
  deleteAccountPermanently,
  isSessionLinkedToProfile,
  type AccountSession,
} from '../services/accountAuthService';

interface SyncAndAccountModalProps {
  open: boolean;
  initialTab: 'account' | 'history';
  profile: TrainerProfile;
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
  onForceSyncNow: () => void;
  onUpdateSettings: (next: AppSettings) => void;
  onRestoreBackup: (payload: AccountBackupPayload) => void;
  onResetTutorials?: () => void;
  onOpenAppInfo?: () => void;
  onResetCurrentLists: () => void;
  onLogout: () => void;
  onAccountDeleted?: () => void;
  onToast: (msg: string) => void;
}

export const SyncAndAccountModal: React.FC<SyncAndAccountModalProps> = ({
  open,
  initialTab,
  profile,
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
  onForceSyncNow,
  onUpdateSettings,
  onRestoreBackup,
  onResetTutorials,
  onOpenAppInfo,
  onResetCurrentLists,
  onLogout,
  onAccountDeleted,
  onToast,
}) => {
  const { lang, t, strings, ui } = useI18n();
  const [tab, setTab] = useState<'account' | 'history'>(initialTab);
  const [telemetryCount, setTelemetryCount] = useState(0);
  const [sendingTelemetry, setSendingTelemetry] = useState(false);
  const [deleteZoneOpen, setDeleteZoneOpen] = useState(false);
  const [deletePassword, setDeletePassword] = useState('');
  const [deleteConfirmed, setDeleteConfirmed] = useState(false);
  const [deletingAccount, setDeletingAccount] = useState(false);
  const accountLinked = isSessionLinkedToProfile(accountSession ?? null, profile.username);
  const [syncingVault, setSyncingVault] = useState(false);
  const [showChangePassword, setShowChangePassword] = useState(false);
  const [curPassInput, setCurPassInput] = useState('');
  const [newPassInput, setNewPassInput] = useState('');
  const [changingPass, setChangingPass] = useState(false);
  const [bgUpdaterStatus, setBgUpdaterStatus] = useState<BackgroundUpdaterStatus | null>(null);
  const [testingBgUpdater, setTestingBgUpdater] = useState(false);
  const [catalogStatus, setCatalogStatus] = useState<CatalogStatus>(() => getEmbeddedCatalogStatus());
  const [refreshingCatalog, setRefreshingCatalog] = useState(false);

  useEffect(() => {
    if (!open) return;
    void getDiagnosticTelemetryCount().then(setTelemetryCount);
    void getBackgroundUpdaterStatus().then(setBgUpdaterStatus);
    void loadCachedCatalogStatus().then(setCatalogStatus);
  }, [open]);

  const [restoreText, setRestoreText] = useState('');

  useEffect(() => {
    setTab(initialTab);
  }, [initialTab, open]);

  if (!open) return null;

  const theme = TEAM_THEMES[profile.team];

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
    onToast(
      t(
        'Copia de seguridad exportada y copiada al portapapeles',
        'Backup exported and copied to clipboard'
      )
    );
  };

  const handleShareBackup = async () => {
    await shareTextNative(
      t(`Respaldo PoGO Trade Sync (${profile.username})`, `TradeSync PG Backup (${profile.username})`),
      backupJsonString
    );
    onToast(
      t(
        'Respaldo listo para guardar o enviarte por WhatsApp/Drive',
        'Backup ready to save or send via WhatsApp/Drive'
      )
    );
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

  return (
    <div
      className="fixed inset-0 z-50 bg-black/80 backdrop-blur-xs flex items-end sm:items-center justify-center p-2 sm:p-4"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg max-h-[90vh] bg-slate-900 border border-slate-700 rounded-2xl flex flex-col overflow-hidden shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className={`p-4 border-b ${theme.headerBorder} ${theme.headerBg} flex items-center justify-between gap-2`}>
          <div className="min-w-0">
            <h2 className="text-sm font-bold">{t('Ajustes y Cuenta', 'Settings & Account')}</h2>
            <p className="text-xs text-slate-300 truncate">
              {profile.username}
              {profile.trainerLevel ? ` · ${t('Nv.', 'Lv.')} ${profile.trainerLevel}` : ''} ·{' '}
              {getTeamLabel(profile.team, lang)} · {connectionMessage}
            </p>
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              onClick={onForceSyncNow}
              title={t('Sincronizar ahora', 'Sync now')}
              aria-label={t('Sincronizar ahora', 'Sync now')}
              className="p-1.5 rounded-lg bg-slate-800/90 text-cyan-300"
            >
              <RefreshCw className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={onClose}
              aria-label={t('Cerrar ajustes', 'Close settings')}
              className="p-1.5 rounded-lg bg-slate-800/90 text-slate-300"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        <div className="grid grid-cols-2 border-b border-slate-800 bg-slate-950/60 text-xs font-semibold">
          <button
            type="button"
            onClick={() => setTab('account')}
            className={`py-2.5 flex items-center justify-center gap-1.5 border-b-2 transition ${
              tab === 'account'
                ? `border-current ${theme.accentText}`
                : 'border-transparent text-slate-400'
            }`}
          >
            <Shield className="w-3.5 h-3.5" /> {t('Cuenta y App', 'Account & App')}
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
            <History className="w-3.5 h-3.5" /> {t('Historial', 'History')} ({activityLog.length})
          </button>
        </div>

        <div className="p-4 overflow-y-auto space-y-4">
          {tab === 'account' && (
            <>
              {/* App Visual Theme: Oscuro (Lujo Ball) vs Claro (Pokéball) */}
              <div className="bg-slate-950/70 border luxury-accent-border rounded-xl p-3 space-y-2">
                <div className="flex items-center justify-between gap-2">
                  <p className="text-xs font-bold text-slate-200">
                    {strings.theme.sectionTitle}
                  </p>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      onUpdateSettings({ ...settings, themeMode: 'dark' });
                      onToast(t('Tema Lujo activado', 'Luxury theme enabled'));
                    }}
                    className={`py-2 px-2.5 rounded-xl border text-xs font-extrabold flex items-center justify-center gap-1.5 transition ${
                      (settings.themeMode ?? 'dark') === 'dark'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    <Moon className="w-3.5 h-3.5 shrink-0" />
                    <span>{strings.theme.darkLabel}</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      onUpdateSettings({ ...settings, themeMode: 'light' });
                      onToast(t('Tema Honor activado', 'Premier theme enabled'));
                    }}
                    className={`py-2 px-2.5 rounded-xl border text-xs font-extrabold flex items-center justify-center gap-1.5 transition ${
                      settings.themeMode === 'light'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    <Sun className="w-3.5 h-3.5 shrink-0" />
                    <span>{strings.theme.lightLabel}</span>
                  </button>
                </div>
                <p className="text-[10.5px] text-slate-400">{strings.theme.subtitle}</p>
              </div>

              {/* Language selector: Español / English / 日本語 */}
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2">
                <p className="text-xs font-bold text-slate-200">
                  {ui.languageTitle}
                </p>
                <div className="grid grid-cols-3 gap-1.5">
                  <button
                    type="button"
                    onClick={() => {
                      setAppLanguage('es');
                      onUpdateSettings({ ...settings, language: 'es' });
                      onToast('Idioma cambiado a Español');
                    }}
                    className={`py-2 px-2 rounded-xl border text-xs font-extrabold transition ${
                      (settings.language ?? 'es') === 'es'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    Español
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setAppLanguage('en');
                      onUpdateSettings({ ...settings, language: 'en' });
                      onToast('Language switched to English');
                    }}
                    className={`py-2 px-2 rounded-xl border text-xs font-extrabold transition ${
                      settings.language === 'en'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    English
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setAppLanguage('ja');
                      onUpdateSettings({ ...settings, language: 'ja' });
                      onToast('言語を日本語に切り替えました');
                    }}
                    className={`py-2 px-2 rounded-xl border text-xs font-extrabold transition ${
                      settings.language === 'ja'
                        ? 'segmented-active border-transparent shadow-xs'
                        : 'bg-slate-900 border-slate-800 text-slate-300'
                    }`}
                  >
                    日本語
                  </button>
                </div>
                <p className="text-[10.5px] text-slate-400">
                  {ui.languageHint}
                </p>
              </div>

              {/* In-App OTA APK Self-Updater (sideload channel only; Google Play handles updates automatically) */}
              {!isPlayStoreChannel() && (
              <div className="bg-slate-950/70 border border-cyan-500/30 rounded-xl p-3 space-y-2.5">
                <div className="flex items-center justify-between">
                  <p className="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                    <ArrowDownCircle className="w-4 h-4" />
                    {t('Actualizaciones de la app', 'App updates')}
                  </p>
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                    v{appVersion.versionName}
                  </span>
                </div>
                <button
                  type="button"
                  disabled={checkingUpdate}
                  onClick={() => onCheckUpdate(APP_INFO.repoSlug)}
                  className="w-full py-2 rounded-xl bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 text-xs font-bold"
                >
                  {checkingUpdate
                    ? t('Buscando actualizaciones...', 'Checking for updates...')
                    : t('Buscar actualizaciones', 'Check for updates')}
                </button>

                {updateStatusMsg && (
                  <p className="text-[11px] text-slate-300">{updateStatusMsg}</p>
                )}

                {updateProgress && (
                  <div className="space-y-1">
                    <div className="flex justify-between text-[10px] text-cyan-300 font-mono">
                      <span>{t('Descargando actualización...', 'Downloading update...')}</span>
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
                      {t('Nueva versión disponible:', 'New version available:')} {availableUpdate.versionName}
                    </div>
                    {availableUpdate.changelog && (() => {
                      const summaryItems = parseChangelogItems(availableUpdate.changelog, lang).slice(0, 4);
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
                        ? t(`Descargando (${updateProgress.percent}%)...`, `Downloading (${updateProgress.percent}%)...`)
                        : t('Descargar e instalar ahora', 'Download & install now')}
                    </button>
                  </div>
                )}

                {bgUpdaterStatus && (
                  <div className="pt-2 border-t border-slate-800/80 space-y-2">
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-[11px] font-bold text-slate-200">
                        {strings.bgUpdater.title}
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
                                onToast(t('¡Notificación de actualización enviada!', 'Update notification sent!'));
                              } else if (fresh.lastCheckResult === 'no_permission' || fresh.lastCheckResult === 'channel_muted') {
                                onToast(
                                  t(
                                    'Activa las notificaciones de TradeSync PG en Android.',
                                    'Enable TradeSync PG notifications in Android settings.'
                                  )
                                );
                              } else if (fresh.lastCheckResult === 'no_network') {
                                onToast(
                                  t(
                                    'Sin conexión al comprobar el servidor.',
                                    'No connection while checking the server.'
                                  )
                                );
                              } else {
                                onToast(
                                  t(
                                    `Chequeo OK (${fresh.lastRemoteVersion ? `v${fresh.lastRemoteVersion}` : 'al día'}).`,
                                    `Check OK (${fresh.lastRemoteVersion ? `v${fresh.lastRemoteVersion}` : 'up to date'}).`
                                  )
                                );
                              }
                            }
                          } finally {
                            setTestingBgUpdater(false);
                          }
                        }}
                        className="px-2 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 disabled:opacity-50 text-[10px] font-semibold text-cyan-200"
                      >
                        {testingBgUpdater ? strings.bgUpdater.testingBtn : strings.bgUpdater.testNowBtn}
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
                          ? strings.bgUpdater.notifBlocked
                          : !bgUpdaterStatus.updateChannelEnabled
                            ? strings.bgUpdater.channelMuted
                            : strings.bgUpdater.notifOk}
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded-full font-semibold ${
                          bgUpdaterStatus.ignoringBatteryOptimizations
                            ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                            : 'bg-amber-500/15 text-amber-300 border border-amber-500/30'
                        }`}
                      >
                        {bgUpdaterStatus.ignoringBatteryOptimizations
                          ? strings.bgUpdater.batteryOk
                          : strings.bgUpdater.batteryRestricted}
                      </span>
                    </div>

                    <p className="text-[10px] text-slate-400">
                      {bgUpdaterStatus.lastCheckAtMs > 0
                        ? `${strings.bgUpdater.lastCheckPrefix}: ${new Date(
                            bgUpdaterStatus.lastCheckAtMs
                          ).toLocaleTimeString(getDateLocale(lang), {
                            hour: '2-digit',
                            minute: '2-digit',
                          })} · ${
                            bgUpdaterStatus.lastCheckResult === 'notified'
                              ? t('Aviso enviado', 'Alert sent')
                              : bgUpdaterStatus.lastCheckResult === 'up_to_date'
                                ? `${t('Al día', 'Up to date')}${bgUpdaterStatus.lastRemoteVersion ? ` (v${bgUpdaterStatus.lastRemoteVersion})` : ''}`
                                : bgUpdaterStatus.lastCheckResult === 'already_notified'
                                  ? `${t('Ya avisado', 'Already notified')} (v${bgUpdaterStatus.lastRemoteVersion})`
                                  : bgUpdaterStatus.lastCheckResult === 'no_permission'
                                    ? t('Sin permiso de notificaciones', 'No notification permission')
                                    : bgUpdaterStatus.lastCheckResult === 'channel_muted'
                                      ? t('Canal de avisos silenciado', 'Alert channel muted')
                                      : t('Sin red', 'No network')
                          }`
                        : strings.bgUpdater.lastCheckNever}
                    </p>

                    {(!bgUpdaterStatus.ignoringBatteryOptimizations ||
                      !bgUpdaterStatus.notificationsGranted ||
                      !bgUpdaterStatus.updateChannelEnabled) && (
                      <div className="p-2 rounded-lg bg-amber-500/10 border border-amber-500/25 space-y-1.5">
                        <p className="text-[10px] text-amber-200 leading-snug">
                          {strings.bgUpdater.hyperOsHint}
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
                          {strings.bgUpdater.openBatteryBtn}
                        </button>
                      </div>
                    )}
                  </div>
                )}
              </div>
              )}

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold flex items-center gap-1.5">
                    <Bell className="w-4 h-4 text-amber-400" />
                    {t('Notificaciones de tus amigos', 'Friend notifications')}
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
                <p className="text-[10.5px] text-slate-400 leading-snug">
                  {t(
                    'Solo de amigos aceptados: indica el Pokémon exacto en cambios puntuales y agrupa automáticamente ediciones masivas para evitar spam.',
                    'Accepted friends only: shows the exact Pokémon for single updates and automatically groups bulk edits to avoid spam.'
                  )}
                </p>
                <button
                  type="button"
                  onClick={async () => {
                    const sent = await sendUpdateNotification(
                      t('TradeSync PG — Prueba', 'TradeSync PG — Test'),
                      t(
                        '¡Notificaciones activas! Recibirás avisos agrupados de tus amigos.',
                        'Notifications active! You will receive grouped alerts from your friends.'
                      ),
                      'test-ping'
                    );
                    onToast(
                      sent
                        ? t('Notificación de prueba enviada', 'Test notification sent')
                        : t(
                            'Revisa los permisos de notificaciones de TradeSync PG en Android',
                            'Check TradeSync PG notification permissions in Android settings'
                          )
                    );
                  }}
                  className="text-xs text-amber-300 hover:text-amber-200 font-semibold"
                >
                  {t('Enviar notificación de prueba', 'Send test notification')}
                </button>
              </div>

              {/* Private Account & Encrypted Cloud Vault */}
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                {isSessionLinkedToProfile(accountSession ?? null, profile.username) ? (
                  <>
                    <div className="flex items-center justify-between gap-2">
                      <div className="min-w-0">
                        <p className="text-xs font-bold text-emerald-300 truncate">
                          {t('Cuenta privada protegida', 'Protected private account')} (@{profile.username})
                        </p>
                        <p className="text-[10.5px] text-slate-400">
                          {accountSession?.lastVaultSyncAt
                            ? `${t('Copia cifrada en la nube', 'Encrypted cloud backup')} · ${new Date(accountSession.lastVaultSyncAt).toLocaleTimeString(getDateLocale(lang), { hour: '2-digit', minute: '2-digit' })}`
                            : t('Vinculada con contraseña y cifrado privado', 'Linked with password and private encryption')}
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
                        {syncingVault ? t('Guardando...', 'Saving...') : t('Guardar nube', 'Save cloud')}
                      </button>
                    </div>

                    <button
                      type="button"
                      onClick={() => setShowChangePassword((v) => !v)}
                      className="text-[11px] font-bold text-indigo-300 underline"
                    >
                      {showChangePassword
                        ? t('Cancelar cambio de contraseña', 'Cancel password change')
                        : t('Cambiar contraseña', 'Change password')}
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
                              onToast(res.error || t('No se pudo cambiar la contraseña.', 'Could not change password.'));
                              return;
                            }
                            onAccountSessionUpdated?.(res.session);
                            setCurPassInput('');
                            setNewPassInput('');
                            setShowChangePassword(false);
                            onToast(
                              t(
                                'Contraseña actualizada y bóveda re-cifrada.',
                                'Password updated and vault re-encrypted.'
                              )
                            );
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
                          placeholder={t('Contraseña actual', 'Current password')}
                          className="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                          required
                        />
                        <input
                          type="password"
                          value={newPassInput}
                          onChange={(e) => setNewPassInput(e.target.value)}
                          placeholder={t('Nueva contraseña (mín. 6 caracteres)', 'New password (min. 6 characters)')}
                          className="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs"
                          required
                        />
                        <button
                          type="submit"
                          disabled={changingPass}
                          className="w-full py-1.5 rounded-lg bg-indigo-600 text-white text-xs font-bold disabled:opacity-50"
                        >
                          {changingPass
                            ? t('Actualizando...', 'Updating...')
                            : t('Guardar nueva contraseña', 'Save new password')}
                        </button>
                      </form>
                    )}
                  </>
                ) : (
                  <div className="space-y-2">
                    <p className="text-xs font-bold text-amber-300">
                      {t('Perfil local sin contraseña', 'Local profile without password')} (@{profile.username})
                    </p>
                    <p className="text-[11px] text-slate-400 leading-snug">
                      {t(
                        'Asigna una contraseña para vincular tu perfil a la nube y guardar tus listas cifradas automáticamente.',
                        'Set a password to link your profile to the cloud and store your encrypted lists automatically.'
                      )}
                    </p>
                    <button
                      type="button"
                      onClick={() => {
                        onClose();
                        onOpenPasswordSetup?.();
                      }}
                      className="w-full py-2 rounded-xl bg-amber-500 text-zinc-950 text-xs font-black"
                    >
                      {t('Proteger mi cuenta con contraseña', 'Protect my account with a password')}
                    </button>
                  </div>
                )}
              </div>

              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2.5">
                <p className="text-xs font-bold text-emerald-300">
                  {t('Respaldo local manual (.json)', 'Manual local backup (.json)')}
                </p>
                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={handleExportBackupFile}
                    className="py-2 px-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center justify-center gap-1.5"
                  >
                    <Download className="w-3.5 h-3.5" /> {t('Exportar .JSON', 'Export .JSON')}
                  </button>
                  <button
                    type="button"
                    onClick={handleShareBackup}
                    className="py-2 px-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-semibold flex items-center justify-center gap-1.5"
                  >
                    <Copy className="w-3.5 h-3.5" /> {t('Compartir', 'Share')}
                  </button>
                </div>

                <label className="block text-center py-2 px-3 rounded-xl border border-dashed border-slate-700 hover:border-emerald-400 text-xs text-slate-300 cursor-pointer">
                  <Upload className="w-3.5 h-3.5 inline mr-1.5" />
                  {t('Restaurar desde archivo .json', 'Restore from .json file')}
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
                    placeholder={t('O pega JSON de respaldo aquí...', 'Or paste backup JSON here...')}
                    className="flex-1 px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-xs font-mono"
                  />
                  <button
                    type="button"
                    onClick={handleRestoreFromText}
                    className="px-3 py-1.5 rounded-lg bg-slate-800 text-emerald-300 text-xs font-bold"
                  >
                    {t('Restaurar', 'Restore')}
                  </button>
                </div>
              </div>

              {/* Unified Live Auto-Updating Data Catalog (Pokédex, Formas, Disfraces, Raids, Eventos) */}
              <div className="bg-slate-950/70 border border-emerald-500/30 rounded-xl p-3 flex items-center justify-between gap-2">
                <div className="min-w-0">
                  <p className="text-xs font-bold text-emerald-300">
                    {t('Base de datos viva (auto-actualizable)', 'Live database (auto-updating)')}
                  </p>
                  <p className="text-[11px] text-slate-400">
                    {catalogStatus.speciesCount} Pokémon · {catalogStatus.formVariantsCount} {t('formas', 'forms')} · {catalogStatus.costumesCount} {t('disfraces', 'costumes')}
                  </p>
                </div>
                <button
                  type="button"
                  disabled={refreshingCatalog}
                  onClick={async () => {
                    setRefreshingCatalog(true);
                    try {
                      const res = await refreshDataCatalog();
                      setCatalogStatus(res.status);
                      onToast(res.message);
                    } finally {
                      setRefreshingCatalog(false);
                    }
                  }}
                  className="px-3 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 disabled:opacity-50 text-white text-xs font-bold flex items-center gap-1.5 shrink-0"
                >
                  <RefreshCw className={`w-3.5 h-3.5 ${refreshingCatalog ? 'animate-spin' : ''}`} />
                  {refreshingCatalog ? t('Actualizando...', 'Updating...') : t('Actualizar', 'Update')}
                </button>
              </div>

              {/* Interactive Tutorials Accordion + Reset */}
              <TutorialsSettingsSection
                onResetTutorials={() => {
                  onResetTutorials?.();
                  onToast(strings.tutorials.resetDone);
                }}
              />

              {/* Diagnostic Scanner Telemetry (JSONL opt-out for GDPR/Play Store) */}
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-3 space-y-2">
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <p className="text-xs font-bold text-slate-200">
                      {strings.telemetry.settingsTitle}
                    </p>
                    <p className="text-[10.5px] text-slate-400 leading-snug mt-0.5">
                      {strings.telemetry.settingsSubtitle}
                    </p>
                  </div>
                </div>
                <div className="space-y-2 pt-1">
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
                      className="accent-emerald-500 w-4 h-4 shrink-0"
                    />
                    <span>{strings.telemetry.enabledLabel}</span>
                  </label>
                  <div className="flex flex-wrap items-center gap-1.5 w-full min-w-0">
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
                            onToast(
                              t(
                                `Enviados ${res.count} registros técnicos al servidor.`,
                                `Sent ${res.count} diagnostic records to the server.`
                              )
                            );
                          } else {
                            onToast(
                              t(
                                'No se pudieron enviar ahora; siguen guardados en local.',
                                'Could not send right now; they remain saved locally.'
                              )
                            );
                          }
                        } finally {
                          setSendingTelemetry(false);
                        }
                      }}
                      className="px-2.5 py-1 rounded-lg bg-emerald-600/85 disabled:opacity-40 text-[10.5px] font-bold text-white"
                    >
                      {sendingTelemetry ? t('Enviando...', 'Sending...') : t('Enviar ahora', 'Send now')}
                    </button>
                    <button
                      type="button"
                      disabled={telemetryCount === 0}
                      onClick={async () => {
                        const { count, jsonl } = await exportDiagnosticTelemetryJsonl();
                        if (count === 0 || !jsonl) {
                          onToast(
                            t(
                              'No hay registros técnicos en cola todavía.',
                              'No diagnostic records in queue yet.'
                            )
                          );
                          return;
                        }
                        await shareTextNative(
                          t(`TradeSync PG · Telemetría OCR (${count})`, `TradeSync PG · OCR Telemetry (${count})`),
                          jsonl
                        );
                        onToast(t(`Exportados ${count} registros JSONL`, `Exported ${count} JSONL records`));
                      }}
                      className="px-2.5 py-1 rounded-lg bg-indigo-600/80 disabled:opacity-40 text-[10.5px] font-bold text-white"
                    >
                      {t('Exportar JSONL', 'Export JSONL')}
                    </button>
                    <button
                      type="button"
                      onClick={async () => {
                        await clearDiagnosticTelemetry();
                        setTelemetryCount(0);
                        onToast(t('Cola local de telemetría vaciada', 'Local telemetry queue cleared'));
                      }}
                      className="px-2.5 py-1 rounded-lg bg-slate-800 text-[10.5px] font-bold text-slate-300"
                    >
                      {strings.telemetry.clearQueue} ({telemetryCount})
                    </button>
                  </div>
                </div>
              </div>

              {onOpenAppInfo && (
                <button
                  type="button"
                  onClick={onOpenAppInfo}
                  className="w-full py-2.5 px-3 rounded-xl bg-slate-950/70 hover:bg-slate-900 border border-slate-800 text-slate-200 text-xs font-bold flex items-center justify-center gap-1.5"
                >
                  <Scale className="w-3.5 h-3.5 text-cyan-400" />
                  {t('Aviso legal, política de privacidad e información', 'Legal notice, privacy policy & app info')}
                </button>
              )}

              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => {
                    onResetCurrentLists();
                    onClose();
                  }}
                  className="py-2.5 rounded-xl bg-amber-500/15 hover:bg-amber-500/25 border border-amber-500/40 text-amber-200 text-xs font-bold"
                >
                  {t('Vaciar mis listas', 'Clear my lists')}
                </button>
                <button
                  type="button"
                  onClick={onLogout}
                  className="py-2.5 rounded-xl bg-rose-500/15 hover:bg-rose-500/25 border border-rose-500/40 text-rose-200 text-xs font-bold flex items-center justify-center gap-1.5"
                >
                  <LogOut className="w-4 h-4" />
                  {t('Cerrar sesión', 'Sign out')}
                </button>
              </div>

              {/* Permanent Account & Data Deletion (Google Play User Data Policy compliance) */}
              <div className="rounded-xl bg-rose-950/25 border border-rose-500/30 p-3 space-y-2">
                <button
                  type="button"
                  onClick={() => {
                    setDeleteZoneOpen((v) => !v);
                    setDeletePassword('');
                    setDeleteConfirmed(false);
                  }}
                  className="w-full flex items-center justify-between text-left text-[11px] font-bold text-rose-300"
                >
                  <span className="flex items-center gap-1.5">
                    <Trash2 className="w-3.5 h-3.5" />
                    {t(
                      'Eliminar cuenta y todos mis datos',
                      'Delete account & all my data',
                      'アカウントと全データを完全削除'
                    )}
                  </span>
                  <span className="text-[10px] opacity-80">{deleteZoneOpen ? '▲' : '▼'}</span>
                </button>
                {deleteZoneOpen && (
                  <div className="space-y-2 pt-1 text-[11px] text-rose-200/90">
                    <p className="leading-relaxed">
                      {accountLinked
                        ? t(
                            'Esta acción borra permanentemente tu cuenta, copia cifrada en la nube, amistades sincronizadas, perfil de Vivillon y tus datos locales. No se puede deshacer.',
                            'This permanently deletes your cloud account, encrypted vault, synced friendships, Vivillon listing, and local data. This cannot be undone.',
                            'アカウント・暗号化バックアップ・同期フレンド・ビビヨン掲載・端末内データをすべて完全削除します。元に戻せません。'
                          )
                        : t(
                            'Esta acción borra permanentemente tu perfil y todas tus listas locales de este dispositivo. No se puede deshacer.',
                            'This permanently deletes your profile and all local lists from this device. This cannot be undone.',
                            'この端末内のプロフィールと全リストを完全削除します。元に戻せません。'
                          )}
                    </p>
                    {accountLinked && (
                      <input
                        type="password"
                        value={deletePassword}
                        onChange={(e) => setDeletePassword(e.target.value)}
                        placeholder={t(
                          'Confirma tu contraseña actual',
                          'Confirm your current password',
                          '現在のパスワードを入力'
                        )}
                        className="w-full px-3 py-2 rounded-lg bg-slate-950/80 border border-rose-500/40 text-xs text-white placeholder:text-slate-500"
                      />
                    )}
                    <label className="flex items-start gap-2 cursor-pointer text-[10.5px]">
                      <input
                        type="checkbox"
                        checked={deleteConfirmed}
                        onChange={(e) => setDeleteConfirmed(e.target.checked)}
                        className="mt-0.5 accent-rose-500"
                      />
                      <span>
                        {t(
                          'Entiendo que todos mis datos se eliminarán de forma irreversible.',
                          'I understand all my data will be permanently deleted.',
                          'すべてのデータが復元不可能に削除されることに同意します。'
                        )}
                      </span>
                    </label>
                    <button
                      type="button"
                      disabled={
                        deletingAccount ||
                        !deleteConfirmed ||
                        (accountLinked && deletePassword.trim().length === 0)
                      }
                      onClick={async () => {
                        setDeletingAccount(true);
                        try {
                          const res = await deleteAccountPermanently({
                            password: deletePassword,
                            serverUrl: settings.customBackendUrl,
                          });
                          if (!res.ok) {
                            onToast(
                              res.error ||
                                t(
                                  'No se pudo eliminar la cuenta.',
                                  'Could not delete the account.',
                                  'アカウントを削除できませんでした。'
                                )
                            );
                            return;
                          }
                          setDeleteZoneOpen(false);
                          setDeletePassword('');
                          setDeleteConfirmed(false);
                          if (onAccountDeleted) {
                            onAccountDeleted();
                          } else {
                            onLogout();
                          }
                        } finally {
                          setDeletingAccount(false);
                        }
                      }}
                      className="w-full py-2 rounded-lg bg-rose-600 hover:bg-rose-500 disabled:opacity-40 text-white text-xs font-extrabold"
                    >
                      {deletingAccount
                        ? t('Eliminando...', 'Deleting...', '削除中...')
                        : t(
                            'Confirmar eliminación permanente',
                            'Confirm permanent deletion',
                            '完全削除を確定する'
                          )}
                    </button>
                  </div>
                )}
              </div>
            </>
          )}

          {tab === 'history' && (
            <div className="space-y-2">
              {activityLog.length === 0 ? (
                <p className="text-center text-xs text-slate-500 py-8">
                  {t('Aún no hay cambios registrados en el historial.', 'No changes recorded in history yet.')}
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
                        {entry.username} {entry.isRemote ? t('(Remoto)', '(Remote)') : t('(Tú)', '(You)')}
                      </span>
                      <span>
                        {new Date(entry.timestamp).toLocaleTimeString(getDateLocale(lang), {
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
