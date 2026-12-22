/**
 * Real-world Pokémon GO regional spawn locations (in Spanish) for both
 * regional species (Pokédex) and regional-spawn forms (Oricorio, Furfrou, Flabébé, Shellos, etc.).
 */

export const REGIONAL_SPECIES_LOCATIONS: Record<number, string> = {
  83: 'Kanto: Asia Oriental (Japón, Corea, Taiwán) · Galar: Huevos 7 km',
  115: 'Australia',
  122: 'Kanto: Europa · Galar: Eventos / Investigación',
  128: 'Kanto: Norteamérica · Paldea Combate: España/Portugal · Ardiente: Hemisferio Oriental · Acuática: Hemisferio Occidental',
  214: 'Centroamérica, Sudamérica y sur de Florida/Texas',
  222: 'Johto: Zonas tropicales (Canarias, Caribe, SE Asia) · Galar: Huevos 7 km',
  313: 'Europa, Asia y Australia',
  314: 'América y África',
  324: 'India, Oriente Medio y Sudeste Asiático',
  335: 'Europa, Asia y Australia',
  336: 'América y África',
  337: 'Hemisferio Occidental (América)',
  338: 'Hemisferio Oriental (Europa, Asia, África, Oceanía)',
  357: 'África, Oriente Medio, Canarias y sur de España (Andalucía)',
  369: 'Nueva Zelanda e islas del Pacífico Sur',
  417: 'Canadá, Alaska y Rusia',
  422: 'Oeste (Rosa): Oeste meridiano Greenwich · Este (Azul): Este meridiano',
  423: 'Oeste (Rosa): Oeste meridiano Greenwich · Este (Azul): Este meridiano',
  439: 'Europa (Huevos 5 km)',
  441: 'Hemisferio Sur (Sudamérica, Sudáfrica, Australia, NZ)',
  455: 'Sureste de EE. UU. y Bahamas',
  480: 'Asia-Pacífico (Incursiones)',
  481: 'Europa, Oriente Medio, África e India (Incursiones)',
  482: 'América y Groenlandia (Incursiones)',
  511: 'Asia-Pacífico',
  512: 'Asia-Pacífico (evolución de Pansage)',
  513: 'Europa, Oriente Medio, África e India',
  514: 'Europa, Oriente Medio, África e India (evolución de Pansear)',
  515: 'América y Groenlandia',
  516: 'América y Groenlandia (evolución de Panpour)',
  538: 'América y África',
  539: 'Europa, Asia y Australia',
  550: 'Raya Roja: Hemisferio Oriental · Raya Azul: Occidental · Blanca: Rutas Mateo',
  556: 'Centroamérica, Sudamérica, México y sur de EE. UU.',
  561: 'Egipto, Grecia e Israel',
  626: 'Nueva York y alrededores (EE. UU.)',
  631: 'Europa, Asia y Australia',
  632: 'América y África',
  669: 'Roja: Europa/África · Amarilla: América · Azul: Asia-Pacífico',
  670: 'Roja: Europa/África · Amarilla: América · Azul: Asia-Pacífico',
  671: 'Roja: Europa/África · Amarilla: América · Azul: Asia-Pacífico',
  676: 'Cortes regionales (Rombo: Europa, Estrella: Asia, Señorita: América, Faraón: Egipto, Kabuki: Japón, Aristócrata: Francia)',
  701: 'México',
  707: 'Francia (y zonas fronterizas)',
  741: 'Apasionado: Europa/África · Animado: América · Plácido: Islas/Canarias · Refinado: Asia-Pacífico',
  764: 'Hawái',
  774: 'Núcleo Rojo: Hemisferio Norte · Núcleo Azul: Hemisferio Sur',
  795: 'Europa, Oriente Medio, África e India (Ultraente)',
  794: 'América y Groenlandia (Ultraente)',
  796: 'Asia-Pacífico (Ultraente)',
  797: 'Hemisferio Sur (Ultraente)',
  798: 'Hemisferio Norte (Ultraente)',
  805: 'Hemisferio Oriental (Ultraente)',
  806: 'Hemisferio Occidental (Ultraente)',
  874: 'Reino Unido e Irlanda',
  931: 'Plumaje Verde: Hemisferio Oriental · Plumaje Azul: Hemisferio Occidental',
  978: 'Curvada: Europa/África · Lánguida: América · Recta: Asia-Pacífico',
};

/**
 * Specific spawn locations per form variant ID (matches IDs generated in pokemonForms.ts).
 */
export const REGIONAL_FORM_LOCATIONS: Record<string, string> = {
  // Oricorio
  'f-741-apasionado': 'Europa, Oriente Medio y África',
  'f-741-animado': 'América',
  'f-741-placido': 'Islas de África, Asia, Pacífico, Caribe y Canarias',
  'f-741-refinado': 'Asia-Pacífico',

  // Flabébé, Floette, Florges
  'f-669-roja': 'Europa, Oriente Medio y África',
  'f-669-amarilla': 'América',
  'f-669-azul': 'Asia-Pacífico',
  'f-669-blanca': 'Global (rara)',
  'f-669-naranja': 'Global (rara)',
  'f-670-roja': 'Europa, Oriente Medio y África',
  'f-670-amarilla': 'América',
  'f-670-azul': 'Asia-Pacífico',
  'f-670-blanca': 'Global (rara)',
  'f-670-naranja': 'Global (rara)',
  'f-671-roja': 'Europa, Oriente Medio y África',
  'f-671-amarilla': 'América',
  'f-671-azul': 'Asia-Pacífico',
  'f-671-blanca': 'Global (rara)',
  'f-671-naranja': 'Global (rara)',

  // Shellos & Gastrodon
  'f-422-oeste': 'Hemisferio Occidental (Oeste meridiano Greenwich)',
  'f-422-este': 'Hemisferio Oriental (Este meridiano Greenwich)',
  'f-423-oeste': 'Hemisferio Occidental (Oeste meridiano Greenwich)',
  'f-423-este': 'Hemisferio Oriental (Este meridiano Greenwich)',

  // Basculin
  'f-550-roja': 'Hemisferio Oriental (Europa, Asia, África, Oceanía)',
  'f-550-azul': 'Hemisferio Occidental (América)',
  'f-550-blanca': 'Huevos 7 km de Mateo (Rutas) / Eventos',

  // Furfrou
  'f-676-salvaje': 'Global',
  'f-676-dama': 'Global',
  'f-676-caballero': 'Global',
  'f-676-corazon': 'Global (solo evento San Valentín)',
  'f-676-rombo': 'Europa, Oriente Medio y África',
  'f-676-estrella': 'Asia-Pacífico',
  'f-676-senorita': 'América',
  'f-676-aristocrata': 'Francia',
  'f-676-kabuki': 'Japón',
  'f-676-faraon': 'Egipto',

  // Tauros
  'f-128-kanto': 'Norteamérica',
  'f-128-paldea-combat': 'Península Ibérica (España y Portugal)',
  'f-128-paldea-blaze': 'Hemisferio Oriental (Europa, Asia, África)',
  'f-128-paldea-aqua': 'Hemisferio Occidental (América)',

  // Farfetch'd, Mr. Mime, Corsola
  'f-83-kanto': 'Asia Oriental (Japón, Corea del Sur, Taiwán)',
  'f-83-galar': 'Global (Huevos 7 km / Eventos)',
  'f-122-kanto': 'Europa',
  'f-122-galar': 'Global (Eventos / Investigación)',
  'f-222-johto': 'Zonas tropicales (Canarias, Caribe, SE Asia)',
  'f-222-galar': 'Global (Huevos 7 km / Rutas)',

  // Minior
  'f-774-rojo': 'Hemisferio Norte',
  'f-774-azul': 'Hemisferio Sur',

  // Squawkabilly
  'f-931-verde': 'Hemisferio Oriental (Europa, Asia, África, Oceanía)',
  'f-931-azul': 'Hemisferio Occidental (América)',

  // Tatsugiri
  'f-978-curvada': 'Europa, Oriente Medio y África',
  'f-978-languida': 'América',
  'f-978-recta': 'Asia-Pacífico',
};

export function getSpeciesLocationHint(dexId: number): string | undefined {
  return REGIONAL_SPECIES_LOCATIONS[dexId];
}

export function isGeographicRegionalSpecies(dexId: number): boolean {
  return Boolean(REGIONAL_SPECIES_LOCATIONS[dexId]);
}

export function getGeographicRegionalCount(): number {
  return Object.keys(REGIONAL_SPECIES_LOCATIONS).length;
}

export function getFormLocationHint(formId: string): string | undefined {
  return REGIONAL_FORM_LOCATIONS[formId];
}

export function applyLiveRegionalLocationsPatch(patch?: {
  species?: Record<string, string>;
  forms?: Record<string, string>;
}): number {
  if (!patch) return 0;
  let changes = 0;
  if (patch.species && typeof patch.species === 'object') {
    for (const [k, v] of Object.entries(patch.species)) {
      const dexId = Number(k);
      if (Number.isInteger(dexId) && dexId > 0 && typeof v === 'string' && v.trim()) {
        if (REGIONAL_SPECIES_LOCATIONS[dexId] !== v.trim()) {
          REGIONAL_SPECIES_LOCATIONS[dexId] = v.trim();
          changes++;
        }
      }
    }
  }
  if (patch.forms && typeof patch.forms === 'object') {
    for (const [k, v] of Object.entries(patch.forms)) {
      if (k.trim() && typeof v === 'string' && v.trim()) {
        if (REGIONAL_FORM_LOCATIONS[k.trim()] !== v.trim()) {
          REGIONAL_FORM_LOCATIONS[k.trim()] = v.trim();
          changes++;
        }
      }
    }
  }
  return changes;
}
