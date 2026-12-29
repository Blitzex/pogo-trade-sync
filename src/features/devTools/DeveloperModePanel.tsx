import React, { useCallback, useEffect, useState } from 'react';
import {
  Shield,
  Bug,
  RefreshCw,
  CheckCircle2,
  Copy,
  Database,
  Trash2,
  AlertTriangle,
  Eye,
  Save,
  Sparkles,
  Inbox,
  MailOpen,
  Mail,
  Lightbulb,
  Heart,
  Smartphone,
  Monitor,
  Tag,
} from 'lucide-react';
import {
  DEFAULT_TRADESYNC_SERVER_URL,
  getBackendProvider,
} from '../../services/backend/BackendRegistry';
import { loadAccountSession } from '../../services/accountAuthService';
import { copyTextToClipboard } from '../../services/storageService';
import { clearDiagnosticLogs, getRecentDiagnosticLogs } from '../../services/loggerService';
import {
  deleteDevFeedbackItem,
  fetchDevCreditsEditorState,
  fetchDevFeedbackList,
  saveDevCreditsConfig,
  setDevFeedbackRead,
  type DeveloperCardConfig,
  type DeveloperFeedbackCategory,
  type DeveloperFeedbackItem,
  type PublicDeveloperCard,
} from '../../services/developerCardService';
import { getDateLocale, tr, useI18n } from '../../i18n/useI18n';
import { DeveloperCardView } from './DeveloperCardView';
import type { AppSettings, BugReportItem, FriendshipTrackerEntry } from '../../types/appTypes';
import { isDeveloperAccount } from './devAccountGuard';
import {
  findFriendsToVerifyVivillonDispute,
  parseVivillonDisputeMessage,
} from '../friendship/friendshipXpEngine';
import { VIVILLON_PATTERNS, getVivillonLocalizedName } from '../../data/vivillon';
import { saveRemotePostcardOverride } from '../../services/friendsSyncService';
import {
  loadLearnedPostcardOverrides,
  saveLearnedPostcardOverride,
} from '../friendship/postcardVivillonEngine';
import { syncOverlayQuickData } from '../../services/floatingOverlayService';
import { Capacitor } from '@capacitor/core';
import { APP_INFO } from '../../config/appInfo';
import {
  isPlayStoreClassicSpritesEnabled,
  isV4SpritesEnabled,
  setPlayStoreClassicSpritesEnabled,
  setV4SpritesEnabled,
  toggleAccountClassicSpritesRemote,
  toggleAccountV4SpritesRemote,
} from '../../services/v4SpritesFlagService';
import { isPlayStoreChannel } from '../../services/distributionChannelService';

export { isDeveloperAccount };

export type DeveloperSectionId =
  | 'overview'
  | 'feedback'
  | 'accounts'
  | 'telemetry'
  | 'bugs'
  | 'credits'
  | 'logs';

interface DeveloperModePanelProps {
  section: DeveloperSectionId;
  username: string;
  profileId?: string;
  friendshipEntries?: FriendshipTrackerEntry[];
  settings: AppSettings;
  connectionState: string;
  connectionMessage: string;
  onUpdateSettings: (next: AppSettings) => void;
  onNavigateSection?: (section: DeveloperSectionId) => void;
  onToast: (msg: string) => void;
}

interface DevAccountRow {
  username: string;
  normalizedUsername: string;
  createdAt: number;
  hasVault: boolean;
  vaultUpdatedAt: number;
  activeSessions: number;
  friendCode: string;
  lastOnlineAt: number;
  snapshotUpdatedAt: number;
  appVersion?: string;
  devicePlatform?: string;
  deviceLabel?: string;
  pendingPasswordSetup?: boolean;
}

interface DevTelemetryRow {
  id: number;
  appVersion: string;
  sentAt: number;
  mode: string;
  dexId: number;
  species: string;
  ok: boolean;
  iv?: string;
  res?: string;
  h?: number;
  w?: number;
  priorNick?: string;
  errOcr?: string;
  lang?: string;
  platform?: string;
  formId?: string;
  imgSize?: string;
  filledAfterScan?: boolean;
}

interface DevDashboardPayload {
  ok: boolean;
  generatedAt: number;
  stats: {
    totalAccounts: number;
    legacyOnlyProfiles: number;
    activeSessions: number;
    totalFriendships: number;
    vivillonDirectoryCount: number;
    openBugs: number;
    resolvedBugs: number;
    unreadFeedback?: number;
    totalFeedback?: number;
  };
  accounts: DevAccountRow[];
  catalog: {
    catalogVersion: string;
    updatedAt: string;
    costumeAdditions: number;
    geographicRegionals: number;
    featuredRaidBosses: number;
    events: number;
  } | null;
  telemetry: {
    total: number;
    okCount: number;
    failCount: number;
    successRatePct: number;
    maxId: number;
    byMode: Array<{ mode: string; count: number; fails: number }>;
    byVersion: Array<{ version: string; count: number; fails: number }>;
    topFailingSpecies: Array<{ species: string; fails: number }>;
    recent: DevTelemetryRow[];
  };
  bugs: BugReportItem[];
  v4SpritesTesters?: string[];
  classicSpritesTesters?: string[];
}

function formatShortDate(ms: number, locale: string): string {
  if (!ms) return '—';
  const d = new Date(ms);
  return d.toLocaleString(locale, {
    day: '2-digit',
    month: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  });
}

const FEEDBACK_META: Record<
  DeveloperFeedbackCategory,
  {
    label: string;
    enLabel: string;
    badgeClass: string;
    Icon: React.FC<{ className?: string }>;
  }
> = {
  bug: {
    label: 'Error concreto',
    enLabel: 'Specific bug',
    badgeClass: 'bg-rose-500/18 text-rose-400 border-rose-500/35',
    Icon: Bug,
  },
  suggestion: {
    label: 'Idea / Mejora',
    enLabel: 'Idea / Feature',
    badgeClass: 'bg-sky-500/18 text-sky-400 border-sky-500/35',
    Icon: Lightbulb,
  },
  thanks: {
    label: 'Agradecimiento',
    enLabel: 'Thank you',
    badgeClass: 'bg-emerald-500/18 text-emerald-400 border-emerald-500/35',
    Icon: Heart,
  },
  vivillon_dispute: {
    label: 'Disputa Vivillon',
    enLabel: 'Vivillon dispute',
    badgeClass: 'bg-amber-500/18 text-amber-400 border-amber-500/35',
    Icon: Bug,
  },
};

export const DeveloperModePanel: React.FC<DeveloperModePanelProps> = ({
  section,
  username,
  profileId,
  friendshipEntries,
  settings,
  connectionState,
  connectionMessage,
  onUpdateSettings,
  onNavigateSection,
  onToast,
}) => {
  const { lang, t } = useI18n();
  const dateLocale = getDateLocale(lang);
  const [dashboard, setDashboard] = useState<DevDashboardPayload | null>(null);
  const [loadingDash, setLoadingDash] = useState(false);
  const [dashError, setDashError] = useState<string | null>(null);
  const [syncingCatalog, setSyncingCatalog] = useState(false);
  const [purgingTelemetry, setPurgingTelemetry] = useState(false);
  const [onlyErrors, setOnlyErrors] = useState(false);
  const [logs, setLogs] = useState<string[]>([]);
  const [feedbackList, setFeedbackList] = useState<DeveloperFeedbackItem[]>([]);
  const [feedbackFilter, setFeedbackFilter] = useState<
    'all' | 'unread' | DeveloperFeedbackCategory
  >('all');
  const [creditsCfg, setCreditsCfg] = useState<DeveloperCardConfig>({
    visible: false,
    role: 'Creador y desarrollador de TradeSync PG',
    description: '',
    showTrainerStats: true,
    socials: [
      {
        id: 'github',
        label: 'GitHub',
        handle: '@Blitzex',
        url: 'https://github.com/Blitzex',
        enabled: false,
      },
      { id: 'x', label: 'X / Twitter', handle: '@Blitzex', url: 'https://x.com', enabled: false },
    ],
    updatedAt: 0,
  });
  const [creditsPreviewBase, setCreditsPreviewBase] = useState<PublicDeveloperCard | null>(null);
  const [savingCredits, setSavingCredits] = useState(false);
  const [togglingV4User, setTogglingV4User] = useState<string | null>(null);
  const [togglingClassicUser, setTogglingClassicUser] = useState<string | null>(null);
  const [localClassicEnabled, setLocalClassicEnabled] = useState<boolean>(() =>
    isPlayStoreClassicSpritesEnabled()
  );
  const [localV4Enabled, setLocalV4Enabled] = useState<boolean>(() => isV4SpritesEnabled());

  const myNormalizedUsername = username.trim().toLowerCase();
  const onPlayStore = isPlayStoreChannel();
  const v4TestersSet = new Set(
    (dashboard?.v4SpritesTesters ?? []).map((u) => u.trim().toLowerCase())
  );
  const classicTestersSet = new Set(
    (dashboard?.classicSpritesTesters ?? []).map((u) => u.trim().toLowerCase())
  );

  const handleToggleClassicSpritesForAccount = async (
    targetNorm: string,
    displayName: string,
    nextEnabled: boolean
  ) => {
    const cleanTarget = targetNorm.trim().toLowerCase();
    if (!cleanTarget) return;
    setTogglingClassicUser(cleanTarget);
    try {
      const session = await loadAccountSession();
      const res = await toggleAccountClassicSpritesRemote({
        session,
        targetNormalizedUsername: cleanTarget,
        enabled: nextEnabled,
        serverUrl: settings.customBackendUrl,
      });
      if (!res.ok) {
        onToast(
          t(
            `Error al cambiar sprites clásicos (${res.error ?? 'error'})`,
            `Failed to toggle classic sprites (${res.error ?? 'error'})`
          )
        );
        return;
      }
      const nextList = res.testers ?? [];
      setDashboard((prev) =>
        prev ? { ...prev, classicSpritesTesters: nextList } : prev
      );
      if (cleanTarget === myNormalizedUsername) {
        setPlayStoreClassicSpritesEnabled(nextEnabled);
        setLocalClassicEnabled(nextEnabled);
      }
      onToast(
        nextEnabled
          ? t(
              `Sprites clásicos activados en Play Store para @${displayName}`,
              `Classic sprites enabled on Play Store for @${displayName}`
            )
          : t(
              `SVGs propios v4 restaurados en Play Store para @${displayName}`,
              `Default v4 SVGs restored on Play Store for @${displayName}`
            )
      );
    } finally {
      setTogglingClassicUser(null);
    }
  };

  const handleToggleV4SpritesForAccount = async (
    targetNorm: string,
    displayName: string,
    nextEnabled: boolean
  ) => {
    const cleanTarget = targetNorm.trim().toLowerCase();
    if (!cleanTarget) return;
    setTogglingV4User(cleanTarget);
    try {
      const session = await loadAccountSession();
      const res = await toggleAccountV4SpritesRemote({
        session,
        targetNormalizedUsername: cleanTarget,
        enabled: nextEnabled,
        serverUrl: settings.customBackendUrl,
      });
      if (!res.ok) {
        onToast(
          t(
            `Error al cambiar SVGs v4 (${res.error ?? 'error'})`,
            `Failed to toggle v4 SVGs (${res.error ?? 'error'})`
          )
        );
        return;
      }
      const nextList = res.testers ?? [];
      setDashboard((prev) => (prev ? { ...prev, v4SpritesTesters: nextList } : prev));
      if (cleanTarget === myNormalizedUsername) {
        setV4SpritesEnabled(nextEnabled);
        setLocalV4Enabled(nextEnabled);
      }
      onToast(
        nextEnabled
          ? t(
              `SVGs v4 activados para @${displayName}`,
              `v4 SVGs enabled for @${displayName}`
            )
          : t(
              `SVGs v4 desactivados para @${displayName} (vuelve a iconos actuales)`,
              `v4 SVGs disabled for @${displayName} (reverted to standard icons)`
            )
      );
    } finally {
      setTogglingV4User(null);
    }
  };

  const allowed = isDeveloperAccount(username);
  const apiBase = (settings.customBackendUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(
    /\/+$/,
    ''
  );

  const loadSectionData = useCallback(async () => {
    setLoadingDash(true);
    setDashError(null);
    try {
      const session = await loadAccountSession();
      if (!session?.sessionToken) {
        setDashError(
          tr(
            'Inicia sesión con tu cuenta Blitzex para cargar los datos internos.',
            'Sign in with your Blitzex account to load internal data.',
            lang
          )
        );
        return;
      }

      if (section === 'feedback') {
        const fbRes = await fetchDevFeedbackList(apiBase);
        if (!fbRes.ok) {
          setDashError(
            tr(
              'No se pudo cargar el buzón de comentarios desde el servidor.',
              'Could not load the feedback mailbox from the server.',
              lang
            )
          );
        } else {
          setFeedbackList(fbRes.items);
        }
        return;
      }

      if (section === 'credits') {
        const credRes = await fetchDevCreditsEditorState(apiBase);
        if (credRes.ok && credRes.config) setCreditsCfg(credRes.config);
        if (credRes.ok && credRes.previewCard) setCreditsPreviewBase(credRes.previewCard);
        return;
      }

      if (section === 'logs') {
        setLogs(getRecentDiagnosticLogs(80));
        return;
      }

      const res = await fetch(`${apiBase}/api/v1/dev/dashboard`, {
        headers: { Authorization: `Bearer ${session.sessionToken}` },
      });
      if (!res.ok) {
        setDashError(
          res.status === 403
            ? tr(
                'Sesión sin permisos de desarrollador (vuelve a iniciar sesión como Blitzex).',
                'Session lacks developer permissions (sign in again as Blitzex).',
                lang
              )
            : tr(
                `Error al consultar el servidor (HTTP ${res.status}).`,
                `Error querying the server (HTTP ${res.status}).`,
                lang
              )
        );
        return;
      }
      const data = (await res.json()) as DevDashboardPayload;
      setDashboard(data);
    } catch {
      setDashError(
        tr(
          'Sin conexión con el servidor para cargar estadísticas internas.',
          'No server connection to load internal stats.',
          lang
        )
      );
    } finally {
      setLoadingDash(false);
    }
  }, [apiBase, section, lang]);

  useEffect(() => {
    if (!allowed) return;
    if (section === 'logs') {
      setLogs(getRecentDiagnosticLogs(80));
      return;
    }
    void loadSectionData();
  }, [allowed, section, loadSectionData]);

  if (!allowed) return null;

  const handleSyncCatalogNow = async () => {
    setSyncingCatalog(true);
    try {
      const session = await loadAccountSession();
      if (!session?.sessionToken) return;
      const res = await fetch(`${apiBase}/api/v1/dev/catalog/sync`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${session.sessionToken}` },
      });
      if (!res.ok) {
        onToast(
          t(
            `Error al sincronizar catálogo (HTTP ${res.status})`,
            `Error syncing catalog (HTTP ${res.status})`
          )
        );
        return;
      }
      const out = (await res.json()) as {
        changed?: boolean;
        updatedRegionals?: number;
        addedCostumes?: number;
        addedSpecies?: number;
      };
      onToast(
        out.changed
          ? t(
              `Catálogo actualizado (reg: ${out.updatedRegionals ?? 0}, disfraces: ${out.addedCostumes ?? 0}, especies: ${out.addedSpecies ?? 0})`,
              `Catalog updated (regionals: ${out.updatedRegionals ?? 0}, costumes: ${out.addedCostumes ?? 0}, species: ${out.addedSpecies ?? 0})`
            )
          : t(
              'Catálogo vivo ya al día sin cambios nuevos',
              'Live catalog is already up to date with no new changes'
            )
      );
      void loadSectionData();
    } catch {
      onToast(t('Error de red al sincronizar el catálogo', 'Network error while syncing the catalog'));
    } finally {
      setSyncingCatalog(false);
    }
  };

  const handlePurgeTelemetry = async () => {
    const maxId = dashboard?.telemetry.maxId ?? 0;
    if (maxId <= 0) return;
    setPurgingTelemetry(true);
    try {
      const session = await loadAccountSession();
      if (!session?.sessionToken) return;
      const res = await fetch(`${apiBase}/api/v1/dev/telemetry?upToId=${maxId}`, {
        method: 'DELETE',
        headers: { Authorization: `Bearer ${session.sessionToken}` },
      });
      if (res.ok) {
        onToast(
          t(`Telemetría purgada hasta #${maxId}`, `Telemetry purged up to #${maxId}`)
        );
        void loadSectionData();
      } else {
        onToast(t(`No se pudo purgar (HTTP ${res.status})`, `Could not purge (HTTP ${res.status})`));
      }
    } catch {
      onToast(t('Error de red al purgar telemetría', 'Network error while purging telemetry'));
    } finally {
      setPurgingTelemetry(false);
    }
  };

  const handleResolveBug = async (id: string) => {
    const provider = getBackendProvider(settings.backendMode, settings.customBackendUrl);
    await provider.bugReports.markBugResolved(id);
    setDashboard((prev) =>
      prev
        ? {
            ...prev,
            bugs: prev.bugs.map((b) => (b.id === id ? { ...b, resolved: true } : b)),
          }
        : prev
    );
    onToast(t('Reporte marcado como resuelto', 'Report marked as resolved'));
  };

  const handleToggleFeedbackRead = async (item: DeveloperFeedbackItem) => {
    const nextRead = !item.isRead;
    const ok = await setDevFeedbackRead(item.id, nextRead, apiBase);
    if (!ok) {
      onToast(
        t('No se pudo actualizar el estado del comentario', 'Could not update comment status')
      );
      return;
    }
    setFeedbackList((prev) =>
      prev.map((x) => (x.id === item.id ? { ...x, isRead: nextRead } : x))
    );
  };

  const handleDeleteFeedback = async (id: string) => {
    const ok = await deleteDevFeedbackItem(id, apiBase);
    if (!ok) {
      onToast(t('No se pudo eliminar el comentario', 'Could not delete comment'));
      return;
    }
    setFeedbackList((prev) => prev.filter((x) => x.id !== id));
    onToast(t('Comentario eliminado del buzón', 'Comment deleted from inbox'));
  };

  const handleSaveCredits = async () => {
    setSavingCredits(true);
    try {
      const res = await saveDevCreditsConfig(creditsCfg, apiBase);
      if (!res.ok) {
        onToast(
          t(
            'No se pudieron guardar los créditos en el servidor.',
            'Could not save credits on the server.'
          )
        );
        return;
      }
      if (res.config) setCreditsCfg(res.config);
      if (res.previewCard) setCreditsPreviewBase(res.previewCard);
      onUpdateSettings({
        ...settings,
        featureFlags: {
          ...(settings.featureFlags ?? { showDeveloperCredits: false }),
          showDeveloperCredits: Boolean(res.config?.visible ?? creditsCfg.visible),
        },
      });
      onToast(
        (res.config?.visible ?? creditsCfg.visible)
          ? t(
              'Créditos guardados y VISIBLES para todos en tiempo real',
              'Credits saved and VISIBLE to everyone in real time'
            )
          : t(
              'Créditos guardados (ocultos al público por ahora)',
              'Credits saved (hidden from public for now)'
            )
      );
    } finally {
      setSavingCredits(false);
    }
  };

  const livePreviewCard: PublicDeveloperCard = {
    username: creditsPreviewBase?.username || username || 'Blitzex',
    role: creditsCfg.role || 'Creador y desarrollador de TradeSync PG',
    description: creditsCfg.description,
    appFriendCode: creditsPreviewBase?.appFriendCode || '0000-0000',
    team: creditsPreviewBase?.team || 'valor',
    trainerLevel: creditsPreviewBase?.trainerLevel,
    avatarId: creditsPreviewBase?.avatarId,
    vivillonPatternId: creditsPreviewBase?.vivillonPatternId,
    ...(creditsCfg.showTrainerStats && creditsPreviewBase?.stats
      ? { stats: creditsPreviewBase.stats }
      : {}),
    socials: creditsCfg.socials.filter((s) => s.enabled && s.url.trim().startsWith('http')),
    updatedAt: Date.now(),
  };

  const visibleTelemetry = (dashboard?.telemetry.recent ?? []).filter((t) =>
    onlyErrors ? !t.ok : true
  );

  const visibleFeedback = feedbackList.filter((item) => {
    if (feedbackFilter === 'unread') return !item.isRead;
    if (feedbackFilter === 'all') return true;
    return item.category === feedbackFilter;
  });

  const unreadFeedbackCount = feedbackList.filter((f) => !f.isRead).length;

  return (
    <div className="space-y-3.5">
      {/* Compact Status & Refresh Header Card */}
      <div className="soft-card rounded-3xl p-3.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-2xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center shrink-0">
            <Shield className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <div className="text-xs font-black text-zinc-900 truncate">
              {t(`Modo Desarrollador · @${username}`, `Developer Mode · @${username}`)}
            </div>
            <div className="text-[10.5px] font-mono text-zinc-500 truncate">
              {connectionState} · {connectionMessage}
            </div>
          </div>
        </div>
        <button
          type="button"
          onClick={() => void loadSectionData()}
          disabled={loadingDash}
          aria-label={t('Actualizar datos internos', 'Refresh internal data')}
          className="px-3 py-1.5 rounded-full bg-zinc-100 text-zinc-700 text-[11px] font-bold flex items-center gap-1 shrink-0"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loadingDash ? 'animate-spin' : ''}`} />
          {t('Actualizar', 'Refresh')}
        </button>
      </div>

      {dashError && (
        <div className="p-3 rounded-2xl bg-amber-500/15 border border-amber-500/35 text-xs text-amber-400 flex items-start gap-2">
          <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
          <span>{dashError}</span>
        </div>
      )}

      {/* SECTION 1: OVERVIEW */}
      {section === 'overview' && (
        <div className="space-y-3">
          {loadingDash && !dashboard ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              {t('Cargando métricas en vivo...', 'Loading live metrics...')}
            </div>
          ) : dashboard ? (
            <>
              <div className="grid grid-cols-3 gap-2">
                <button
                  type="button"
                  onClick={() => onNavigateSection?.('accounts')}
                  className="soft-card rounded-2xl p-2.5 text-center transition active:scale-95"
                >
                  <div className="text-lg font-black text-zinc-900">
                    {dashboard.stats.totalAccounts}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">
                    {t('Cuentas', 'Accounts')}
                  </div>
                </button>
                <div className="soft-card rounded-2xl p-2.5 text-center">
                  <div className="text-lg font-black text-emerald-500">
                    {dashboard.stats.activeSessions}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">
                    {t('Sesiones activas', 'Active sessions')}
                  </div>
                </div>
                <div className="soft-card rounded-2xl p-2.5 text-center">
                  <div className="text-lg font-black text-sky-500">
                    {dashboard.stats.totalFriendships}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">
                    {t('Amistades', 'Friendships')}
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => onNavigateSection?.('telemetry')}
                  className="soft-card rounded-2xl p-2.5 text-center transition active:scale-95"
                >
                  <div className="text-lg font-black text-amber-500">
                    {dashboard.telemetry.successRatePct}%
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">
                    OCR OK ({dashboard.telemetry.total})
                  </div>
                </button>
                <button
                  type="button"
                  onClick={() => onNavigateSection?.('feedback')}
                  className="soft-card rounded-2xl p-2.5 text-center transition active:scale-95"
                >
                  <div className="text-lg font-black text-indigo-400">
                    {dashboard.stats.unreadFeedback ?? 0}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">
                    {t('Buzón sin leer', 'Unread inbox')}
                  </div>
                </button>
                <button
                  type="button"
                  onClick={() => onNavigateSection?.('bugs')}
                  className="soft-card rounded-2xl p-2.5 text-center transition active:scale-95"
                >
                  <div className="text-lg font-black text-rose-400">
                    {dashboard.stats.openBugs}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">
                    {t('Bugs abiertos', 'Open bugs')}
                  </div>
                </button>
              </div>

              {/* Live Catalog Card */}
              <div className="soft-card rounded-3xl p-4 space-y-2">
                <div className="flex items-center justify-between gap-2">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                    <Database className="w-3.5 h-3.5 text-sky-500" />
                    {t('Catálogo vivo del servidor', 'Live server catalog')}
                  </div>
                  <button
                    type="button"
                    disabled={syncingCatalog}
                    onClick={() => void handleSyncCatalogNow()}
                    className="px-2.5 py-1 rounded-full bg-sky-500/20 text-sky-500 text-[10px] font-extrabold flex items-center gap-1"
                  >
                    <RefreshCw className={`w-3 h-3 ${syncingCatalog ? 'animate-spin' : ''}`} />
                    {syncingCatalog
                      ? t('Sincronizando...', 'Syncing...')
                      : t('Sincronizar ahora', 'Sync now')}
                  </button>
                </div>
                {dashboard.catalog ? (
                  <div className="text-[11px] text-zinc-600 space-y-0.5 font-mono">
                    <div>
                      {t('Versión:', 'Version:')} {dashboard.catalog.catalogVersion}
                    </div>
                    <div>
                      {t('Regionales:', 'Regionals:')} {dashboard.catalog.geographicRegionals} ·{' '}
                      {t('Disfraces:', 'Costumes:')} {dashboard.catalog.costumeAdditions} · Raids:{' '}
                      {dashboard.catalog.featuredRaidBosses}
                    </div>
                  </div>
                ) : (
                  <div className="text-[11px] text-zinc-500">
                    {t('Sin estado en caché todavía.', 'No cached status yet.')}
                  </div>
                )}
              </div>

              {/* Temporary Admin-Only v4 Bespoke SVG Preview Controls (strictly @Blitzex) */}
              <div className="soft-card rounded-3xl p-4 space-y-2.5 border border-fuchsia-500/30">
                <div className="flex items-center justify-between gap-2">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5 min-w-0">
                    <Eye className="w-3.5 h-3.5 text-fuchsia-400 shrink-0" />
                    <span className="truncate">
                      {t('Prueba SVGs propios v4 (temporal)', 'v4 Custom SVGs test (temporary)')}
                    </span>
                  </div>
                  <button
                    type="button"
                    disabled={togglingV4User === myNormalizedUsername}
                    onClick={() => {
                      const activeNow = dashboard
                        ? v4TestersSet.has(myNormalizedUsername)
                        : localV4Enabled;
                      void handleToggleV4SpritesForAccount(
                        myNormalizedUsername,
                        username,
                        !activeNow
                      );
                    }}
                    className={`shrink-0 px-3 py-1 rounded-full text-[10.5px] font-black border transition active:scale-95 ${
                      (dashboard ? v4TestersSet.has(myNormalizedUsername) : localV4Enabled)
                        ? 'bg-fuchsia-500/20 border-fuchsia-500/50 text-fuchsia-400'
                        : 'bg-zinc-100 border-zinc-200 text-zinc-600'
                    }`}
                  >
                    {togglingV4User === myNormalizedUsername
                      ? '...'
                      : (dashboard ? v4TestersSet.has(myNormalizedUsername) : localV4Enabled)
                        ? t('Activado en mi cuenta', 'ON on my account')
                        : t('Desactivado en mi cuenta', 'OFF on my account')}
                  </button>
                </div>
                <p className="text-[11px] text-zinc-500 leading-snug">
                  {t(
                    'Solo visible en Modo Desarrollador. Al activarlo en tu cuenta o en otra cuenta desde «Cuentas», esa app pasa a mostrar los SVGs propios v4; al desmarcarlo vuelve a los sprites actuales.',
                    'Visible only in Developer Mode. Toggling it for your account or another account in Accounts switches that user live between v4 bespoke SVGs and standard sprites.'
                  )}
                </p>
                <div className="flex items-center justify-between gap-2 text-[10.5px]">
                  <span className="font-bold text-zinc-600">
                    {t(
                      `Cuentas en test v4: ${v4TestersSet.size}`,
                      `Accounts in v4 test: ${v4TestersSet.size}`
                    )}
                  </span>
                  <button
                    type="button"
                    onClick={() => onNavigateSection?.('accounts')}
                    className="px-2.5 py-1 rounded-full bg-fuchsia-500/15 text-fuchsia-400 font-bold"
                  >
                    {t('Gestionar cuentas →', 'Manage accounts →')}
                  </button>
                </div>
              </div>

              {/* Play Store Inverted Override: v4 SVGs ON by default; @Blitzex can grant classic sprites per account */}
              <div className="soft-card rounded-3xl p-4 space-y-2.5 border border-sky-500/30">
                <div className="flex items-center justify-between gap-2">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5 min-w-0">
                    <Sparkles className="w-3.5 h-3.5 text-sky-400 shrink-0" />
                    <span className="truncate">
                      {t('Play Store · Sprites clásicos (inverso)', 'Play Store · Classic sprites (inverted)')}
                    </span>
                  </div>
                  <button
                    type="button"
                    disabled={togglingClassicUser === myNormalizedUsername}
                    onClick={() => {
                      const activeNow = dashboard
                        ? classicTestersSet.has(myNormalizedUsername)
                        : localClassicEnabled;
                      void handleToggleClassicSpritesForAccount(
                        myNormalizedUsername,
                        username,
                        !activeNow
                      );
                    }}
                    className={`shrink-0 px-3 py-1 rounded-full text-[10.5px] font-black border transition active:scale-95 ${
                      (dashboard ? classicTestersSet.has(myNormalizedUsername) : localClassicEnabled)
                        ? 'bg-sky-500/20 border-sky-500/50 text-sky-400'
                        : 'bg-zinc-100 border-zinc-200 text-zinc-600'
                    }`}
                  >
                    {togglingClassicUser === myNormalizedUsername
                      ? '...'
                      : (dashboard ? classicTestersSet.has(myNormalizedUsername) : localClassicEnabled)
                        ? t('Sprites: ON', 'Sprites: ON')
                        : t('SVGs v4 (defecto)', 'v4 SVGs (default)')}
                  </button>
                </div>
                <p className="text-[11px] text-zinc-500 leading-snug">
                  {t(
                    `En la app de Google Play los SVGs propios v4 vienen activados por defecto para todos. Desde aquí o en «Cuentas» puedes activar sprites clásicos solo a las cuentas que elijas.${onPlayStore ? ' (Están en canal Play Store)' : ''}`,
                    `On Google Play builds, v4 bespoke SVGs are ON by default for everyone. Toggle classic sprites here or in Accounts strictly for the accounts you choose.${onPlayStore ? ' (Active Play Store channel)' : ''}`
                  )}
                </p>
                <div className="flex items-center justify-between gap-2 text-[10.5px]">
                  <span className="font-bold text-zinc-600">
                    {t(
                      `Cuentas con sprites en Play Store: ${classicTestersSet.size}`,
                      `Accounts with classic sprites on Play Store: ${classicTestersSet.size}`
                    )}
                  </span>
                  <button
                    type="button"
                    onClick={() => onNavigateSection?.('accounts')}
                    className="px-2.5 py-1 rounded-full bg-sky-500/15 text-sky-400 font-bold"
                  >
                    {t('Gestionar cuentas →', 'Manage accounts →')}
                  </button>
                </div>
              </div>

              {/* Opt-in Developer Diagnostic Export (strictly @Blitzex, explicit 1-tap upload & delete) */}
              <div className="soft-card rounded-3xl p-4 space-y-2.5 border border-indigo-500/25">
                <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                  <Sparkles className="w-3.5 h-3.5 text-indigo-400" />
                  {t(
                    'Diagnóstico temporal de Amistades y Postales (solo tú)',
                    'Temporary Friendships & Postcards diagnostic (only you)'
                  )}
                </div>
                <p className="text-[11px] text-zinc-500 leading-snug">
                  {t(
                    `Tu bóveda privada sigue cifrada de extremo a extremo. Pulsa aquí solo cuando quieras enviarme una foto temporal de tus ${(friendshipEntries ?? []).length} amistades/postales para depurar errores de OCR o Vivillon, y bórrala en cuanto terminemos.`,
                    `Your private vault stays end-to-end encrypted. Tap here only when you want to send a temporary snapshot of your ${(friendshipEntries ?? []).length} friendships/postcards for OCR/Vivillon debugging, and delete it right after.`
                  )}
                </p>
                <div className="flex flex-wrap gap-1.5">
                  <button
                    type="button"
                    onClick={async () => {
                      try {
                        const session = await loadAccountSession();
                        if (!session?.sessionToken) {
                          onToast(t('Inicia sesión primero.', 'Sign in first.'));
                          return;
                        }
                        const compactEntries = (friendshipEntries ?? []).map((e) => ({
                          trainerName: e.trainerName,
                          targetTier: e.targetTier,
                          pointsRemaining: e.pointsRemaining,
                          isLuckyFriend: e.isLuckyFriend,
                          vivillonPatternId: e.vivillonPatternId,
                          vivillonLocations: e.vivillonLocations,
                          friendshipLevelPending: e.friendshipLevelPending,
                          updatedAt: e.updatedAt,
                          source: e.source,
                        }));
                        const res = await fetch(`${apiBase}/api/v1/dev/diagnostics/friendships`, {
                          method: 'POST',
                          headers: {
                            'Content-Type': 'application/json',
                            Authorization: `Bearer ${session.sessionToken}`,
                          },
                          body: JSON.stringify({
                            appVersion: APP_INFO.versionName,
                            exportedAt: Date.now(),
                            entries: compactEntries,
                            overrides: loadLearnedPostcardOverrides(),
                          }),
                        });
                        if (!res.ok) {
                          onToast(t(`Error al subir diagnóstico (HTTP ${res.status})`, `Diagnostic upload failed (HTTP ${res.status})`));
                          return;
                        }
                        onToast(
                          t(
                            `Diagnóstico enviado (${compactEntries.length} amistades/postales). Avísame para revisarlo.`,
                            `Diagnostic uploaded (${compactEntries.length} entries).`
                          )
                        );
                      } catch {
                        onToast(t('Sin conexión para enviar el diagnóstico.', 'Offline — could not upload diagnostic.'));
                      }
                    }}
                    className="px-3 py-1.5 rounded-full team-btn text-[11px] font-extrabold inline-flex items-center gap-1"
                  >
                    <Save className="w-3.5 h-3.5" />
                    {t('Enviar mi diagnóstico', 'Upload my diagnostic')}
                  </button>
                  <button
                    type="button"
                    onClick={async () => {
                      try {
                        const session = await loadAccountSession();
                        if (!session?.sessionToken) return;
                        const res = await fetch(`${apiBase}/api/v1/dev/diagnostics/friendships`, {
                          method: 'DELETE',
                          headers: { Authorization: `Bearer ${session.sessionToken}` },
                        });
                        if (res.ok) {
                          onToast(t('Diagnóstico borrado del servidor.', 'Diagnostic deleted from server.'));
                        }
                      } catch {
                        onToast(t('No se pudo borrar del servidor.', 'Could not delete from server.'));
                      }
                    }}
                    className="px-3 py-1.5 rounded-full bg-rose-500/15 text-rose-400 text-[11px] font-extrabold inline-flex items-center gap-1"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                    {t('Borrar del servidor', 'Delete from server')}
                  </button>
                </div>
              </div>

              {dashboard.telemetry.total > 0 && (
                <div className="grid grid-cols-2 gap-2">
                  <div className="soft-card rounded-2xl p-3 space-y-1.5">
                    <div className="text-[10.5px] font-extrabold text-zinc-700">
                      {t('Escaneos por versión', 'Scans by version')}
                    </div>
                    {dashboard.telemetry.byVersion.map((v) => (
                      <div
                        key={v.version}
                        className="flex items-center justify-between text-[11px] font-mono"
                      >
                        <span className="text-zinc-900 font-bold">v{v.version}</span>
                        <span className="text-zinc-500">
                          {t(`${v.count} (${v.fails} fallos)`, `${v.count} (${v.fails} fails)`)}
                        </span>
                      </div>
                    ))}
                  </div>
                  <div className="soft-card rounded-2xl p-3 space-y-1.5">
                    <div className="text-[10.5px] font-extrabold text-zinc-700">
                      {t('Escaneos por modo', 'Scans by mode')}
                    </div>
                    {dashboard.telemetry.byMode.map((m) => (
                      <div
                        key={m.mode}
                        className="flex items-center justify-between text-[11px] font-mono"
                      >
                        <span className="text-zinc-900 font-bold uppercase">{m.mode}</span>
                        <span className="text-zinc-500">
                          {t(`${m.count} (${m.fails} fallos)`, `${m.count} (${m.fails} fails)`)}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {dashboard.telemetry.topFailingSpecies.length > 0 && (
                <div className="p-3.5 rounded-3xl bg-rose-500/10 border border-rose-500/25 space-y-1.5">
                  <div className="text-[10.5px] font-extrabold text-rose-400">
                    {t(
                      'Especies con más fallos OCR pendientes',
                      'Species with most pending OCR failures'
                    )}
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {dashboard.telemetry.topFailingSpecies.map((f) => (
                      <span
                        key={f.species}
                        className="px-2 py-0.5 rounded-full bg-rose-500/15 text-rose-400 text-[10.5px] font-bold"
                      >
                        {f.species}: {f.fails}
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </>
          ) : null}
        </div>
      )}

      {/* SECTION 2: INTERNAL DEVELOPER FEEDBACK MAILBOX */}
      {section === 'feedback' && (
        <div className="space-y-3">
          <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <Inbox className="w-4 h-4 text-indigo-400" />
                {t(
                  `Buzón interno de comentarios (${feedbackList.length})`,
                  `Internal feedback mailbox (${feedbackList.length})`
                )}
              </div>
              {unreadFeedbackCount > 0 && (
                <span className="px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-400 text-[10px] font-extrabold">
                  {t(`${unreadFeedbackCount} sin leer`, `${unreadFeedbackCount} unread`)}
                </span>
              )}
            </div>
            <p className="text-[11px] text-zinc-500 leading-snug">
              {t(
                'Mensajes privados enviados desde tu tarjeta «Sobre el desarrollador». Solo visibles para ti y para la IA al revisar mejoras de la app.',
                'Private messages sent from your "About the developer" card. Visible only to you and the AI when reviewing app improvements.'
              )}
            </p>
            <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar">
              {(
                [
                  ['all', t(`Todos (${feedbackList.length})`, `All (${feedbackList.length})`)],
                  [
                    'unread',
                    t(`Sin leer (${unreadFeedbackCount})`, `Unread (${unreadFeedbackCount})`),
                  ],
                  ['bug', t('Errores', 'Bugs')],
                  ['vivillon_dispute', t('Vivillon', 'Vivillon')],
                  ['suggestion', t('Ideas', 'Ideas')],
                  ['thanks', t('Gracias', 'Thanks')],
                ] as const
              ).map(([id, label]) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => setFeedbackFilter(id)}
                  className={`shrink-0 px-2.5 py-1 rounded-full text-[10.5px] font-bold border transition ${
                    feedbackFilter === id
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-500'
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>
          </div>

          {loadingDash && feedbackList.length === 0 ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              {t('Cargando buzón de comentarios...', 'Loading feedback mailbox...')}
            </div>
          ) : visibleFeedback.length === 0 ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              {t('No hay comentarios en esta vista todavía.', 'No comments in this view yet.')}
            </div>
          ) : (
            <div className="space-y-2">
              {visibleFeedback.map((item) => {
                const meta = FEEDBACK_META[item.category] ?? FEEDBACK_META.suggestion;
                const metaLabel = t(meta.label, meta.enLabel);
                const CatIcon = meta.Icon;
                return (
                  <div
                    key={item.id}
                    className={`soft-card rounded-3xl p-3.5 space-y-2 border transition ${
                      item.isRead ? 'opacity-75 border-zinc-200/60' : 'border-indigo-500/40'
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2 flex-wrap">
                      <div className="flex items-center gap-1.5 min-w-0">
                        {!item.isRead && (
                          <span className="w-2 h-2 rounded-full bg-indigo-400 shrink-0" />
                        )}
                        <span
                          className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-extrabold border ${meta.badgeClass}`}
                        >
                          <CatIcon className="w-3 h-3" />
                          {metaLabel}
                        </span>
                        <span className="text-xs font-black text-zinc-900 truncate">
                          @{item.senderUsername}
                        </span>
                      </div>
                      <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                        {item.appVersion ? `v${item.appVersion} · ` : ''}
                        {formatShortDate(item.createdAt, dateLocale)}
                      </span>
                    </div>

                    <p className="text-xs text-zinc-800 whitespace-pre-wrap leading-relaxed bg-zinc-50 rounded-2xl p-2.5 border border-zinc-200/60">
                      {item.message}
                    </p>

                    {item.category === 'vivillon_dispute' &&
                      (() => {
                        const dispute = parseVivillonDisputeMessage(item.message);
                        if (!dispute) return null;
                        const currentPat = VIVILLON_PATTERNS.find(
                          (p) => p.id === dispute.currentPatternId
                        );
                        const proposedPat = VIVILLON_PATTERNS.find(
                          (p) => p.id === dispute.proposedPatternId
                        );
                        const currentLabel = currentPat
                          ? getVivillonLocalizedName(currentPat, lang)
                          : dispute.currentPatternId;
                        const proposedLabel = proposedPat
                          ? getVivillonLocalizedName(proposedPat, lang)
                          : dispute.proposedPatternId;
                        const suggestions = findFriendsToVerifyVivillonDispute(
                          dispute,
                          friendshipEntries ?? []
                        );
                        return (
                          <div className="rounded-2xl bg-emerald-500/8 border border-emerald-500/25 p-2.5 space-y-2">
                            <div className="flex flex-wrap items-center gap-1.5 text-[10.5px]">
                              <span className="px-2 py-0.5 rounded-full bg-zinc-100 text-zinc-700 font-bold">
                                {t('Oficial:', 'Official:')} {currentLabel}
                              </span>
                              <span className="text-zinc-400">→</span>
                              <span className="px-2 py-0.5 rounded-full bg-amber-500/15 text-amber-500 font-extrabold">
                                {t('Propuesto:', 'Proposed:')} {proposedLabel}
                              </span>
                            </div>

                            <div className="space-y-1">
                              <div className="text-[10.5px] font-extrabold text-zinc-800">
                                {t(
                                  'Amistades tuyas a las que abrir regalo para comprobarlo (pulsa para copiar nick):',
                                  'Your friends whose gift you can open to verify (tap to copy nickname):'
                                )}
                              </div>
                              {suggestions.length === 0 ? (
                                <div className="text-[10.5px] text-zinc-500">
                                  {t(
                                    'Ninguna de tus amistades escaneadas tiene postales de esta zona ni de estos motivos todavía.',
                                    'None of your scanned friends have postcards from this area or patterns yet.'
                                  )}
                                </div>
                              ) : (
                                <div className="flex flex-wrap gap-1.5">
                                  {suggestions.map((s) => {
                                    const badge =
                                      s.matchKind === 'exact_location'
                                        ? t('Misma ubicación', 'Exact location')
                                        : s.matchKind === 'same_region'
                                          ? t('Misma zona', 'Same area')
                                          : t('Mismo motivo', 'Same pattern');
                                    const patObj = s.vivillonPatternId
                                      ? VIVILLON_PATTERNS.find((p) => p.id === s.vivillonPatternId)
                                      : null;
                                    const patName = patObj
                                      ? getVivillonLocalizedName(patObj, lang)
                                      : '';
                                    return (
                                      <button
                                        key={`${s.trainerName}-${s.matchKind}`}
                                        type="button"
                                        onClick={async () => {
                                          await copyTextToClipboard(s.trainerName);
                                          onToast(
                                            t(
                                              `Nick «${s.trainerName}» copiado para buscarlo en Pokémon GO`,
                                              `Nickname "${s.trainerName}" copied to search in Pokémon GO`
                                            )
                                          );
                                        }}
                                        className={`px-2 py-1 rounded-xl border text-left text-[10px] leading-tight transition active:scale-95 ${
                                          s.matchKind === 'exact_location'
                                            ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-600'
                                            : s.matchKind === 'same_region'
                                              ? 'bg-sky-500/15 border-sky-500/35 text-sky-600'
                                              : 'bg-zinc-100 border-zinc-200 text-zinc-700'
                                        }`}
                                      >
                                        <div className="font-extrabold">
                                          {s.trainerName}{' '}
                                          <span className="font-semibold opacity-80">· {badge}</span>
                                        </div>
                                        {(s.matchedLocation || patName) && (
                                          <div className="text-[9.5px] opacity-80 truncate max-w-[220px]">
                                            {s.matchedLocation
                                              ? `${s.matchedLocation}${patName ? ` (${patName})` : ''}`
                                              : patName}
                                          </div>
                                        )}
                                      </button>
                                    );
                                  })}
                                </div>
                              )}
                            </div>

                            <div className="flex flex-wrap gap-1.5 pt-0.5">
                              <button
                                type="button"
                                onClick={async () => {
                                  const session = await loadAccountSession();
                                  const res = await saveRemotePostcardOverride({
                                    session,
                                    username,
                                    profileId: profileId || 'blitzex',
                                    locationKey: dispute.locationKey,
                                    patternId: dispute.proposedPatternId,
                                    appVersion: APP_INFO.versionName,
                                    serverUrl: settings.customBackendUrl,
                                  });
                                  if (!res.ok) {
                                    onToast(
                                      t(
                                        'No se pudo actualizar el motivo global en el servidor.',
                                        'Could not update global pattern on server.'
                                      )
                                    );
                                    return;
                                  }
                                  saveLearnedPostcardOverride(
                                    dispute.locationKey,
                                    dispute.proposedPatternId
                                  );
                                  if (
                                    Capacitor.isNativePlatform() &&
                                    Capacitor.getPlatform() === 'android'
                                  ) {
                                    void syncOverlayQuickData({
                                      postcardOverridesJson: JSON.stringify(
                                        loadLearnedPostcardOverrides()
                                      ),
                                    });
                                  }
                                  if (!item.isRead) {
                                    await handleToggleFeedbackRead(item);
                                  }
                                  onToast(
                                    t(
                                      `Aplicado «${proposedLabel}» para «${dispute.locationKey}» para todos`,
                                      `Applied "${proposedLabel}" for "${dispute.locationKey}" for everyone`
                                    )
                                  );
                                }}
                                className="px-2.5 py-1 rounded-full bg-emerald-600 text-white text-[10.5px] font-extrabold inline-flex items-center gap-1"
                              >
                                <CheckCircle2 className="w-3 h-3" />
                                {t(`Aplicar «${proposedLabel}» para todos`, `Apply "${proposedLabel}" globally`)}
                              </button>
                            </div>
                          </div>
                        );
                      })()}

                    <div className="flex items-center justify-between gap-2 pt-0.5">
                      <div className="flex items-center gap-1.5">
                        <button
                          type="button"
                          onClick={() => void handleToggleFeedbackRead(item)}
                          className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10.5px] font-bold text-zinc-700 inline-flex items-center gap-1"
                        >
                          {item.isRead ? (
                            <>
                              <Mail className="w-3 h-3" />
                              {t('Marcar sin leer', 'Mark unread')}
                            </>
                          ) : (
                            <>
                              <MailOpen className="w-3 h-3 text-emerald-500" />
                              {t('Marcar leído', 'Mark read')}
                            </>
                          )}
                        </button>
                        <button
                          type="button"
                          onClick={async () => {
                            await copyTextToClipboard(
                              `[${metaLabel}] @${item.senderUsername} (v${item.appVersion}): ${item.message}`
                            );
                            onToast(t('Comentario copiado', 'Comment copied'));
                          }}
                          className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10.5px] font-bold text-zinc-700 inline-flex items-center gap-1"
                        >
                          <Copy className="w-3 h-3" />
                          {t('Copiar', 'Copy')}
                        </button>
                      </div>
                      <button
                        type="button"
                        aria-label={t('Eliminar comentario', 'Delete comment')}
                        onClick={() => void handleDeleteFeedback(item.id)}
                        className="p-1.5 rounded-full text-zinc-400 hover:text-rose-500"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* SECTION 3: ACCOUNTS */}
      {section === 'accounts' && (
        <div className="space-y-2">
          {(dashboard?.accounts ?? []).length === 0 ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              {loadingDash
                ? t('Cargando cuentas...', 'Loading accounts...')
                : t('No hay cuentas registradas todavía.', 'No registered accounts yet.')}
            </div>
          ) : (
            (dashboard?.accounts ?? []).map((acc) => (
              <div key={acc.normalizedUsername} className="soft-card rounded-3xl p-3.5 space-y-1">
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-1.5 min-w-0">
                    <span className="text-xs font-black text-zinc-900 truncate">
                      @{acc.username}
                    </span>
                    {acc.pendingPasswordSetup ? (
                      <span className="px-1.5 py-0.5 rounded-full bg-amber-500/20 text-amber-400 text-[9.5px] font-bold">
                        {t('Sin contraseña aún', 'No password yet')}
                      </span>
                    ) : (
                      <span className="px-1.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-500 text-[9.5px] font-bold">
                        {t(
                          `${acc.activeSessions} sesión${acc.activeSessions === 1 ? '' : 'es'}`,
                          `${acc.activeSessions} session${acc.activeSessions === 1 ? '' : 's'}`
                        )}
                      </span>
                    )}
                  </div>
                  {acc.friendCode && (
                    <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                      {acc.friendCode}
                    </span>
                  )}
                </div>
                <div className="flex flex-wrap items-center justify-between gap-1.5 pt-0.5">
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-zinc-100 border border-zinc-200/80 text-[10px] font-bold text-zinc-700">
                      {acc.devicePlatform === 'web' ? (
                        <Monitor className="w-3 h-3 text-sky-500" />
                      ) : (
                        <Smartphone
                          className={`w-3 h-3 ${
                            acc.devicePlatform === 'ios'
                              ? 'text-indigo-400'
                              : acc.devicePlatform === 'android'
                                ? 'text-emerald-500'
                                : 'text-zinc-400'
                          }`}
                        />
                      )}
                      {(acc.deviceLabel ? acc.deviceLabel.replace(/\uFFFD/g, '·') : '') ||
                        t('Dispositivo sin reportar aún', 'Device not reported yet')}
                    </span>
                    <span
                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-mono font-bold border ${
                        acc.appVersion
                          ? 'bg-indigo-500/12 border-indigo-500/30 text-indigo-400'
                          : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                      }`}
                    >
                      <Tag className="w-2.5 h-2.5" />
                      {acc.appVersion
                        ? `v${acc.appVersion}`
                        : t('Versión anterior', 'Older version')}
                    </span>
                  </div>
                  <div className="flex flex-wrap items-center gap-1.5">
                    <button
                      type="button"
                      disabled={togglingV4User === acc.normalizedUsername}
                      onClick={() =>
                        void handleToggleV4SpritesForAccount(
                          acc.normalizedUsername,
                          acc.username,
                          !v4TestersSet.has(acc.normalizedUsername)
                        )
                      }
                      className={`shrink-0 px-2.5 py-0.5 rounded-full text-[10px] font-extrabold border transition active:scale-95 flex items-center gap-1 ${
                        v4TestersSet.has(acc.normalizedUsername)
                          ? 'bg-fuchsia-500/20 border-fuchsia-500/50 text-fuchsia-400'
                          : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                      }`}
                    >
                      <Eye className="w-2.5 h-2.5 shrink-0" />
                      {togglingV4User === acc.normalizedUsername
                        ? '...'
                        : v4TestersSet.has(acc.normalizedUsername)
                          ? t('SVGs v4: ON', 'v4 SVGs: ON')
                          : t('SVGs v4: OFF', 'v4 SVGs: OFF')}
                    </button>
                    <button
                      type="button"
                      disabled={togglingClassicUser === acc.normalizedUsername}
                      onClick={() =>
                        void handleToggleClassicSpritesForAccount(
                          acc.normalizedUsername,
                          acc.username,
                          !classicTestersSet.has(acc.normalizedUsername)
                        )
                      }
                      className={`shrink-0 px-2.5 py-0.5 rounded-full text-[10px] font-extrabold border transition active:scale-95 flex items-center gap-1 ${
                        classicTestersSet.has(acc.normalizedUsername)
                          ? 'bg-sky-500/20 border-sky-500/50 text-sky-400'
                          : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                      }`}
                    >
                      <Sparkles className="w-2.5 h-2.5 shrink-0" />
                      {togglingClassicUser === acc.normalizedUsername
                        ? '...'
                        : classicTestersSet.has(acc.normalizedUsername)
                          ? t('Play Sprites: ON', 'Play Sprites: ON')
                          : t('Play Sprites: OFF', 'Play Sprites: OFF')}
                    </button>
                  </div>
                </div>
                <div className="text-[10.5px] text-zinc-500 flex flex-wrap gap-x-3 gap-y-0.5">
                  <span>
                    {t('Alta:', 'Created:')} {formatShortDate(acc.createdAt, dateLocale)}
                  </span>
                  <span>
                    {t('Bóveda:', 'Vault:')}{' '}
                    {acc.hasVault
                      ? formatShortDate(acc.vaultUpdatedAt, dateLocale)
                      : t('Sin copia', 'No backup')}
                  </span>
                  <span>
                    {t('Últ. actividad:', 'Last active:')}{' '}
                    {formatShortDate(acc.lastOnlineAt, dateLocale)}
                  </span>
                </div>
              </div>
            ))
          )}
        </div>
      )}

      {/* SECTION 4: OCR TELEMETRY */}
      {section === 'telemetry' && (
        <div className="space-y-2.5">
          <div className="soft-card rounded-3xl p-3 flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setOnlyErrors(false)}
                className={`px-2.5 py-1 rounded-full text-[10.5px] font-bold border ${
                  !onlyErrors ? 'team-pill-active' : 'bg-zinc-100 border-transparent text-zinc-500'
                }`}
              >
                {t(
                  `Todos (${dashboard?.telemetry.recent.length ?? 0})`,
                  `All (${dashboard?.telemetry.recent.length ?? 0})`
                )}
              </button>
              <button
                type="button"
                onClick={() => setOnlyErrors(true)}
                className={`px-2.5 py-1 rounded-full text-[10.5px] font-bold border ${
                  onlyErrors
                    ? 'bg-rose-500/20 border-rose-500/50 text-rose-400'
                    : 'bg-zinc-100 border-transparent text-zinc-500'
                }`}
              >
                {t(
                  `Solo fallos (${dashboard?.telemetry.failCount ?? 0})`,
                  `Failures only (${dashboard?.telemetry.failCount ?? 0})`
                )}
              </button>
            </div>
            {(dashboard?.telemetry.total ?? 0) > 0 && (
              <button
                type="button"
                disabled={purgingTelemetry}
                onClick={() => void handlePurgeTelemetry()}
                className="px-2.5 py-1 rounded-full bg-rose-500/15 text-rose-400 text-[10px] font-extrabold flex items-center gap-1"
              >
                <Trash2 className="w-3 h-3" />
                {purgingTelemetry
                  ? t('Purgando...', 'Purging...')
                  : t('Purgar revisados', 'Purge reviewed')}
              </button>
            )}
          </div>

          {visibleTelemetry.length === 0 ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              {t('Sin registros de telemetría pendientes.', 'No pending telemetry records.')}
            </div>
          ) : (
            <div className="space-y-2">
              {visibleTelemetry.map((row) => (
                <div
                  key={row.id}
                  className={`p-3 rounded-2xl border text-[11px] space-y-1 ${
                    row.ok ? 'soft-card' : 'bg-rose-500/10 border-rose-500/30'
                  }`}
                >
                  <div className="flex items-center justify-between gap-2 font-mono">
                    <span className="font-extrabold text-zinc-900 truncate">
                      #{row.id} · {row.species || t('(desconocido)', '(unknown)')}{' '}
                      <span className="text-[10px] text-zinc-500 uppercase">[{row.mode}]</span>
                    </span>
                    <span className="text-[10px] text-zinc-500 shrink-0">
                      v{row.appVersion} · {row.ok ? 'OK' : t('FALLO', 'FAIL')}
                    </span>
                  </div>
                  {(row.platform || row.lang || row.formId || row.imgSize || row.filledAfterScan) && (
                    <div className="flex flex-wrap gap-1 text-[9.5px] font-mono">
                      {row.platform && (
                        <span className="px-1.5 py-0.5 rounded bg-sky-500/15 text-sky-400 font-bold">
                          {row.platform}
                        </span>
                      )}
                      {row.lang && (
                        <span className="px-1.5 py-0.5 rounded bg-violet-500/15 text-violet-400 font-bold uppercase">
                          {row.lang}
                        </span>
                      )}
                      {row.formId && (
                        <span className="px-1.5 py-0.5 rounded bg-amber-500/15 text-amber-400 font-bold">
                          {row.formId}
                        </span>
                      )}
                      {row.imgSize && (
                        <span className="px-1.5 py-0.5 rounded bg-zinc-500/15 text-zinc-400">
                          {row.imgSize}
                        </span>
                      )}
                      {row.filledAfterScan && (
                        <span className="px-1.5 py-0.5 rounded bg-emerald-500/15 text-emerald-400 font-bold">
                          {t('Rellenado', 'Filled')}
                        </span>
                      )}
                    </div>
                  )}
                  <div className="text-[10.5px] text-zinc-600 font-mono">
                    {[
                      row.iv ? `IV ${row.iv}` : null,
                      row.h ? `${row.h}m` : null,
                      row.w ? `${row.w}kg` : null,
                      row.res ? `→ ${row.res}` : null,
                    ]
                      .filter(Boolean)
                      .join(' · ') || t('Sin datos extraídos', 'No extracted data')}
                  </div>
                  {row.errOcr && (
                    <div className="text-[10px] font-mono text-rose-400 break-words bg-black/15 rounded-lg p-1.5">
                      {row.errOcr.slice(0, 220)}
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* SECTION 5: BUG REPORTS */}
      {section === 'bugs' && (
        <div className="space-y-2.5">
          {(dashboard?.bugs ?? []).length === 0 ? (
            <div className="soft-card rounded-3xl text-center py-8 text-xs text-zinc-500">
              {t('No hay reportes recibidos todavía.', 'No bug reports received yet.')}
            </div>
          ) : (
            <div className="space-y-2">
              {(dashboard?.bugs ?? []).map((r) => (
                <div
                  key={r.id}
                  className={`p-3.5 rounded-3xl border space-y-1.5 ${
                    r.resolved ? 'bg-emerald-500/10 border-emerald-500/30 opacity-70' : 'soft-card'
                  }`}
                >
                  <div className="flex items-center justify-between text-[11px]">
                    <span className="font-extrabold text-zinc-900">
                      @{r.reporterName} · {r.screen}
                    </span>
                    <span className="font-mono text-zinc-500">v{r.appVersion}</span>
                  </div>
                  <p className="text-xs text-zinc-800">{r.description}</p>
                  <div className="flex items-center gap-1.5 pt-1">
                    <button
                      type="button"
                      onClick={async () => {
                        await copyTextToClipboard(JSON.stringify(r, null, 2));
                        onToast(t('Reporte copiado', 'Report copied'));
                      }}
                      className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10px] font-bold text-zinc-700 flex items-center gap-1"
                    >
                      <Copy className="w-3 h-3" />
                      {t('Copiar JSON', 'Copy JSON')}
                    </button>
                    {!r.resolved && (
                      <button
                        type="button"
                        onClick={() => void handleResolveBug(r.id)}
                        className="px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-400 text-[10px] font-bold flex items-center gap-1"
                      >
                        <CheckCircle2 className="w-3 h-3" />
                        {t('Resolver', 'Resolve')}
                      </button>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* SECTION 6: DEVELOPER CREDITS EDITOR + LIVE PREVIEW */}
      {section === 'credits' && (
        <div className="space-y-3">
          <label className="soft-card rounded-3xl p-3.5 flex items-center justify-between gap-3 cursor-pointer">
            <div>
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <Sparkles className="w-3.5 h-3.5 text-indigo-400" />
                {t('Visible para todos los usuarios', 'Visible to all users')}
              </div>
              <div className="text-[11px] text-zinc-500">
                {t(
                  'Actívalo solo cuando hayas ajustado la vista previa. Se aplica en vivo sin actualizar la app.',
                  'Enable only after fine-tuning the preview. Applies live without an app update.'
                )}
              </div>
            </div>
            <input
              type="checkbox"
              checked={creditsCfg.visible}
              onChange={(e) =>
                setCreditsCfg((prev) => ({ ...prev, visible: e.target.checked }))
              }
              className="w-4 h-4 accent-indigo-500 shrink-0"
            />
          </label>

          <div className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="space-y-1">
              <label className="text-[10.5px] font-extrabold text-zinc-600">
                {t('Subtítulo / Rol', 'Subtitle / Role')}
              </label>
              <input
                type="text"
                value={creditsCfg.role}
                onChange={(e) => setCreditsCfg((prev) => ({ ...prev, role: e.target.value }))}
                maxLength={90}
                placeholder={t(
                  'Creador y desarrollador de TradeSync PG',
                  'Creator and developer of TradeSync PG'
                )}
                className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
              />
            </div>
            <div className="space-y-1">
              <label className="text-[10.5px] font-extrabold text-zinc-600">
                {t(
                  `Tu descripción personal (${creditsCfg.description.length}/500)`,
                  `Your personal description (${creditsCfg.description.length}/500)`
                )}
              </label>
              <textarea
                rows={3}
                value={creditsCfg.description}
                onChange={(e) =>
                  setCreditsCfg((prev) => ({ ...prev, description: e.target.value }))
                }
                maxLength={500}
                placeholder={t(
                  'Cuéntale brevemente a la comunidad quién eres, cómo usas la app o cualquier nota...',
                  'Briefly tell the community who you are, how you use the app, or any note...'
                )}
                className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900 resize-none"
              />
            </div>
            <label className="flex items-center justify-between gap-2 pt-1 cursor-pointer">
              <span className="text-[11px] font-bold text-zinc-700">
                {t(
                  'Mostrar resumen de colección (sin ubicación ni código GO)',
                  'Show collection summary (no location or GO code)'
                )}
              </span>
              <input
                type="checkbox"
                checked={creditsCfg.showTrainerStats}
                onChange={(e) =>
                  setCreditsCfg((prev) => ({ ...prev, showTrainerStats: e.target.checked }))
                }
                className="w-4 h-4 accent-indigo-500"
              />
            </label>
          </div>

          <div className="soft-card rounded-3xl p-4 space-y-2">
            <div className="text-[11px] font-extrabold text-zinc-700">
              {t('Enlaces sociales opcionales', 'Optional social links')}
            </div>
            {creditsCfg.socials.map((soc, idx) => (
              <div
                key={soc.id}
                className="p-2.5 rounded-xl bg-zinc-50 border border-zinc-200/80 space-y-1.5"
              >
                <label className="flex items-center justify-between gap-2 cursor-pointer">
                  <span className="text-xs font-extrabold text-zinc-900">{soc.label}</span>
                  <input
                    type="checkbox"
                    checked={soc.enabled}
                    onChange={(e) =>
                      setCreditsCfg((prev) => ({
                        ...prev,
                        socials: prev.socials.map((item, i) =>
                          i === idx ? { ...item, enabled: e.target.checked } : item
                        ),
                      }))
                    }
                    className="w-4 h-4 accent-indigo-500"
                  />
                </label>
                {soc.enabled && (
                  <div className="grid grid-cols-2 gap-1.5">
                    <input
                      type="text"
                      value={soc.handle}
                      onChange={(e) =>
                        setCreditsCfg((prev) => ({
                          ...prev,
                          socials: prev.socials.map((item, i) =>
                            i === idx ? { ...item, handle: e.target.value } : item
                          ),
                        }))
                      }
                      placeholder={t('@usuario', '@username')}
                      className="px-2.5 py-1.5 rounded-lg bg-white text-[11px] text-zinc-900"
                    />
                    <input
                      type="url"
                      value={soc.url}
                      onChange={(e) =>
                        setCreditsCfg((prev) => ({
                          ...prev,
                          socials: prev.socials.map((item, i) =>
                            i === idx ? { ...item, url: e.target.value } : item
                          ),
                        }))
                      }
                      placeholder="https://..."
                      className="px-2.5 py-1.5 rounded-lg bg-white text-[11px] font-mono text-zinc-900"
                    />
                  </div>
                )}
              </div>
            ))}
          </div>

          <div className="space-y-1.5">
            <div className="text-[11px] font-extrabold text-zinc-700 flex items-center justify-between px-1">
              <span className="flex items-center gap-1.5">
                <Eye className="w-3.5 h-3.5 text-indigo-400" />
                {t(
                  'Vista previa exacta (así lo verán los demás)',
                  'Exact preview (how others will see it)'
                )}
              </span>
              <span
                className={`px-2 py-0.5 rounded-full text-[9.5px] font-extrabold ${
                  creditsCfg.visible
                    ? 'bg-emerald-500/20 text-emerald-500'
                    : 'bg-amber-500/20 text-amber-500'
                }`}
              >
                {creditsCfg.visible ? t('PÚBLICO', 'PUBLIC') : t('OCULTO', 'HIDDEN')}
              </span>
            </div>
            <DeveloperCardView card={livePreviewCard} isPreview onToast={onToast} />
          </div>

          <button
            type="button"
            disabled={savingCredits}
            onClick={() => void handleSaveCredits()}
            className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5 disabled:opacity-60"
          >
            <Save className="w-4 h-4" />
            {savingCredits
              ? t('Guardando en servidor...', 'Saving to server...')
              : t('Guardar y aplicar en vivo', 'Save and apply live')}
          </button>
        </div>
      )}

      {/* SECTION 7: LOCAL DIAGNOSTIC LOGS */}
      {section === 'logs' && (
        <div className="soft-card rounded-3xl p-4 space-y-2.5">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold text-zinc-700">
              {t(`Logs locales (${logs.length})`, `Local logs (${logs.length})`)}
            </span>
            <div className="flex gap-1.5">
              <button
                type="button"
                onClick={async () => {
                  await copyTextToClipboard(logs.join('\n'));
                  onToast(t('Logs copiados', 'Logs copied'));
                }}
                className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10px] font-bold text-zinc-700"
              >
                {t('Copiar', 'Copy')}
              </button>
              <button
                type="button"
                onClick={() => {
                  clearDiagnosticLogs();
                  setLogs([]);
                  onToast(t('Logs locales limpiados', 'Local logs cleared'));
                }}
                className="px-2.5 py-1 rounded-full bg-rose-500/15 text-rose-400 text-[10px] font-bold"
              >
                {t('Limpiar', 'Clear')}
              </button>
            </div>
          </div>
          <pre className="p-3 rounded-2xl bg-zinc-900 text-zinc-100 text-[10px] font-mono overflow-x-auto max-h-96 whitespace-pre-wrap">
            {logs.length > 0 ? logs.join('\n') : t('Sin entradas recientes.', 'No recent entries.')}
          </pre>
        </div>
      )}
    </div>
  );
};
