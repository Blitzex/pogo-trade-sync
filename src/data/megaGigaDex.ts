import {
  POKEDEX_BY_ID,
  getLocalizedSpeciesNameById,
  getPokemonSpriteUrl,
  type RegionName,
} from './pokedex';
import { isSpeciesShinyReleasedInPogo } from './availabilityCatalog';
import type { FilterCategory } from '../engine/pogoFilterEngine';
import type { AppLanguage } from '../types/appTypes';
import {
  getV4GigaSpriteUrl,
  getV4MegaSpriteUrl,
  isV4SpritesEnabled,
} from '../services/v4SpritesFlagService';

export type MegaLevel = 0 | 1 | 2 | 3 | 4;

export interface MegaFormVariant {
  /** Stable form ID aligned 1:1 with assets/v4-sprites/megas/ (e.g. 'm-678-mega-m') */
  id: string;
  /** Spanish form label (localized via getMegaFormDisplayLabel) */
  label: string;
  /** Short badge tag (e.g. '♂', '♀', 'Vetusto', 'Curvada') */
  shortTag: string;
  /** Verified PokéAPI sprite ID */
  pokeApiSpriteId: number | null;
}

export interface MegaEntry {
  /** Stable ID aligned 1:1 with assets/v4-sprites/megas/ (e.g. 'm-006-mega-x') */
  id: string;
  dexId: number;
  /** Optional suffix such as 'X', 'Y', 'Z', or form note */
  variantSuffix?: string;
  isPrimal?: boolean;
  /** Verified PokéAPI sprite ID (10033..10090 classic + 10278..10326 Legends Z-A & Mega Dimension) */
  pokeApiSpriteId: number | null;
  /** Whether this Mega/Primal is currently released in Pokémon GO (verified Dec 2026) */
  releasedInPogo: boolean;
  region: RegionName;
  /** Optional form variants grouped inside this single Mega card (e.g. Meowstic ♂/♀, Magearna, Tatsugiri) */
  forms?: readonly MegaFormVariant[];
}

export interface GigaFormVariant {
  /** Stable form ID aligned 1:1 with assets/v4-sprites/gigamax/ (e.g. 'g-892-gmax-brusco') */
  id: string;
  /** Spanish form label */
  label: string;
  /** Short badge tag (e.g. 'Brusco', 'Fluido') */
  shortTag: string;
  pokeApiSpriteId: number | null;
}

export interface GigaEntry {
  /** Stable ID aligned 1:1 with assets/v4-sprites/gigamax/ (e.g. 'g-006-gmax') */
  id: string;
  dexId: number;
  styleTag?: 'brusco' | 'fluido' | 'eternamax';
  pokeApiSpriteId: number | null;
  releasedInPogo: boolean;
  shinyReleasedInPogo?: boolean;
  region: RegionName;
  /** Optional form variants grouped inside this single Gigantamax card (e.g. Urshifu) */
  forms?: readonly GigaFormVariant[];
}

const POKEAPI_SPRITE_BASE =
  'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/';

function regionOf(dexId: number): RegionName {
  return POKEDEX_BY_ID.get(dexId)?.region ?? 'Kanto';
}

/**
 * Complete catalog of all 93 distinct official Mega Evolutions + 2 Primal Reversions (95 cards,
 * covering all 99 form variants via grouped `forms` for Meowstic ♂/♀, Magearna, and Tatsugiri),
 * verified against PokéAPI (IDs 10033-10090 & 10278-10326) and Pokémon GO 2026 rollout.
 */
export const MEGA_DEX_CATALOG: readonly MegaEntry[] = [
  // Gen 1 · Kanto (21)
  { id: 'm-003-mega', dexId: 3, pokeApiSpriteId: 10033, releasedInPogo: true, region: regionOf(3) },
  { id: 'm-006-mega-x', dexId: 6, variantSuffix: 'X', pokeApiSpriteId: 10034, releasedInPogo: true, region: regionOf(6) },
  { id: 'm-006-mega-y', dexId: 6, variantSuffix: 'Y', pokeApiSpriteId: 10035, releasedInPogo: true, region: regionOf(6) },
  { id: 'm-009-mega', dexId: 9, pokeApiSpriteId: 10036, releasedInPogo: true, region: regionOf(9) },
  { id: 'm-015-mega', dexId: 15, pokeApiSpriteId: 10090, releasedInPogo: true, region: regionOf(15) },
  { id: 'm-018-mega', dexId: 18, pokeApiSpriteId: 10073, releasedInPogo: true, region: regionOf(18) },
  { id: 'm-026-mega-x', dexId: 26, variantSuffix: 'X', pokeApiSpriteId: 10304, releasedInPogo: true, region: regionOf(26) },
  { id: 'm-026-mega-y', dexId: 26, variantSuffix: 'Y', pokeApiSpriteId: 10305, releasedInPogo: true, region: regionOf(26) },
  { id: 'm-036-mega', dexId: 36, pokeApiSpriteId: 10278, releasedInPogo: true, region: regionOf(36) },
  { id: 'm-065-mega', dexId: 65, pokeApiSpriteId: 10037, releasedInPogo: true, region: regionOf(65) },
  { id: 'm-071-mega', dexId: 71, pokeApiSpriteId: 10279, releasedInPogo: true, region: regionOf(71) },
  { id: 'm-080-mega', dexId: 80, pokeApiSpriteId: 10071, releasedInPogo: true, region: regionOf(80) },
  { id: 'm-094-mega', dexId: 94, pokeApiSpriteId: 10038, releasedInPogo: true, region: regionOf(94) },
  { id: 'm-115-mega', dexId: 115, pokeApiSpriteId: 10039, releasedInPogo: true, region: regionOf(115) },
  { id: 'm-121-mega', dexId: 121, pokeApiSpriteId: 10280, releasedInPogo: true, region: regionOf(121) },
  { id: 'm-127-mega', dexId: 127, pokeApiSpriteId: 10040, releasedInPogo: true, region: regionOf(127) },
  { id: 'm-130-mega', dexId: 130, pokeApiSpriteId: 10041, releasedInPogo: true, region: regionOf(130) },
  { id: 'm-142-mega', dexId: 142, pokeApiSpriteId: 10042, releasedInPogo: true, region: regionOf(142) },
  { id: 'm-149-mega', dexId: 149, pokeApiSpriteId: 10281, releasedInPogo: true, region: regionOf(149) },
  { id: 'm-150-mega-x', dexId: 150, variantSuffix: 'X', pokeApiSpriteId: 10043, releasedInPogo: true, region: regionOf(150) },
  { id: 'm-150-mega-y', dexId: 150, variantSuffix: 'Y', pokeApiSpriteId: 10044, releasedInPogo: true, region: regionOf(150) },
  // Gen 2 · Johto (9)
  { id: 'm-154-mega', dexId: 154, pokeApiSpriteId: 10282, releasedInPogo: false, region: regionOf(154) },
  { id: 'm-160-mega', dexId: 160, pokeApiSpriteId: 10283, releasedInPogo: false, region: regionOf(160) },
  { id: 'm-181-mega', dexId: 181, pokeApiSpriteId: 10045, releasedInPogo: true, region: regionOf(181) },
  { id: 'm-208-mega', dexId: 208, pokeApiSpriteId: 10072, releasedInPogo: true, region: regionOf(208) },
  { id: 'm-212-mega', dexId: 212, pokeApiSpriteId: 10046, releasedInPogo: true, region: regionOf(212) },
  { id: 'm-214-mega', dexId: 214, pokeApiSpriteId: 10047, releasedInPogo: true, region: regionOf(214) },
  { id: 'm-227-mega', dexId: 227, pokeApiSpriteId: 10284, releasedInPogo: true, region: regionOf(227) },
  { id: 'm-229-mega', dexId: 229, pokeApiSpriteId: 10048, releasedInPogo: true, region: regionOf(229) },
  { id: 'm-248-mega', dexId: 248, pokeApiSpriteId: 10049, releasedInPogo: true, region: regionOf(248) },
  // Gen 3 · Hoenn (24)
  { id: 'm-254-mega', dexId: 254, pokeApiSpriteId: 10065, releasedInPogo: true, region: regionOf(254) },
  { id: 'm-257-mega', dexId: 257, pokeApiSpriteId: 10050, releasedInPogo: true, region: regionOf(257) },
  { id: 'm-260-mega', dexId: 260, pokeApiSpriteId: 10064, releasedInPogo: true, region: regionOf(260) },
  { id: 'm-282-mega', dexId: 282, pokeApiSpriteId: 10051, releasedInPogo: true, region: regionOf(282) },
  { id: 'm-302-mega', dexId: 302, pokeApiSpriteId: 10066, releasedInPogo: true, region: regionOf(302) },
  { id: 'm-303-mega', dexId: 303, pokeApiSpriteId: 10052, releasedInPogo: true, region: regionOf(303) },
  { id: 'm-306-mega', dexId: 306, pokeApiSpriteId: 10053, releasedInPogo: true, region: regionOf(306) },
  { id: 'm-308-mega', dexId: 308, pokeApiSpriteId: 10054, releasedInPogo: true, region: regionOf(308) },
  { id: 'm-310-mega', dexId: 310, pokeApiSpriteId: 10055, releasedInPogo: true, region: regionOf(310) },
  { id: 'm-319-mega', dexId: 319, pokeApiSpriteId: 10070, releasedInPogo: true, region: regionOf(319) },
  { id: 'm-323-mega', dexId: 323, pokeApiSpriteId: 10087, releasedInPogo: true, region: regionOf(323) },
  { id: 'm-334-mega', dexId: 334, pokeApiSpriteId: 10067, releasedInPogo: true, region: regionOf(334) },
  { id: 'm-354-mega', dexId: 354, pokeApiSpriteId: 10056, releasedInPogo: true, region: regionOf(354) },
  { id: 'm-358-mega', dexId: 358, pokeApiSpriteId: 10306, releasedInPogo: false, region: regionOf(358) },
  { id: 'm-359-mega', dexId: 359, pokeApiSpriteId: 10057, releasedInPogo: true, region: regionOf(359) },
  { id: 'm-359-mega-z', dexId: 359, variantSuffix: 'Z', pokeApiSpriteId: 10307, releasedInPogo: false, region: regionOf(359) },
  { id: 'm-362-mega', dexId: 362, pokeApiSpriteId: 10074, releasedInPogo: true, region: regionOf(362) },
  { id: 'm-373-mega', dexId: 373, pokeApiSpriteId: 10089, releasedInPogo: true, region: regionOf(373) },
  { id: 'm-376-mega', dexId: 376, pokeApiSpriteId: 10076, releasedInPogo: true, region: regionOf(376) },
  { id: 'm-380-mega', dexId: 380, pokeApiSpriteId: 10062, releasedInPogo: true, region: regionOf(380) },
  { id: 'm-381-mega', dexId: 381, pokeApiSpriteId: 10063, releasedInPogo: true, region: regionOf(381) },
  { id: 'm-382-primal', dexId: 382, isPrimal: true, pokeApiSpriteId: 10077, releasedInPogo: true, region: regionOf(382) },
  { id: 'm-383-primal', dexId: 383, isPrimal: true, pokeApiSpriteId: 10078, releasedInPogo: true, region: regionOf(383) },
  { id: 'm-384-mega', dexId: 384, pokeApiSpriteId: 10079, releasedInPogo: true, region: regionOf(384) },
  // Gen 4 · Sinnoh (11)
  { id: 'm-398-mega', dexId: 398, pokeApiSpriteId: 10308, releasedInPogo: true, region: regionOf(398) },
  { id: 'm-428-mega', dexId: 428, pokeApiSpriteId: 10088, releasedInPogo: true, region: regionOf(428) },
  { id: 'm-445-mega', dexId: 445, pokeApiSpriteId: 10058, releasedInPogo: true, region: regionOf(445) },
  { id: 'm-445-mega-z', dexId: 445, variantSuffix: 'Z', pokeApiSpriteId: 10309, releasedInPogo: false, region: regionOf(445) },
  { id: 'm-448-mega', dexId: 448, pokeApiSpriteId: 10059, releasedInPogo: true, region: regionOf(448) },
  { id: 'm-448-mega-z', dexId: 448, variantSuffix: 'Z', pokeApiSpriteId: 10310, releasedInPogo: false, region: regionOf(448) },
  { id: 'm-460-mega', dexId: 460, pokeApiSpriteId: 10060, releasedInPogo: true, region: regionOf(460) },
  { id: 'm-475-mega', dexId: 475, pokeApiSpriteId: 10068, releasedInPogo: true, region: regionOf(475) },
  { id: 'm-478-mega', dexId: 478, pokeApiSpriteId: 10285, releasedInPogo: false, region: regionOf(478) },
  { id: 'm-485-mega', dexId: 485, pokeApiSpriteId: 10311, releasedInPogo: false, region: regionOf(485) },
  { id: 'm-491-mega', dexId: 491, pokeApiSpriteId: 10312, releasedInPogo: false, region: regionOf(491) },
  // Gen 5 · Teselia (8)
  { id: 'm-500-mega', dexId: 500, pokeApiSpriteId: 10286, releasedInPogo: false, region: regionOf(500) },
  { id: 'm-530-mega', dexId: 530, pokeApiSpriteId: 10287, releasedInPogo: false, region: regionOf(530) },
  { id: 'm-531-mega', dexId: 531, pokeApiSpriteId: 10069, releasedInPogo: true, region: regionOf(531) },
  { id: 'm-545-mega', dexId: 545, pokeApiSpriteId: 10288, releasedInPogo: false, region: regionOf(545) },
  { id: 'm-560-mega', dexId: 560, pokeApiSpriteId: 10289, releasedInPogo: false, region: regionOf(560) },
  { id: 'm-604-mega', dexId: 604, pokeApiSpriteId: 10290, releasedInPogo: false, region: regionOf(604) },
  { id: 'm-609-mega', dexId: 609, pokeApiSpriteId: 10291, releasedInPogo: true, region: regionOf(609) },
  { id: 'm-623-mega', dexId: 623, pokeApiSpriteId: 10313, releasedInPogo: false, region: regionOf(623) },
  // Gen 6 · Kalos (12 cards, Meowstic ♂/♀ grouped inside forms)
  { id: 'm-652-mega', dexId: 652, pokeApiSpriteId: 10292, releasedInPogo: true, region: regionOf(652) },
  { id: 'm-655-mega', dexId: 655, pokeApiSpriteId: 10293, releasedInPogo: true, region: regionOf(655) },
  { id: 'm-658-mega', dexId: 658, pokeApiSpriteId: 10294, releasedInPogo: true, region: regionOf(658) },
  { id: 'm-668-mega', dexId: 668, pokeApiSpriteId: 10295, releasedInPogo: false, region: regionOf(668) },
  { id: 'm-670-mega', dexId: 670, variantSuffix: 'Eterna', pokeApiSpriteId: 10296, releasedInPogo: false, region: regionOf(670) },
  {
    id: 'm-678-mega',
    dexId: 678,
    pokeApiSpriteId: 10314,
    releasedInPogo: false,
    region: regionOf(678),
    forms: [
      { id: 'm-678-mega-m', label: 'Macho (♂)', shortTag: '♂', pokeApiSpriteId: 10314 },
      { id: 'm-678-mega-f', label: 'Hembra (♀)', shortTag: '♀', pokeApiSpriteId: 10326 },
    ],
  },
  { id: 'm-687-mega', dexId: 687, pokeApiSpriteId: 10297, releasedInPogo: true, region: regionOf(687) },
  { id: 'm-689-mega', dexId: 689, pokeApiSpriteId: 10298, releasedInPogo: false, region: regionOf(689) },
  { id: 'm-691-mega', dexId: 691, pokeApiSpriteId: 10299, releasedInPogo: false, region: regionOf(691) },
  { id: 'm-701-mega', dexId: 701, pokeApiSpriteId: 10300, releasedInPogo: false, region: regionOf(701) },
  { id: 'm-718-mega', dexId: 718, pokeApiSpriteId: 10301, releasedInPogo: false, region: regionOf(718) },
  { id: 'm-719-mega', dexId: 719, pokeApiSpriteId: 10075, releasedInPogo: true, region: regionOf(719) },
  // Gen 7 · Alola (5 cards, Magearna Normal/Vetusto grouped inside forms)
  { id: 'm-740-mega', dexId: 740, pokeApiSpriteId: 10315, releasedInPogo: false, region: regionOf(740) },
  { id: 'm-768-mega', dexId: 768, pokeApiSpriteId: 10316, releasedInPogo: false, region: regionOf(768) },
  { id: 'm-780-mega', dexId: 780, pokeApiSpriteId: 10302, releasedInPogo: false, region: regionOf(780) },
  {
    id: 'm-801-mega',
    dexId: 801,
    pokeApiSpriteId: 10317,
    releasedInPogo: false,
    region: regionOf(801),
    forms: [
      { id: 'm-801-mega', label: 'Forma Normal', shortTag: 'Normal', pokeApiSpriteId: 10317 },
      { id: 'm-801-mega-vetusto', label: 'Color Vetusto', shortTag: 'Vetusto', pokeApiSpriteId: 10318 },
    ],
  },
  { id: 'm-807-mega', dexId: 807, pokeApiSpriteId: 10319, releasedInPogo: false, region: regionOf(807) },
  // Gen 8 · Galar (1)
  { id: 'm-870-mega', dexId: 870, pokeApiSpriteId: 10303, releasedInPogo: true, region: regionOf(870) },
  // Gen 9 · Paldea (4 cards, Tatsugiri Curvada/Lánguida/Recta grouped inside forms)
  { id: 'm-952-mega', dexId: 952, pokeApiSpriteId: 10320, releasedInPogo: false, region: regionOf(952) },
  { id: 'm-970-mega', dexId: 970, pokeApiSpriteId: 10321, releasedInPogo: false, region: regionOf(970) },
  {
    id: 'm-978-mega',
    dexId: 978,
    pokeApiSpriteId: 10322,
    releasedInPogo: false,
    region: regionOf(978),
    forms: [
      { id: 'm-978-mega-curvada', label: 'Forma Curvada', shortTag: 'Curvada', pokeApiSpriteId: 10322 },
      { id: 'm-978-mega-languida', label: 'Forma Lánguida', shortTag: 'Lánguida', pokeApiSpriteId: 10323 },
      { id: 'm-978-mega-recta', label: 'Forma Recta', shortTag: 'Recta', pokeApiSpriteId: 10324 },
    ],
  },
  { id: 'm-998-mega', dexId: 998, pokeApiSpriteId: 10325, releasedInPogo: false, region: regionOf(998) },
];

/**
 * Complete catalog of all 32 official Gigantamax species + Eternatus Eternamax (33 cards,
 * covering all 34 forms via grouped `forms` for Urshifu Single/Rapid Strike).
 */
export const GIGA_DEX_CATALOG: readonly GigaEntry[] = [
  // Kanto
  { id: 'g-003-gmax', dexId: 3, pokeApiSpriteId: 10195, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(3) },
  { id: 'g-006-gmax', dexId: 6, pokeApiSpriteId: 10196, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(6) },
  { id: 'g-009-gmax', dexId: 9, pokeApiSpriteId: 10197, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(9) },
  { id: 'g-012-gmax', dexId: 12, pokeApiSpriteId: 10198, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(12) },
  { id: 'g-025-gmax', dexId: 25, pokeApiSpriteId: 10199, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(25) },
  { id: 'g-052-gmax', dexId: 52, pokeApiSpriteId: 10200, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(52) },
  { id: 'g-068-gmax', dexId: 68, pokeApiSpriteId: 10201, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(68) },
  { id: 'g-094-gmax', dexId: 94, pokeApiSpriteId: 10202, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(94) },
  { id: 'g-099-gmax', dexId: 99, pokeApiSpriteId: 10203, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(99) },
  { id: 'g-131-gmax', dexId: 131, pokeApiSpriteId: 10204, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(131) },
  { id: 'g-133-gmax', dexId: 133, pokeApiSpriteId: 10205, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(133) },
  { id: 'g-143-gmax', dexId: 143, pokeApiSpriteId: 10206, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(143) },
  // Teselia
  { id: 'g-569-gmax', dexId: 569, pokeApiSpriteId: 10207, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(569) },
  // Desconocida (GO)
  { id: 'g-809-gmax', dexId: 809, pokeApiSpriteId: 10208, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(809) },
  // Galar
  { id: 'g-812-gmax', dexId: 812, pokeApiSpriteId: 10209, releasedInPogo: true, shinyReleasedInPogo: false, region: regionOf(812) },
  { id: 'g-815-gmax', dexId: 815, pokeApiSpriteId: 10210, releasedInPogo: true, shinyReleasedInPogo: false, region: regionOf(815) },
  { id: 'g-818-gmax', dexId: 818, pokeApiSpriteId: 10211, releasedInPogo: true, shinyReleasedInPogo: false, region: regionOf(818) },
  { id: 'g-823-gmax', dexId: 823, pokeApiSpriteId: 10212, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(823) },
  { id: 'g-826-gmax', dexId: 826, pokeApiSpriteId: 10213, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(826) },
  { id: 'g-834-gmax', dexId: 834, pokeApiSpriteId: 10214, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(834) },
  { id: 'g-839-gmax', dexId: 839, pokeApiSpriteId: 10215, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(839) },
  { id: 'g-841-gmax', dexId: 841, pokeApiSpriteId: 10216, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(841) },
  { id: 'g-842-gmax', dexId: 842, pokeApiSpriteId: 10217, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(842) },
  { id: 'g-844-gmax', dexId: 844, pokeApiSpriteId: 10218, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(844) },
  { id: 'g-849-gmax', dexId: 849, pokeApiSpriteId: 10219, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(849) },
  { id: 'g-851-gmax', dexId: 851, pokeApiSpriteId: 10220, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(851) },
  { id: 'g-858-gmax', dexId: 858, pokeApiSpriteId: 10221, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(858) },
  { id: 'g-861-gmax', dexId: 861, pokeApiSpriteId: 10222, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(861) },
  { id: 'g-869-gmax', dexId: 869, pokeApiSpriteId: 10223, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(869) },
  { id: 'g-879-gmax', dexId: 879, pokeApiSpriteId: 10224, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(879) },
  { id: 'g-884-gmax', dexId: 884, pokeApiSpriteId: 10225, releasedInPogo: true, shinyReleasedInPogo: true, region: regionOf(884) },
  { id: 'g-890-eternamax', dexId: 890, styleTag: 'eternamax', pokeApiSpriteId: 10190, releasedInPogo: false, shinyReleasedInPogo: false, region: regionOf(890) },
  {
    id: 'g-892-gmax',
    dexId: 892,
    pokeApiSpriteId: 10226,
    releasedInPogo: false,
    shinyReleasedInPogo: false,
    region: regionOf(892),
    forms: [
      { id: 'g-892-gmax-brusco', label: 'Estilo Brusco', shortTag: 'Brusco', pokeApiSpriteId: 10226 },
      { id: 'g-892-gmax-fluido', label: 'Estilo Fluido', shortTag: 'Fluido', pokeApiSpriteId: 10227 },
    ],
  },
];

export function getMegaFormSpriteUrl(
  form: MegaFormVariant,
  dexId: number,
  shiny = false
): string {
  if (isV4SpritesEnabled()) {
    return getV4MegaSpriteUrl(form.id, shiny);
  }
  if (!form.pokeApiSpriteId) return getPokemonSpriteUrl(dexId, shiny);
  return shiny
    ? `${POKEAPI_SPRITE_BASE}shiny/${form.pokeApiSpriteId}.png`
    : `${POKEAPI_SPRITE_BASE}${form.pokeApiSpriteId}.png`;
}

export function getMegaSpriteUrl(entry: MegaEntry, shiny = false): string {
  if (entry.forms && entry.forms.length > 0) {
    return getMegaFormSpriteUrl(entry.forms[0], entry.dexId, shiny);
  }
  if (isV4SpritesEnabled()) {
    return getV4MegaSpriteUrl(entry.id, shiny);
  }
  if (!entry.pokeApiSpriteId) return getPokemonSpriteUrl(entry.dexId, shiny);
  return shiny
    ? `${POKEAPI_SPRITE_BASE}shiny/${entry.pokeApiSpriteId}.png`
    : `${POKEAPI_SPRITE_BASE}${entry.pokeApiSpriteId}.png`;
}

export function getGigaFormSpriteUrl(
  form: GigaFormVariant,
  dexId: number,
  shiny = false
): string {
  if (isV4SpritesEnabled()) {
    return getV4GigaSpriteUrl(form.id, shiny);
  }
  if (!form.pokeApiSpriteId) return getPokemonSpriteUrl(dexId, shiny);
  return shiny
    ? `${POKEAPI_SPRITE_BASE}shiny/${form.pokeApiSpriteId}.png`
    : `${POKEAPI_SPRITE_BASE}${form.pokeApiSpriteId}.png`;
}

export function getGigaSpriteUrl(entry: GigaEntry, shiny = false): string {
  if (entry.forms && entry.forms.length > 0) {
    return getGigaFormSpriteUrl(entry.forms[0], entry.dexId, shiny);
  }
  if (isV4SpritesEnabled()) {
    return getV4GigaSpriteUrl(entry.id, shiny);
  }
  if (!entry.pokeApiSpriteId) return getPokemonSpriteUrl(entry.dexId, shiny);
  return shiny
    ? `${POKEAPI_SPRITE_BASE}shiny/${entry.pokeApiSpriteId}.png`
    : `${POKEAPI_SPRITE_BASE}${entry.pokeApiSpriteId}.png`;
}

export function getMegaFormDisplayLabel(labelEs: string, lang: AppLanguage): string {
  if (lang === 'es') return labelEs;
  const map: Record<string, { en: string; ja: string }> = {
    'Macho (♂)': { en: 'Male (♂)', ja: 'オス (♂)' },
    'Hembra (♀)': { en: 'Female (♀)', ja: 'メス (♀)' },
    'Forma Normal': { en: 'Standard Form', ja: '通常フォルム' },
    'Color Vetusto': { en: 'Original Color', ja: '500ねんまえのいろ' },
    'Forma Curvada': { en: 'Curly Form', ja: 'そったすがた' },
    'Forma Lánguida': { en: 'Droopy Form', ja: 'たれたすがた' },
    'Forma Recta': { en: 'Stretchy Form', ja: 'のびたすがた' },
    'Estilo Brusco': { en: 'Single Strike Style', ja: 'いちげきのかた' },
    'Estilo Fluido': { en: 'Rapid Strike Style', ja: 'れんげきのかた' },
  };
  const found = map[labelEs];
  if (!found) return labelEs;
  return lang === 'ja' ? found.ja : found.en;
}

export function isMegaEntryObtained(
  entry: MegaEntry,
  obtained: Record<string, boolean>
): boolean {
  if (entry.forms && entry.forms.length > 0) {
    return entry.forms.some((f) => Boolean(obtained[f.id])) || Boolean(obtained[entry.id]);
  }
  return Boolean(obtained[entry.id]);
}

export function getObtainedMegaFormCount(
  entry: MegaEntry,
  obtained: Record<string, boolean>
): number {
  if (!entry.forms || entry.forms.length === 0) return obtained[entry.id] ? 1 : 0;
  return entry.forms.filter((f) => Boolean(obtained[f.id])).length;
}

export function getEffectiveMegaLevel(
  entry: MegaEntry,
  megaLevels: Record<string, MegaLevel>
): MegaLevel {
  let maxLv: MegaLevel = megaLevels[entry.id] ?? 0;
  if (entry.forms) {
    for (const f of entry.forms) {
      const lv = megaLevels[f.id] ?? 0;
      if (lv > maxLv) maxLv = lv;
    }
  }
  return maxLv;
}

export function countObtainedMegaEntries(obtained: Record<string, boolean>): number {
  let count = 0;
  for (const m of MEGA_DEX_CATALOG) {
    if (isMegaEntryObtained(m, obtained)) count++;
  }
  return count;
}

export function isGigaEntryObtained(
  entry: GigaEntry,
  obtained: Record<string, boolean>
): boolean {
  if (entry.forms && entry.forms.length > 0) {
    return entry.forms.some((f) => Boolean(obtained[f.id])) || Boolean(obtained[entry.id]);
  }
  return Boolean(obtained[entry.id]);
}

export function getObtainedGigaFormCount(
  entry: GigaEntry,
  obtained: Record<string, boolean>
): number {
  if (!entry.forms || entry.forms.length === 0) return obtained[entry.id] ? 1 : 0;
  return entry.forms.filter((f) => Boolean(obtained[f.id])).length;
}

export function countObtainedGigaEntries(obtained: Record<string, boolean>): number {
  let count = 0;
  for (const g of GIGA_DEX_CATALOG) {
    if (isGigaEntryObtained(g, obtained)) count++;
  }
  return count;
}

export function getMegaDisplayName(entry: MegaEntry, lang: AppLanguage): string {
  const baseName = getLocalizedSpeciesNameById(entry.dexId, lang);
  if (entry.isPrimal) {
    if (lang === 'ja') return `ゲンシ${baseName}`;
    if (lang === 'en') return `Primal ${baseName}`;
    return `${baseName} Primigenio`;
  }
  const suffixMap: Record<string, { en: string; ja: string }> = {
    Eterna: { en: 'Eternal', ja: 'えいえん' },
    Vetusto: { en: 'Original', ja: '500年前' },
    Curvada: { en: 'Curly', ja: 'そった' },
    Lánguida: { en: 'Droopy', ja: 'たれた' },
    Recta: { en: 'Stretchy', ja: 'のびた' },
  };
  const localizedSuffix = entry.variantSuffix
    ? lang === 'ja'
      ? suffixMap[entry.variantSuffix]?.ja ?? entry.variantSuffix
      : lang === 'en'
        ? suffixMap[entry.variantSuffix]?.en ?? entry.variantSuffix
        : entry.variantSuffix
    : '';
  const suffix = localizedSuffix ? ` ${localizedSuffix}` : '';
  if (lang === 'ja') return `メガ${baseName}${suffix}`;
  return `Mega ${baseName}${suffix}`;
}

export function getGigaDisplayName(entry: GigaEntry, lang: AppLanguage): string {
  const baseName = getLocalizedSpeciesNameById(entry.dexId, lang);
  if (entry.styleTag === 'eternamax') {
    if (lang === 'ja') return `${baseName}（ムゲンダイマックス）`;
    if (lang === 'en') return `Eternamax ${baseName}`;
    return `${baseName} Dinamax Infinito`;
  }
  const styleLabel =
    entry.styleTag === 'brusco'
      ? lang === 'ja'
        ? '（いちげき）'
        : lang === 'en'
          ? ' (Single Strike)'
          : ' (Brusco)'
      : entry.styleTag === 'fluido'
        ? lang === 'ja'
          ? '（れんげき）'
          : lang === 'en'
            ? ' (Rapid Strike)'
            : ' (Fluido)'
        : '';
  if (lang === 'ja') return `キョダイ${baseName}${styleLabel}`;
  if (lang === 'en') return `G-Max ${baseName}${styleLabel}`;
  return `${baseName}${styleLabel}`;
}

export function getMegaUnavailableReason(
  entry: MegaEntry,
  category: FilterCategory
): 'unreleased' | 'shiny_locked' | null {
  if (!entry.releasedInPogo) return 'unreleased';
  if (category === 'shiny' && !isSpeciesShinyReleasedInPogo(entry.dexId)) {
    return 'shiny_locked';
  }
  return null;
}

export function getGigaUnavailableReason(
  entry: GigaEntry,
  category: FilterCategory
): 'unreleased' | 'shiny_locked' | null {
  if (!entry.releasedInPogo) return 'unreleased';
  if (category === 'shiny' && entry.shinyReleasedInPogo === false) {
    return 'shiny_locked';
  }
  return null;
}

export function getMegaLevelLabel(level: MegaLevel, lang: AppLanguage): string {
  if (lang === 'ja') {
    if (level === 1) return 'Lv.1 ベース';
    if (level === 2) return 'Lv.2 ハイ';
    if (level === 3) return 'Lv.3 マックス';
    if (level === 4) return 'Lv.4 スーパー';
    return '未登録';
  }
  if (lang === 'en') {
    if (level === 1) return 'Lv.1 Base';
    if (level === 2) return 'Lv.2 High';
    if (level === 3) return 'Lv.3 Max';
    if (level === 4) return 'Lv.4 Super';
    return 'Unregistered';
  }
  if (level === 1) return 'Nv.1 Base';
  if (level === 2) return 'Nv.2 Alto';
  if (level === 3) return 'Nv.3 Máx.';
  if (level === 4) return 'Nv.4 Super';
  return 'Sin reg.';
}
