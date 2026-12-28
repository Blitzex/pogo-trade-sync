import React from 'react';
import { ChevronDown, ChevronUp, Crown } from 'lucide-react';
import { REGION_VISUAL_THEMES } from './PokedexGrid';
import type { RegionName } from '../data/pokedex';
import { useI18n } from '../i18n/useI18n';

export interface DexGenerationAccordionProps {
  title: string;
  primaryRegion: RegionName;
  rangeLabel?: string;
  obtained: number;
  total: number;
  missing?: number;
  /** Set false to hide the "X faltan" pill (e.g. Shundos/Nundos showcase) */
  showMissingPill?: boolean;
  regionalMissing?: number;
  complete?: boolean;
  isOpen: boolean;
  onToggle: () => void;
  emptyMessage?: string;
  hasItems: boolean;
  children: React.ReactNode;
}

/**
 * Shared generation accordion with game-version gradients, 2-line never-truncated header,
 * completion crown, progress bar, and responsive 3/4/5-column species grid.
 */
export const DexGenerationAccordion: React.FC<DexGenerationAccordionProps> = ({
  title,
  primaryRegion,
  rangeLabel,
  obtained,
  total,
  missing = Math.max(0, total - obtained),
  showMissingPill = true,
  regionalMissing = 0,
  complete = total > 0 && obtained >= total,
  isOpen,
  onToggle,
  emptyMessage,
  hasItems,
  children,
}) => {
  const { t } = useI18n();
  const genTheme = REGION_VISUAL_THEMES[primaryRegion] ?? REGION_VISUAL_THEMES.Kanto;
  const pct = total > 0 ? Math.round((obtained / total) * 100) : 0;

  return (
    <div
      style={{
        borderColor: genTheme.borderColor,
        backgroundImage: genTheme.accordionWash,
      }}
      className="soft-card rounded-2xl overflow-hidden border"
    >
      <button
        type="button"
        aria-expanded={isOpen}
        onClick={onToggle}
        className="w-full px-3.5 py-3 text-left transition active:scale-[0.99] space-y-1.5"
      >
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 min-w-0">
            <span
              className="w-3 h-3 rounded-full shrink-0 shadow-xs"
              style={{ background: genTheme.barGradient }}
            />
            <span className="text-[13px] font-extrabold text-zinc-900 leading-tight">
              {title}
            </span>
          </div>
          <div className="flex items-center gap-1.5 shrink-0 font-mono text-xs font-bold">
            <span className="text-zinc-900">{obtained}</span>
            <span className="text-zinc-500">/{total}</span>
            {isOpen ? (
              <ChevronUp className="w-4 h-4 text-zinc-500" />
            ) : (
              <ChevronDown className="w-4 h-4 text-zinc-500" />
            )}
          </div>
        </div>

        <div className="flex items-center justify-between gap-2">
          <span className="text-[10px] font-mono text-zinc-500 pl-5">
            {rangeLabel ?? ''}
          </span>
          <div className="flex items-center gap-1.5 shrink-0 font-mono text-[10px] font-bold">
            {complete && (
              <span className="inline-flex items-center gap-1 text-amber-400">
                <Crown className="w-3.5 h-3.5" />
                {regionalMissing === 0 && t('Completa', 'Complete')}
              </span>
            )}
            {showMissingPill && missing > 0 && (
              <span
                style={{ background: genTheme.pillBg, color: genTheme.pillText }}
                className="px-2 py-0.5 rounded-full"
              >
                {t(`${missing} faltan`, `${missing} missing`)}
              </span>
            )}
            {regionalMissing > 0 && (
              <span className="px-2 py-0.5 rounded-full bg-amber-500/15 text-amber-400">
                +{regionalMissing} reg.
              </span>
            )}
          </div>
        </div>

        <div className="h-1.5 w-full rounded-full bg-zinc-200/70 overflow-hidden">
          <div
            className="h-full rounded-full transition-all"
            style={{ width: `${pct}%`, background: genTheme.barGradient }}
          />
        </div>
      </button>

      {isOpen && (
        <div className="px-2.5 pb-3 pt-1 border-t border-zinc-200/60">
          {hasItems ? (
            <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
              {children}
            </div>
          ) : (
            <div className="py-4 text-center text-[11px] text-zinc-500">
              {emptyMessage ??
                t(
                  'Sin Pokémon en esta generación con el filtro actual.',
                  'No Pokémon in this generation match the current filter.'
                )}
            </div>
          )}
        </div>
      )}
    </div>
  );
};
