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
import { DeveloperCardView } from './DeveloperCardView';
import type { AppSettings, BugReportItem } from '../../types/appTypes';
import { isDeveloperAccount } from './devAccountGuard';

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
}

function formatShortDate(ms: number): string {
  if (!ms) return '—';
  const d = new Date(ms);
  return d.toLocaleString('es-ES', {
    day: '2-digit',
    month: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  });
}

const FEEDBACK_META: Record<
  DeveloperFeedbackCategory,
  { label: string; badgeClass: string; Icon: React.FC<{ className?: string }> }
> = {
  bug: {
    label: 'Error concreto',
    badgeClass: 'bg-rose-500/18 text-rose-400 border-rose-500/35',
    Icon: Bug,
  },
  suggestion: {
    label: 'Idea / Mejora',
    badgeClass: 'bg-sky-500/18 text-sky-400 border-sky-500/35',
    Icon: Lightbulb,
  },
  thanks: {
    label: 'Agradecimiento',
    badgeClass: 'bg-emerald-500/18 text-emerald-400 border-emerald-500/35',
    Icon: Heart,
  },
};

export const DeveloperModePanel: React.FC<DeveloperModePanelProps> = ({
  section,
  username,
  settings,
  connectionState,
  connectionMessage,
  onUpdateSettings,
  onNavigateSection,
  onToast,
}) => {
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
        setDashError('Inicia sesión con tu cuenta Blitzex para cargar los datos internos.');
        return;
      }

      if (section === 'feedback') {
        const fbRes = await fetchDevFeedbackList(apiBase);
        if (!fbRes.ok) {
          setDashError('No se pudo cargar el buzón de comentarios desde el servidor.');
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
            ? 'Sesión sin permisos de desarrollador (vuelve a iniciar sesión como Blitzex).'
            : `Error al consultar el servidor (HTTP ${res.status}).`
        );
        return;
      }
      const data = (await res.json()) as DevDashboardPayload;
      setDashboard(data);
    } catch {
      setDashError('Sin conexión con el servidor para cargar estadísticas internas.');
    } finally {
      setLoadingDash(false);
    }
  }, [apiBase, section]);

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
        onToast(`Error al sincronizar catálogo (HTTP ${res.status})`);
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
          ? `Catálogo actualizado (reg: ${out.updatedRegionals ?? 0}, disfraces: ${out.addedCostumes ?? 0}, especies: ${out.addedSpecies ?? 0})`
          : 'Catálogo vivo ya al día sin cambios nuevos'
      );
      void loadSectionData();
    } catch {
      onToast('Error de red al sincronizar el catálogo');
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
        onToast(`Telemetría purgada hasta #${maxId}`);
        void loadSectionData();
      } else {
        onToast(`No se pudo purgar (HTTP ${res.status})`);
      }
    } catch {
      onToast('Error de red al purgar telemetría');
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
    onToast('Reporte marcado como resuelto');
  };

  const handleToggleFeedbackRead = async (item: DeveloperFeedbackItem) => {
    const nextRead = !item.isRead;
    const ok = await setDevFeedbackRead(item.id, nextRead, apiBase);
    if (!ok) {
      onToast('No se pudo actualizar el estado del comentario');
      return;
    }
    setFeedbackList((prev) =>
      prev.map((x) => (x.id === item.id ? { ...x, isRead: nextRead } : x))
    );
  };

  const handleDeleteFeedback = async (id: string) => {
    const ok = await deleteDevFeedbackItem(id, apiBase);
    if (!ok) {
      onToast('No se pudo eliminar el comentario');
      return;
    }
    setFeedbackList((prev) => prev.filter((x) => x.id !== id));
    onToast('Comentario eliminado del buzón');
  };

  const handleSaveCredits = async () => {
    setSavingCredits(true);
    try {
      const res = await saveDevCreditsConfig(creditsCfg, apiBase);
      if (!res.ok) {
        onToast('No se pudieron guardar los créditos en el servidor.');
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
          ? 'Créditos guardados y VISIBLES para todos en tiempo real'
          : 'Créditos guardados (ocultos al público por ahora)'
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
              Modo Desarrollador · @{username}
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
          aria-label="Actualizar datos internos"
          className="px-3 py-1.5 rounded-full bg-zinc-100 text-zinc-700 text-[11px] font-bold flex items-center gap-1 shrink-0"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loadingDash ? 'animate-spin' : ''}`} />
          Actualizar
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
              Cargando métricas en vivo...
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
                  <div className="text-[10px] font-bold text-zinc-500">Cuentas</div>
                </button>
                <div className="soft-card rounded-2xl p-2.5 text-center">
                  <div className="text-lg font-black text-emerald-500">
                    {dashboard.stats.activeSessions}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">Sesiones activas</div>
                </div>
                <div className="soft-card rounded-2xl p-2.5 text-center">
                  <div className="text-lg font-black text-sky-500">
                    {dashboard.stats.totalFriendships}
                  </div>
                  <div className="text-[10px] font-bold text-zinc-500">Amistades</div>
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
                    Buzón sin leer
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
                  <div className="text-[10px] font-bold text-zinc-500">Bugs abiertos</div>
                </button>
              </div>

              {/* Live Catalog Card */}
              <div className="soft-card rounded-3xl p-4 space-y-2">
                <div className="flex items-center justify-between gap-2">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                    <Database className="w-3.5 h-3.5 text-sky-500" />
                    Catálogo vivo del servidor
                  </div>
                  <button
                    type="button"
                    disabled={syncingCatalog}
                    onClick={() => void handleSyncCatalogNow()}
                    className="px-2.5 py-1 rounded-full bg-sky-500/20 text-sky-500 text-[10px] font-extrabold flex items-center gap-1"
                  >
                    <RefreshCw className={`w-3 h-3 ${syncingCatalog ? 'animate-spin' : ''}`} />
                    {syncingCatalog ? 'Sincronizando...' : 'Sincronizar ahora'}
                  </button>
                </div>
                {dashboard.catalog ? (
                  <div className="text-[11px] text-zinc-600 space-y-0.5 font-mono">
                    <div>Versión: {dashboard.catalog.catalogVersion}</div>
                    <div>
                      Regionales: {dashboard.catalog.geographicRegionals} · Disfraces:{' '}
                      {dashboard.catalog.costumeAdditions} · Raids:{' '}
                      {dashboard.catalog.featuredRaidBosses}
                    </div>
                  </div>
                ) : (
                  <div className="text-[11px] text-zinc-500">Sin estado en caché todavía.</div>
                )}
              </div>

              {dashboard.telemetry.total > 0 && (
                <div className="grid grid-cols-2 gap-2">
                  <div className="soft-card rounded-2xl p-3 space-y-1.5">
                    <div className="text-[10.5px] font-extrabold text-zinc-700">
                      Escaneos por versión
                    </div>
                    {dashboard.telemetry.byVersion.map((v) => (
                      <div
                        key={v.version}
                        className="flex items-center justify-between text-[11px] font-mono"
                      >
                        <span className="text-zinc-900 font-bold">v{v.version}</span>
                        <span className="text-zinc-500">
                          {v.count} ({v.fails} fallos)
                        </span>
                      </div>
                    ))}
                  </div>
                  <div className="soft-card rounded-2xl p-3 space-y-1.5">
                    <div className="text-[10.5px] font-extrabold text-zinc-700">
                      Escaneos por modo
                    </div>
                    {dashboard.telemetry.byMode.map((m) => (
                      <div
                        key={m.mode}
                        className="flex items-center justify-between text-[11px] font-mono"
                      >
                        <span className="text-zinc-900 font-bold uppercase">{m.mode}</span>
                        <span className="text-zinc-500">
                          {m.count} ({m.fails} fallos)
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {dashboard.telemetry.topFailingSpecies.length > 0 && (
                <div className="p-3.5 rounded-3xl bg-rose-500/10 border border-rose-500/25 space-y-1.5">
                  <div className="text-[10.5px] font-extrabold text-rose-400">
                    Especies con más fallos OCR pendientes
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
                Buzón interno de comentarios ({feedbackList.length})
              </div>
              {unreadFeedbackCount > 0 && (
                <span className="px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-400 text-[10px] font-extrabold">
                  {unreadFeedbackCount} sin leer
                </span>
              )}
            </div>
            <p className="text-[11px] text-zinc-500 leading-snug">
              Mensajes privados enviados desde tu tarjeta «Sobre el desarrollador». Solo visibles para ti y para la IA al revisar mejoras de la app.
            </p>
            <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar">
              {(
                [
                  ['all', `Todos (${feedbackList.length})`],
                  ['unread', `Sin leer (${unreadFeedbackCount})`],
                  ['bug', 'Errores'],
                  ['suggestion', 'Ideas'],
                  ['thanks', 'Gracias'],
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
              Cargando buzón de comentarios...
            </div>
          ) : visibleFeedback.length === 0 ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              No hay comentarios en esta vista todavía.
            </div>
          ) : (
            <div className="space-y-2">
              {visibleFeedback.map((item) => {
                const meta = FEEDBACK_META[item.category] ?? FEEDBACK_META.suggestion;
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
                          {meta.label}
                        </span>
                        <span className="text-xs font-black text-zinc-900 truncate">
                          @{item.senderUsername}
                        </span>
                      </div>
                      <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                        {item.appVersion ? `v${item.appVersion} · ` : ''}
                        {formatShortDate(item.createdAt)}
                      </span>
                    </div>

                    <p className="text-xs text-zinc-800 whitespace-pre-wrap leading-relaxed bg-zinc-50 rounded-2xl p-2.5 border border-zinc-200/60">
                      {item.message}
                    </p>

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
                              Marcar sin leer
                            </>
                          ) : (
                            <>
                              <MailOpen className="w-3 h-3 text-emerald-500" />
                              Marcar leído
                            </>
                          )}
                        </button>
                        <button
                          type="button"
                          onClick={async () => {
                            await copyTextToClipboard(
                              `[${meta.label}] @${item.senderUsername} (v${item.appVersion}): ${item.message}`
                            );
                            onToast('Comentario copiado');
                          }}
                          className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10.5px] font-bold text-zinc-700 inline-flex items-center gap-1"
                        >
                          <Copy className="w-3 h-3" />
                          Copiar
                        </button>
                      </div>
                      <button
                        type="button"
                        aria-label="Eliminar comentario"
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
              {loadingDash ? 'Cargando cuentas...' : 'No hay cuentas registradas todavía.'}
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
                        Sin contraseña aún
                      </span>
                    ) : (
                      <span className="px-1.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-500 text-[9.5px] font-bold">
                        {acc.activeSessions} sesión{acc.activeSessions === 1 ? '' : 'es'}
                      </span>
                    )}
                  </div>
                  {acc.friendCode && (
                    <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                      {acc.friendCode}
                    </span>
                  )}
                </div>
                <div className="flex flex-wrap items-center gap-1.5 pt-0.5">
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
                    {acc.deviceLabel || 'Dispositivo sin reportar aún'}
                  </span>
                  <span
                    className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-mono font-bold border ${
                      acc.appVersion
                        ? 'bg-indigo-500/12 border-indigo-500/30 text-indigo-400'
                        : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                    }`}
                  >
                    <Tag className="w-2.5 h-2.5" />
                    {acc.appVersion ? `v${acc.appVersion}` : 'Versión anterior'}
                  </span>
                </div>
                <div className="text-[10.5px] text-zinc-500 flex flex-wrap gap-x-3 gap-y-0.5">
                  <span>Alta: {formatShortDate(acc.createdAt)}</span>
                  <span>
                    Bóveda: {acc.hasVault ? formatShortDate(acc.vaultUpdatedAt) : 'Sin copia'}
                  </span>
                  <span>Últ. actividad: {formatShortDate(acc.lastOnlineAt)}</span>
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
                Todos ({dashboard?.telemetry.recent.length ?? 0})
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
                Solo fallos ({dashboard?.telemetry.failCount ?? 0})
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
                {purgingTelemetry ? 'Purgando...' : 'Purgar revisados'}
              </button>
            )}
          </div>

          {visibleTelemetry.length === 0 ? (
            <div className="soft-card rounded-3xl py-8 text-center text-xs text-zinc-500">
              Sin registros de telemetría pendientes.
            </div>
          ) : (
            <div className="space-y-2">
              {visibleTelemetry.map((t) => (
                <div
                  key={t.id}
                  className={`p-3 rounded-2xl border text-[11px] space-y-1 ${
                    t.ok ? 'soft-card' : 'bg-rose-500/10 border-rose-500/30'
                  }`}
                >
                  <div className="flex items-center justify-between gap-2 font-mono">
                    <span className="font-extrabold text-zinc-900 truncate">
                      #{t.id} · {t.species || '(desconocido)'}{' '}
                      <span className="text-[10px] text-zinc-500 uppercase">[{t.mode}]</span>
                    </span>
                    <span className="text-[10px] text-zinc-500 shrink-0">
                      v{t.appVersion} · {t.ok ? 'OK' : 'FALLO'}
                    </span>
                  </div>
                  <div className="text-[10.5px] text-zinc-600 font-mono">
                    {[
                      t.iv ? `IV ${t.iv}` : null,
                      t.h ? `${t.h}m` : null,
                      t.w ? `${t.w}kg` : null,
                      t.res ? `→ ${t.res}` : null,
                    ]
                      .filter(Boolean)
                      .join(' · ') || 'Sin datos extraídos'}
                  </div>
                  {t.errOcr && (
                    <div className="text-[10px] font-mono text-rose-400 break-words bg-black/15 rounded-lg p-1.5">
                      {t.errOcr.slice(0, 220)}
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
              No hay reportes recibidos todavía.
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
                        onToast('Reporte copiado');
                      }}
                      className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10px] font-bold text-zinc-700 flex items-center gap-1"
                    >
                      <Copy className="w-3 h-3" />
                      Copiar JSON
                    </button>
                    {!r.resolved && (
                      <button
                        type="button"
                        onClick={() => void handleResolveBug(r.id)}
                        className="px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-400 text-[10px] font-bold flex items-center gap-1"
                      >
                        <CheckCircle2 className="w-3 h-3" />
                        Resolver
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
                Visible para todos los usuarios
              </div>
              <div className="text-[11px] text-zinc-500">
                Actívalo solo cuando hayas ajustado la vista previa. Se aplica en vivo sin actualizar la app.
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
              <label className="text-[10.5px] font-extrabold text-zinc-600">Subtítulo / Rol</label>
              <input
                type="text"
                value={creditsCfg.role}
                onChange={(e) => setCreditsCfg((prev) => ({ ...prev, role: e.target.value }))}
                maxLength={90}
                placeholder="Creador y desarrollador de TradeSync PG"
                className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
              />
            </div>
            <div className="space-y-1">
              <label className="text-[10.5px] font-extrabold text-zinc-600">
                Tu descripción personal ({creditsCfg.description.length}/500)
              </label>
              <textarea
                rows={3}
                value={creditsCfg.description}
                onChange={(e) =>
                  setCreditsCfg((prev) => ({ ...prev, description: e.target.value }))
                }
                maxLength={500}
                placeholder="Cuéntale brevemente a la comunidad quién eres, cómo usas la app o cualquier nota..."
                className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900 resize-none"
              />
            </div>
            <label className="flex items-center justify-between gap-2 pt-1 cursor-pointer">
              <span className="text-[11px] font-bold text-zinc-700">
                Mostrar resumen de colección (sin ubicación ni código GO)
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
              Enlaces sociales opcionales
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
                      placeholder="@usuario"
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
                Vista previa exacta (así lo verán los demás)
              </span>
              <span
                className={`px-2 py-0.5 rounded-full text-[9.5px] font-extrabold ${
                  creditsCfg.visible
                    ? 'bg-emerald-500/20 text-emerald-500'
                    : 'bg-amber-500/20 text-amber-500'
                }`}
              >
                {creditsCfg.visible ? 'PÚBLICO' : 'OCULTO'}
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
            {savingCredits ? 'Guardando en servidor...' : 'Guardar y aplicar en vivo'}
          </button>
        </div>
      )}

      {/* SECTION 7: LOCAL DIAGNOSTIC LOGS */}
      {section === 'logs' && (
        <div className="soft-card rounded-3xl p-4 space-y-2.5">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold text-zinc-700">
              Logs locales ({logs.length})
            </span>
            <div className="flex gap-1.5">
              <button
                type="button"
                onClick={async () => {
                  await copyTextToClipboard(logs.join('\n'));
                  onToast('Logs copiados');
                }}
                className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10px] font-bold text-zinc-700"
              >
                Copiar
              </button>
              <button
                type="button"
                onClick={() => {
                  clearDiagnosticLogs();
                  setLogs([]);
                  onToast('Logs locales limpiados');
                }}
                className="px-2.5 py-1 rounded-full bg-rose-500/15 text-rose-400 text-[10px] font-bold"
              >
                Limpiar
              </button>
            </div>
          </div>
          <pre className="p-3 rounded-2xl bg-zinc-900 text-zinc-100 text-[10px] font-mono overflow-x-auto max-h-96 whitespace-pre-wrap">
            {logs.length > 0 ? logs.join('\n') : 'Sin entradas recientes.'}
          </pre>
        </div>
      )}
    </div>
  );
};
