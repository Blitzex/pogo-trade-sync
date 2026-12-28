import {
  Activity,
  ArrowLeftRight,
  Award,
  Bookmark,
  Bug,
  Calendar,
  CheckSquare,
  Compass,
  Flag,
  Flame,
  Gauge,
  Grid,
  Heart,
  HelpCircle,
  Home,
  Inbox,
  Layers,
  ListChecks,
  MapPin,
  Package,
  Radar,
  ScanLine,
  Search,
  Shield,
  ShieldAlert,
  Shirt,
  SlidersHorizontal,
  Sparkles,
  Star,
  Swords,
  Tag,
  Terminal,
  Trophy,
  Users,
  Zap,
  type LucideIcon,
} from 'lucide-react';
import type { ThemeMode } from '../types/appTypes';
import { getAppLanguage } from '../i18n/es';
import rawStudioConfig from './uiStudioConfig.json';

export type StudioHubId = 'home' | 'dexHub' | 'collectionsHub' | 'evalHub' | 'eventsHub' | 'friendsHub';

export type StudioPastelKey =
  | 'sky'
  | 'indigo'
  | 'amber'
  | 'cyan'
  | 'emerald'
  | 'violet'
  | 'fuchsia'
  | 'rose'
  | 'teal'
  | 'blue';

export interface StudioThemePalette {
  appBg: string;
  appSurface: string;
  appSurface2: string;
  appSurfaceMuted: string;
  appInk: string;
  appInk2: string;
  appInkMuted: string;
  teamAccent: string;
  teamAccentHover: string;
  luxuryGold: string;
  cardRadiusPx: number;
}

export interface StudioMenuItemConfig {
  id: string;
  title: string;
  subtitle: string;
  icon: string;
  pastel: StudioPastelKey;
  visible: boolean;
}

export type StudioCustomBlock =
  | {
      id: string;
      type: 'note';
      title: string;
      body: string;
    }
  | {
      id: string;
      type: 'pogo_search';
      title: string;
      description: string;
      query: string;
    }
  | {
      id: string;
      type: 'checklist';
      title: string;
      items: string[];
    }
  | {
      id: string;
      type: 'shortcuts';
      title: string;
      targets: string[];
    }
  | {
      id: string;
      type: 'divider';
      title: string;
    };

export interface StudioCustomPageConfig {
  id: string;
  title: string;
  subtitle: string;
  parentMenu: StudioHubId;
  icon: string;
  pastel: StudioPastelKey;
  visible: boolean;
  blocks: StudioCustomBlock[];
}

export interface UiStudioConfig {
  schemaVersion: number;
  theme: {
    dark: StudioThemePalette;
    light: StudioThemePalette;
  };
  layout: {
    homeColumns: 1 | 2 | 3;
    hubColumns: 1 | 2 | 3;
    cardDensity: 'comfortable' | 'compact';
    showDailyBonusesBanner: boolean;
    showHomeStatsBar: boolean;
    defaultPinnedShortcuts: string[];
  };
  menus: Record<StudioHubId, StudioMenuItemConfig[]>;
  customPages: StudioCustomPageConfig[];
}

export const UI_STUDIO_CONFIG: UiStudioConfig = rawStudioConfig as UiStudioConfig;

export const STUDIO_ICON_MAP: Record<string, LucideIcon> = {
  Grid,
  Gauge,
  Trophy,
  ArrowLeftRight,
  Bug,
  Flame,
  Package,
  Layers,
  HelpCircle,
  Shirt,
  Sparkles,
  Award,
  SlidersHorizontal,
  Swords,
  ShieldAlert,
  Calendar,
  Home,
  Star,
  Heart,
  Bookmark,
  Compass,
  Zap,
  Tag,
  Search,
  CheckSquare,
  ListChecks,
  Shield,
  Inbox,
  Activity,
  ScanLine,
  Flag,
  Terminal,
  Users,
  MapPin,
  Radar,
};

export const STUDIO_PASTEL_CLASS: Record<StudioPastelKey, string> = {
  sky: 'bg-sky-100 text-sky-700',
  indigo: 'bg-indigo-100 text-indigo-700',
  amber: 'bg-amber-100 text-amber-700',
  cyan: 'bg-cyan-100 text-cyan-700',
  emerald: 'bg-emerald-100 text-emerald-700',
  violet: 'bg-violet-100 text-violet-700',
  fuchsia: 'bg-fuchsia-100 text-fuchsia-700',
  rose: 'bg-rose-100 text-rose-700',
  teal: 'bg-teal-100 text-teal-700',
  blue: 'bg-blue-100 text-blue-700',
};

export function resolveStudioIcon(name?: string, fallback: LucideIcon = Sparkles): LucideIcon {
  if (name && STUDIO_ICON_MAP[name]) return STUDIO_ICON_MAP[name];
  return fallback;
}

export function resolveStudioPastel(pastel?: string, fallback = 'bg-sky-100 text-sky-700'): string {
  if (pastel && pastel in STUDIO_PASTEL_CLASS) {
    return STUDIO_PASTEL_CLASS[pastel as StudioPastelKey];
  }
  return fallback;
}

/**
 * Applies the active TradeSync PG Studio theme variables cleanly on top of CSS defaults.
 */
export function applyStudioThemeOverrides(themeMode: ThemeMode): void {
  if (typeof document === 'undefined') return;
  const palette =
    themeMode === 'light' ? UI_STUDIO_CONFIG.theme?.light : UI_STUDIO_CONFIG.theme?.dark;
  if (!palette) return;
  const root = document.documentElement.style;
  if (palette.appBg) root.setProperty('--app-bg', palette.appBg);
  if (palette.appSurface) root.setProperty('--app-surface', palette.appSurface);
  if (palette.appSurface2) root.setProperty('--app-surface-2', palette.appSurface2);
  if (palette.appSurfaceMuted) root.setProperty('--app-surface-muted', palette.appSurfaceMuted);
  if (palette.appInk) root.setProperty('--app-ink', palette.appInk);
  if (palette.appInk2) root.setProperty('--app-ink-2', palette.appInk2);
  if (palette.appInkMuted) root.setProperty('--app-ink-muted', palette.appInkMuted);
  if (palette.teamAccent) root.setProperty('--team-accent', palette.teamAccent);
  if (palette.teamAccentHover) root.setProperty('--team-accent-hover', palette.teamAccentHover);
  if (palette.luxuryGold) root.setProperty('--luxury-gold', palette.luxuryGold);
  if (typeof palette.cardRadiusPx === 'number' && palette.cardRadiusPx >= 8 && palette.cardRadiusPx <= 36) {
    root.setProperty('--studio-card-radius', `${palette.cardRadiusPx}px`);
  }
}

export interface ResolvedHubCard {
  key: string;
  title: string;
  subtitle: string;
  icon: LucideIcon;
  pastel: string;
}

/**
 * Merges base dynamic cards (with live counts/subtitles) with visual ordering, labels,
 * icons, colors, visibility flags, and user-created custom pages from uiStudioConfig.json.
 */
export function resolveStudioMenuCards(
  hubId: StudioHubId,
  baseCards: ResolvedHubCard[]
): ResolvedHubCard[] {
  const baseById = new Map<string, ResolvedHubCard>(baseCards.map((c) => [c.key, c]));
  const customPagesForHub = (UI_STUDIO_CONFIG.customPages ?? []).filter(
    (p) => p.parentMenu === hubId && p.visible !== false
  );
  for (const cp of customPagesForHub) {
    const customKey = `custom:${cp.id}`;
    baseById.set(customKey, {
      key: customKey,
      title: cp.title || 'Menú personalizado',
      subtitle: cp.subtitle || `${cp.blocks.length} bloque${cp.blocks.length === 1 ? '' : 's'}`,
      icon: resolveStudioIcon(cp.icon, Star),
      pastel: resolveStudioPastel(cp.pastel, 'bg-amber-100 text-amber-700'),
    });
  }

  const configured = UI_STUDIO_CONFIG.menus?.[hubId] ?? [];
  const result: ResolvedHubCard[] = [];
  const seen = new Set<string>();

  const isNonEs = getAppLanguage() !== 'es';
  for (const item of configured) {
    const base = baseById.get(item.id);
    if (!base) continue;
    seen.add(item.id);
    if (item.visible === false) continue;
    result.push({
      key: base.key,
      title: !isNonEs && item.title?.trim() ? item.title : base.title,
      subtitle: !isNonEs && item.subtitle?.trim() ? item.subtitle : base.subtitle,
      icon: resolveStudioIcon(item.icon, base.icon),
      pastel: resolveStudioPastel(item.pastel, base.pastel),
    });
  }

  // Append any newly added base cards or custom pages not yet listed in menus[hubId]
  for (const [id, card] of baseById.entries()) {
    if (!seen.has(id)) {
      result.push(card);
    }
  }

  return result;
}

export function findCustomPageBySubTab(subTab: string): StudioCustomPageConfig | null {
  if (!subTab.startsWith('custom:')) return null;
  const pageId = subTab.slice('custom:'.length);
  return (UI_STUDIO_CONFIG.customPages ?? []).find((p) => p.id === pageId) ?? null;
}

export function getStudioGridColsClass(cols?: number): string {
  if (cols === 1) return 'grid-cols-1';
  if (cols === 3) return 'grid-cols-3';
  return 'grid-cols-2';
}
