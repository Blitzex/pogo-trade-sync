import React, { useMemo } from 'react';
import {
  Sparkles,
  Wrench,
  Zap,
  Palette,
  Download,
  X,
  CheckCircle2,
  ArrowRight,
  ExternalLink,
} from 'lucide-react';
import type {
  AppVersionInfo,
  DownloadProgressEvent,
  RemoteUpdateInfo,
} from '../services/updaterService';

interface UpdateChangelogModalProps {
  open: boolean;
  currentVersion: AppVersionInfo;
  remoteUpdate: RemoteUpdateInfo;
  isDownloading: boolean;
  downloadProgress: DownloadProgressEvent | null;
  onDownloadAndInstall: () => void;
  onClose: () => void;
}

export interface ChangelogItem {
  category: 'feature' | 'fix' | 'perf' | 'ui';
  label: string;
  text: string;
}

export function parseChangelogItems(raw: string): ChangelogItem[] {
  const cleaned = raw.trim();
  if (!cleaned) return [];

  // Split by newlines first; if single paragraph, split by " + "
  const rawParts = cleaned.includes('\n')
    ? cleaned.split(/\r?\n+/)
    : cleaned.split(/\s+\+\s+/);

  return rawParts
    .map((line) => line.replace(/^[\s•\-*]+/, '').trim())
    .filter((line) => line.length > 0 && !line.startsWith('#'))
    .map((text) => {
      const lower = text.toLowerCase();
      if (
        lower.includes('arregl') ||
        lower.includes('fix') ||
        lower.includes('correg') ||
        lower.includes('limpi') ||
        lower.includes('elimin') ||
        lower.includes('vacía') ||
        lower.includes('vaciad') ||
        lower.includes('error') ||
        lower.includes('aviso')
      ) {
        return { category: 'fix', label: 'Arreglo', text };
      }
      if (
        lower.includes('batería') ||
        lower.includes('bateria') ||
        lower.includes('optimiz') ||
        lower.includes('rendimiento') ||
        lower.includes('fluidez') ||
        lower.includes('0 fps')
      ) {
        return { category: 'perf', label: 'Rendimiento', text };
      }
      if (
        lower.includes('diseñ') ||
        lower.includes('interfaz') ||
        lower.includes('pokémon home') ||
        lower.includes('discord') ||
        lower.includes('visual') ||
        lower.includes('paleta') ||
        lower.includes('tema')
      ) {
        return { category: 'ui', label: 'Diseño', text };
      }
      return { category: 'feature', label: 'Nuevo', text };
    });
}

const CATEGORY_STYLES: Record<
  ChangelogItem['category'],
  { icon: React.ComponentType<{ className?: string }>; badgeClass: string; iconWrap: string }
> = {
  feature: {
    icon: Sparkles,
    badgeClass: 'bg-indigo-100 text-indigo-700',
    iconWrap: 'bg-indigo-100 text-indigo-700',
  },
  fix: {
    icon: Wrench,
    badgeClass: 'bg-emerald-100 text-emerald-700',
    iconWrap: 'bg-emerald-100 text-emerald-700',
  },
  perf: {
    icon: Zap,
    badgeClass: 'bg-amber-100 text-amber-700',
    iconWrap: 'bg-amber-100 text-amber-700',
  },
  ui: {
    icon: Palette,
    badgeClass: 'bg-violet-100 text-violet-700',
    iconWrap: 'bg-violet-100 text-violet-700',
  },
};

export const UpdateChangelogModal: React.FC<UpdateChangelogModalProps> = ({
  open,
  currentVersion,
  remoteUpdate,
  isDownloading,
  downloadProgress,
  onDownloadAndInstall,
  onClose,
}) => {
  const items = useMemo(
    () => parseChangelogItems(remoteUpdate.changelog || ''),
    [remoteUpdate.changelog]
  );

  if (!open) return null;

  const hasUpdate =
    remoteUpdate.versionCode > currentVersion.versionCode ||
    remoteUpdate.versionName !== currentVersion.versionName;

  const pct = downloadProgress?.percent ?? 0;
  const mbDone =
    downloadProgress && downloadProgress.downloadedBytes > 0
      ? (downloadProgress.downloadedBytes / (1024 * 1024)).toFixed(1)
      : null;
  const mbTotal =
    downloadProgress && downloadProgress.totalBytes > 0
      ? (downloadProgress.totalBytes / (1024 * 1024)).toFixed(1)
      : null;

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label="Novedades de actualización"
    >
      <div className="w-full max-w-md rounded-3xl overflow-hidden soft-card border shadow-2xl flex flex-col max-h-[88vh]">
        {/* Hero Header */}
        <div
          className="relative px-5 pt-5 pb-4 border-b border-zinc-200/80"
          style={{
            background:
              'linear-gradient(135deg, var(--team-pastel) 0%, rgba(30, 32, 40, 0.96) 75%)',
          }}
        >
          <button
            type="button"
            onClick={onClose}
            aria-label="Cerrar novedades"
            className="absolute top-3.5 right-3.5 w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center"
          >
            <X className="w-4 h-4" />
          </button>

          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-2xl team-btn flex items-center justify-center shadow-lg shrink-0">
              <Sparkles className="w-6 h-6" />
            </div>
            <div className="min-w-0 pr-8">
              <div className="text-[11px] font-extrabold uppercase tracking-wider team-text">
                {hasUpdate ? 'Nueva versión disponible' : 'Novedades de la versión'}
              </div>
              <h2 className="text-lg font-black text-zinc-900 leading-tight mt-0.5">
                PoGO Trade Sync v{remoteUpdate.versionName}
              </h2>
            </div>
          </div>

          {/* Version transition pill */}
          <div className="mt-3 flex items-center flex-wrap gap-2">
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-zinc-100 text-xs font-mono font-bold text-zinc-700">
              v{currentVersion.versionName}
              <ArrowRight className="w-3.5 h-3.5 team-text" />
              <span className="team-text">v{remoteUpdate.versionName}</span>
            </span>
            <span className="text-[11px] text-zinc-500 font-semibold">
              Tus listas y sala se conservan intactas
            </span>
          </div>
        </div>

        {/* Scrollable Changes List */}
        <div className="px-4 py-3.5 overflow-y-auto space-y-2.5">
          <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
            Qué hay de nuevo ({items.length})
          </div>

          {items.length > 0 ? (
            <div className="space-y-2">
              {items.map((item, idx) => {
                const cfg = CATEGORY_STYLES[item.category];
                const Icon = cfg.icon;
                return (
                  <div
                    key={idx}
                    className="p-3 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 flex items-start gap-3"
                  >
                    <div
                      className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 mt-0.5 ${cfg.iconWrap}`}
                    >
                      <Icon className="w-4 h-4" />
                    </div>
                    <div className="min-w-0 flex-1">
                      <span
                        className={`inline-block text-[10px] font-extrabold uppercase tracking-wider px-2 py-0.5 rounded-full mb-1 ${cfg.badgeClass}`}
                      >
                        {item.label}
                      </span>
                      <p className="text-xs leading-relaxed text-zinc-800 font-medium">
                        {item.text}
                      </p>
                    </div>
                  </div>
                );
              })}
            </div>
          ) : (
            <div className="p-3.5 rounded-2xl bg-zinc-100 text-xs text-zinc-700">
              {remoteUpdate.changelog || 'Mejoras generales de estabilidad y rendimiento.'}
            </div>
          )}

          {/* Download Progress Bar */}
          {isDownloading && (
            <div className="p-3 rounded-2xl team-pill-active border space-y-2">
              <div className="flex items-center justify-between text-xs font-bold">
                <span>Descargando APK...</span>
                <span className="font-mono">
                  {pct > 0 ? `${pct}%` : '...'}
                  {mbDone && mbTotal ? ` (${mbDone}/${mbTotal} MB)` : ''}
                </span>
              </div>
              <div className="h-2 w-full rounded-full bg-zinc-200 overflow-hidden">
                <div
                  className="h-full rounded-full transition-all duration-200"
                  style={{
                    width: `${Math.max(8, pct)}%`,
                    backgroundColor: 'var(--team-accent)',
                  }}
                />
              </div>
            </div>
          )}
        </div>

        {/* Footer Actions */}
        <div className="px-4 py-3.5 border-t border-zinc-200/80 bg-zinc-50 flex flex-col gap-2">
          {hasUpdate ? (
            <button
              type="button"
              disabled={isDownloading}
              onClick={onDownloadAndInstall}
              className="w-full py-3 rounded-2xl team-btn font-extrabold text-sm flex items-center justify-center gap-2 shadow-md disabled:opacity-60"
            >
              <Download className="w-4 h-4" />
              {isDownloading ? 'Descargando actualización...' : `Actualizar a v${remoteUpdate.versionName}`}
            </button>
          ) : (
            <div className="w-full py-2.5 rounded-2xl bg-emerald-100 text-emerald-700 font-bold text-xs flex items-center justify-center gap-1.5">
              <CheckCircle2 className="w-4 h-4" />
              Ya tienes la última versión instalada
            </div>
          )}

          <div className="flex items-center justify-between gap-2">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 py-2 rounded-xl bg-zinc-200/80 text-zinc-700 font-bold text-xs"
            >
              {hasUpdate ? 'Más tarde' : 'Cerrar'}
            </button>
            {remoteUpdate.apkUrl && (
              <a
                href={remoteUpdate.apkUrl}
                target="_blank"
                rel="noreferrer"
                className="px-3 py-2 rounded-xl bg-zinc-100 text-zinc-600 font-semibold text-xs inline-flex items-center gap-1"
              >
                <ExternalLink className="w-3.5 h-3.5" />
                Enlace APK
              </a>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
