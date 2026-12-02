export interface VivillonPattern {
  id: string;
  name: string;
  defaultTag: string;
  aliases: string[];
  regionHint: string;
  colors: [string, string];
  isEvent?: boolean;
}

/**
 * Official Spanish (España) names and regions for all 20 Vivillon patterns.
 */
export const VIVILLON_PATTERNS: VivillonPattern[] = [
  {
    id: 'icy-snow',
    name: 'Polar',
    defaultTag: 'Polar',
    aliases: ['polar', 'icysnow', 'nieve', 'helado'],
    regionHint: 'Canadá, Rusia, Finlandia y Noruega',
    colors: ['#f1f5f9', '#94a3b8'],
  },
  {
    id: 'polar',
    name: 'Taiga',
    defaultTag: 'Taiga',
    aliases: ['taiga'],
    regionHint: 'Canadá, Noruega, Suecia, EE. UU. (Alaska/NE) y Chile (Magallanes)',
    colors: ['#1d4ed8', '#0f172a'],
  },
  {
    id: 'tundra',
    name: 'Tundra',
    defaultTag: 'Tundra',
    aliases: ['tundra'],
    regionHint: 'Noruega, Islandia, Groenlandia y Japón (Hokaido)',
    colors: ['#38bdf8', '#e0f2fe'],
  },
  {
    id: 'continental',
    name: 'Continental',
    defaultTag: 'Continental',
    aliases: ['continental'],
    regionHint: 'Bélgica, Francia, Alemania, Corea del Sur, Polonia, Rusia, Argentina...',
    colors: ['#eab308', '#78350f'],
  },
  {
    id: 'garden',
    name: 'Vergel',
    defaultTag: 'Vergel',
    aliases: ['vergel', 'jardin', 'jardín', 'garden'],
    regionHint: 'República Checa, Irlanda, Nueva Zelanda, Polonia y Reino Unido',
    colors: ['#22c55e', '#14532d'],
  },
  {
    id: 'elegant',
    name: 'Oriental',
    defaultTag: 'Oriental',
    aliases: ['oriental', 'elegante', 'elegant'],
    regionHint: 'Japón (excepto Hokaido)',
    colors: ['#a855f7', '#581c87'],
  },
  {
    id: 'meadow',
    name: 'Floral',
    defaultTag: 'Floral',
    aliases: ['floral', 'meadow'],
    regionHint: 'España (Cataluña), Francia, Italia, Alemania, Austria, Reino Unido...',
    colors: ['#ec4899', '#9d174d'],
  },
  {
    id: 'modern',
    name: 'Moderno',
    defaultTag: 'Moderno',
    aliases: ['moderno', 'modern'],
    regionHint: 'Canadá y Estados Unidos',
    colors: ['#ef4444', '#1d4ed8'],
  },
  {
    id: 'marine',
    name: 'Marino',
    defaultTag: 'Marino',
    aliases: ['marino', 'marine'],
    regionHint: 'España (excepto Canarias y Cataluña), Portugal, Italia, Grecia, Chile...',
    colors: ['#3b82f6', '#1e3a8a'],
  },
  {
    id: 'archipelago',
    name: 'Isleño',
    defaultTag: 'Isleno',
    aliases: ['isleno', 'isleño', 'archipielago', 'archipiélago', 'archipelago'],
    regionHint: 'Jamaica, Puerto Rico, Santa Lucía, Santo Domingo y Venezuela',
    colors: ['#f59e0b', '#92400e'],
  },
  {
    id: 'high-plains',
    name: 'Estepa',
    defaultTag: 'Estepa',
    aliases: ['estepa', 'highplains'],
    regionHint: 'Canadá, México (Territorio del Norte) y Estados Unidos',
    colors: ['#ea580c', '#7c2d12'],
  },
  {
    id: 'sandstorm',
    name: 'Desierto',
    defaultTag: 'Desierto',
    aliases: ['desierto', 'sandstorm'],
    regionHint: 'Somalia y Emiratos Árabes Unidos',
    colors: ['#fbbf24', '#b45309'],
  },
  {
    id: 'river',
    name: 'Oasis',
    defaultTag: 'Oasis',
    aliases: ['oasis', 'rio', 'río', 'river'],
    regionHint: 'España (Canarias) y Australia',
    colors: ['#d97706', '#0ea5e9'],
  },
  {
    id: 'monsoon',
    name: 'Monzón',
    defaultTag: 'Monzon',
    aliases: ['monzon', 'monzón', 'monsoon'],
    regionHint: 'India, Hong Kong y Taiwán',
    colors: ['#64748b', '#0f172a'],
  },
  {
    id: 'savanna',
    name: 'Pantano',
    defaultTag: 'Pantano',
    aliases: ['pantano', 'sabana', 'savanna'],
    regionHint: 'Argentina, Uruguay, Bolivia, Brasil, Paraguay y Perú',
    colors: ['#0284c7', '#facc15'],
  },
  {
    id: 'sun',
    name: 'Solar',
    defaultTag: 'Solar',
    aliases: ['solar', 'sol', 'sun'],
    regionHint: 'Costa Rica, México (Centro y Sur), Guatemala y Australia (Norte)',
    colors: ['#f97316', '#facc15'],
  },
  {
    id: 'ocean',
    name: 'Océano',
    defaultTag: 'Oceano',
    aliases: ['oceano', 'océano', 'ocean'],
    regionHint: 'Estados Unidos (Hawái) e Isla Reunión',
    colors: ['#06b6d4', '#f97316'],
  },
  {
    id: 'jungle',
    name: 'Jungla',
    defaultTag: 'Jungla',
    aliases: ['jungla', 'jungle'],
    regionHint: 'Singapur, R. Dominicana, Colombia, Panamá, Ecuador, Perú, Malasia...',
    colors: ['#16a34a', '#1e293b'],
  },
  {
    id: 'fancy',
    name: 'Fantasía',
    defaultTag: 'Fantasia',
    aliases: ['fantasia', 'fantasía', 'fancy'],
    regionHint: 'Evento / Paldea',
    colors: ['#4ade80', '#ec4899'],
    isEvent: true,
  },
  {
    id: 'pokeball',
    name: 'Poké Ball',
    defaultTag: 'PokeBall',
    aliases: ['pokeball', 'pokéball', 'poké ball', 'poke ball'],
    regionHint: 'Disponible únicamente mediante evento',
    colors: ['#dc2626', '#f8fafc'],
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

export function findVivillonByTag(tag: string): VivillonPattern | undefined {
  const norm = normalizeToken(tag);
  return VIVILLON_PATTERNS.find(
    (p) =>
      normalizeToken(p.defaultTag) === norm ||
      normalizeToken(p.name) === norm ||
      p.aliases.some((a) => normalizeToken(a) === norm)
  );
}
