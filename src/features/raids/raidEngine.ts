import { POKEDEX_BY_ID } from '../../data/pokedex';
import { getCombatStats } from '../../data/pokemonCombatStats';
import { getPokemonSizeData, type PokemonTypeId } from '../../data/showcaseSizes';
import { computePokemonCp } from '../pvp/pvpRankEngine';
import { getCpmForLevel } from '../pvp/pvpCpmTable';

export interface RaidBossAnalysis {
  dexId: number;
  formId?: string;
  name: string;
  types: PokemonTypeId[];
  lv20MinCp: number;
  lv20HundoCp: number;
  lv25MinCp: number;
  lv25HundoCp: number;
  doubleWeaknesses: PokemonTypeId[];
  weaknesses: PokemonTypeId[];
  resistances: PokemonTypeId[];
}

export const TYPE_LABELS_ES: Record<PokemonTypeId, string> = {
  normal: 'Normal',
  fire: 'Fuego',
  water: 'Agua',
  electric: 'Eléctrico',
  grass: 'Planta',
  ice: 'Hielo',
  fighting: 'Lucha',
  poison: 'Veneno',
  ground: 'Tierra',
  flying: 'Volador',
  psychic: 'Psíquico',
  bug: 'Bicho',
  rock: 'Roca',
  ghost: 'Fantasma',
  dragon: 'Dragón',
  dark: 'Siniestro',
  steel: 'Acero',
  fairy: 'Hada',
};

const ALL_TYPES = Object.keys(TYPE_LABELS_ES) as PokemonTypeId[];

// Pokémon GO effectiveness multipliers: Super Effective = 1.6, Not Very Effective = 0.625, Immune = 0.390625
const SUPER_EFFECTIVE: Record<PokemonTypeId, PokemonTypeId[]> = {
  normal: [],
  fire: ['grass', 'ice', 'bug', 'steel'],
  water: ['fire', 'ground', 'rock'],
  electric: ['water', 'flying'],
  grass: ['water', 'ground', 'rock'],
  ice: ['grass', 'ground', 'flying', 'dragon'],
  fighting: ['normal', 'ice', 'rock', 'dark', 'steel'],
  poison: ['grass', 'fairy'],
  ground: ['fire', 'electric', 'poison', 'rock', 'steel'],
  flying: ['grass', 'fighting', 'bug'],
  psychic: ['fighting', 'poison'],
  bug: ['grass', 'psychic', 'dark'],
  rock: ['fire', 'ice', 'flying', 'bug'],
  ghost: ['psychic', 'ghost'],
  dragon: ['dragon'],
  dark: ['psychic', 'ghost'],
  steel: ['ice', 'rock', 'fairy'],
  fairy: ['fighting', 'dragon', 'dark'],
};

const RESISTED_BY: Record<PokemonTypeId, PokemonTypeId[]> = {
  normal: ['rock', 'steel'],
  fire: ['fire', 'water', 'rock', 'dragon'],
  water: ['water', 'grass', 'dragon'],
  electric: ['electric', 'grass', 'dragon'],
  grass: ['fire', 'grass', 'poison', 'flying', 'bug', 'dragon', 'steel'],
  ice: ['fire', 'water', 'ice', 'steel'],
  fighting: ['poison', 'flying', 'psychic', 'bug', 'fairy'],
  poison: ['poison', 'ground', 'rock', 'ghost'],
  ground: ['grass', 'bug'],
  flying: ['electric', 'rock', 'steel'],
  psychic: ['psychic', 'steel'],
  bug: ['fire', 'fighting', 'poison', 'flying', 'ghost', 'steel', 'fairy'],
  rock: ['fighting', 'ground', 'steel'],
  ghost: ['dark'],
  dragon: ['steel'],
  dark: ['fighting', 'dark', 'fairy'],
  steel: ['fire', 'water', 'electric', 'steel'],
  fairy: ['fire', 'poison', 'steel'],
};

const IMMUNE_TO: Record<PokemonTypeId, PokemonTypeId[]> = {
  normal: ['ghost'],
  fire: [],
  water: [],
  electric: ['ground'],
  grass: [],
  ice: [],
  fighting: ['ghost'],
  poison: ['steel'],
  ground: ['flying'],
  flying: [],
  psychic: ['dark'],
  bug: [],
  rock: [],
  ghost: ['normal'],
  dragon: ['fairy'],
  dark: [],
  steel: [],
  fairy: [],
};

function attackMultiplier(attackType: PokemonTypeId, defenseType: PokemonTypeId): number {
  if (IMMUNE_TO[attackType].includes(defenseType)) return 0.390625;
  if (SUPER_EFFECTIVE[attackType].includes(defenseType)) return 1.6;
  if (RESISTED_BY[attackType].includes(defenseType)) return 0.625;
  return 1.0;
}

export function analyzeRaidBoss(dexId: number, formId?: string): RaidBossAnalysis | null {
  const stats = getCombatStats(dexId, formId);
  if (!stats) return null;

  const cpm20 = getCpmForLevel(20);
  const cpm25 = getCpmForLevel(25);
  const sizeData = getPokemonSizeData(dexId);
  const types: PokemonTypeId[] = [sizeData.type1];
  if (sizeData.type2 && sizeData.type2 !== sizeData.type1) {
    types.push(sizeData.type2);
  }

  const doubleWeaknesses: PokemonTypeId[] = [];
  const weaknesses: PokemonTypeId[] = [];
  const resistances: PokemonTypeId[] = [];

  for (const atkType of ALL_TYPES) {
    let mult = 1.0;
    for (const defType of types) {
      mult *= attackMultiplier(atkType, defType);
    }
    if (mult >= 2.5) {
      doubleWeaknesses.push(atkType);
    } else if (mult >= 1.5) {
      weaknesses.push(atkType);
    } else if (mult <= 0.65) {
      resistances.push(atkType);
    }
  }

  return {
    dexId,
    formId,
    name: POKEDEX_BY_ID.get(dexId)?.name ?? `#${dexId}`,
    types,
    lv20MinCp: computePokemonCp(stats, 10, 10, 10, cpm20),
    lv20HundoCp: computePokemonCp(stats, 15, 15, 15, cpm20),
    lv25MinCp: computePokemonCp(stats, 10, 10, 10, cpm25),
    lv25HundoCp: computePokemonCp(stats, 15, 15, 15, cpm25),
    doubleWeaknesses,
    weaknesses,
    resistances,
  };
}
