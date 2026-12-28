import React from 'react';
import { CheckCircle2, Circle, Globe } from 'lucide-react';
import { REGION_VISUAL_THEMES } from './PokedexGrid';
import {
  getUnavailableBadgeLabel,
  type AvailabilityUnavailableReason,
} from '../data/availabilityCatalog';
import type { RegionName } from '../data/pokedex';
import type { AppLanguage } from '../types/appTypes';
import { useI18n } from '../i18n/useI18n';

export interface DexSpeciesCardProps {
  dexId: number;
  /** Visual generation theme region (determines barGradient, stripGradient, borderColor) */
  visualRegion: RegionName;
  /** Highlighted / active card style (bright border & generation strip vs dimmed muted card) */
  highlighted: boolean;
  /** Whether the check icon shows Checked (CheckCircle2) or Unchecked (Circle) */
  checked: boolean;
  /** Optional custom check color class (defaults to emerald-500) */
  checkedIconClassName?: string;
  /** Optional custom left header text (defaults to `N.° 0001`) */
  headerLabel?: string;
  /** Optional custom right header content (defaults to CheckCircle2/Circle) */
  headerRight?: React.ReactNode;
  /** Optional accessible label for the card button */
  ariaLabel?: string;
  spriteUrl: string;
  fallbackSpriteUrl?: string;
  /** Optional custom accessible alt text for sprite image (defaults to `title`) */
  imgAlt?: string;
  title: string;
  subtitle?: string;
  subtitleClassName?: string;
  /** Localized regional exclusive location hint (renders Globe badge in top-right of sprite body) */
  localizedGeoHint?: string;
  /** Unreleased or shiny-locked reason (renders grayscale sprite + badge) */
  unavailableReason?: AvailabilityUnavailableReason;
  /** Optional small badges shown under the title */
  extraBadges?: React.ReactNode;
  /** Optional bottom action bar / pill / Mega level selector */
  footer?: React.ReactNode;
  readOnly?: boolean;
  onPress?: () => void;
  lang?: AppLanguage;
}

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

/**
 * Single source of truth for Pokémon HOME-style species cards across Pokédex,
 * Shundos, Nundos, MegaDex, and GigaDex.
 * Guarantees consistent generation gradients, header layout, top-right regional
 * globe placement, grayscale unavailable treatment, and aligned card heights.
 */
export const DexSpeciesCard: React.FC<DexSpeciesCardProps> = React.memo(
  ({
    dexId,
    visualRegion,
    highlighted,
    checked,
    checkedIconClassName = 'text-emerald-500',
    headerLabel,
    headerRight,
    ariaLabel,
    spriteUrl,
    fallbackSpriteUrl,
    imgAlt,
    title,
    subtitle,
    subtitleClassName,
    localizedGeoHint,
    unavailableReason,
    extraBadges,
    footer,
    readOnly = false,
    onPress,
    lang: langProp,
  }) => {
    const { lang: ctxLang, t } = useI18n();
    const lang = langProp ?? ctxLang;
    const genTheme = REGION_VISUAL_THEMES[visualRegion] ?? REGION_VISUAL_THEMES.Kanto;

    return (
      <div
        style={highlighted ? { borderColor: genTheme.borderColor } : undefined}
        className={`rounded-xl overflow-hidden border transition flex flex-col ${
          highlighted
            ? 'bg-white shadow-xs'
            : 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
        }`}
      >
        {/* 3px generation game-color gradient accent line */}
        {highlighted && (
          <div className="h-[3px] w-full shrink-0" style={{ background: genTheme.barGradient }} />
        )}

        {/* Unified top strip: ● N.° 0001 + check status (regional globe NEVER sits in the header) */}
        <div
          style={
            highlighted
              ? { background: genTheme.stripGradient, borderBottomColor: genTheme.borderColor }
              : undefined
          }
          className={`px-2 py-1 flex items-center justify-between gap-1 text-[10px] font-extrabold ${
            highlighted ? 'text-zinc-900 border-b' : 'bg-zinc-200/70 text-zinc-500'
          }`}
        >
          <span className="font-mono flex items-center gap-1 min-w-0 truncate">
            <span
              style={highlighted ? { background: genTheme.barGradient } : undefined}
              className={`w-2 h-2 rounded-full shrink-0 ${
                highlighted ? '' : 'bg-emerald-500'
              }`}
            />
            <span className="truncate">
              {headerLabel ?? `${t('N.°', 'No.')} ${formatHomeNumber(dexId)}`}
            </span>
          </span>
          <span className="flex items-center gap-0.5 shrink-0">
            {headerRight !== undefined ? (
              headerRight
            ) : checked ? (
              <CheckCircle2 className={`w-3 h-3 shrink-0 ${checkedIconClassName}`} />
            ) : (
              <Circle className="w-2.5 h-2.5 shrink-0 opacity-60" />
            )}
          </span>
        </div>

        {/* Unified Sprite Body with top-right regional Globe badge */}
        <button
          type="button"
          aria-label={ariaLabel}
          disabled={readOnly || !onPress}
          onClick={onPress}
          className="relative px-1 pt-1 pb-1 flex-1 flex flex-col items-center justify-center text-center active:scale-95 transition"
        >
          {localizedGeoHint && (
            <span
              title={t(
                `Exclusivo regional: ${localizedGeoHint}`,
                `Regional exclusive: ${localizedGeoHint}`
              )}
              aria-label={`Regional: ${localizedGeoHint}`}
              className="absolute top-1 right-1 w-4 h-4 rounded-full bg-sky-500/15 border border-sky-500/30 flex items-center justify-center pointer-events-none"
            >
              <Globe className="w-2.5 h-2.5 text-sky-400 shrink-0" />
            </span>
          )}
          <img
            src={spriteUrl}
            alt={imgAlt ?? title}
            loading="lazy"
            decoding="async"
            className={`w-[74px] h-[74px] object-contain${unavailableReason ? ' grayscale opacity-55' : ''}`}
            onError={(e) => {
              const el = e.currentTarget;
              if (fallbackSpriteUrl && el.src !== fallbackSpriteUrl) {
                el.src = fallbackSpriteUrl;
              }
            }}
          />
          <div className="text-[11px] font-bold text-zinc-900 truncate w-full mt-0.5 px-0.5">
            {title}
          </div>
          {subtitle && (
            <div
              className={`text-[9px] font-semibold truncate w-full px-0.5 ${
                subtitleClassName ?? 'text-zinc-500'
              }`}
            >
              {subtitle}
            </div>
          )}
          {unavailableReason && (
            <div
              title={
                unavailableReason === 'unreleased'
                  ? t('Aún no activo en Pokémon GO', 'Not yet released in Pokémon GO')
                  : t('Shiny aún no activo en Pokémon GO', 'Shiny not yet released in Pokémon GO')
              }
              className="mt-0.5 px-1.5 rounded-full bg-zinc-200/90 text-zinc-600 text-[8.5px] font-bold truncate max-w-full"
            >
              {getUnavailableBadgeLabel(unavailableReason, lang)}
            </div>
          )}
          {extraBadges}
        </button>

        {footer && (
          <div className="px-1.5 pb-1.5 pt-0.5 flex flex-wrap items-center justify-center gap-1">
            {footer}
          </div>
        )}
      </div>
    );
  }
);

DexSpeciesCard.displayName = 'DexSpeciesCard';
