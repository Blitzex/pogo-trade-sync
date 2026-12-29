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
import type { AppLanguage } from '../types/appTypes';
import { APP_INFO } from '../config/appInfo';
import { isPlayStoreChannel } from '../services/distributionChannelService';
import { useI18n } from '../i18n/useI18n';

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

const EXPLICIT_PREFIX_RULES: {
  pattern: RegExp;
  category: ChangelogItem['category'];
  label: string;
}[] = [
  { pattern: /^(?:nuevo|novedad|feature)\s*[:\-–]\s*/i, category: 'feature', label: 'Nuevo' },
  { pattern: /^(?:arreglo|arreglado|correcci[oó]n|corregido|fix)\s*[:\-–]\s*/i, category: 'fix', label: 'Arreglo' },
  { pattern: /^(?:dise[nñ]o|interfaz|visual|ui)\s*[:\-–]\s*/i, category: 'ui', label: 'Diseño' },
  { pattern: /^(?:rendimiento|optimizaci[oó]n|bater[ií]a|perf)\s*[:\-–]\s*/i, category: 'perf', label: 'Rendimiento' },
  { pattern: /^(?:mejora|actualizaci[oó]n)\s*[:\-–]\s*/i, category: 'feature', label: 'Mejora' },
];

const NOISE_LINE_PATTERN =
  /^(?:versioncode|sha-?256|checksum|verificaci[oó]n|tests?|vitest|junit|gradle|descarga(?:r)?\s+apk|instalaci[oó]n)\b/i;

function stripMarkdownFormatting(text: string): string {
  return text
    .replace(/\*\*(.+?)\*\*/g, '$1')
    .replace(/__(.+?)__/g, '$1')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/^[\s✅✨🔧⚡🎨🚀📦•\-*]+/, '')
    .replace(/\s+/g, ' ')
    .trim();
}

function significantWordSet(text: string): Set<string> {
  const words = text
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9\s]/g, ' ')
    .split(/\s+/)
    .filter((w) => w.length >= 4);
  return new Set(words);
}

function isNearDuplicate(a: string, b: string): boolean {
  const normA = a.toLowerCase().trim();
  const normB = b.toLowerCase().trim();
  if (normA === normB) return true;
  if (normA.includes(normB) || normB.includes(normA)) return true;

  const setA = significantWordSet(a);
  const setB = significantWordSet(b);
  if (setA.size === 0 || setB.size === 0) return false;
  let shared = 0;
  for (const w of setA) {
    if (setB.has(w)) shared++;
  }
  const minSize = Math.min(setA.size, setB.size);
  return shared / minSize >= 0.65;
}

function localizeChangelogLabel(esLabel: string, lang?: AppLanguage): string {
  if (lang === 'ja') {
    switch (esLabel) {
      case 'Nuevo':
        return '新機能';
      case 'Arreglo':
        return '修正';
      case 'Diseño':
        return 'デザイン';
      case 'Rendimiento':
        return '高速化';
      case 'Mejora':
        return '改善';
      default:
        return esLabel;
    }
  }
  if (lang !== 'en') return esLabel;
  switch (esLabel) {
    case 'Nuevo':
      return 'New';
    case 'Arreglo':
      return 'Fix';
    case 'Diseño':
      return 'Design';
    case 'Rendimiento':
      return 'Performance';
    case 'Mejora':
      return 'Improvement';
    default:
      return esLabel;
  }
}

function splitTopLevelPlus(input: string): string[] {
  const parts: string[] = [];
  let depth = 0;
  let start = 0;
  for (let i = 0; i < input.length; i++) {
    const ch = input[i];
    if (ch === '(' || ch === '[') depth++;
    else if ((ch === ')' || ch === ']') && depth > 0) depth--;
    else if (
      depth === 0 &&
      ch === '+' &&
      i > 0 &&
      i + 1 < input.length &&
      /\s/.test(input[i - 1]) &&
      /\s/.test(input[i + 1])
    ) {
      parts.push(input.slice(start, i).trim());
      start = i + 1;
    }
  }
  const tail = input.slice(start).trim();
  if (tail) parts.push(tail);
  return parts;
}

export function parseChangelogItems(raw: string, lang?: AppLanguage): ChangelogItem[] {
  const cleaned = raw.trim();
  if (!cleaned) return [];

  const lines = cleaned.includes('\n')
    ? cleaned.split(/\r?\n+/)
    : splitTopLevelPlus(cleaned);

  // If explicit bullet lines exist, prefer ONLY bullet lines so intro summary paragraphs don't duplicate them
  const bulletLines = lines.filter((line) => /^\s*(?:[-*•]|\d+[.)])\s+/.test(line));
  const candidateLines = bulletLines.length > 0 ? bulletLines : lines;

  const items: ChangelogItem[] = [];

  for (const rawLine of candidateLines) {
    const trimmed = rawLine.trim();
    if (!trimmed || trimmed.startsWith('#') || trimmed.startsWith('---')) continue;

    let text = stripMarkdownFormatting(trimmed);
    if (!text || NOISE_LINE_PATTERN.test(text)) continue;

    // Strip leading app/version banner prefix like "TradeSync PG v3.0.2: ..."
    text = text.replace(/^(?:TradeSync PG|PoGO Trade Sync)\s+v?\d+(?:\.\d+)*\s*[:\-–]\s*/i, '').trim();
    if (!text) continue;

    let category: ChangelogItem['category'] | null = null;
    let label: string | null = null;

    for (const rule of EXPLICIT_PREFIX_RULES) {
      if (rule.pattern.test(text)) {
        category = rule.category;
        label = rule.label;
        text = text.replace(rule.pattern, '').trim();
        break;
      }
    }

    if (!text) continue;

    if (!category || !label) {
      const lower = text.toLowerCase();
      if (
        lower.includes('arregl') ||
        lower.includes('fix') ||
        lower.includes('correg') ||
        lower.includes('error') ||
        lower.includes('bucle')
      ) {
        category = 'fix';
        label = 'Arreglo';
      } else if (
        lower.includes('batería') ||
        lower.includes('bateria') ||
        lower.includes('optimiz') ||
        lower.includes('rendimiento') ||
        lower.includes('fluidez') ||
        lower.includes('consumo')
      ) {
        category = 'perf';
        label = 'Rendimiento';
      } else if (
        lower.includes('diseñ') ||
        lower.includes('interfaz') ||
        lower.includes('cabecera') ||
        lower.includes('barra superior') ||
        lower.includes('visual') ||
        lower.includes('paleta') ||
        lower.includes('tema')
      ) {
        category = 'ui';
        label = 'Diseño';
      } else {
        category = 'feature';
        label = 'Nuevo';
      }
    }

    // Capitalize first letter cleanly after stripping prefix
    text = text.charAt(0).toUpperCase() + text.slice(1);

    // Deduplicate overlapping items so the same change never shows up twice
    if (items.some((existing) => isNearDuplicate(existing.text, text))) {
      continue;
    }

    items.push({ category, label: localizeChangelogLabel(label, lang), text });
  }

  return items;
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
  const { lang, t } = useI18n();
  const items = useMemo(
    () => parseChangelogItems(remoteUpdate.changelog || '', lang),
    [remoteUpdate.changelog, lang]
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
      aria-label={t('Novedades de actualización', 'Update changelog')}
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
            aria-label={t('Cerrar novedades', 'Close changelog')}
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
                {hasUpdate
                  ? t('Nueva versión disponible', 'New version available')
                  : t('Novedades de la versión', "What's new in this version")}
              </div>
              <h2 className="text-lg font-black text-zinc-900 leading-tight mt-0.5">
                {APP_INFO.appName} v{remoteUpdate.versionName}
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
              {t('Tus listas y amigos se conservan intactos', 'Your lists and friends stay untouched')}
            </span>
          </div>
        </div>

        {/* Scrollable Changes List */}
        <div className="px-4 py-3.5 overflow-y-auto space-y-2.5">
          <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
            {t('Qué hay de nuevo', "What's new")} ({items.length})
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
              {remoteUpdate.changelog ||
                t('Mejoras generales de estabilidad y rendimiento.', 'General stability and performance improvements.')}
            </div>
          )}

          {/* Download Progress Bar */}
          {isDownloading && (
            <div className="p-3 rounded-2xl team-pill-active border space-y-2">
              <div className="flex items-center justify-between text-xs font-bold">
                <span>{t('Descargando APK...', 'Downloading APK...')}</span>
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
              {isDownloading
                ? t('Descargando actualización...', 'Downloading update...')
                : t(`Actualizar a v${remoteUpdate.versionName}`, `Update to v${remoteUpdate.versionName}`)}
            </button>
          ) : (
            <div className="w-full py-2.5 rounded-2xl bg-emerald-100 text-emerald-700 font-bold text-xs flex items-center justify-center gap-1.5">
              <CheckCircle2 className="w-4 h-4" />
              {t('Ya tienes la última versión instalada', 'You already have the latest version installed')}
            </div>
          )}

          <div className="flex items-center justify-between gap-2">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 py-2 rounded-xl bg-zinc-200/80 text-zinc-700 font-bold text-xs"
            >
              {hasUpdate ? t('Más tarde', 'Later') : t('Cerrar', 'Close')}
            </button>
            {remoteUpdate.apkUrl && !isPlayStoreChannel() && (
              <a
                href={remoteUpdate.apkUrl}
                target="_blank"
                rel="noreferrer"
                className="px-3 py-2 rounded-xl bg-zinc-100 text-zinc-600 font-semibold text-xs inline-flex items-center gap-1"
              >
                <ExternalLink className="w-3.5 h-3.5" />
                {t('Enlace APK', 'APK link')}
              </a>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
