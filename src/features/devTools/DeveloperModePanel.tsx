import React, { useEffect, useState } from 'react';
import {
  X,
  Lock,
  Bug,
  Flag,
  Server,
  Terminal,
  RefreshCw,
  CheckCircle2,
  Copy,
} from 'lucide-react';
import { getBackendProvider } from '../../services/backend/BackendRegistry';
import { copyTextToClipboard } from '../../services/storageService';
import { clearDiagnosticLogs, getRecentDiagnosticLogs } from '../../services/loggerService';
import type { AppSettings, BackendMode, BugReportItem } from '../../types/appTypes';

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

const DEVELOPER_PIN = '2026';

export function isDeveloperAccount(username?: string | null): boolean {
  if (!username) return false;
  return username.trim().toLowerCase().replace(/\s+/g, '') === 'blitzex';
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
  const [unlocked, setUnlocked] = useState(false);
  const [pinInput, setPinInput] = useState('');
  const [tab, setTab] = useState<'bugs' | 'flags' | 'backend' | 'logs'>('bugs');
  const [reports, setReports] = useState<BugReportItem[]>([]);
  const [loadingReports, setLoadingReports] = useState(false);
  const [logs, setLogs] = useState<string[]>([]);

  const allowed = isDeveloperAccount(username);

  useEffect(() => {
    if (!open || !unlocked) return;
    setLogs(getRecentDiagnosticLogs(50));
  }, [open, unlocked, tab]);

  if (!open || !allowed) return null;

  const loadReports = async () => {
    setLoadingReports(true);
    try {
      const provider = getBackendProvider(settings.backendMode, settings.customBackendUrl);
      const list = await provider.bugReports.fetchBugReports();
      setReports(list);
    } catch {
      onToast('No se pudieron cargar los reportes de bugs');
    } finally {
      setLoadingReports(false);
    }
  };

  const handleUnlock = (e: React.FormEvent) => {
    e.preventDefault();
    if (pinInput.trim() === DEVELOPER_PIN) {
      setUnlocked(true);
      setPinInput('');
      void loadReports();
    } else {
      onToast('PIN de desarrollador incorrecto');
    }
  };

  const handleResolveBug = async (id: string) => {
    const provider = getBackendProvider(settings.backendMode, settings.customBackendUrl);
    await provider.bugReports.markBugResolved(id);
    setReports((prev) => prev.map((r) => (r.id === id ? { ...r, resolved: true } : r)));
    onToast('Reporte marcado como resuelto');
  };

  const showDeveloperCredits = settings.featureFlags?.showDeveloperCredits ?? false;

  return (
    <div
      role="dialog"
      className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg max-h-[86vh] overflow-y-auto soft-card rounded-3xl p-5 space-y-4 shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-9 h-9 rounded-2xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center">
              <Lock className="w-4 h-4" />
            </div>
            <div>
              <h3 className="text-sm font-black text-zinc-900">Modo Desarrollador</h3>
              <p className="text-[11px] font-mono text-zinc-500">
                @{username} · {connectionState} ({connectionMessage})
              </p>
            </div>
          </div>
          <button
            type="button"
            aria-label="Cerrar modo desarrollador"
            onClick={onClose}
            className="p-2 rounded-full bg-zinc-100 text-zinc-600"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {!unlocked ? (
          <form onSubmit={handleUnlock} className="space-y-3 py-4">
            <div className="text-xs text-zinc-600 text-center">
              Introduce el PIN de desarrollador para acceder a la bandeja de bugs y Feature Flags.
            </div>
            <input
              type="password"
              inputMode="numeric"
              value={pinInput}
              onChange={(e) => setPinInput(e.target.value)}
              placeholder="PIN de desarrollador"
              className="w-full px-4 py-2.5 rounded-2xl bg-zinc-100 text-center font-mono text-sm font-bold text-zinc-900"
            />
            <button
              type="submit"
              className="w-full py-2.5 rounded-full team-btn text-xs font-extrabold"
            >
              Desbloquear
            </button>
          </form>
        ) : (
          <>
            <div className="grid grid-cols-4 gap-1 p-1 rounded-full bg-zinc-100">
              {(
                [
                  ['bugs', 'Bugs', Bug],
                  ['flags', 'Flags', Flag],
                  ['backend', 'Red', Server],
                  ['logs', 'Logs', Terminal],
                ] as const
              ).map(([id, label, Icon]) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => setTab(id)}
                  className={`py-1.5 rounded-full text-[11px] font-extrabold flex items-center justify-center gap-1 ${
                    tab === id ? 'segmented-active shadow-xs' : 'text-zinc-500'
                  }`}
                >
                  <Icon className="w-3 h-3" />
                  {label}
                </button>
              ))}
            </div>

            {tab === 'bugs' && (
              <div className="space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-extrabold text-zinc-700">
                    Bandeja cifrada ({reports.length})
                  </span>
                  <button
                    type="button"
                    onClick={() => void loadReports()}
                    className="px-3 py-1 rounded-full bg-zinc-100 text-[11px] font-bold text-zinc-700 flex items-center gap-1"
                  >
                    <RefreshCw className={`w-3 h-3 ${loadingReports ? 'animate-spin' : ''}`} />
                    Actualizar
                  </button>
                </div>
                {reports.length === 0 ? (
                  <div className="text-center py-6 text-xs text-zinc-500">
                    No hay reportes recibidos todavía.
                  </div>
                ) : (
                  <div className="space-y-2">
                    {reports.map((r) => (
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

            {tab === 'flags' && (
              <div className="space-y-2.5">
                <label className="flex items-center justify-between p-3 rounded-2xl bg-zinc-50 border border-zinc-200/70 cursor-pointer">
                  <div>
                    <div className="text-xs font-extrabold text-zinc-900">
                      showDeveloperCredits
                    </div>
                    <div className="text-[11px] text-zinc-500">
                      Muestra créditos y redes de Blitzex en Información de la app (oculto por defecto)
                    </div>
                  </div>
                  <input
                    type="checkbox"
                    checked={showDeveloperCredits}
                    onChange={(e) =>
                      onUpdateSettings({
                        ...settings,
                        featureFlags: {
                          ...(settings.featureFlags ?? { showDeveloperCredits: false }),
                          showDeveloperCredits: e.target.checked,
                        },
                      })
                    }
                    className="w-4 h-4 accent-[var(--team-accent)]"
                  />
                </label>
              </div>
            )}

            {tab === 'backend' && (
              <div className="space-y-3">
                <label className="block text-xs font-bold text-zinc-700 space-y-1">
                  <span>Proveedor de red activo</span>
                  <select
                    value={settings.backendMode ?? 'relay'}
                    onChange={(e) =>
                      onUpdateSettings({
                        ...settings,
                        backendMode: e.target.value as BackendMode,
                      })
                    }
                    className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-bold text-zinc-900"
                  >
                    <option value="relay">Relay descentralizado (por defecto)</option>
                    <option value="custom_server">Servidor propio (HTTP/WS)</option>
                  </select>
                </label>

                {(settings.backendMode ?? 'relay') === 'custom_server' && (
                  <label className="block text-xs font-bold text-zinc-700 space-y-1">
                    <span>URL del servidor propio</span>
                    <input
                      type="url"
                      value={settings.customBackendUrl ?? ''}
                      onChange={(e) =>
                        onUpdateSettings({
                          ...settings,
                          customBackendUrl: e.target.value,
                        })
                      }
                      placeholder="https://api.tudominio.com"
                      className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-mono text-zinc-900"
                    />
                  </label>
                )}
              </div>
            )}

            {tab === 'logs' && (
              <div className="space-y-2">
                <div className="flex justify-between items-center">
                  <span className="text-xs font-bold text-zinc-700">
                    Registros recientes ({logs.length})
                  </span>
                  <button
                    type="button"
                    onClick={() => {
                      clearDiagnosticLogs();
                      setLogs([]);
                    }}
                    className="text-[11px] font-bold text-rose-500"
                  >
                    Limpiar
                  </button>
                </div>
                <div className="p-3 rounded-2xl bg-zinc-900 text-[10px] font-mono text-zinc-200 max-h-56 overflow-y-auto space-y-1">
                  {logs.length === 0 ? (
                    <div className="text-zinc-500">Sin entradas de diagnóstico aún.</div>
                  ) : (
                    logs.map((l, i) => <div key={i}>{l}</div>)
                  )}
                </div>
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
};
