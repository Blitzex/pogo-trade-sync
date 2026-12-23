import React, { useCallback, useEffect, useState } from 'react';
import {
  X,
  Shield,
  Bug,
  Flag,
  Terminal,
  RefreshCw,
  CheckCircle2,
  Copy,
  Users,
  Activity,
  Database,
  Trash2,
  AlertTriangle,
  ScanLine,
} from 'lucide-react';
import {
  DEFAULT_TRADESYNC_SERVER_URL,
  getBackendProvider,
} from '../../services/backend/BackendRegistry';
import { loadAccountSession } from '../../services/accountAuthService';
import { copyTextToClipboard } from '../../services/storageService';
import { clearDiagnosticLogs, getRecentDiagnosticLogs } from '../../services/loggerService';
import type { AppSettings, BugReportItem } from '../../types/appTypes';
import { isDeveloperAccount } from './devAccountGuard';

export { isDeveloperAccount };

interface DeveloperModePanelProps {
  open: boolean;
  username: string;
  settings: AppSettings;
  connectionState: string;
  connectionMessage: string;
  onUpdateSettings: (next: AppSettings) => void;
  onClose: () => void;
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

export const DeveloperModePanel: React.FC<DeveloperModePanelProps> = ({
  open,
  username,
  settings,
  connectionState,
  connectionMessage,
  onUpdateSettings,
  onClose,
  onToast,
}) => {
  const [tab, setTab] = useState<'overview' | 'accounts' | 'telemetry' | 'bugs' | 'flags' | 'logs'>(
    'overview'
  );
  const [dashboard, setDashboard] = useState<DevDashboardPayload | null>(null);
  const [loadingDash, setLoadingDash] = useState(false);
  const [dashError, setDashError] = useState<string | null>(null);
  const [syncingCatalog, setSyncingCatalog] = useState(false);
  const [purgingTelemetry, setPurgingTelemetry] = useState(false);
  const [onlyErrors, setOnlyErrors] = useState(false);
  const [logs, setLogs] = useState<string[]>([]);

  const allowed = isDeveloperAccount(username);
  const apiBase = (settings.customBackendUrl?.trim() || DEFAULT_TRADESYNC_SERVER_URL).replace(
    /\/+$/,
    ''
  );

  const loadDashboard = useCallback(async () => {
    setLoadingDash(true);
    setDashError(null);
    try {
      const session = await loadAccountSession();
      if (!session?.sessionToken) {
        setDashError('Inicia sesión con tu cuenta Blitzex para cargar las métricas internas.');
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
  }, [apiBase]);

  useEffect(() => {
    if (!open || !allowed) return;
    setLogs(getRecentDiagnosticLogs(60));
    void loadDashboard();
  }, [open, allowed, loadDashboard]);

  if (!open || !allowed) return null;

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
      void loadDashboard();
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
        void loadDashboard();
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

  const showDeveloperCredits = settings.featureFlags?.showDeveloperCredits ?? false;
  const visibleTelemetry = (dashboard?.telemetry.recent ?? []).filter((t) =>
    onlyErrors ? !t.ok : true
  );

  return (
    <div
      role="dialog"
      aria-label="Panel de Desarrollador"
      className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-2.5"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg max-h-[88vh] overflow-y-auto soft-card rounded-3xl p-4 space-y-3.5 shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 min-w-0">
            <div className="w-9 h-9 rounded-2xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center shrink-0">
              <Shield className="w-4 h-4" />
            </div>
            <div className="min-w-0">
              <h3 className="text-sm font-black text-zinc-900">Panel de Desarrollador</h3>
              <p className="text-[10.5px] font-mono text-zinc-500 truncate">
                @{username} · {connectionState} ({connectionMessage})
              </p>
            </div>
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            <button
              type="button"
              onClick={() => void loadDashboard()}
              disabled={loadingDash}
              aria-label="Actualizar panel"
              className="p-2 rounded-full bg-zinc-100 text-zinc-700"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${loadingDash ? 'animate-spin' : ''}`} />
            </button>
            <button
              type="button"
              aria-label="Cerrar panel de desarrollador"
              onClick={onClose}
              className="p-2 rounded-full bg-zinc-100 text-zinc-600"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Navigation Pills */}
        <div className="flex items-center gap-1 overflow-x-auto no-scrollbar p-1 rounded-2xl bg-zinc-100">
          {(
            [
              ['overview', 'Resumen', Activity],
              ['accounts', `Cuentas (${dashboard?.accounts.length ?? 0})`, Users],
              ['telemetry', `Escáner (${dashboard?.telemetry.total ?? 0})`, ScanLine],
              ['bugs', `Bugs (${dashboard?.stats.openBugs ?? 0})`, Bug],
              ['flags', 'Flags', Flag],
              ['logs', 'Logs', Terminal],
            ] as const
          ).map(([id, label, Icon]) => (
            <button
              key={id}
              type="button"
              onClick={() => setTab(id)}
              className={`shrink-0 px-2.5 py-1.5 rounded-xl text-[10.5px] font-extrabold flex items-center gap-1 transition ${
                tab === id ? 'segmented-active shadow-xs' : 'text-zinc-500'
              }`}
            >
              <Icon className="w-3 h-3 shrink-0" />
              {label}
            </button>
          ))}
        </div>

        {dashError && (
          <div className="p-3 rounded-2xl bg-amber-500/15 border border-amber-500/35 text-xs text-amber-400 flex items-start gap-2">
            <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
            <span>{dashError}</span>
          </div>
        )}

        {/* TAB 1: OVERVIEW */}
        {tab === 'overview' && (
          <div className="space-y-3">
            {loadingDash && !dashboard ? (
              <div className="py-8 text-center text-xs text-zinc-500">
                Cargando métricas en vivo...
              </div>
            ) : dashboard ? (
              <>
                <div className="grid grid-cols-3 gap-2">
                  <div className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-center">
                    <div className="text-lg font-black text-zinc-900">
                      {dashboard.stats.totalAccounts}
                    </div>
                    <div className="text-[10px] font-bold text-zinc-500">Cuentas</div>
                  </div>
                  <div className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-center">
                    <div className="text-lg font-black text-emerald-500">
                      {dashboard.stats.activeSessions}
                    </div>
                    <div className="text-[10px] font-bold text-zinc-500">Sesiones activas</div>
                  </div>
                  <div className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-center">
                    <div className="text-lg font-black text-sky-500">
                      {dashboard.stats.totalFriendships}
                    </div>
                    <div className="text-[10px] font-bold text-zinc-500">Amistades</div>
                  </div>
                  <div className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-center">
                    <div className="text-lg font-black text-amber-500">
                      {dashboard.telemetry.successRatePct}%
                    </div>
                    <div className="text-[10px] font-bold text-zinc-500">
                      OCR OK ({dashboard.telemetry.total})
                    </div>
                  </div>
                  <div className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-center">
                    <div className="text-lg font-black text-violet-400">
                      {dashboard.stats.vivillonDirectoryCount}
                    </div>
                    <div className="text-[10px] font-bold text-zinc-500">Dir. Vivillon</div>
                  </div>
                  <div className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-center">
                    <div className="text-lg font-black text-rose-400">
                      {dashboard.stats.openBugs}
                    </div>
                    <div className="text-[10px] font-bold text-zinc-500">Bugs abiertos</div>
                  </div>
                </div>

                {/* Live Catalog Card */}
                <div className="p-3 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-2">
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

                {/* Telemetry Breakdown by Version & Mode */}
                {dashboard.telemetry.total > 0 && (
                  <div className="grid grid-cols-2 gap-2">
                    <div className="p-3 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-1.5">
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
                    <div className="p-3 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-1.5">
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
                  <div className="p-3 rounded-2xl bg-rose-500/10 border border-rose-500/25 space-y-1.5">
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

        {/* TAB 2: ACCOUNTS */}
        {tab === 'accounts' && (
          <div className="space-y-2">
            {(dashboard?.accounts ?? []).length === 0 ? (
              <div className="py-6 text-center text-xs text-zinc-500">
                No hay cuentas registradas todavía.
              </div>
            ) : (
              (dashboard?.accounts ?? []).map((acc) => (
                <div
                  key={acc.normalizedUsername}
                  className="p-3 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-1"
                >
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

        {/* TAB 3: TELEMETRY */}
        {tab === 'telemetry' && (
          <div className="space-y-2.5">
            <div className="flex items-center justify-between gap-2">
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
              <div className="py-6 text-center text-xs text-zinc-500">
                Sin registros de telemetría pendientes.
              </div>
            ) : (
              <div className="space-y-1.5">
                {visibleTelemetry.map((t) => (
                  <div
                    key={t.id}
                    className={`p-2.5 rounded-2xl border text-[11px] space-y-1 ${
                      t.ok
                        ? 'bg-zinc-50 border-zinc-200/70'
                        : 'bg-rose-500/10 border-rose-500/30'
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

        {/* TAB 4: BUGS */}
        {tab === 'bugs' && (
          <div className="space-y-2.5">
            {(dashboard?.bugs ?? []).length === 0 ? (
              <div className="text-center py-6 text-xs text-zinc-500">
                No hay reportes recibidos todavía.
              </div>
            ) : (
              <div className="space-y-2">
                {(dashboard?.bugs ?? []).map((r) => (
                  <div
                    key={r.id}
                    className={`p-3 rounded-2xl border space-y-1.5 ${
                      r.resolved
                        ? 'bg-emerald-500/10 border-emerald-500/30 opacity-70'
                        : 'bg-zinc-50 border-zinc-200/70'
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

        {/* TAB 5: FEATURE FLAGS */}
        {tab === 'flags' && (
          <div className="space-y-2.5">
            <label className="flex items-center justify-between p-3 rounded-2xl bg-zinc-50 border border-zinc-200/70 cursor-pointer">
              <div>
                <div className="text-xs font-extrabold text-zinc-900">showDeveloperCredits</div>
                <div className="text-[11px] text-zinc-500">
                  Muestra créditos y redes en Información de la app (oculto por defecto)
                </div>
              </div>
              <input
                type="checkbox"
                checked={showDeveloperCredits}
                onChange={(e) => {
                  onUpdateSettings({
                    ...settings,
                    featureFlags: {
                      ...(settings.featureFlags ?? { showDeveloperCredits: false }),
                      showDeveloperCredits: e.target.checked,
                    },
                  });
                  onToast(
                    e.target.checked
                      ? 'Créditos de desarrollador activados'
                      : 'Créditos de desarrollador ocultados'
                  );
                }}
                className="w-4 h-4 accent-indigo-500"
              />
            </label>
          </div>
        )}

        {/* TAB 6: LOCAL LOGS */}
        {tab === 'logs' && (
          <div className="space-y-2">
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
            <pre className="p-3 rounded-2xl bg-zinc-900 text-zinc-100 text-[10px] font-mono overflow-x-auto max-h-60 whitespace-pre-wrap">
              {logs.length > 0 ? logs.join('\n') : 'Sin entradas recientes.'}
            </pre>
          </div>
        )}
      </div>
    </div>
  );
};
