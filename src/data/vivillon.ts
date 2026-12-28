import type { AppLanguage } from '../types/appTypes';
import { getAppLanguage } from '../i18n/es';
import { translateRegionalLocationText } from '../i18n/dynamicTranslator';
import { getV4VivillonSpriteUrl, isV4SpritesEnabled } from '../services/v4SpritesFlagService';

export interface VivillonPattern {
  id: string;
  name: string;
  enName?: string;
  defaultTag: string;
  enTag?: string;
  aliases: string[];
  regionHint: string;
  colors: [string, string];
  iconSlug: string;
  isEvent?: boolean;
}

const VIVILLON_POGO_BASE =
  'https://raw.githubusercontent.com/PokeMiners/pogo_assets/master/Images/Pokemon%20-%20256x256/Addressable%20Assets/';

/** Returns the official Pokémon GO 256x256 sprite URL for any of the 20 Vivillon patterns (normal or shiny). */
export function getVivillonSpriteUrl(pattern: VivillonPattern, shiny = false): string {
  if (isV4SpritesEnabled()) {
    return getV4VivillonSpriteUrl(pattern.id, shiny);
  }
  const file = `pm666.f${pattern.iconSlug}${shiny ? '.s' : ''}.icon.png`;
  return `${VIVILLON_POGO_BASE}${encodeURIComponent(file)}`;
}

/**
 * Official Spanish (España) names and regions for all 20 Vivillon patterns.
 */
export const VIVILLON_PATTERNS: VivillonPattern[] = [
  {
    id: 'icy-snow',
    name: 'Polar',
    enName: 'Icy Snow',
    defaultTag: 'Polar',
    enTag: 'Icy Snow',
    aliases: ['polar', 'icysnow', 'icy snow', 'nieve', 'helado'],
    regionHint: 'Canadá, Rusia, Finlandia y Noruega',
    colors: ['#f1f5f9', '#94a3b8'],
    iconSlug: 'ICY_SNOW',
  },
  {
    id: 'polar',
    name: 'Taiga',
    enName: 'Polar',
    defaultTag: 'Taiga',
    enTag: 'Polar',
    aliases: ['taiga'],
    regionHint: 'Canadá, Noruega, Suecia, EE. UU. (Alaska/NE) y Chile (Magallanes)',
    colors: ['#1d4ed8', '#0f172a'],
    iconSlug: 'POLAR',
  },
  {
    id: 'tundra',
    name: 'Tundra',
    defaultTag: 'Tundra',
    aliases: ['tundra'],
    regionHint: 'Noruega, Islandia, Groenlandia y Japón (Hokaido)',
    colors: ['#38bdf8', '#e0f2fe'],
    iconSlug: 'TUNDRA',
  },
  {
    id: 'continental',
    name: 'Continental',
    defaultTag: 'Continental',
    aliases: ['continental'],
    regionHint: 'Bélgica, Francia, Alemania, Corea del Sur, Polonia, Rusia, Argentina...',
    colors: ['#eab308', '#78350f'],
    iconSlug: 'CONTINENTAL',
  },
  {
    id: 'garden',
    name: 'Vergel',
    defaultTag: 'Vergel',
    aliases: ['vergel', 'jardin', 'jardín', 'garden'],
    regionHint: 'República Checa, Irlanda, Nueva Zelanda, Polonia y Reino Unido',
    colors: ['#22c55e', '#14532d'],
    iconSlug: 'GARDEN',
  },
  {
    id: 'elegant',
    name: 'Oriental',
    defaultTag: 'Oriental',
    aliases: ['oriental', 'elegante', 'elegant'],
    regionHint: 'Japón (excepto Hokaido)',
    colors: ['#a855f7', '#581c87'],
    iconSlug: 'ELEGANT',
  },
  {
    id: 'meadow',
    name: 'Floral',
    defaultTag: 'Floral',
    aliases: ['floral', 'meadow'],
    regionHint: 'España (Cataluña), Francia, Italia, Alemania, Austria, Reino Unido...',
    colors: ['#ec4899', '#9d174d'],
    iconSlug: 'MEADOW',
  },
  {
    id: 'modern',
    name: 'Moderno',
    defaultTag: 'Moderno',
    aliases: ['moderno', 'modern'],
    regionHint: 'Canadá y Estados Unidos',
    colors: ['#ef4444', '#1d4ed8'],
    iconSlug: 'MODERN',
  },
  {
    id: 'marine',
    name: 'Marino',
    defaultTag: 'Marino',
    aliases: ['marino', 'marine'],
    regionHint: 'España (excepto Canarias y Cataluña), Portugal, Italia, Grecia, Chile...',
    colors: ['#3b82f6', '#1e3a8a'],
    iconSlug: 'MARINE',
  },
  {
    id: 'archipelago',
    name: 'Isleño',
    defaultTag: 'Isleno',
    aliases: ['isleno', 'isleño', 'archipielago', 'archipiélago', 'archipelago'],
    regionHint: 'Jamaica, Puerto Rico, Santa Lucía, Santo Domingo y Venezuela',
    colors: ['#f59e0b', '#92400e'],
    iconSlug: 'ARCHIPELAGO',
  },
  {
    id: 'high-plains',
    name: 'Estepa',
    defaultTag: 'Estepa',
    aliases: ['estepa', 'highplains'],
    regionHint: 'Canadá, México (Territorio del Norte) y Estados Unidos',
    colors: ['#ea580c', '#7c2d12'],
    iconSlug: 'HIGH_PLAINS',
  },
  {
    id: 'sandstorm',
    name: 'Desierto',
    defaultTag: 'Desierto',
    aliases: ['desierto', 'sandstorm'],
    regionHint: 'Somalia y Emiratos Árabes Unidos',
    colors: ['#fbbf24', '#b45309'],
    iconSlug: 'SANDSTORM',
  },
  {
    id: 'river',
    name: 'Oasis',
    defaultTag: 'Oasis',
    aliases: ['oasis', 'rio', 'río', 'river'],
    regionHint: 'España (Canarias) y Australia',
    colors: ['#d97706', '#0ea5e9'],
    iconSlug: 'RIVER',
  },
  {
    id: 'monsoon',
    name: 'Monzón',
    defaultTag: 'Monzon',
    aliases: ['monzon', 'monzón', 'monsoon'],
    regionHint: 'India, Hong Kong y Taiwán',
    colors: ['#64748b', '#0f172a'],
    iconSlug: 'MONSOON',
  },
  {
    id: 'savanna',
    name: 'Pantano',
    defaultTag: 'Pantano',
    aliases: ['pantano', 'sabana', 'savanna'],
    regionHint: 'Argentina, Uruguay, Bolivia, Brasil, Paraguay y Perú',
    colors: ['#0284c7', '#facc15'],
    iconSlug: 'SAVANNA',
  },
  {
    id: 'sun',
    name: 'Solar',
    defaultTag: 'Solar',
    aliases: ['solar', 'sol', 'sun'],
    regionHint: 'Costa Rica, México (Centro y Sur), Guatemala y Australia (Norte)',
    colors: ['#f97316', '#facc15'],
    iconSlug: 'SUN',
  },
  {
    id: 'ocean',
    name: 'Océano',
    defaultTag: 'Oceano',
    aliases: ['oceano', 'océano', 'ocean'],
    regionHint: 'Estados Unidos (Hawái) e Isla Reunión',
    colors: ['#06b6d4', '#f97316'],
    iconSlug: 'OCEAN',
  },
  {
    id: 'jungle',
    name: 'Jungla',
    defaultTag: 'Jungla',
    aliases: ['jungla', 'jungle'],
    regionHint: 'Singapur, R. Dominicana, Colombia, Panamá, Ecuador, Perú, Malasia...',
    colors: ['#16a34a', '#1e293b'],
    iconSlug: 'JUNGLE',
  },
  {
    id: 'fancy',
    name: 'Fantasía',
    defaultTag: 'Fantasia',
    aliases: ['fantasia', 'fantasía', 'fancy'],
    regionHint: 'Evento / Paldea',
    colors: ['#4ade80', '#ec4899'],
    iconSlug: 'FANCY',
    isEvent: true,
  },
  {
    id: 'pokeball',
    name: 'Poké Ball',
    defaultTag: 'PokeBall',
    aliases: ['pokeball', 'pokéball', 'poké ball', 'poke ball'],
    regionHint: 'Disponible únicamente mediante evento',
    colors: ['#dc2626', '#f8fafc'],
    iconSlug: 'POKEBALL',
    isEvent: true,
  },
];

export function normalizeToken(raw: string): string {
  return raw
    .trim()
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
}

export function getVivillonEnglishTag(patternId: string): string | undefined {
  const map: Record<string, string> = {
    'icy-snow': 'Icy Snow',
    polar: 'Polar',
    tundra: 'Tundra',
    continental: 'Continental',
    garden: 'Garden',
    elegant: 'Elegant',
    meadow: 'Meadow',
    modern: 'Modern',
    marine: 'Marine',
    archipelago: 'Archipelago',
    'high-plains': 'High Plains',
    sandstorm: 'Sandstorm',
    river: 'River',
    monsoon: 'Monsoon',
    savanna: 'Savanna',
    sun: 'Sun',
    ocean: 'Ocean',
    jungle: 'Jungle',
    fancy: 'Fancy',
    pokeball: 'Poké Ball',
  };
  return map[patternId];
}

export function getVivillonJapaneseTag(patternId: string): string | undefined {
  const map: Record<string, string> = {
    'icy-snow': 'ひょうせつ',
    polar: 'ゆきぐに',
    tundra: 'せつげん',
    continental: 'たいりく',
    garden: 'ていえん',
    elegant: 'みやび',
    meadow: 'はなぞの',
    modern: 'モダン',
    marine: 'マリン',
    archipelago: 'ぐんとう',
    'high-plains': 'こうや',
    sandstorm: 'さじん',
    river: 'たいが',
    monsoon: 'スコール',
    savanna: 'サバンナ',
    sun: 'たいよう',
    ocean: 'オーシャン',
    jungle: 'ジャングル',
    fancy: 'ファンシー',
    pokeball: 'ボール',
  };
  return map[patternId];
}

const VIVILLON_JA_REGION_HINTS: Record<string, string> = {
  'icy-snow': 'カナダ北部・フィンランド・ノルウェー・グリーンランド',
  polar: 'カナダ南部・スウェーデン・米国北東部・パタゴニア',
  tundra: '日本（北海道・青森）・アイスランド・ノルウェー',
  continental: 'ドイツ・ポーランド・韓国・アルゼンチンなど',
  garden: 'イギリス・アイルランド・ニュージーランド',
  elegant: '日本（北海道・青森・沖縄を除く）',
  meadow: 'フランス・スイス・オーストリア・ドイツ南部',
  modern: 'アメリカ中東部・南部',
  marine: 'スペイン・ポルトガル・イタリア・ギリシャ・チリ',
  archipelago: 'カリブ海・フロリダ南部・南アフリカ（ケープ）',
  'high-plains': 'アメリカ西部・メキシコ北部',
  sandstorm: '中東・アラビア半島',
  river: 'オーストラリア・エジプト・モロッコ・ナミビア',
  monsoon: '沖縄・台湾・香港・東南アジア・インド',
  savanna: 'ブラジル・ペルー・ボリビア・パラグアイ',
  sun: 'メキシコ中南部・中米・オーストラリア北部・マダガスカル',
  ocean: 'ハワイ・太平洋の島々・レユニオン島',
  jungle: 'シンガポール・インドネシア・コロンビア・アマゾン',
  fancy: 'イベント限定 / パルデア',
  pokeball: 'イベント限定',
};

/**
 * Returns the Vivillon search tag adapted to the copying player's game language ('es', 'en', or 'ja'),
 * so copying a friend's list across different languages always produces a tag that works in YOUR game.
 */
export function getVivillonLocalizedName(
  pattern: VivillonPattern,
  lang?: AppLanguage
): string {
  const effective = lang ?? getAppLanguage();
  if (effective === 'ja') {
    return getVivillonJapaneseTag(pattern.id) ?? pattern.name;
  }
  if (effective === 'en') {
    return pattern.enName ?? getVivillonEnglishTag(pattern.id) ?? pattern.name;
  }
  return pattern.name;
}

export function getVivillonLocalizedRegionHint(
  pattern: VivillonPattern,
  lang?: AppLanguage
): string {
  const effective = lang ?? getAppLanguage();
  if (effective === 'ja') {
    return VIVILLON_JA_REGION_HINTS[pattern.id] ?? pattern.regionHint;
  }
  if (effective !== 'en') return pattern.regionHint;
  if (pattern.id === 'fancy') return 'Event / Paldea';
  if (pattern.id === 'pokeball') return 'Event exclusive only';
  return translateRegionalLocationText(pattern.regionHint, 'en');
}

export function getVivillonLocalizedTag(
  patternId: string,
  storedTag: string,
  lang: AppLanguage
): string {
  if (lang === 'ja') {
    return getVivillonJapaneseTag(patternId) ?? storedTag;
  }
  const enTag = getVivillonEnglishTag(patternId);
  if (lang === 'en') {
    return enTag ?? storedTag;
  }
  const pat = VIVILLON_PATTERNS.find((p) => p.id === patternId);
  if (!pat) return storedTag;
  const normStored = normalizeToken(storedTag);
  const isSpanishAlready =
    normStored === normalizeToken(pat.defaultTag) || normStored === normalizeToken(pat.name);
  if (isSpanishAlready) return storedTag;
  return pat.defaultTag;
}

export function findVivillonByTag(tag: string): VivillonPattern | undefined {
  const norm = normalizeToken(tag);
  return VIVILLON_PATTERNS.find(
    (p) =>
      normalizeToken(p.defaultTag) === norm ||
      normalizeToken(p.name) === norm ||
      (p.enName && normalizeToken(p.enName) === norm) ||
      (p.enTag && normalizeToken(p.enTag) === norm) ||
      normalizeToken(getVivillonEnglishTag(p.id) ?? '') === norm ||
      normalizeToken(getVivillonJapaneseTag(p.id) ?? '') === norm ||
      p.aliases.some((a) => normalizeToken(a) === norm)
  );
}
