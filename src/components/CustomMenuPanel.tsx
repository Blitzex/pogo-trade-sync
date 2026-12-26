import { useEffect, useState } from 'react';
import { Check, ChevronRight, Copy, Sparkles } from 'lucide-react';
import {
  resolveStudioIcon,
  resolveStudioPastel,
  type StudioCustomPageConfig,
} from '../config/uiStudioConfig';
import { useI18n } from '../i18n/useI18n';
import { copyTextToClipboard } from '../services/storageService';

interface CustomMenuPanelProps {
  page: StudioCustomPageConfig;
  sectionTitles: Record<string, string>;
  onNavigate: (targetKey: string) => void;
  onToast: (msg: string) => void;
}

export function CustomMenuPanel({
  page,
  sectionTitles,
  onNavigate,
  onToast,
}: CustomMenuPanelProps) {
  const { t } = useI18n();
  const storageKey = `tradesync_custom_page_checks_${page.id}`;
  const [checkedMap, setCheckedMap] = useState<Record<string, boolean>>({});
  const [copiedId, setCopiedId] = useState<string | null>(null);

  useEffect(() => {
    try {
      const raw = localStorage.getItem(storageKey);
      setCheckedMap(raw ? (JSON.parse(raw) as Record<string, boolean>) : {});
    } catch {
      setCheckedMap({});
    }
  }, [storageKey]);

  const toggleCheck = (key: string) => {
    setCheckedMap((prev) => {
      const next = { ...prev, [key]: !prev[key] };
      try {
        localStorage.setItem(storageKey, JSON.stringify(next));
      } catch {
        // ignore storage quota errors
      }
      return next;
    });
  };

  const HeaderIcon = resolveStudioIcon(page.icon, Sparkles);
  const pastelClass = resolveStudioPastel(page.pastel);

  return (
    <div className="space-y-3.5 pb-6">
      <div className="soft-card rounded-3xl p-4 flex items-center gap-3">
        <div className={`w-11 h-11 rounded-2xl flex items-center justify-center shrink-0 ${pastelClass}`}>
          <HeaderIcon className="w-5 h-5" />
        </div>
        <div className="min-w-0">
          <h2 className="text-base font-extrabold text-zinc-900 truncate">{page.title}</h2>
          {page.subtitle && (
            <p className="text-xs text-zinc-500 leading-snug mt-0.5">{page.subtitle}</p>
          )}
        </div>
      </div>

      {page.blocks.length === 0 && (
        <div className="soft-card rounded-3xl p-5 text-center text-xs text-zinc-500">
          {t(
            'Esta sección personalizada todavía no tiene bloques. Añádelos visualmente desde TradeSync PG Studio.',
            'This custom section has no blocks yet. Add them visually from TradeSync PG Studio.'
          )}
        </div>
      )}

      {page.blocks.map((block) => {
        if (block.type === 'divider') {
          return (
            <div
              key={block.id}
              className="px-1 pt-2 text-[11px] font-extrabold uppercase tracking-wider text-zinc-500"
            >
              {block.title}
            </div>
          );
        }

        if (block.type === 'note') {
          return (
            <div key={block.id} className="soft-card rounded-3xl p-4 space-y-1.5">
              {block.title && (
                <div className="text-sm font-extrabold text-zinc-900">{block.title}</div>
              )}
              <p className="text-xs text-zinc-600 whitespace-pre-line leading-relaxed">
                {block.body}
              </p>
            </div>
          );
        }

        if (block.type === 'pogo_search') {
          const isCopied = copiedId === block.id;
          return (
            <div key={block.id} className="soft-card rounded-3xl p-4 space-y-2.5">
              <div className="flex items-start justify-between gap-2">
                <div className="min-w-0">
                  <div className="text-sm font-extrabold text-zinc-900">{block.title}</div>
                  {block.description && (
                    <div className="text-[11px] text-zinc-500 mt-0.5">{block.description}</div>
                  )}
                </div>
                <button
                  type="button"
                  onClick={async () => {
                    await copyTextToClipboard(block.query);
                    setCopiedId(block.id);
                    onToast(
                      t(`Código «${block.title}» copiado`, `Code "${block.title}" copied`)
                    );
                    setTimeout(() => setCopiedId((curr) => (curr === block.id ? null : curr)), 1800);
                  }}
                  className="shrink-0 px-3 py-1.5 rounded-full team-btn text-xs font-bold inline-flex items-center gap-1"
                >
                  {isCopied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
                  {isCopied ? t('Copiado', 'Copied') : t('Copiar', 'Copy')}
                </button>
              </div>
              <div className="rounded-2xl bg-zinc-100 border border-zinc-200 px-3 py-2 font-mono text-[11px] text-zinc-700 break-all">
                {block.query}
              </div>
            </div>
          );
        }

        if (block.type === 'checklist') {
          return (
            <div key={block.id} className="soft-card rounded-3xl p-4 space-y-2">
              <div className="text-sm font-extrabold text-zinc-900">{block.title}</div>
              <div className="space-y-1.5">
                {block.items.map((label, idx) => {
                  const key = `${block.id}:${idx}`;
                  const done = Boolean(checkedMap[key]);
                  return (
                    <button
                      key={key}
                      type="button"
                      onClick={() => toggleCheck(key)}
                      className={`w-full px-3 py-2 rounded-2xl border text-left text-xs font-semibold flex items-center gap-2.5 transition ${
                        done
                          ? 'bg-emerald-500/12 border-emerald-500/35 text-emerald-400 line-through opacity-80'
                          : 'bg-zinc-100 border-zinc-200 text-zinc-800'
                      }`}
                    >
                      <span
                        className={`w-4 h-4 rounded-md border flex items-center justify-center shrink-0 ${
                          done ? 'bg-emerald-500 border-emerald-500 text-zinc-950' : 'border-zinc-400'
                        }`}
                      >
                        {done && <Check className="w-3 h-3" />}
                      </span>
                      <span className="truncate">{label}</span>
                    </button>
                  );
                })}
              </div>
            </div>
          );
        }

        if (block.type === 'shortcuts') {
          return (
            <div key={block.id} className="soft-card rounded-3xl p-4 space-y-2">
              {block.title && (
                <div className="text-sm font-extrabold text-zinc-900">{block.title}</div>
              )}
              <div className="grid grid-cols-2 gap-2">
                {block.targets.map((target) => (
                  <button
                    key={target}
                    type="button"
                    onClick={() => onNavigate(target)}
                    className="px-3 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200 text-xs font-bold text-zinc-800 flex items-center justify-between gap-1.5 active:scale-95 transition"
                  >
                    <span className="truncate">{sectionTitles[target] ?? target}</span>
                    <ChevronRight className="w-3.5 h-3.5 shrink-0 text-zinc-400" />
                  </button>
                ))}
              </div>
            </div>
          );
        }

        return null;
      })}
    </div>
  );
}
