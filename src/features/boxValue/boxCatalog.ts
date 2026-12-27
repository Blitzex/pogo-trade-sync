import { tr } from '../../i18n/es';

/**
 * TradeSync PG — Shop Box Value Catalog (Official Store vs Historical Best Market Value).
 * Reference prices can be customized by the user directly in the UI.
 */

export interface BoxItemDefinition {
  id: string;
  label: string;
  shortLabel: string;
  enLabel: string;
  enShortLabel: string;
  category: 'key' | 'utility' | 'filler';
  /** Standard Pokémon GO in-game shop price per unit (PokéCoins) */
  officialCoins: number;
  /** Best historical bundle/market value per unit (PokéCoins) */
  marketCoins: number;
  /** Default weight: filler items default to 0 when "Solo lo que te importa" is active */
  isFarmableFiller?: boolean;
}

export const BOX_CATALOG_REVISION = '2026-12-02';

export const DEFAULT_BOX_ITEMS: readonly BoxItemDefinition[] = [
  {
    id: 'premium_pass',
    label: 'Pase de Combate Premium',
    shortLabel: 'Pase Premium',
    enLabel: 'Premium Battle Pass',
    enShortLabel: 'Premium Pass',
    category: 'key',
    officialCoins: 100,
    marketCoins: 54.5, // 99 passes for 5425 coins
  },
  {
    id: 'remote_pass',
    label: 'Pase de Incursión Remota',
    shortLabel: 'Pase Remoto',
    enLabel: 'Remote Raid Pass',
    enShortLabel: 'Remote Pass',
    category: 'key',
    officialCoins: 175, // 3-pack 525 / 3
    marketCoins: 155,
  },
  {
    id: 'super_incubator',
    label: 'Superincubadora',
    shortLabel: 'Superinc.',
    enLabel: 'Super Incubator',
    enShortLabel: 'Super Inc.',
    category: 'key',
    officialCoins: 200,
    marketCoins: 70, // 7000 coins 50+50 box
  },
  {
    id: 'incubator',
    label: 'Incubadora',
    shortLabel: 'Incubadora',
    enLabel: 'Incubator',
    enShortLabel: 'Incubator',
    category: 'key',
    officialCoins: 150,
    marketCoins: 65,
  },
  {
    id: 'max_particles',
    label: 'Pack Partículas Max (800)',
    shortLabel: 'Part. Max',
    enLabel: 'Max Particle Pack (800)',
    enShortLabel: 'Max Part.',
    category: 'key',
    officialCoins: 150,
    marketCoins: 100,
  },
  {
    id: 'elite_tm',
    label: 'MT Élite (Rápida / Cargada)',
    shortLabel: 'MT Élite',
    enLabel: 'Elite TM (Fast / Charged)',
    enShortLabel: 'Elite TM',
    category: 'key',
    officialCoins: 1000,
    marketCoins: 500,
  },
  {
    id: 'storage_upgrade',
    label: 'Espacio Bolsa / Pokémon (+50)',
    shortLabel: 'Espacio +50',
    enLabel: 'Item / Pokémon Storage (+50)',
    enShortLabel: 'Storage +50',
    category: 'utility',
    officialCoins: 200,
    marketCoins: 160,
  },
  {
    id: 'star_piece',
    label: 'Trozo Estrella',
    shortLabel: 'Trozo Est.',
    enLabel: 'Star Piece',
    enShortLabel: 'Star Piece',
    category: 'utility',
    officialCoins: 80,
    marketCoins: 40,
  },
  {
    id: 'lucky_egg',
    label: 'Huevo Suerte',
    shortLabel: 'Huevo Suerte',
    enLabel: 'Lucky Egg',
    enShortLabel: 'Lucky Egg',
    category: 'utility',
    officialCoins: 62.5,
    marketCoins: 35,
  },
  {
    id: 'poffin',
    label: 'Pokocho',
    shortLabel: 'Pokocho',
    enLabel: 'Poffin',
    enShortLabel: 'Poffin',
    category: 'utility',
    officialCoins: 100,
    marketCoins: 45,
  },
  {
    id: 'rocket_radar',
    label: 'Radar Rocket',
    shortLabel: 'Radar Rocket',
    enLabel: 'Rocket Radar',
    enShortLabel: 'Rocket Radar',
    category: 'utility',
    officialCoins: 200,
    marketCoins: 90,
  },
  {
    id: 'incense',
    label: 'Incienso / Módulo Cebo',
    shortLabel: 'Incienso/Cebo',
    enLabel: 'Incense / Lure Module',
    enShortLabel: 'Incense/Lure',
    category: 'utility',
    officialCoins: 40,
    marketCoins: 20,
  },
  {
    id: 'filler_items',
    label: 'Relleno farmeable (Balls / Pociones / Revivir)',
    shortLabel: 'Relleno',
    enLabel: 'Farmable filler (Balls / Potions / Revives)',
    enShortLabel: 'Filler',
    category: 'filler',
    officialCoins: 20,
    marketCoins: 0,
    isFarmableFiller: true,
  },
];

export function getBoxItemLabel(item: BoxItemDefinition, lang: 'es' | 'en' | 'ja' = 'es'): string {
  if (lang === 'ja') return tr(item.label, item.enLabel, 'ja');
  return lang === 'en' ? item.enLabel : item.label;
}

export function getBoxItemShortLabel(
  item: BoxItemDefinition,
  lang: 'es' | 'en' | 'ja' = 'es'
): string {
  if (lang === 'ja') return tr(item.shortLabel, item.enShortLabel, 'ja');
  return lang === 'en' ? item.enShortLabel : item.shortLabel;
}
