import type { AppLanguage } from '../../types/appTypes';
import { getAppLanguage } from '../../i18n/es';
import { translateEventText } from '../../i18n/dynamicTranslator';

export interface DailyBonusItem {
  id: string;
  title: string;
  subtitle: string;
  accent: 'emerald' | 'amber' | 'sky' | 'violet' | 'rose';
  kind: 'daily' | 'season' | 'event';
  specialTradesCap?: number;
}

export interface DailyBonusScheduleOverride {
  seasonName?: string;
  seasonBonuses?: string[];
  activeEventName?: string;
  activeEventBonuses?: string[];
  extraSpecialTrades?: number;
}

const DAILY_BONUS_CACHE_KEY = 'tradesync_daily_bonuses_override_v1';

/**
 * Pokémon GO Daily Discoveries (valid Dec 2026) by JS weekday (0 = Sunday .. 6 = Saturday).
 */
const WEEKLY_DAILY_DISCOVERIES_ES: Record<number, DailyBonusItem> = {
  0: {
    id: 'sunday-discovery',
    title: 'Domingo de Exploración',
    subtitle: 'Bonus de incursiones, intercambios y rutas de fin de semana',
    accent: 'sky',
    kind: 'daily',
    specialTradesCap: 1,
  },
  1: {
    id: 'monday-discovery',
    title: 'Lunes de Sincroaventura',
    subtitle: 'Recompensas semanales de pasos y Combates Max',
    accent: 'violet',
    kind: 'daily',
    specialTradesCap: 1,
  },
  2: {
    id: 'tuesday-showcases',
    title: 'Martes de Exhibiciones (Top 5)',
    subtitle: 'Hasta 5 Pokémon en Exhibiciones XXL · Hora Destacada 18:00',
    accent: 'amber',
    kind: 'daily',
    specialTradesCap: 1,
  },
  3: {
    id: 'wednesday-raids',
    title: 'Miércoles de Incursiones',
    subtitle: 'Hora de Incursiones 18:00 · Captura β Nv. 20 / 25 lista',
    accent: 'rose',
    kind: 'daily',
    specialTradesCap: 1,
  },
  4: {
    id: 'thursday-discovery',
    title: 'Jueves de Caramelos y PX',
    subtitle: 'Ideal para limpiar bolsa y preparar evoluciones/intercambios',
    accent: 'sky',
    kind: 'daily',
    specialTradesCap: 1,
  },
  5: {
    id: 'friday-friendship',
    title: 'Viernes de Amistad',
    subtitle: '+2 intercambios especiales · -20% Polvos Estelares · ↑ prob. Con Suerte',
    accent: 'emerald',
    kind: 'daily',
    specialTradesCap: 3,
  },
  6: {
    id: 'saturday-discovery',
    title: 'Sábado de Comunidad y Eventos',
    subtitle: 'Comprueba los bonus activos del evento de fin de semana',
    accent: 'violet',
    kind: 'daily',
    specialTradesCap: 1,
  },
};

const WEEKLY_DAILY_DISCOVERIES_EN: Record<number, DailyBonusItem> = {
  0: {
    id: 'sunday-discovery',
    title: 'Exploration Sunday',
    subtitle: 'Weekend raids, trades & Routes bonuses',
    accent: 'sky',
    kind: 'daily',
    specialTradesCap: 1,
  },
  1: {
    id: 'monday-discovery',
    title: 'Adventure Sync Monday',
    subtitle: 'Weekly walking rewards & Max Monday battles',
    accent: 'violet',
    kind: 'daily',
    specialTradesCap: 1,
  },
  2: {
    id: 'tuesday-showcases',
    title: 'Showcase Tuesday (Top 5)',
    subtitle: 'Up to 5 Pokémon in XXL Showcases · Spotlight Hour 6:00 PM',
    accent: 'amber',
    kind: 'daily',
    specialTradesCap: 1,
  },
  3: {
    id: 'wednesday-raids',
    title: 'Raid Wednesday',
    subtitle: 'Raid Hour 6:00 PM · Catch β Lv. 20 / 25 ready',
    accent: 'rose',
    kind: 'daily',
    specialTradesCap: 1,
  },
  4: {
    id: 'thursday-discovery',
    title: 'Candy & XP Thursday',
    subtitle: 'Great day to clean your storage and prep trades/evolutions',
    accent: 'sky',
    kind: 'daily',
    specialTradesCap: 1,
  },
  5: {
    id: 'friday-friendship',
    title: 'Friendship Friday',
    subtitle: '+2 Special Trades · -20% Stardust · ↑ Lucky trade odds',
    accent: 'emerald',
    kind: 'daily',
    specialTradesCap: 3,
  },
  6: {
    id: 'saturday-discovery',
    title: 'Community & Event Saturday',
    subtitle: 'Check active bonuses for this weekend’s event',
    accent: 'violet',
    kind: 'daily',
    specialTradesCap: 1,
  },
};

const WEEKLY_DAILY_DISCOVERIES_JA: Record<number, DailyBonusItem> = {
  0: {
    id: 'sunday-discovery',
    title: '探索サンデー',
    subtitle: '週末レイド・交換・ルートボーナス',
    accent: 'sky',
    kind: 'daily',
    specialTradesCap: 1,
  },
  1: {
    id: 'monday-discovery',
    title: 'いつでも冒険モード月曜',
    subtitle: '週間リワード＆マックスマンデー',
    accent: 'violet',
    kind: 'daily',
    specialTradesCap: 1,
  },
  2: {
    id: 'tuesday-showcases',
    title: 'おひろめ火曜（Top 5）',
    subtitle: 'おひろめXXL最大5匹 · スポットライトアワー18:00',
    accent: 'amber',
    kind: 'daily',
    specialTradesCap: 1,
  },
  3: {
    id: 'wednesday-raids',
    title: 'レイド水曜',
    subtitle: 'レイドアワー18:00 · 捕獲β PL20/25対応',
    accent: 'rose',
    kind: 'daily',
    specialTradesCap: 1,
  },
  4: {
    id: 'thursday-discovery',
    title: 'アメ＆XP木曜',
    subtitle: 'ボックス整理や進化・交換準備に最適',
    accent: 'sky',
    kind: 'daily',
    specialTradesCap: 1,
  },
  5: {
    id: 'friday-friendship',
    title: 'フレンドフライデー',
    subtitle: '特別な交換+2回 · ほしのすな-20% · キラ確率アップ',
    accent: 'emerald',
    kind: 'daily',
    specialTradesCap: 3,
  },
  6: {
    id: 'saturday-discovery',
    title: 'コミュニティ＆イベント土曜',
    subtitle: '週末イベントの開催中ボーナスを確認',
    accent: 'violet',
    kind: 'daily',
    specialTradesCap: 1,
  },
};

export function loadCachedBonusOverride(): DailyBonusScheduleOverride | null {
  try {
    const raw = localStorage.getItem(DAILY_BONUS_CACHE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as DailyBonusScheduleOverride;
    return parsed && typeof parsed === 'object' ? parsed : null;
  } catch {
    return null;
  }
}

export function saveCachedBonusOverride(override: DailyBonusScheduleOverride): void {
  try {
    localStorage.setItem(DAILY_BONUS_CACHE_KEY, JSON.stringify(override));
  } catch {
    // ignore
  }
}

export function getSpecialTradesCapForDate(
  date: Date = new Date(),
  override?: DailyBonusScheduleOverride | null
): number {
  const base = WEEKLY_DAILY_DISCOVERIES_ES[date.getDay()]?.specialTradesCap ?? 1;
  const extra = override?.extraSpecialTrades ?? 0;
  return Math.max(1, base + extra);
}

export function getActiveBonusesForDate(
  date: Date = new Date(),
  override?: DailyBonusScheduleOverride | null,
  lang?: AppLanguage
): DailyBonusItem[] {
  const effective = lang ?? getAppLanguage();
  const isJa = effective === 'ja';
  const isEn = effective === 'en';
  const map = isJa
    ? WEEKLY_DAILY_DISCOVERIES_JA
    : isEn
      ? WEEKLY_DAILY_DISCOVERIES_EN
      : WEEKLY_DAILY_DISCOVERIES_ES;
  const daily = map[date.getDay()] ?? map[0];
  const items: DailyBonusItem[] = [daily];

  const seasonName = override?.seasonName
    ? translateEventText(override.seasonName, effective)
    : isJa
      ? '開催中のシーズン · ポケモンGO'
      : isEn
        ? 'Active Season · Pokémon GO'
        : 'Temporada activa · Pokémon GO';
  const seasonSubtitle =
    override?.seasonBonuses && override.seasonBonuses.length > 0
      ? override.seasonBonuses.map((b) => translateEventText(b, effective)).join(' · ')
      : isJa
        ? '毎日特別な交換1回（金曜+2回） · 火曜おひろめTop 5'
        : isEn
          ? '1 daily Special Trade (+2 on Fridays) · Top 5 Showcases on Tuesdays'
          : '1 intercambio especial diario (+2 los Viernes) · Top 5 Exhibiciones los Martes';

  items.push({
    id: 'season-active',
    title: seasonName,
    subtitle: seasonSubtitle,
    accent: 'sky',
    kind: 'season',
  });

  if (override?.activeEventName && override.activeEventBonuses?.length) {
    items.push({
      id: 'event-live',
      title: translateEventText(override.activeEventName, effective),
      subtitle: override.activeEventBonuses.map((b) => translateEventText(b, effective)).join(' · '),
      accent: 'rose',
      kind: 'event',
    });
  }

  return items;
}

export function getLocalDateKey(date: Date = new Date()): string {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}
