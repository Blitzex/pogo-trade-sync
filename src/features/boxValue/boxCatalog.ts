/**
 * TradeSync PG — Shop Box Value Catalog (Official Store vs Historical Best Market Value).
 * Reference prices can be customized by the user directly in the UI.
 */

export interface BoxItemDefinition {
  id: string;
  label: string;
  shortLabel: string;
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
    category: 'key',
    officialCoins: 100,
    marketCoins: 54.5, // 99 passes for 5425 coins
  },
  {
    id: 'remote_pass',
    label: 'Pase de Incursión Remota',
    shortLabel: 'Pase Remoto',
    category: 'key',
    officialCoins: 175, // 3-pack 525 / 3
    marketCoins: 155,
  },
  {
    id: 'super_incubator',
    label: 'Superincubadora',
    shortLabel: 'Superinc.',
    category: 'key',
    officialCoins: 200,
    marketCoins: 70, // 7000 coins 50+50 box
  },
  {
    id: 'incubator',
    label: 'Incubadora',
    shortLabel: 'Incubadora',
    category: 'key',
    officialCoins: 150,
    marketCoins: 65,
  },
  {
    id: 'max_particles',
    label: 'Pack Partículas Max (800)',
    shortLabel: 'Part. Max',
    category: 'key',
    officialCoins: 150,
    marketCoins: 100,
  },
  {
    id: 'elite_tm',
    label: 'MT Élite (Rápida / Cargada)',
    shortLabel: 'MT Élite',
    category: 'key',
    officialCoins: 1000,
    marketCoins: 500,
  },
  {
    id: 'storage_upgrade',
    label: 'Espacio Bolsa / Pokémon (+50)',
    shortLabel: 'Espacio +50',
    category: 'utility',
    officialCoins: 200,
    marketCoins: 160,
  },
  {
    id: 'star_piece',
    label: 'Trozo Estrella',
    shortLabel: 'Trozo Est.',
    category: 'utility',
    officialCoins: 80,
    marketCoins: 40,
  },
  {
    id: 'lucky_egg',
    label: 'Huevo Suerte',
    shortLabel: 'Huevo Suerte',
    category: 'utility',
    officialCoins: 62.5,
    marketCoins: 35,
  },
  {
    id: 'poffin',
    label: 'Pokocho',
    shortLabel: 'Pokocho',
    category: 'utility',
    officialCoins: 100,
    marketCoins: 45,
  },
  {
    id: 'rocket_radar',
    label: 'Radar Rocket',
    shortLabel: 'Radar Rocket',
    category: 'utility',
    officialCoins: 200,
    marketCoins: 90,
  },
  {
    id: 'incense',
    label: 'Incienso / Módulo Cebo',
    shortLabel: 'Incienso/Cebo',
    category: 'utility',
    officialCoins: 40,
    marketCoins: 20,
  },
  {
    id: 'filler_items',
    label: 'Relleno farmeable (Balls / Pociones / Revivir)',
    shortLabel: 'Relleno',
    category: 'filler',
    officialCoins: 20,
    marketCoins: 0,
    isFarmableFiller: true,
  },
];
