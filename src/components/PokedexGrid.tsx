import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  Search,
  Plus,
  X,
  CheckCircle2,
  Circle,
  GitBranch,
  Trash2,
  ClipboardPaste,
  ChevronDown,
  ChevronUp,
  Crown,
  ArrowUpDown,
  Layers,
  Globe,
  MapPin,
} from 'lucide-react';
import {
  EVOLUTION_CHAINS,
  POKEDEX,
  POKEDEX_BY_ID,
  REGIONS,
  formatDexNumber,
  getLocalizedRegionName,
  getLocalizedSpeciesName,
  getPokemonSpriteUrl,
  type PokemonSpecies,
  type RegionName,
} from '../data/pokedex';
import type {
  DexFilterEntry,
  FilterCategory,
  FilterConfig,
  NamedFilterEntry,
} from '../engine/pogoFilterEngine';
import {
  getVivillonLocalizedName,
  getVivillonSpriteUrl,
  normalizeToken,
} from '../data/vivillon';
import {
  getGeographicRegionalCount,
  getSpeciesLocationHint,
  getSpeciesRegionalBreakdown,
  isGeographicRegionalSpecies,
} from '../data/regionalLocations';
import {
  getRegionalSpawnsForLocation,
  getVivillonPatternForLocation,
  type LocalRegionalSpawn,
} from '../engine/regionalSpawnEngine';
import type { AppLanguage, PrivateGeoLocation } from '../types/appTypes';
import {
  POKEMON_FORM_GROUPS,
  classifyDexEntryRegionalStatus,
  getSpeciesFormTagSpriteUrl,
  getSpeciesSpriteForNotes,
  isNoteForRegion,
  type DexRegionalClassification,
} from '../data/pokemonForms';
import {
  getSpeciesUnavailableReason,
  getUnavailableBadgeLabel,
} from '../data/availabilityCatalog';
import { subscribeDataCatalogUpdates } from '../services/dataCatalogService';
import { useI18n } from '../i18n/useI18n';
import { translateRegionalLocationText } from '../i18n/dynamicTranslator';

export interface RegionVisualTheme {
  /** Vivid gradient for progress bar, indicator dot, and 2px card top accent */
  barGradient: string;
  /** Subtle low-opacity tinted surface wash for headers and entry top strips */
  stripGradient: string;
  /** Subtle card wash for accordion background */
  accordionWash: string;
  /** Tinted border for active/wanted cards */
  borderColor: string;
  /** Clean tinted pill surface + text for missing/note chips */
  pillBg: string;
  pillText: string;
}

export const REGION_VISUAL_THEMES: Readonly<Record<RegionName, RegionVisualTheme>> = {
  // Gen 1: Rojo / Amarillo / Azul
  Kanto: {
    barGradient: 'linear-gradient(90deg, #ef4444 0%, #facc15 50%, #3b82f6 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(239,68,68,0.34) 0%, rgba(250,204,21,0.28) 50%, rgba(59,130,246,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(239,68,68,0.16) 0%, rgba(250,204,21,0.10) 50%, rgba(59,130,246,0.16) 100%)',
    borderColor: 'rgba(239, 68, 68, 0.52)',
    pillBg: 'rgba(239, 68, 68, 0.22)',
    pillText: '#f87171',
  },
  // Gen 2: Oro / Plata / Cristal
  Johto: {
    barGradient: 'linear-gradient(90deg, #eab308 0%, #cbd5e1 50%, #38bdf8 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(234,179,8,0.34) 0%, rgba(203,213,225,0.28) 50%, rgba(56,189,248,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(234,179,8,0.16) 0%, rgba(203,213,225,0.10) 50%, rgba(56,189,248,0.16) 100%)',
    borderColor: 'rgba(234, 179, 8, 0.54)',
    pillBg: 'rgba(234, 179, 8, 0.22)',
    pillText: '#facc15',
  },
  // Gen 3: Rubí / Esmeralda / Zafiro
  Hoenn: {
    barGradient: 'linear-gradient(90deg, #f43f5e 0%, #10b981 50%, #0ea5e9 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(244,63,94,0.34) 0%, rgba(16,185,129,0.30) 50%, rgba(14,165,233,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(244,63,94,0.16) 0%, rgba(16,185,129,0.12) 50%, rgba(14,165,233,0.16) 100%)',
    borderColor: 'rgba(16, 185, 129, 0.54)',
    pillBg: 'rgba(16, 185, 129, 0.22)',
    pillText: '#34d399',
  },
  // Gen 4: Diamante / Platino / Perla
  Sinnoh: {
    barGradient: 'linear-gradient(90deg, #38bdf8 0%, #cbd5e1 50%, #f472b6 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(56,189,248,0.34) 0%, rgba(203,213,225,0.28) 50%, rgba(244,114,182,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(56,189,248,0.16) 0%, rgba(203,213,225,0.10) 50%, rgba(244,114,182,0.16) 100%)',
    borderColor: 'rgba(56, 189, 248, 0.54)',
    pillBg: 'rgba(56, 189, 248, 0.22)',
    pillText: '#38bdf8',
  },
  // Gen 5: Blanco / Gris / Negro
  Teselia: {
    barGradient: 'linear-gradient(90deg, #f8fafc 0%, #94a3b8 55%, #3f3f46 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(248,250,252,0.30) 0%, rgba(148,163,184,0.24) 55%, rgba(24,24,27,0.44) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(248,250,252,0.15) 0%, rgba(148,163,184,0.10) 55%, rgba(9,9,11,0.26) 100%)',
    borderColor: 'rgba(148, 163, 184, 0.56)',
    pillBg: 'rgba(148, 163, 184, 0.22)',
    pillText: '#cbd5e1',
  },
  // Gen 6: X / Z-A / Y
  Kalos: {
    barGradient: 'linear-gradient(90deg, #3b82f6 0%, #10b981 50%, #ef4444 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(59,130,246,0.34) 0%, rgba(16,185,129,0.28) 50%, rgba(239,68,68,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(59,130,246,0.16) 0%, rgba(16,185,129,0.10) 50%, rgba(239,68,68,0.16) 100%)',
    borderColor: 'rgba(96, 165, 250, 0.54)',
    pillBg: 'rgba(59, 130, 246, 0.22)',
    pillText: '#60a5fa',
  },
  // Gen 7: Sol / Ultrasol-Ultraluna (Prisma) / Luna
  Alola: {
    barGradient: 'linear-gradient(90deg, #f97316 0%, #facc15 50%, #6366f1 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(249,115,22,0.34) 0%, rgba(250,204,21,0.28) 50%, rgba(99,102,241,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(249,115,22,0.16) 0%, rgba(250,204,21,0.10) 50%, rgba(99,102,241,0.16) 100%)',
    borderColor: 'rgba(249, 115, 22, 0.54)',
    pillBg: 'rgba(249, 115, 22, 0.22)',
    pillText: '#fb923c',
  },
  // Dex GO / Desconocida (Meltan y Melmetal)
  Desconocida: {
    barGradient: 'linear-gradient(90deg, #38bdf8 0%, #facc15 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(56,189,248,0.34) 0%, rgba(250,204,21,0.30) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(56,189,248,0.16) 0%, rgba(250,204,21,0.14) 100%)',
    borderColor: 'rgba(56, 189, 248, 0.56)',
    pillBg: 'rgba(56, 189, 248, 0.22)',
    pillText: '#38bdf8',
  },
  // Gen 8: Espada / Escudo
  Galar: {
    barGradient: 'linear-gradient(90deg, #06b6d4 0%, #ec4899 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(6,182,212,0.34) 0%, rgba(236,72,153,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(6,182,212,0.16) 0%, rgba(236,72,153,0.16) 100%)',
    borderColor: 'rgba(6, 182, 212, 0.54)',
    pillBg: 'rgba(6, 182, 212, 0.22)',
    pillText: '#22d3ee',
  },
  // Hisui: Leyendas Arceus (Jade / Dorado antiguo / Índigo astral)
  Hisui: {
    barGradient: 'linear-gradient(90deg, #2dd4bf 0%, #fbbf24 50%, #818cf8 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(45,212,191,0.34) 0%, rgba(251,191,36,0.28) 50%, rgba(129,140,248,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(45,212,191,0.16) 0%, rgba(251,191,36,0.10) 50%, rgba(129,140,248,0.16) 100%)',
    borderColor: 'rgba(45, 212, 191, 0.54)',
    pillBg: 'rgba(45, 212, 191, 0.22)',
    pillText: '#2dd4bf',
  },
  // Gen 9: Escarlata / Púrpura
  Paldea: {
    barGradient: 'linear-gradient(90deg, #ef4444 0%, #a855f7 100%)',
    stripGradient: 'linear-gradient(90deg, rgba(239,68,68,0.34) 0%, rgba(168,85,247,0.34) 100%)',
    accordionWash: 'linear-gradient(135deg, rgba(239,68,68,0.16) 0%, rgba(168,85,247,0.16) 100%)',
    borderColor: 'rgba(168, 85, 247, 0.54)',
    pillBg: 'rgba(168, 85, 247, 0.22)',
    pillText: '#c084fc',
  },
};

export interface GenerationDef {
  id: string;
  gen: number;
  title: string;
  primaryRegion: RegionName;
  regions: readonly RegionName[];
  rangeLabel: string;
}

export const GENERATIONS: readonly GenerationDef[] = [
  { id: 'kanto', gen: 1, title: 'Gen 1 · Kanto', primaryRegion: 'Kanto', regions: ['Kanto'], rangeLabel: '#001–#151' },
  { id: 'johto', gen: 2, title: 'Gen 2 · Johto', primaryRegion: 'Johto', regions: ['Johto'], rangeLabel: '#152–#251' },
  { id: 'hoenn', gen: 3, title: 'Gen 3 · Hoenn', primaryRegion: 'Hoenn', regions: ['Hoenn'], rangeLabel: '#252–#386' },
  { id: 'sinnoh', gen: 4, title: 'Gen 4 · Sinnoh', primaryRegion: 'Sinnoh', regions: ['Sinnoh'], rangeLabel: '#387–#493' },
  { id: 'teselia', gen: 5, title: 'Gen 5 · Teselia', primaryRegion: 'Teselia', regions: ['Teselia'], rangeLabel: '#494–#649' },
  { id: 'kalos', gen: 6, title: 'Gen 6 · Kalos', primaryRegion: 'Kalos', regions: ['Kalos'], rangeLabel: '#650–#721' },
  { id: 'alola', gen: 7, title: 'Gen 7 · Alola', primaryRegion: 'Alola', regions: ['Alola'], rangeLabel: '#722–#807' },
  { id: 'desconocida', gen: 7.5, title: 'Dex GO · Meltan', primaryRegion: 'Desconocida', regions: ['Desconocida'], rangeLabel: '#808–#809' },
  { id: 'galar', gen: 8, title: 'Gen 8 · Galar', primaryRegion: 'Galar', regions: ['Galar'], rangeLabel: '#810–#898' },
  { id: 'hisui', gen: 8.5, title: 'Hisui', primaryRegion: 'Hisui', regions: ['Hisui'], rangeLabel: '#899–#905' },
  { id: 'paldea', gen: 9, title: 'Gen 9 · Paldea', primaryRegion: 'Paldea', regions: ['Paldea'], rangeLabel: '#906–#1025' },
];

const FORM_SUGGESTIONS_BY_DEX: ReadonlyMap<number, string[]> = (() => {
  const map = new Map<number, string[]>();
  for (const g of POKEMON_FORM_GROUPS) {
    const tags: string[] = [];
    for (const v of g.variants) {
      const slug = v.regionTag
        ? v.regionTag
        : v.id.replace(/^f-\d+-/, '');
      if (slug && !tags.includes(slug)) {
        tags.push(slug);
      }
    }
    if (tags.length > 0) {
      map.set(g.dexId, tags);
    }
  }
  return map;
})();

// Pokémon with notable visual gender differences or gender-gated evolutions in Pokémon GO
const NOTABLE_GENDER_DEX_IDS = new Set<number>([
  25,  // Pikachu (cola)
  133, // Eevee (cola)
  202, // Wobbuffet
  281, // Kirlia (macho -> Gallade)
  361, // Snorunt (hembra -> Froslass)
  412, // Burmy (macho -> Mothim, hembra -> Wormadam)
  415, // Combee (hembra -> Vespiquen)
  449, // Hippopotas (color distinto)
  450, // Hippowdon (color distinto)
  521, // Unfezant (máscara macho/hembra)
  592, // Frillish (azul/rosa)
  593, // Jellicent (azul/rosa)
  667, // Litleo (evolución Pyroar)
  668, // Pyroar (melena)
  677, // Espurr (evolución Meowstic)
  678, // Meowstic (azul/blanco)
  757, // Salandit (hembra -> Salazzle)
  876, // Indeedee (macho/hembra)
  902, // Basculegion (rojo/blanco)
  915, // Lechonk (evolución Oinkologne)
  916, // Oinkologne (macho/hembra)
]);

export function getFormTagSuggestionsForSpecies(species: PokemonSpecies): string[] {
  // Alcremie (#869) has 63 cream×sweet combinations; surface concise cream & sweet tags in Pokédex notes
  if (species.id === 869) {
    return [
      'vainilla',
      'rosa',
      'te',
      'menta',
      'limon',
      'salada',
      'mezcla-rosa',
      'mezcla-caramelo',
      'tres-sabores',
      'fresa',
      'baya',
      'corazon',
      'estrella',
      'trebol',
      'flor',
      'lazo',
    ];
  }
  const merged: string[] = [];
  const seenNorm = new Set<string>();
  const addUnique = (tag: string) => {
    const norm = normalizeToken(tag);
    if (!norm || seenNorm.has(norm)) return;
    seenNorm.add(norm);
    merged.push(tag);
  };
  if (species.formSuggestions) {
    for (const s of species.formSuggestions) addUnique(s);
  }
  const fromCatalog = FORM_SUGGESTIONS_BY_DEX.get(species.id);
  if (fromCatalog) {
    for (const s of fromCatalog) addUnique(s);
  }
  if (NOTABLE_GENDER_DEX_IDS.has(species.id)) {
    addUnique('macho');
    addUnique('hembra');
  }
  return merged;
}

interface PokedexGridProps {
  config: FilterConfig;
  category: FilterCategory;
  readOnly: boolean;
  onChange: (next: FilterConfig, changeSummary: string) => void;
  onRequestImportCode?: () => void;
  privateGeoLocation?: PrivateGeoLocation;
  onOpenProfile?: () => void;
  focusLocalRegionalsNonce?: number;
}

type HomeDexTab = 'generaciones' | 'nacional' | 'otros';
type StatusFilter = 'all' | 'wanted' | 'noted' | 'obtained' | 'geoRegional';
type SortMode = 'dex' | 'name';

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

function localizeRegionName(r: RegionName | 'Todas', langOrIsEn: AppLanguage | boolean): string {
  const lang: AppLanguage =
    typeof langOrIsEn === 'boolean' ? (langOrIsEn ? 'en' : 'es') : langOrIsEn;
  if (r === 'Todas') return lang === 'ja' ? 'すべて' : lang === 'en' ? 'All' : 'Todas';
  return getLocalizedRegionName(r, lang);
}

const NOTE_TAG_EN_MAP: Readonly<Record<string, string>> = {
  teselia: 'unova',
  macho: 'male',
  hembra: 'female',
  combate: 'combat',
  ardiente: 'blaze',
  acuatica: 'aqua',
  sol: 'sunny',
  lluvia: 'rainy',
  hielo: 'snowy',
  ataque: 'attack',
  defensa: 'defense',
  velocidad: 'speed',
  planta: 'plant',
  arena: 'sandy',
  basura: 'trash',
  encapuchado: 'overcast',
  soleado: 'sunshine',
  oeste: 'west',
  este: 'east',
  calor: 'heat',
  lavado: 'wash',
  frio: 'frost',
  ventilador: 'fan',
  corte: 'mow',
  roja: 'red',
  rojo: 'red',
  azul: 'blue',
  blanca: 'white',
  blanco: 'white',
  amarilla: 'yellow',
  amarillo: 'yellow',
  naranja: 'orange',
  verde: 'green',
  anil: 'indigo',
  violeta: 'violet',
  primavera: 'spring',
  verano: 'summer',
  otono: 'autumn',
  invierno: 'winter',
  avatar: 'incarnate',
  totem: 'therian',
  salvaje: 'natural',
  corazon: 'heart',
  estrella: 'star',
  rombo: 'diamond',
  senorita: 'debutante',
  dama: 'matron',
  caballero: 'dandy',
  aristocrata: 'la-reine',
  faraon: 'pharaoh',
  pequeno: 'small',
  grande: 'large',
  extragrande: 'super',
  apasionado: 'baile',
  animado: 'pom-pom',
  placido: 'pau',
  refinado: 'sensu',
  diurno: 'midday',
  nocturno: 'midnight',
  crepuscular: 'dusk',
  origen: 'origin',
  modificada: 'altered',
  tierra: 'land',
  cielo: 'sky',
  curvada: 'curly',
  languida: 'droopy',
  recta: 'stretchy',
  andante: 'roaming',
  cofre: 'chest',
};

const NOTE_TAG_JA_MAP: Readonly<Record<string, string>> = {
  kanto: 'カントー',
  johto: 'ジョウト',
  hoenn: 'ホウエン',
  sinnoh: 'シンオウ',
  teselia: 'イッシュ',
  unova: 'イッシュ',
  kalos: 'カロス',
  alola: 'アローラ',
  galar: 'ガラル',
  hisui: 'ヒスイ',
  paldea: 'パルデア',
  macho: 'オス',
  hembra: 'メス',
  combate: 'コンバット',
  ardiente: 'ブレイズ',
  acuatica: 'ウォーター',
  sol: 'たいよう',
  lluvia: 'あまみず',
  hielo: 'ゆきぐも',
  ataque: 'アタック',
  defensa: 'ディフェンス',
  velocidad: 'スピード',
  planta: 'くさき',
  arena: 'すなち',
  basura: 'ゴミ',
  encapuchado: 'ネガ',
  soleado: 'ポジ',
  oeste: 'にし',
  este: 'ひがし',
  calor: 'ヒート',
  lavado: 'ウォッシュ',
  frio: 'フロスト',
  ventilador: 'スピン',
  corte: 'カット',
  roja: '赤',
  rojo: '赤',
  azul: '青',
  blanca: '白',
  blanco: '白',
  amarilla: '黄',
  amarillo: '黄',
  naranja: 'オレンジ',
  verde: '緑',
  anil: 'あい色',
  violeta: '紫',
  primavera: '春',
  verano: '夏',
  otono: '秋',
  invierno: '冬',
  avatar: 'けしん',
  totem: 'れいじゅう',
  salvaje: 'やせい',
  corazon: 'ハート',
  estrella: 'スター',
  rombo: 'ダイヤ',
  senorita: 'レディ',
  dama: 'マダム',
  caballero: 'ジェントル',
  aristocrata: 'クイーン',
  faraon: 'キングダム',
  kabuki: 'カブキ',
  pequeno: 'ちいさい',
  grande: 'おおきい',
  extragrande: 'とくだい',
  apasionado: 'めらめら',
  animado: 'ぱちぱち',
  placido: 'ふらふら',
  refinado: 'まいまい',
  diurno: 'まひる',
  nocturno: 'まよなか',
  crepuscular: 'たそがれ',
  origen: 'オリジン',
  modificada: 'アナザー',
  tierra: 'ランド',
  cielo: 'スカイ',
  curvada: 'そった',
  languida: 'たれた',
  recta: 'のびた',
  andante: 'とほ',
  cofre: 'はこ',
  normal: '通常',
  base: '通常',
};

function localizeNoteTag(tag: string, lang: AppLanguage): string {
  if (lang === 'es') return tag;
  const norm = normalizeToken(tag);
  if (lang === 'ja') return NOTE_TAG_JA_MAP[norm] ?? tag;
  return NOTE_TAG_EN_MAP[norm] ?? tag;
}

function localizeGenTitle(gen: GenerationDef, lang: AppLanguage | boolean): string {
  const effective: AppLanguage = typeof lang === 'boolean' ? (lang ? 'en' : 'es') : lang;
  if (effective === 'ja') {
    const jaMap: Record<string, string> = {
      kanto: '第1世代 · カントー',
      johto: '第2世代 · ジョウト',
      hoenn: '第3世代 · ホウエン',
      sinnoh: '第4世代 · シンオウ',
      teselia: '第5世代 · イッシュ',
      kalos: '第6世代 · カロス',
      alola: '第7世代 · アローラ',
      galar: '第8世代 · ガラル / ヒスイ',
      paldea: '第9世代 · パルデア',
      desconocida: 'GO図鑑 · メルタン',
    };
    return jaMap[gen.id] ?? gen.title;
  }
  if (effective !== 'en') return gen.title;
  if (gen.id === 'teselia') return 'Gen 5 · Unova';
  if (gen.id === 'desconocida') return 'GO Dex · Meltan';
  return gen.title;
}

function translateRegionalDisplay(raw: string, lang: AppLanguage): string {
  if (lang === 'es' || !raw) return raw;
  if (lang === 'ja') return translateRegionalLocationText(raw, 'ja');
  const pre = raw
    .replace(/\bEste \(Azul\)/gi, 'East Sea (Blue)')
    .replace(/\bOeste \(Rosa\)/gi, 'West Sea (Pink)')
    .replace(/\bPaldea Combate\b/gi, 'Paldean Combat')
    .replace(/\bPaldea Ardiente\b/gi, 'Paldean Blaze')
    .replace(/\bPaldea Acuática\b/gi, 'Paldean Aqua')
    .replace(/\bRaya Blanca\b/gi, 'White-Striped')
    .replace(/\bNúcleo Rojo\b/gi, 'Red Core')
    .replace(/\bNúcleo Azul\b/gi, 'Blue Core')
    .replace(/\bFlor Roja\b/gi, 'Red Flower')
    .replace(/\bFlor Amarilla\b/gi, 'Yellow Flower')
    .replace(/\bFlor Azul\b/gi, 'Blue Flower')
    .replace(/\bFlor Naranja\b/gi, 'Orange Flower')
    .replace(/\bFlor Blanca\b/gi, 'White Flower')
    .replace(/\bPlumaje Verde\b/gi, 'Green Plumage')
    .replace(/\bPlumaje Azul\b/gi, 'Blue Plumage')
    .replace(/\bPlumaje Amarillo\b/gi, 'Yellow Plumage')
    .replace(/\bPlumaje Blanco\b/gi, 'White Plumage')
    .replace(/\bForma Curvada\b/gi, 'Curly Form')
    .replace(/\bForma Lánguida\b/gi, 'Droopy Form')
    .replace(/\bForma Recta\b/gi, 'Stretchy Form')
    .replace(/\bHuevos (\d+\s*km) de Mateo \(Rutas\)/gi, 'Mateo $1 Eggs (Routes)')
    .replace(/\bHuevos (\d+\s*km)\b/gi, '$1 Eggs')
    .replace(/\bRutas Mateo\b/gi, 'Mateo Routes')
    .replace(/\bNueva York y alrededores\b/gi, 'New York & surrounding area')
    .replace(/\bFrancia \(y zonas fronterizas\)/gi, 'France (& border areas)')
    .replace(/\bsolo evento San Valentín\b/gi, "Valentine's Day event only")
    .replace(/\bSan Valentín\b/gi, "Valentine's Day")
    .replace(/\bOeste meridiano Greenwich\b/gi, 'west of Prime Meridian')
    .replace(/\bEste meridiano Greenwich\b/gi, 'east of Prime Meridian')
    .replace(/\bEste meridiano\b/gi, 'east of Prime Meridian')
    .replace(/\btras rotación\b/gi, 'after rotation')
    .replace(/\bislas del Pacífico Sur\b/gi, 'South Pacific islands')
    .replace(
      /\bIslas de África, Asia, Pacífico, Caribe y Canarias\b/gi,
      'Islands of Africa, Asia, Pacific, Caribbean & Canary Islands'
    )
    .replace(/\bel Caribe\b/gi, 'Caribbean');

  return translateRegionalLocationText(pre, lang)
    .replace(/\bEventos\s*\/\s*Investigación\b/gi, 'Events / Research')
    .replace(/\bEventos\s*\/\s*Rutas\b/gi, 'Events / Routes')
    .replace(/\bEventos\b/gi, 'Events')
    .replace(/\bInvestigación\b/gi, 'Research')
    .replace(/\bRutas\b/gi, 'Routes')
    .replace(/\bAsia Oriental\b/gi, 'East Asia')
    .replace(/\bSur de Asia\b/gi, 'South Asia')
    .replace(/\bSureste de\b/gi, 'Southeastern')
    .replace(/\b([Ss])ur de\b/g, (_m, c) => (c === 'S' ? 'Southern' : 'southern'))
    .replace(/\bZonas tropicales\b/gi, 'Tropical regions')
    .replace(/\bOceanía\b/gi, 'Oceania')
    .replace(/\bFiyi\b/gi, 'Fiji')
    .replace(/\bAndalucía\b/gi, 'Andalusia')
    .replace(/\bSudáfrica\b/gi, 'South Africa')
    .replace(/\bCorea\b/gi, 'Korea')
    .replace(/\bTailandia\b/gi, 'Thailand')
    .replace(/\bEmiratos Árabes\b/gi, 'UAE')
    .replace(/\bevolución de\b/gi, 'evolves from')
    .replace(/\(raras?\)/gi, '(rare)')
    .replace(/\bCurvada\b/gi, 'Curly')
    .replace(/\bLánguida\b/gi, 'Droopy')
    .replace(/\bRecta\b/gi, 'Stretchy')
    .replace(/\bApasionado\b/gi, 'Baile')
    .replace(/\bAnimado\b/gi, 'Pom-Pom')
    .replace(/\bPlácido\b/gi, "Pa'u")
    .replace(/\bRefinado\b/gi, 'Sensu')
    .replace(/\bCorazón\b/gi, 'Heart')
    .replace(/\bGlobales\b/gi, 'Global')
    .replace(/\bAmarillo\b/gi, 'Yellow')
    .replace(/\bBlanco\b/gi, 'White')
    .replace(/\bVerde\b/gi, 'Green')
    .replace(/\bAñil\b/gi, 'Indigo')
    .replace(/\bVioleta\b/gi, 'Violet')
    .replace(/\bSalvaje\b/gi, 'Natural')
    .replace(/\bDama\b/gi, 'Matron')
    .replace(/\bCaballero\b/gi, 'Dandy');
}

export const PokedexGrid: React.FC<PokedexGridProps> = React.memo(({
  config,
  category,
  readOnly,
  onChange,
  onRequestImportCode,
  privateGeoLocation,
  onOpenProfile,
  focusLocalRegionalsNonce,
}) => {
  const { lang, t } = useI18n();
  const [homeTab, setHomeTab] = useState<HomeDexTab>('nacional');
  const [expandedOthersKeys, setExpandedOthersKeys] = useState<Record<string, boolean>>({});
  const [search, setSearch] = useState('');
  const [region, setRegion] = useState<RegionName | 'Todas'>('Todas');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>(
    config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted'
  );
  const [localGeoOnly, setLocalGeoOnly] = useState(false);
  const [sortMode, setSortMode] = useState<SortMode>('dex');
  const [filtersOpen, setFiltersOpen] = useState(false);
  const [expandedGens, setExpandedGens] = useState<Record<string, boolean>>({ kanto: true });
  const [visibleLimit, setVisibleLimit] = useState(60);
  const [editingDex, setEditingDex] = useState<number | null>(null);
  const [customNoteInput, setCustomNoteInput] = useState('');
  const [newNamedToken, setNewNamedToken] = useState('');
  const [newNamedNote, setNewNamedNote] = useState('');
  const [, setCatalogVersion] = useState(0);
  const loadMoreRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => subscribeDataCatalogUpdates(() => setCatalogVersion((v) => v + 1)), []);

  const localSpawnsByDex = useMemo(() => {
    const map = new Map<number, LocalRegionalSpawn[]>();
    if (!privateGeoLocation) return map;
    for (const sp of getRegionalSpawnsForLocation(privateGeoLocation)) {
      const list = map.get(sp.dexId) ?? [];
      list.push(sp);
      map.set(sp.dexId, list);
    }
    return map;
  }, [privateGeoLocation]);

  const localVivillonPattern = useMemo(
    () => (privateGeoLocation ? getVivillonPatternForLocation(privateGeoLocation) : null),
    [privateGeoLocation]
  );

  useEffect(() => {
    if (focusLocalRegionalsNonce && focusLocalRegionalsNonce > 0 && privateGeoLocation) {
      setHomeTab('nacional');
      setStatusFilter('geoRegional');
      setLocalGeoOnly(true);
      setVisibleLimit(80);
    }
  }, [focusLocalRegionalsNonce, privateGeoLocation]);

  useEffect(() => {
    if (!privateGeoLocation && localGeoOnly) {
      setLocalGeoOnly(false);
    }
  }, [privateGeoLocation, localGeoOnly]);

  useEffect(() => {
    setStatusFilter(config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted');
    setVisibleLimit(60);
  }, [category, readOnly]);

  // Infinite scroll via IntersectionObserver (loads +60 Pokémon automatically on scroll)
  useEffect(() => {
    const el = loadMoreRef.current;
    if (!el || typeof IntersectionObserver === 'undefined') return;
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0]?.isIntersecting) {
          setVisibleLimit((n) => n + 60);
        }
      },
      { rootMargin: '220px' }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, [homeTab, statusFilter, region, search]);

  const wantedMap = useMemo(() => {
    const map = new Map<number, DexFilterEntry>();
    for (const e of config.dexEntries) {
      map.set(e.dexId, e);
    }
    return map;
  }, [config.dexEntries]);

  // Regional-aware completion: e.g. `122,//galar` means Galarian Mr. Mime is missing,
  // NOT Kanto Mr. Mime — so Kanto completion still counts #122 as obtained!
  const regionalStatusByDex = useMemo(() => {
    const map = new Map<number, DexRegionalClassification>();
    for (const e of config.dexEntries) {
      const sp = POKEDEX_BY_ID.get(e.dexId);
      if (!sp) continue;
      map.set(e.dexId, classifyDexEntryRegionalStatus(e.dexId, sp.region, e.notes));
    }
    return map;
  }, [config.dexEntries]);

  const isBaseSpeciesMissing = (dexId: number): boolean =>
    Boolean(regionalStatusByDex.get(dexId)?.missingBaseForm);

  const baseMissingCount = useMemo(
    () => POKEDEX.filter((p) => regionalStatusByDex.get(p.id)?.missingBaseForm).length,
    [regionalStatusByDex]
  );

  const matchesSearch = (p: PokemonSpecies, entry: DexFilterEntry | undefined, q: string) => {
    if (!q) return true;
    const dexStr = formatDexNumber(p.id);
    if (dexStr.includes(q) || formatHomeNumber(p.id).includes(q) || String(p.id) === q)
      return true;
    if (normalizeToken(p.name).includes(q)) return true;
    const jaName = getLocalizedSpeciesName(p, 'ja');
    if (jaName && normalizeToken(jaName).includes(q)) return true;
    if (
      normalizeToken(p.region).includes(q) ||
      normalizeToken(localizeRegionName(p.region, 'en')).includes(q) ||
      normalizeToken(localizeRegionName(p.region, 'ja')).includes(q)
    )
      return true;
    const locHint = getSpeciesLocationHint(p.id);
    if (
      locHint &&
      (normalizeToken(locHint).includes(q) ||
        normalizeToken(translateRegionalDisplay(locHint, 'en')).includes(q) ||
        q === 'regional' ||
        q === 'regionales' ||
        q === 'regionals')
    ) {
      return true;
    }
    if (entry?.notes.some((n) => normalizeToken(n).includes(q))) return true;
    return false;
  };

  const filteredList = useMemo(() => {
    if (homeTab !== 'nacional') return [];
    const q = normalizeToken(search);
    const list = POKEDEX.filter((p) => {
      if (region !== 'Todas' && p.region !== region) return false;
      const entry = wantedMap.get(p.id);
      const baseMissing = Boolean(regionalStatusByDex.get(p.id)?.missingBaseForm);
      if (statusFilter === 'wanted' && !entry) return false;
      if (statusFilter === 'obtained' && baseMissing) return false;
      if (statusFilter === 'noted' && (!entry || entry.notes.length === 0)) return false;
      if (statusFilter === 'geoRegional') {
        if (!isGeographicRegionalSpecies(p.id)) return false;
        if (localGeoOnly && privateGeoLocation && !localSpawnsByDex.has(p.id)) return false;
      }

      return matchesSearch(p, entry, q);
    });

    return [...list].sort((a, b) => {
      // Unify structure: in "Todos" view, missing Pokémon ALWAYS appear first
      if (statusFilter === 'all') {
        const aMissing = wantedMap.has(a.id) ? 0 : 1;
        const bMissing = wantedMap.has(b.id) ? 0 : 1;
        if (aMissing !== bMissing) return aMissing - bMissing;
      }
      if (sortMode === 'name') {
        return getLocalizedSpeciesName(a, lang).localeCompare(
          getLocalizedSpeciesName(b, lang),
          lang
        );
      }
      return a.id - b.id;
    });
  }, [homeTab, search, region, statusFilter, localGeoOnly, privateGeoLocation, localSpawnsByDex, sortMode, lang, wantedMap, regionalStatusByDex]);

  const generationSections = useMemo(() => {
    if (homeTab !== 'generaciones') return [];
    const q = normalizeToken(search);
    return GENERATIONS.map((g) => {
      const regionSet = new Set<RegionName>(g.regions);
      const allInGen = POKEDEX.filter((p) => regionSet.has(p.region));
      const missingBaseTotal = allInGen.filter((p) =>
        Boolean(regionalStatusByDex.get(p.id)?.missingBaseForm)
      ).length;
      const obtainedTotal = allInGen.length - missingBaseTotal;

      // Native species cards for this generation (regional-only entries like 122,//galar count as obtained in Kanto!)
      const nativeItems: { species: PokemonSpecies; regionalContext?: RegionName }[] = allInGen
        .filter((p) => {
          const entry = wantedMap.get(p.id);
          const baseMissing = Boolean(regionalStatusByDex.get(p.id)?.missingBaseForm);
          if (statusFilter === 'wanted' && !baseMissing) return false;
          if (statusFilter === 'obtained' && baseMissing) return false;
          if (statusFilter === 'noted' && (!entry || entry.notes.length === 0 || !baseMissing))
            return false;
          if (statusFilter === 'geoRegional') {
            if (!isGeographicRegionalSpecies(p.id)) return false;
            if (localGeoOnly && privateGeoLocation && !localSpawnsByDex.has(p.id)) return false;
          }
          return matchesSearch(p, entry, q);
        })
        .map((species) => ({ species }));

      // Alternate regional forms from earlier generations that belong to this generation (e.g. 122,//galar -> Gen 8)
      const regionalAltItems: { species: PokemonSpecies; regionalContext: RegionName }[] = [];
      let regionalMissingTotal = 0;
      for (const entry of config.dexEntries) {
        const sp = POKEDEX_BY_ID.get(entry.dexId);
        if (!sp || regionSet.has(sp.region)) continue;
        const cls = regionalStatusByDex.get(entry.dexId);
        if (!cls) continue;
        for (const altReg of cls.missingAlternateRegions) {
          if (!regionSet.has(altReg)) continue;
          regionalMissingTotal++;
          if (statusFilter === 'obtained') continue;
          if (
            !matchesSearch(sp, entry, q) &&
            !normalizeToken(altReg).includes(q) &&
            !normalizeToken(localizeRegionName(altReg, true)).includes(q)
          )
            continue;
          regionalAltItems.push({ species: sp, regionalContext: altReg });
        }
      }

      const combined = [...nativeItems, ...regionalAltItems].sort((a, b) => {
        if (statusFilter === 'all') {
          const aMissing = a.regionalContext
            ? 0
            : regionalStatusByDex.get(a.species.id)?.missingBaseForm
              ? 0
              : 1;
          const bMissing = b.regionalContext
            ? 0
            : regionalStatusByDex.get(b.species.id)?.missingBaseForm
              ? 0
              : 1;
          if (aMissing !== bMissing) return aMissing - bMissing;
        }
        if (sortMode === 'name') {
          return getLocalizedSpeciesName(a.species, lang).localeCompare(
            getLocalizedSpeciesName(b.species, lang),
            lang
          );
        }
        return a.species.id - b.species.id;
      });

      return {
        ...g,
        total: allInGen.length,
        obtained: obtainedTotal,
        missing: missingBaseTotal,
        regionalMissing: regionalMissingTotal,
        pct: allInGen.length > 0 ? Math.round((obtainedTotal / allInGen.length) * 100) : 0,
        complete: missingBaseTotal === 0,
        items: combined,
      };
    });
  }, [homeTab, config.dexEntries, search, statusFilter, localGeoOnly, privateGeoLocation, localSpawnsByDex, sortMode, lang, wantedMap, regionalStatusByDex]);

  const allGensExpanded = useMemo(
    () => GENERATIONS.every((g) => Boolean(expandedGens[g.id])),
    [expandedGens]
  );

  const toggleGeneration = (genId: string) => {
    setExpandedGens((prev) => ({ ...prev, [genId]: !prev[genId] }));
  };

  const toggleAllGenerations = () => {
    const nextState = !allGensExpanded;
    const next: Record<string, boolean> = {};
    for (const g of GENERATIONS) {
      next[g.id] = nextState;
    }
    setExpandedGens(next);
  };

  const notedEntries = useMemo(
    () => config.dexEntries.filter((e) => e.notes.length > 0),
    [config.dexEntries]
  );

  const togglePokemon = (
    species: PokemonSpecies,
    options?: { inNativeGen?: boolean; regionalContext?: RegionName }
  ) => {
    if (readOnly) return;
    const entry = wantedMap.get(species.id);
    const cls = regionalStatusByDex.get(species.id);

    // Clicking an alternate regional form card inside its target generation (e.g. 122,//galar in Gen 8)
    if (options?.regionalContext && entry) {
      const targetReg = options.regionalContext;
      const remainingNotes = entry.notes.filter((n) => !isNoteForRegion(n, targetReg));
      let nextEntries: DexFilterEntry[];
      if (remainingNotes.length === 0 && !cls?.missingBaseForm) {
        nextEntries = config.dexEntries.filter((e) => e.dexId !== species.id);
      } else {
        nextEntries = config.dexEntries.map((e) =>
          e.dexId === species.id ? { ...e, notes: remainingNotes } : e
        );
      }
      onChange(
        { ...config, dexEntries: nextEntries },
        t(
          `Obtenido #${formatDexNumber(species.id)} ${species.name} (${targetReg})`,
          `Obtained #${formatDexNumber(species.id)} ${species.name} (${localizeRegionName(targetReg, true)})`
        )
      );
      return;
    }

    // Clicking a native species card inside its native generation when alternate regional notes exist
    if (options?.inNativeGen && entry && cls && cls.missingAlternateRegions.length > 0) {
      const baseTag = normalizeToken(species.region);
      if (!cls.missingBaseForm) {
        // Was obtained in native region (only missing e.g. //galar) -> also mark native region missing
        const nextNotes = [...entry.notes, baseTag];
        const nextEntries = config.dexEntries.map((e) =>
          e.dexId === species.id ? { ...e, notes: nextNotes } : e
        );
        onChange(
          { ...config, dexEntries: nextEntries },
          t(
            `Añadido #${formatDexNumber(species.id)} ${species.name} (${species.region})`,
            `Added #${formatDexNumber(species.id)} ${species.name} (${localizeRegionName(species.region, true)})`
          )
        );
        return;
      } else {
        // Both base & alternate regions were missing -> remove base region tag while keeping e.g. //galar
        const nextNotes = entry.notes.filter((n) => !isNoteForRegion(n, species.region));
        const nextEntries = config.dexEntries.map((e) =>
          e.dexId === species.id ? { ...e, notes: nextNotes } : e
        );
        onChange(
          { ...config, dexEntries: nextEntries },
          t(
            `Obtenido #${formatDexNumber(species.id)} ${species.name} (${species.region})`,
            `Obtained #${formatDexNumber(species.id)} ${species.name} (${localizeRegionName(species.region, true)})`
          )
        );
        return;
      }
    }

    const exists = Boolean(entry);
    let nextEntries: DexFilterEntry[];
    if (exists) {
      nextEntries = config.dexEntries.filter((e) => e.dexId !== species.id);
    } else {
      nextEntries = [...config.dexEntries, { dexId: species.id, notes: [] }].sort(
        (a, b) => a.dexId - b.dexId
      );
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      exists
        ? t(
            `Obtenido #${formatDexNumber(species.id)} ${species.name}`,
            `Obtained #${formatDexNumber(species.id)} ${species.name}`
          )
        : t(
            `Añadido #${formatDexNumber(species.id)} ${species.name}`,
            `Added #${formatDexNumber(species.id)} ${species.name}`
          )
    );
  };

  const toggleFamily = (species: PokemonSpecies) => {
    if (readOnly) return;
    const familyIds = EVOLUTION_CHAINS.get(species.chainId) ?? [species.id];
    const allWanted = familyIds.every((id) => wantedMap.has(id));
    let nextEntries: DexFilterEntry[];
    if (allWanted) {
      const removeSet = new Set(familyIds);
      nextEntries = config.dexEntries.filter((e) => !removeSet.has(e.dexId));
    } else {
      const map = new Map(wantedMap);
      for (const id of familyIds) {
        if (!map.has(id)) map.set(id, { dexId: id, notes: [] });
      }
      nextEntries = Array.from(map.values()).sort((a, b) => a.dexId - b.dexId);
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      allWanted
        ? t(`Quitada familia de ${species.name}`, `Removed ${species.name} family`)
        : t(`Añadida familia de ${species.name}`, `Added ${species.name} family`)
    );
  };

  const toggleNoteForDex = (dexId: number, noteText: string) => {
    if (readOnly) return;
    const clean = noteText.replace(/^\/+/, '').trim();
    if (!clean) return;
    const map = new Map(wantedMap);
    const existing = map.get(dexId) ?? { dexId, notes: [] };
    const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
    const nextNotes = hasNote
      ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
      : [...existing.notes, clean];
    map.set(dexId, { dexId, notes: nextNotes });
    const nextEntries = Array.from(map.values()).sort((a, b) => a.dexId - b.dexId);
    onChange(
      { ...config, dexEntries: nextEntries },
      hasNote
        ? t(
            `Quitada nota //${clean} en #${formatDexNumber(dexId)}`,
            `Removed note //${clean} on #${formatDexNumber(dexId)}`
          )
        : t(
            `Añadida nota //${clean} en #${formatDexNumber(dexId)}`,
            `Added note //${clean} on #${formatDexNumber(dexId)}`
          )
    );
  };

  const handleAddNamed = (e: React.FormEvent) => {
    e.preventDefault();
    if (readOnly) return;
    const token = newNamedToken.trim();
    if (!token) return;
    const notes = newNamedNote
      .split(',')
      .map((n) => n.replace(/^\/+/, '').trim())
      .filter(Boolean);
    const entry: NamedFilterEntry = { token, notes };
    onChange(
      { ...config, namedEntries: [...config.namedEntries, entry] },
      t(`Añadida entrada especial ${token}`, `Added special entry ${token}`)
    );
    setNewNamedToken('');
    setNewNamedNote('');
  };

  const removeNamed = (idx: number) => {
    if (readOnly) return;
    const target = config.namedEntries[idx];
    const next = config.namedEntries.filter((_, i) => i !== idx);
    onChange(
      { ...config, namedEntries: next },
      t(
        `Quitada entrada especial ${target?.token ?? ''}`,
        `Removed special entry ${target?.token ?? ''}`
      )
    );
  };

  const editingSpecies = editingDex ? POKEDEX_BY_ID.get(editingDex) ?? null : null;
  const editingEntry = editingDex ? wantedMap.get(editingDex) : undefined;
  const editingRegionalRows = editingDex ? getSpeciesRegionalBreakdown(editingDex) : [];
  const isShiny = category === 'shiny';

  const renderSpeciesCard = (
    p: PokemonSpecies,
    options?: { inNativeGen?: boolean; regionalContext?: RegionName }
  ) => {
    const entry = wantedMap.get(p.id);
    const cls = regionalStatusByDex.get(p.id);
    const regionalContext = options?.regionalContext;
    const isBaseObtainedOnlyAltMissing = Boolean(entry && cls && !cls.missingBaseForm);
    const isWanted = regionalContext
      ? true
      : options?.inNativeGen
        ? isBaseSpeciesMissing(p.id)
        : statusFilter === 'obtained'
          ? false
          : Boolean(entry);

    const fallbackUrl = getPokemonSpriteUrl(p.id, isShiny);
    const spriteUrl = regionalContext
      ? (() => {
          const regionNotes = (entry?.notes ?? []).filter((n) =>
            isNoteForRegion(n, regionalContext)
          );
          return regionNotes.length > 0
            ? getSpeciesSpriteForNotes(p.id, regionNotes, isShiny)
            : getSpeciesFormTagSpriteUrl(p.id, regionalContext.toLowerCase(), isShiny);
        })()
      : options?.inNativeGen || statusFilter === 'obtained'
        ? fallbackUrl
        : getSpeciesSpriteForNotes(p.id, entry?.notes ?? [], isShiny);

    const visibleNotes = regionalContext
      ? (entry?.notes ?? []).filter((n) => isNoteForRegion(n, regionalContext))
      : entry?.notes ?? [];
    const cardKey = regionalContext ? `${p.id}-${regionalContext}` : String(p.id);
    const visualRegion: RegionName = regionalContext ?? p.region;
    const genTheme = REGION_VISUAL_THEMES[visualRegion] ?? REGION_VISUAL_THEMES.Kanto;
    const geoHint = getSpeciesLocationHint(p.id);
    const localizedGeoHint = geoHint ? translateRegionalDisplay(geoHint, lang) : undefined;
    const localSpawns = localSpawnsByDex.get(p.id);
    const localSpawnLabel =
      statusFilter === 'geoRegional' && localGeoOnly && localSpawns && localSpawns.length > 0
        ? localSpawns
            .map((s) =>
              s.formLabel
                ? translateRegionalDisplay(s.formLabel, lang)
                : s.kind === 'egg'
                  ? t('Huevos 5 km', '5 km Eggs')
                  : s.kind === 'raid'
                    ? t('Incursión', 'Raid')
                    : ''
            )
            .filter(Boolean)
            .join(' / ')
        : '';
    const localGlobalLabel =
      statusFilter === 'geoRegional' && localGeoOnly && localSpawns && localSpawns.length > 0
        ? localSpawns
            .map((s) => (s.globalForms ? translateRegionalDisplay(s.globalForms, lang) : ''))
            .filter(Boolean)
            .join(', ')
        : '';

    const unavailableReason = getSpeciesUnavailableReason(p.id, category);

    return (
      <div
        key={cardKey}
        style={
          isWanted
            ? { borderColor: genTheme.borderColor }
            : undefined
        }
        className={`rounded-xl overflow-hidden border transition flex flex-col ${
          isWanted
            ? 'bg-white shadow-xs'
            : 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
        }`}
      >
        {/* Visible 3px generation game-color gradient accent line */}
        {isWanted && (
          <div className="h-[3px] w-full shrink-0" style={{ background: genTheme.barGradient }} />
        )}

        {/* Pokémon HOME colored top strip: ● N.° 0001 + status */}
        <div
          style={
            isWanted
              ? { background: genTheme.stripGradient, borderBottomColor: genTheme.borderColor }
              : undefined
          }
          className={`px-2 py-1 flex items-center justify-between gap-1 text-[10px] font-extrabold ${
            isWanted ? 'text-zinc-900 border-b' : 'bg-zinc-200/70 text-zinc-500'
          }`}
        >
          <span className="font-mono flex items-center gap-1 min-w-0 truncate">
            <span
              style={isWanted ? { background: genTheme.barGradient } : undefined}
              className={`w-2 h-2 rounded-full shrink-0 ${
                isWanted ? '' : 'bg-emerald-500'
              }`}
            />
            <span className="truncate">
              {t('N.°', 'No.')} {formatHomeNumber(p.id)}
            </span>
          </span>
          <span className="flex items-center gap-0.5 shrink-0">
            {isWanted ? (
              <Circle className="w-2.5 h-2.5 shrink-0 opacity-60" />
            ) : (
              <CheckCircle2 className="w-3 h-3 text-emerald-500 shrink-0" />
            )}
          </span>
        </div>

        {/* Compact Pokémon HOME Sprite Body (tighter padding, zero sprite overlap) */}
        <button
          type="button"
          disabled={readOnly}
          onClick={() => togglePokemon(p, options)}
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
            alt={
              regionalContext
                ? `${getLocalizedSpeciesName(p, lang)} (${localizeRegionName(regionalContext, lang)})`
                : getLocalizedSpeciesName(p, lang)
            }
            loading="lazy"
            decoding="async"
            className={`w-[74px] h-[74px] object-contain${unavailableReason ? ' grayscale opacity-55' : ''}`}
            onError={(e) => {
              const el = e.currentTarget;
              if (el.src !== fallbackUrl) el.src = fallbackUrl;
            }}
          />
          <div className="text-[11px] font-bold text-zinc-900 truncate w-full mt-0.5 px-0.5">
            {getLocalizedSpeciesName(p, lang)}
          </div>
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
          {localSpawnLabel && (
            <div className="mt-0.5 px-1.5 rounded-full bg-emerald-500/15 text-emerald-500 text-[9px] font-bold truncate max-w-full">
              {localSpawnLabel}
            </div>
          )}
          {localGlobalLabel && (
            <div className="mt-0.5 px-1 text-zinc-500 text-[8.5px] font-semibold truncate max-w-full">
              + {localGlobalLabel}
            </div>
          )}
          {!regionalContext &&
            (options?.inNativeGen || statusFilter === 'obtained') &&
            isBaseObtainedOnlyAltMissing && (
              <div className="mt-0.5 px-1.5 rounded-full bg-zinc-200/90 text-zinc-600 text-[9px] font-mono font-semibold truncate max-w-full">
                {t('solo', 'only')} //
                {cls?.missingAlternateRegions[0]
                  ? localizeRegionName(cls.missingAlternateRegions[0], lang).toLowerCase()
                  : ''}
              </div>
            )}
        </button>

        {/* Clearly tappable Form / Note pill bar (replaces tiny corner icon without covering sprite) */}
        {(!readOnly || visibleNotes.length > 0) && (
          <div className="px-1.5 pb-1.5 pt-0.5 flex flex-wrap items-center justify-center gap-1">
            {visibleNotes.length > 0 ? (
              <button
                type="button"
                disabled={readOnly}
                aria-label={t(`Notas de ${p.name}`, `Notes for ${p.name}`)}
                onClick={() => {
                  setEditingDex(p.id);
                  setCustomNoteInput('');
                }}
                style={{ background: genTheme.pillBg, color: genTheme.pillText }}
                className="w-full px-2 py-0.5 rounded-full text-[9px] font-mono font-bold truncate border border-current/20 hover:brightness-110 active:scale-95 transition text-center"
                title={t('Editar formas y notas', 'Edit forms and notes')}
              >
                {visibleNotes.slice(0, 2).map((n) => `//${localizeNoteTag(n, lang)}`).join(' ')}
                {visibleNotes.length > 2 ? ` +${visibleNotes.length - 2}` : ''}
              </button>
            ) : (
              !readOnly && (
                <button
                  type="button"
                  aria-label={t(`Notas de ${p.name}`, `Notes for ${p.name}`)}
                  onClick={() => {
                    setEditingDex(p.id);
                    setCustomNoteInput('');
                  }}
                  className="w-full px-2 py-0.5 rounded-full bg-zinc-200 border border-zinc-300 text-zinc-900 text-[9px] font-bold flex items-center justify-center gap-0.5 active:scale-95 transition"
                  title={t('Añadir forma o nota', 'Add form or note')}
                >
                  <Plus className="w-2.5 h-2.5 shrink-0" />
                  <span>{t('Forma', 'Form')}</span>
                </button>
              )
            )}
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="space-y-3">
      {/* Pokémon HOME 3-tab underline bar: Generaciones | Nacional | Otros */}
      <div className="grid grid-cols-3 border-b border-zinc-200/80">
        {(
          [
            ['generaciones', t('Generaciones', 'Generations')],
            ['nacional', t('Nacional', 'National')],
            ['otros', t('Otros', 'Other')],
          ] as [HomeDexTab, string][]
        ).map(([key, label]) => (
          <button
            key={key}
            type="button"
            onClick={() => setHomeTab(key)}
            className={`py-2 text-xs font-bold border-b-2 transition ${
              homeTab === key
                ? 'team-ring team-text'
                : 'border-transparent text-zinc-500'
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {/* Shared Search + Missing-First Filter Bar for Generaciones & Nacional */}
      {(homeTab === 'generaciones' || homeTab === 'nacional') && (
        <div className="space-y-2.5">
          <div className="rounded-2xl overflow-hidden border luxury-accent-border shadow-sm bg-white">
            <div className="px-3 py-2 flex items-center gap-2 border-b border-zinc-200/80 bg-zinc-50">
              <Search className="w-4 h-4 shrink-0 text-rose-500" />
              <input
                type="text"
                value={search}
                onChange={(e) => {
                  setSearch(e.target.value);
                  setVisibleLimit(60);
                }}
                placeholder={t(
                  'Buscar Pokémon, nº (083) o nota...',
                  'Search Pokémon, # (083) or note...'
                )}
                className="flex-1 bg-transparent text-xs font-semibold text-zinc-900 placeholder:text-zinc-500 focus:outline-none min-w-0"
              />
              {search && (
                <button
                  type="button"
                  onClick={() => setSearch('')}
                  className="p-0.5 rounded-full bg-zinc-200 text-zinc-700"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
              <button
                type="button"
                aria-label={t('Ordenar', 'Sort')}
                onClick={() => setSortMode((s) => (s === 'dex' ? 'name' : 'dex'))}
                className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold flex items-center gap-1 shrink-0"
                title={t('Cambiar orden N.° / A-Z', 'Toggle sort No. / A-Z')}
              >
                <ArrowUpDown className="w-3 h-3" />
                {sortMode === 'dex' ? t('N.°', 'No.') : 'A-Z'}
              </button>
              {homeTab === 'nacional' ? (
                <>
                  <button
                    type="button"
                    aria-label={t('Clasificar por generaciones', 'Group by generations')}
                    onClick={() => setHomeTab('generaciones')}
                    className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold flex items-center gap-1 shrink-0"
                    title={t('Agrupar por generaciones plegables', 'Group by collapsible generations')}
                  >
                    <Layers className="w-3 h-3" />
                    Gen
                  </button>
                  <button
                    type="button"
                    aria-label={t('Desplegar filtros', 'Toggle filters')}
                    onClick={() => setFiltersOpen((v) => !v)}
                    className="w-6 h-6 rounded-full bg-zinc-200 text-zinc-900 flex items-center justify-center shrink-0"
                  >
                    {filtersOpen ? (
                      <ChevronUp className="w-3.5 h-3.5" />
                    ) : (
                      <ChevronDown className="w-3.5 h-3.5" />
                    )}
                  </button>
                </>
              ) : (
                <button
                  type="button"
                  onClick={toggleAllGenerations}
                  className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold shrink-0"
                >
                  {allGensExpanded ? t('Plegar', 'Collapse') : t('Desplegar', 'Expand')}
                </button>
              )}
            </div>

            {/* Active quick strip: Faltan FIRST (unified across Pokédex, Unown, Vivillon, Forms) */}
            <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
              {(
                [
                  ['wanted', t(`Faltan (${config.dexEntries.length})`, `Missing (${config.dexEntries.length})`)],
                  ['all', t(`Todos (${POKEDEX.length})`, `All (${POKEDEX.length})`)],
                  ['obtained', t(`Tengo (${POKEDEX.length - baseMissingCount})`, `Have (${POKEDEX.length - baseMissingCount})`)],
                  ['noted', t(`Notas (${notedEntries.length})`, `Notes (${notedEntries.length})`)],
                  ['geoRegional', t(`Regionales (${getGeographicRegionalCount()})`, `Regionals (${getGeographicRegionalCount()})`)],
                ] as [StatusFilter, string][]
              ).map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  onClick={() => {
                    setStatusFilter(key);
                    setVisibleLimit(60);
                  }}
                  className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                    statusFilter === key
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-500'
                  }`}
                >
                  {label}
                </button>
              ))}

              {homeTab === 'nacional' && region !== 'Todas' && (
                <button
                  type="button"
                  onClick={() => setRegion('Todas')}
                  className="shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold team-btn flex items-center gap-1"
                >
                  {localizeRegionName(region, lang)}
                  <X className="w-3 h-3" />
                </button>
              )}
            </div>

            {statusFilter === 'geoRegional' && (
              <div className="bg-zinc-50 px-2.5 py-2 border-t border-zinc-200/80 space-y-1.5">
                <div className="flex flex-wrap items-center justify-between gap-1.5">
                  <div className="flex items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => {
                        setLocalGeoOnly(false);
                        setVisibleLimit(80);
                      }}
                      className={`px-2.5 py-1 rounded-full text-[10.5px] font-bold border transition ${
                        !localGeoOnly
                          ? 'team-pill-active'
                          : 'bg-white border-zinc-200 text-zinc-600'
                      }`}
                    >
                      {t(`Todos (${getGeographicRegionalCount()})`, `All (${getGeographicRegionalCount()})`)}
                    </button>
                    {privateGeoLocation ? (
                      <button
                        type="button"
                        onClick={() => {
                          setLocalGeoOnly(true);
                          setVisibleLimit(80);
                        }}
                        className={`px-2.5 py-1 rounded-full text-[10.5px] font-bold border transition flex items-center gap-1 ${
                          localGeoOnly
                            ? 'bg-emerald-500/20 border-emerald-500/50 text-emerald-500'
                            : 'bg-white border-zinc-200 text-zinc-600'
                        }`}
                      >
                        <MapPin className="w-3 h-3 shrink-0" />
                        <span>
                          {t(
                            `En ${privateGeoLocation.label} (${localSpawnsByDex.size})`,
                            `In ${privateGeoLocation.label} (${localSpawnsByDex.size})`
                          )}
                        </span>
                      </button>
                    ) : (
                      onOpenProfile && (
                        <button
                          type="button"
                          onClick={onOpenProfile}
                          className="px-2.5 py-1 rounded-full text-[10.5px] font-bold bg-sky-500/15 border border-sky-500/35 text-sky-500 flex items-center gap-1"
                        >
                          <MapPin className="w-3 h-3 shrink-0" />
                          {t('Elegir mi zona (privado)', 'Choose my area (private)')}
                        </button>
                      )
                    )}
                  </div>
                  {privateGeoLocation && onOpenProfile && (
                    <button
                      type="button"
                      onClick={onOpenProfile}
                      className="text-[10px] font-bold text-sky-500 hover:underline px-1.5"
                    >
                      {t('Cambiar zona', 'Change area')}
                    </button>
                  )}
                </div>

                {privateGeoLocation && localGeoOnly && localVivillonPattern && (
                  <div className="px-2.5 py-1.5 rounded-xl bg-white border border-zinc-200 flex items-center gap-2 text-[11px]">
                    <img
                      src={getVivillonSpriteUrl(localVivillonPattern, isShiny)}
                      alt={`Vivillon ${getVivillonLocalizedName(localVivillonPattern, lang)}`}
                      className="w-7 h-7 object-contain shrink-0"
                    />
                    <div className="min-w-0 leading-tight">
                      <span className="text-zinc-500">
                        {t(
                          `Postales de ${privateGeoLocation.label}: `,
                          `Postcards from ${privateGeoLocation.label}: `
                        )}
                      </span>
                      <strong className="text-zinc-900">
                        Vivillon {getVivillonLocalizedName(localVivillonPattern, lang)}
                      </strong>
                    </div>
                  </div>
                )}
              </div>
            )}

            {homeTab === 'nacional' && filtersOpen && (
              <div className="bg-zinc-50 px-2.5 py-2 border-t border-zinc-200/80 flex gap-1.5 overflow-x-auto no-scrollbar">
                {(['Todas', ...REGIONS] as const).map((r) => (
                  <button
                    key={r}
                    type="button"
                    onClick={() => {
                      setRegion(r);
                      setVisibleLimit(60);
                    }}
                    className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-semibold border transition ${
                      region === r
                        ? 'team-pill-active'
                        : 'bg-white border-zinc-200 text-zinc-500'
                    }`}
                  >
                    {localizeRegionName(r, lang)}
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Empty state CTA */}
          {!readOnly && config.dexEntries.length === 0 && onRequestImportCode && (
            <div className="soft-card rounded-2xl p-3.5 flex flex-col sm:flex-row items-center justify-between gap-2">
              <div className="text-xs text-zinc-700 text-center sm:text-left">
                <strong>{t('Tu lista está vacía (0 Pokémon).', 'Your list is empty (0 Pokémon).')}</strong>{' '}
                {t('Pega tu código o toca los que buscas.', 'Paste your code or tap the ones you want.')}
              </div>
              <button
                type="button"
                onClick={onRequestImportCode}
                className="shrink-0 px-3.5 py-1.5 rounded-full team-btn text-xs font-bold flex items-center gap-1.5"
              >
                <ClipboardPaste className="w-3.5 h-3.5" />
                {t('Pegar mi código personalizado de Pokémon GO', 'Paste my custom Pokémon GO code')}
              </button>
            </div>
          )}

          {/* TAB 1: GENERACIONES (2-Line Never-Truncated Accordions with Subtle Game-Version Gradients!) */}
          {homeTab === 'generaciones' && (
            <div className="space-y-2.5">
              {generationSections.map((sec) => {
                const isSearching = search.trim().length > 0;
                if (isSearching && sec.items.length === 0) return null;
                const isOpen = isSearching ? sec.items.length > 0 : Boolean(expandedGens[sec.id]);
                const genTheme = REGION_VISUAL_THEMES[sec.primaryRegion];

                return (
                  <div
                    key={sec.id}
                    style={{
                      borderColor: genTheme.borderColor,
                      backgroundImage: genTheme.accordionWash,
                    }}
                    className="soft-card rounded-2xl overflow-hidden border"
                  >
                    <button
                      type="button"
                      aria-expanded={isOpen}
                      onClick={() => toggleGeneration(sec.id)}
                      className="w-full px-3.5 py-3 text-left transition active:scale-[0.99] space-y-1.5"
                    >
                      {/* Row 1: Full Generation Title (never squashed) + obtained/total + chevron */}
                      <div className="flex items-center justify-between gap-2">
                        <div className="flex items-center gap-2 min-w-0">
                          <span
                            className="w-3 h-3 rounded-full shrink-0 shadow-xs"
                            style={{ background: genTheme.barGradient }}
                          />
                          <span className="text-[13px] font-extrabold text-zinc-900 leading-tight">
                            {localizeGenTitle(sec, lang)}
                          </span>
                        </div>
                        <div className="flex items-center gap-1.5 shrink-0 font-mono text-xs font-bold">
                          <span className="text-zinc-900">{sec.obtained}</span>
                          <span className="text-zinc-500">/{sec.total}</span>
                          {isOpen ? (
                            <ChevronUp className="w-4 h-4 text-zinc-500" />
                          ) : (
                            <ChevronDown className="w-4 h-4 text-zinc-500" />
                          )}
                        </div>
                      </div>

                      {/* Row 2: Dex range on left + Missing / Regional / Crown badges on right */}
                      <div className="flex items-center justify-between gap-2">
                        <span className="text-[10px] font-mono text-zinc-500 pl-5">
                          {sec.rangeLabel}
                        </span>
                        <div className="flex items-center gap-1.5 shrink-0 font-mono text-[10px] font-bold">
                          {sec.complete && (
                            <span className="inline-flex items-center gap-1 text-amber-400">
                              <Crown className="w-3.5 h-3.5" />
                              {sec.regionalMissing === 0 && t('Completa', 'Complete')}
                            </span>
                          )}
                          {sec.missing > 0 && (
                            <span
                              style={{ background: genTheme.pillBg, color: genTheme.pillText }}
                              className="px-2 py-0.5 rounded-full"
                            >
                              {t(`${sec.missing} faltan`, `${sec.missing} missing`)}
                            </span>
                          )}
                          {sec.regionalMissing > 0 && (
                            <span className="px-2 py-0.5 rounded-full bg-amber-500/15 text-amber-400">
                              +{sec.regionalMissing} reg.
                            </span>
                          )}
                        </div>
                      </div>

                      {/* Row 3: Subtle Game-Version Gradient Progress Bar */}
                      <div className="h-1.5 w-full rounded-full bg-zinc-200/70 overflow-hidden">
                        <div
                          className="h-full rounded-full transition-all"
                          style={{ width: `${sec.pct}%`, background: genTheme.barGradient }}
                        />
                      </div>
                    </button>

                    {isOpen && (
                      <div className="px-2.5 pb-3 pt-1 border-t border-zinc-200/60">
                        {sec.items.length > 0 ? (
                          <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                            {sec.items.map((item) =>
                              renderSpeciesCard(item.species, {
                                inNativeGen: !item.regionalContext,
                                regionalContext: item.regionalContext,
                              })
                            )}
                          </div>
                        ) : (
                          <div className="py-4 text-center text-[11px] text-zinc-500">
                            {t(
                              'Sin Pokémon en esta generación con el filtro actual.',
                              'No Pokémon in this generation match the current filter.'
                            )}
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          )}

          {/* TAB 2: NACIONAL (Flat 3-Column Grid with Infinite Scroll) */}
          {homeTab === 'nacional' && (
            <>
              <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                {filteredList.slice(0, visibleLimit).map((p) => renderSpeciesCard(p))}
              </div>

              {filteredList.length > visibleLimit && (
                <div ref={loadMoreRef} className="pt-1">
                  <button
                    type="button"
                    onClick={() => setVisibleLimit((n) => n + 90)}
                    className="w-full py-2.5 rounded-full bg-white border border-zinc-200 text-xs font-bold text-zinc-700"
                  >
                    {t(
                      `Mostrar más (${filteredList.length - visibleLimit} restantes)`,
                      `Show more (${filteredList.length - visibleLimit} remaining)`
                    )}
                  </button>
                </div>
              )}
            </>
          )}
        </div>
      )}

      {/* TAB 3: OTROS (Pokémon HOME pill rows for Special Named Entries & Notes!) */}
      {homeTab === 'otros' && (
        <div className="space-y-3">
          {!readOnly && (
            <form onSubmit={handleAddNamed} className="soft-card rounded-2xl p-3 space-y-2">
              <div className="text-xs font-bold text-zinc-800">
                {t(
                  'Añadir entrada especial (+mr.mime, raichu, disfraz...)',
                  'Add special entry (+mr.mime, raichu, costume...)'
                )}
              </div>
              <div className="flex gap-1.5">
                <input
                  type="text"
                  value={newNamedToken}
                  onChange={(e) => setNewNamedToken(e.target.value)}
                  placeholder={t('Ej: +mr.mime', 'e.g. +mr.mime')}
                  className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
                />
                <input
                  type="text"
                  value={newNamedNote}
                  onChange={(e) => setNewNamedNote(e.target.value)}
                  placeholder={t('Nota (galar)', 'Note (galar)')}
                  className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
                />
                <button
                  type="submit"
                  className="px-3.5 py-1.5 rounded-full team-btn text-xs font-bold flex items-center gap-1"
                >
                  <Plus className="w-3.5 h-3.5" />
                  OK
                </button>
              </div>
            </form>
          )}

          <div className="space-y-2">
            {config.namedEntries.map((ne, idx) => {
              const cardKey = `named-${ne.token}-${idx}`;
              const isExpanded = Boolean(expandedOthersKeys[cardKey]);
              const maxCollapsed = 4;
              const shownNotes = isExpanded ? ne.notes : ne.notes.slice(0, maxCollapsed);
              const hiddenCount = Math.max(0, ne.notes.length - maxCollapsed);
              return (
                <div
                  key={cardKey}
                  className="soft-card rounded-2xl px-3.5 py-2.5 space-y-2 overflow-hidden"
                >
                  <div className="flex items-center justify-between gap-2 min-w-0">
                    <div className="flex items-center gap-2 min-w-0 flex-1">
                      <span className="w-2.5 h-2.5 rounded-full team-btn shrink-0" />
                      <span className="text-xs font-mono font-bold text-zinc-900 truncate">
                        {ne.token}
                      </span>
                    </div>
                    {!readOnly && (
                      <button
                        type="button"
                        onClick={() => removeNamed(idx)}
                        className="text-zinc-400 hover:text-rose-500 p-1 shrink-0"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                  {ne.notes.length > 0 && (
                    <div className="flex flex-wrap gap-1.5">
                      {shownNotes.map((n) => (
                        <span
                          key={n}
                          className="px-2 py-0.5 rounded-full team-pill-active text-[10px] font-mono font-semibold"
                        >
                          //{localizeNoteTag(n, lang)}
                        </span>
                      ))}
                      {hiddenCount > 0 && (
                        <button
                          type="button"
                          onClick={() =>
                            setExpandedOthersKeys((prev) => ({ ...prev, [cardKey]: !isExpanded }))
                          }
                          className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-700 text-[10px] font-bold"
                        >
                          {isExpanded ? t('Ver menos', 'Show less') : t(`+${hiddenCount} más`, `+${hiddenCount} more`)}
                        </button>
                      )}
                    </div>
                  )}
                </div>
              );
            })}

            {notedEntries.map((e) => {
              const sp = POKEDEX_BY_ID.get(e.dexId);
              const cardKey = `noted-${e.dexId}`;
              const isExpanded = Boolean(expandedOthersKeys[cardKey]);
              const maxCollapsed = 4;
              const shownNotes = isExpanded ? e.notes : e.notes.slice(0, maxCollapsed);
              const hiddenCount = Math.max(0, e.notes.length - maxCollapsed);
              return (
                <div
                  key={cardKey}
                  className="w-full soft-card rounded-2xl px-3.5 py-2.5 space-y-2 overflow-hidden"
                >
                  <button
                    type="button"
                    onClick={() => {
                      setEditingDex(e.dexId);
                      setCustomNoteInput('');
                    }}
                    className="w-full flex items-center justify-between gap-2 text-left min-w-0"
                  >
                    <div className="flex items-center gap-2 min-w-0 flex-1">
                      <img
                        src={getSpeciesSpriteForNotes(e.dexId, e.notes, isShiny)}
                        alt={sp?.name ?? ''}
                        loading="lazy"
                        decoding="async"
                        className="w-7 h-7 object-contain shrink-0"
                      />
                      <span className="text-xs font-bold text-zinc-900 truncate">
                        {t('N.°', 'No.')} {formatHomeNumber(e.dexId)}{' '}
                        {sp ? getLocalizedSpeciesName(sp, lang) : ''}
                      </span>
                    </div>
                    <span className="text-[10px] font-bold text-zinc-400 shrink-0">
                      {e.notes.length} {e.notes.length === 1 ? t('forma', 'form') : t('formas', 'forms')}
                    </span>
                  </button>
                  <div className="flex flex-wrap gap-1.5">
                    {shownNotes.map((n) => (
                      <button
                        key={n}
                        type="button"
                        onClick={() => {
                          setEditingDex(e.dexId);
                          setCustomNoteInput('');
                        }}
                        className="px-2 py-0.5 rounded-full team-pill-active text-[10px] font-mono font-semibold"
                      >
                        //{localizeNoteTag(n, lang)}
                      </button>
                    ))}
                    {hiddenCount > 0 && (
                      <button
                        type="button"
                        onClick={() =>
                          setExpandedOthersKeys((prev) => ({ ...prev, [cardKey]: !isExpanded }))
                        }
                        className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-700 text-[10px] font-bold"
                      >
                        {isExpanded ? t('Ver menos', 'Show less') : t(`+${hiddenCount} más`, `+${hiddenCount} more`)}
                      </button>
                    )}
                  </div>
                </div>
              );
            })}

            {config.namedEntries.length === 0 && notedEntries.length === 0 && (
              <div className="text-center py-8 text-xs text-zinc-500">
                {t(
                  'No tienes notas ni entradas especiales todavía.',
                  'You have no notes or special entries yet.'
                )}
              </div>
            )}
          </div>
        </div>
      )}

      {/* Detail & Notes Modal */}
      {editingSpecies && (
        <div
          className="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setEditingDex(null)}
        >
          <div
            className="w-full max-w-md max-h-[88vh] overflow-y-auto bg-white border border-zinc-200 rounded-3xl p-5 space-y-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            {(() => {
              const editingUnavailableReason = getSpeciesUnavailableReason(
                editingSpecies.id,
                category
              );
              return (
                <>
                  <div className="flex items-center justify-between gap-2">
                    <div className="flex items-center gap-3 min-w-0">
                      <img
                        src={getSpeciesSpriteForNotes(
                          editingSpecies.id,
                          editingEntry?.notes ?? [],
                          isShiny
                        )}
                        alt={editingSpecies.name}
                        className={`w-12 h-12 object-contain shrink-0${
                          editingUnavailableReason ? ' grayscale opacity-60' : ''
                        }`}
                      />
                      <div className="min-w-0">
                        <h3 className="text-base font-extrabold text-zinc-900 truncate">
                          {t('N.°', 'No.')} {formatHomeNumber(editingSpecies.id)}{' '}
                          {getLocalizedSpeciesName(editingSpecies, lang)}
                        </h3>
                        <p className="text-xs text-zinc-500">
                          {localizeRegionName(editingSpecies.region, lang)}
                        </p>
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => setEditingDex(null)}
                      className="p-2 rounded-full bg-zinc-100 text-zinc-600 shrink-0"
                    >
                      <X className="w-4 h-4" />
                    </button>
                  </div>

                  {editingUnavailableReason && (
                    <div className="rounded-2xl bg-zinc-100 border border-zinc-200 px-3 py-2 text-[11px] text-zinc-600 leading-snug">
                      <strong className="text-zinc-800">
                        {editingUnavailableReason === 'unreleased'
                          ? t('No activo todavía en Pokémon GO.', 'Not yet released in Pokémon GO.')
                          : t(
                              'Shiny aún no activo en Pokémon GO.',
                              'Shiny not yet released in Pokémon GO.'
                            )}
                      </strong>{' '}
                      {t(
                        'Puedes incluirlo igualmente en tu código si quieres dejarlo preparado.',
                        'You can still include it in your filter code if you want it ready.'
                      )}
                    </div>
                  )}
                </>
              );
            })()}

            {editingRegionalRows.length > 0 && (
              <div className="rounded-2xl bg-sky-500/10 border border-sky-500/25 p-3 space-y-2">
                {privateGeoLocation && localSpawnsByDex.has(editingSpecies.id) && (() => {
                  const spList = localSpawnsByDex.get(editingSpecies.id) ?? [];
                  const localForms = spList
                    .map((s) =>
                      s.formLabel
                        ? translateRegionalDisplay(s.formLabel, lang)
                        : s.kind === 'egg'
                          ? t('Huevos 5 km', '5 km Eggs')
                          : s.kind === 'raid'
                            ? t('Incursión', 'Raid')
                            : ''
                    )
                    .filter(Boolean);
                  const globalForms = spList
                    .map((s) => (s.globalForms ? translateRegionalDisplay(s.globalForms, lang) : ''))
                    .filter(Boolean);
                  return (
                    <div className="px-2.5 py-2 rounded-xl bg-emerald-500/15 border border-emerald-500/30 text-emerald-500 text-[11px] space-y-0.5">
                      <div className="font-extrabold flex items-center gap-1.5">
                        <MapPin className="w-3.5 h-3.5 shrink-0" />
                        <span>
                          {t(
                            `Sale en ${privateGeoLocation.label}`,
                            `Spawns in ${privateGeoLocation.label}`
                          )}
                          {localForms.length > 0 ? `: ${localForms.join(' · ')}` : ''}
                        </span>
                      </div>
                      {globalForms.length > 0 && (
                        <div className="text-[10.5px] text-zinc-600 pl-5">
                          {t('También globales:', 'Also global:')}{' '}
                          <strong className="text-zinc-800">{globalForms.join(', ')}</strong>
                        </div>
                      )}
                    </div>
                  );
                })()}
                {editingRegionalRows.length === 1 && !editingRegionalRows[0].form ? (
                  <div className="flex items-start gap-2 text-xs text-zinc-700 leading-snug">
                    <Globe className="w-3.5 h-3.5 text-sky-500 shrink-0 mt-0.5" />
                    <span>{translateRegionalDisplay(editingRegionalRows[0].region, lang)}</span>
                  </div>
                ) : (
                  <div className="divide-y divide-sky-500/15">
                    {editingRegionalRows.map((row, idx) => (
                      <div
                        key={idx}
                        className="py-1.5 first:pt-0 last:pb-0 flex items-start justify-between gap-2.5 text-[11px] leading-snug"
                      >
                        <div className="flex items-center gap-1.5 shrink-0">
                          {idx === 0 && (
                            <Globe className="w-3.5 h-3.5 text-sky-500 shrink-0" />
                          )}
                          {row.form && (
                            <span className="px-2 py-0.5 rounded-lg bg-sky-500/18 text-sky-500 font-extrabold text-[10px]">
                              {translateRegionalDisplay(row.form, lang)}
                            </span>
                          )}
                        </div>
                        <span className="text-zinc-700 text-right flex-1">
                          {translateRegionalDisplay(row.region, lang)}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}

            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => togglePokemon(editingSpecies)}
                className={`flex-1 py-2.5 rounded-full text-xs font-bold ${
                  editingEntry ? 'bg-zinc-100 text-zinc-800' : 'team-btn'
                }`}
              >
                {editingEntry
                  ? t('Marcar obtenido (quitar)', 'Mark obtained (remove)')
                  : t('Añadir a mi lista', 'Add to my list')}
              </button>
              <button
                type="button"
                onClick={() => toggleFamily(editingSpecies)}
                className="px-3.5 py-2.5 rounded-full bg-zinc-100 text-zinc-800 text-xs font-bold flex items-center gap-1"
              >
                <GitBranch className="w-3.5 h-3.5" />
                {t('Familia', 'Family')}
              </button>
            </div>

            {(() => {
              const speciesForms = getFormTagSuggestionsForSpecies(editingSpecies);
              const existingNotes = editingEntry?.notes ?? [];
              const extraNotes = existingNotes.filter(
                (n) => !speciesForms.some((s) => normalizeToken(s) === normalizeToken(n))
              );
              return (
                <div className="space-y-2">
                  {speciesForms.length > 0 ? (
                    <>
                      <div className="text-xs font-bold text-zinc-700">
                        {t('Formas disponibles (//etiqueta)', 'Available forms (//tag)')}
                      </div>
                      <div className="flex flex-wrap gap-1.5">
                        {speciesForms.map((sug) => {
                          const active = existingNotes.some(
                            (n) => normalizeToken(n) === normalizeToken(sug)
                          );
                          const formSprite = getSpeciesFormTagSpriteUrl(
                            editingSpecies.id,
                            sug,
                            isShiny
                          );
                          return (
                            <button
                              key={sug}
                              type="button"
                              onClick={() => toggleNoteForDex(editingSpecies.id, sug)}
                              className={`pl-1.5 pr-3 py-1 rounded-full text-xs font-mono font-semibold border inline-flex items-center gap-1 ${
                                active
                                  ? 'team-pill-active'
                                  : 'bg-zinc-50 border-zinc-200 text-zinc-600'
                              }`}
                            >
                              <img
                                src={formSprite}
                                alt={`${getLocalizedSpeciesName(editingSpecies, lang)} ${localizeNoteTag(sug, lang)}`}
                                loading="lazy"
                                className="w-6 h-6 object-contain shrink-0"
                              />
                              //{localizeNoteTag(sug, lang)}
                            </button>
                          );
                        })}
                      </div>
                    </>
                  ) : (
                    <div className="text-xs font-bold text-zinc-700">
                      {t(
                        'Notas personales en código (sin formas alternas)',
                        'Personal code notes (no alternate forms)'
                      )}
                    </div>
                  )}

                  {extraNotes.length > 0 && (
                    <div className="flex flex-wrap gap-1.5">
                      {extraNotes.map((note) => (
                        <button
                          key={note}
                          type="button"
                          onClick={() => toggleNoteForDex(editingSpecies.id, note)}
                          className="px-3 py-1 rounded-full text-xs font-mono font-semibold border team-pill-active"
                        >
                          //{localizeNoteTag(note, lang)} ✕
                        </button>
                      ))}
                    </div>
                  )}

                  <div className="flex gap-1.5 pt-1">
                    <input
                      type="text"
                      value={customNoteInput}
                      onChange={(e) => setCustomNoteInput(e.target.value)}
                      placeholder={t(
                        'Otra nota (ej: disfraz, fondo)...',
                        'Another note (e.g. costume, background)...'
                      )}
                      className="flex-1 px-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
                    />
                    <button
                      type="button"
                      onClick={() => {
                        if (customNoteInput.trim()) {
                          toggleNoteForDex(editingSpecies.id, customNoteInput);
                          setCustomNoteInput('');
                        }
                      }}
                      className="px-4 py-2 rounded-full team-btn text-xs font-bold"
                    >
                      {t('Añadir', 'Add')}
                    </button>
                  </div>
                </div>
              );
            })()}
          </div>
        </div>
      )}
    </div>
  );
});
