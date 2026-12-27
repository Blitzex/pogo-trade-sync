import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  normalizeToken,
  type VivillonPattern,
} from '../../data/vivillon';

export interface PostcardVivillonMatch {
  locationText: string;
  senderName: string;
  pokestopName: string;
  confidence: 'exact' | 'possible';
  primary: VivillonPattern;
  alternatives: VivillonPattern[];
  reasonEs: string;
  reasonEn: string;
  learnedFromCorrection?: boolean;
}

const OVERRIDES_STORAGE_KEY = 'tradesync_postcard_vivillon_overrides_v1';
let runtimePostcardOverrides: Record<string, string> | null = null;

export function normalizePostcardLocationKey(locationText: string): string {
  return normalizeToken(locationText)
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, 120);
}

export function loadLearnedPostcardOverrides(): Record<string, string> {
  if (runtimePostcardOverrides) return runtimePostcardOverrides;
  try {
    if (typeof localStorage !== 'undefined') {
      const raw = localStorage.getItem(OVERRIDES_STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw) as unknown;
        if (parsed && typeof parsed === 'object') {
          runtimePostcardOverrides = { ...(parsed as Record<string, string>) };
          return runtimePostcardOverrides;
        }
      }
    }
  } catch {
    // ignore storage errors
  }
  runtimePostcardOverrides = {};
  return runtimePostcardOverrides;
}

export function saveLearnedPostcardOverride(locationText: string, patternId: string): void {
  const key = normalizePostcardLocationKey(locationText);
  if (!key || !VIVILLON_PATTERNS.some((p) => p.id === patternId)) return;
  const map = loadLearnedPostcardOverrides();
  map[key] = patternId;
  runtimePostcardOverrides = map;
  try {
    if (typeof localStorage !== 'undefined') {
      localStorage.setItem(OVERRIDES_STORAGE_KEY, JSON.stringify(map));
    }
  } catch {
    // ignore storage quota errors
  }
}

export function mergeRemotePostcardOverrides(remote: Record<string, string> | null | undefined): number {
  if (!remote || typeof remote !== 'object') return 0;
  const local = loadLearnedPostcardOverrides();
  let changed = 0;
  for (const [k, patternId] of Object.entries(remote)) {
    const cleanKey = normalizePostcardLocationKey(k);
    if (!cleanKey || !VIVILLON_PATTERNS.some((p) => p.id === patternId)) continue;
    if (local[cleanKey] !== patternId) {
      local[cleanKey] = patternId;
      changed++;
    }
  }
  if (changed > 0) {
    runtimePostcardOverrides = local;
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(OVERRIDES_STORAGE_KEY, JSON.stringify(local));
      }
    } catch {
      // ignore
    }
  }
  return changed;
}

interface GeoVivillonRule {
  tokens: string[];
  primaryId: string;
  altIds?: string[];
  confidence: 'exact' | 'possible';
  reasonEs: string;
  reasonEn: string;
}

function getPattern(id: string): VivillonPattern {
  return VIVILLON_PATTERNS.find((p) => p.id === id) ?? VIVILLON_PATTERNS[8];
}

/**
 * High-precision sub-region / state / city rules checked FIRST (before broad country fallbacks).
 * Whenever a province/state/country straddles a real Pokémon GO Vivillon border,
 * `confidence: 'possible'` and `altIds` explicitly report the possible patterns.
 */
const SUBREGION_RULES: GeoVivillonRule[] = [
  // --- SPAIN (precise split) ---
  {
    tokens: ['canarias', 'canary islands', 'tenerife', 'las palmas', 'gran canaria', 'lanzarote', 'fuerteventura', 'la palma', 'la gomera', 'el hierro'],
    primaryId: 'river',
    confidence: 'exact',
    reasonEs: 'Islas Canarias corresponde al motivo Oasis.',
    reasonEn: 'Canary Islands maps to River.',
  },
  {
    tokens: ['cataluna', 'catalunya', 'catalonia', 'barcelona', 'girona', 'gerona', 'lleida', 'lerida', 'tarragona', 'andorra'],
    primaryId: 'meadow',
    altIds: ['marine'],
    confidence: 'possible',
    reasonEs: 'Cataluña es principalmente Floral (con zonas fronterizas al sur/oeste en Marino).',
    reasonEn: 'Catalonia is primarily Meadow (with border areas near Marine).',
  },
  {
    tokens: ['andalucia', 'madrid', 'valencia', 'comunidad valenciana', 'galicia', 'pais vasco', 'euskadi', 'asturias', 'cantabria', 'murcia', 'extremadura', 'castilla', 'navarra', 'la rioja', 'baleares', 'mallorca', 'ibiza', 'menorca', 'ceuta', 'melilla', 'sevilla', 'malaga', 'fuengirola', 'marbella', 'cadiz', 'granada', 'cordoba', 'zaragoza', 'aragon', 'bilbao', 'alicante', 'vigo', 'coruna'],
    primaryId: 'marine',
    confidence: 'exact',
    reasonEs: 'España peninsular (salvo Cataluña), Baleares, Ceuta y Melilla son Marino.',
    reasonEn: 'Mainland Spain (outside Catalonia), Balearics, Ceuta & Melilla are Marine.',
  },

  // --- GERMANY (exact north/south split) ---
  {
    tokens: ['bayern', 'bavaria', 'baviera', 'munchen', 'munich', 'augsburg', 'nurnberg', 'nuremberg', 'regensburg', 'wurzburg', 'passau', 'brand'],
    primaryId: 'continental',
    altIds: ['meadow'],
    confidence: 'possible',
    reasonEs: 'Bayern (Baviera) cruza la frontera entre Continental (norte/este) y Floral (sur/Múnich).',
    reasonEn: 'Bavaria straddles the border between Continental (north/east) and Meadow (south/Munich).',
  },
  {
    tokens: ['baden-wurttemberg', 'baden wuerttemberg', 'stuttgart', 'freiburg', 'karlsruhe', 'heidelberg', 'saarland', 'rheinland-pfalz'],
    primaryId: 'meadow',
    altIds: ['continental'],
    confidence: 'possible',
    reasonEs: 'Suroeste de Alemania está en la transición entre Floral y Continental.',
    reasonEn: 'Southwest Germany sits on the transition between Meadow and Continental.',
  },
  {
    tokens: ['berlin', 'hamburg', 'hamburgo', 'bremen', 'niedersachsen', 'nordrhein-westfalen', 'koln', 'cologne', 'dusseldorf', 'dortmund', 'essen', 'frankfurt', 'hessen', 'sachsen', 'dresden', 'leipzig', 'schleswig-holstein', 'brandenburg', 'thuringen', 'mecklenburg'],
    primaryId: 'continental',
    confidence: 'exact',
    reasonEs: 'Norte y centro de Alemania corresponden a Continental.',
    reasonEn: 'Northern and central Germany map to Continental.',
  },

  // --- FRANCE (split Meadow / Continental / Marine) ---
  {
    tokens: ['paris', 'ile-de-france', 'lyon', 'auvergne', 'occitanie', 'toulouse', 'bordeaux', 'nouvelle-aquitaine', 'provence', 'marseille', 'nice', 'niza', 'bretagne', 'normandie', 'loire', 'bourgogne'],
    primaryId: 'meadow',
    confidence: 'exact',
    reasonEs: 'La mayor parte de Francia es Floral.',
    reasonEn: 'Most of France maps to Meadow.',
  },
  {
    tokens: ['hauts-de-france', 'lille', 'grand est', 'strasbourg', 'estrasburgo', 'alsace', 'metz'],
    primaryId: 'continental',
    altIds: ['meadow'],
    confidence: 'possible',
    reasonEs: 'Norte/noreste de Francia está en frontera entre Continental y Floral.',
    reasonEn: 'Northern/northeastern France sits between Continental and Meadow.',
  },

  // --- ITALY (north Meadow, center/south Marine) ---
  {
    tokens: ['lombardia', 'milan', 'milano', 'piemonte', 'torino', 'turin', 'veneto', 'venezia', 'venecia', 'trentino', 'alto adige', 'liguria', 'genova', 'valle d aosta'],
    primaryId: 'meadow',
    altIds: ['marine'],
    confidence: 'possible',
    reasonEs: 'Norte de Italia es principalmente Floral (con transición a Marino hacia el sur).',
    reasonEn: 'Northern Italy is primarily Meadow (transitioning to Marine further south).',
  },
  {
    tokens: ['roma', 'rome', 'lazio', 'napoli', 'napoles', 'campania', 'sicilia', 'palermo', 'catania', 'sardegna', 'cerdena', 'puglia', 'calabria', 'toscana', 'firenze', 'florencia', 'bologna', 'emilia-romagna'],
    primaryId: 'marine',
    confidence: 'exact',
    reasonEs: 'Centro y sur de Italia corresponden a Marino.',
    reasonEn: 'Central and southern Italy map to Marine.',
  },

  // --- JAPAN (3 distinct regions!) ---
  {
    tokens: ['hokkaido', 'sapporo', 'hakodate', 'asahikawa', 'aomori'],
    primaryId: 'tundra',
    confidence: 'exact',
    reasonEs: 'Hokkaido y extremo norte de Japón son Tundra.',
    reasonEn: 'Hokkaido & northernmost Japan map to Tundra.',
  },
  {
    tokens: ['okinawa', 'naha', 'ishigaki'],
    primaryId: 'monsoon',
    confidence: 'exact',
    reasonEs: 'Okinawa corresponde a Monzón.',
    reasonEn: 'Okinawa maps to Monsoon.',
  },
  {
    tokens: ['tokyo', 'tokio', 'osaka', 'kyoto', 'kioto', 'yokohama', 'nagoya', 'fukuoka', 'hiroshima', 'sendai', 'kobe', 'chiba', 'saitama', 'kanagawa', 'aichi', 'hyogo', 'shizuoka', 'nara', 'niigata', 'nagasaki', 'kumamoto'],
    primaryId: 'elegant',
    confidence: 'exact',
    reasonEs: 'Honshu, Kyushu y Shikoku (Japón principal) son Oriental.',
    reasonEn: 'Mainland Japan (Honshu, Kyushu, Shikoku) maps to Elegant.',
  },

  // --- USA (state-level precision!) ---
  {
    tokens: ['hawaii', 'hawai', 'honolulu', 'maui', 'oahu', 'kauai', 'guam', 'saipan'],
    primaryId: 'ocean',
    confidence: 'exact',
    reasonEs: 'Hawái y las islas del Pacífico son Océano.',
    reasonEn: 'Hawaii and Pacific Islands map to Ocean.',
  },
  {
    tokens: ['alaska', 'anchorage', 'fairbanks', 'juneau'],
    primaryId: 'icy-snow',
    altIds: ['polar'],
    confidence: 'possible',
    reasonEs: 'Alaska es Polar en el norte/interior y Taiga en zonas costeras del sur.',
    reasonEn: 'Alaska is Icy Snow in the north/interior and Polar along southern coasts.',
  },
  {
    tokens: ['new york', 'nueva york', 'massachusetts', 'boston', 'maine', 'vermont', 'new hampshire', 'connecticut', 'rhode island', 'michigan', 'minnesota', 'wisconsin', 'new jersey', 'pennsylvania', 'philadelphia', 'pittsburgh'],
    primaryId: 'polar',
    altIds: ['modern'],
    confidence: 'possible',
    reasonEs: 'Noreste y Grandes Lagos de EE. UU. son principalmente Taiga (borde sur con Moderno).',
    reasonEn: 'US Northeast & Great Lakes are primarily Polar (southern edge borders Modern).',
  },
  {
    tokens: ['miami', 'fort lauderdale', 'key west', 'naples', 'tampa', 'orlando', 'puerto rico', 'san juan', 'florida'],
    primaryId: 'archipelago',
    altIds: ['modern'],
    confidence: 'possible',
    reasonEs: 'Sur de Florida y Puerto Rico son Isleño (norte de Florida entra en Moderno).',
    reasonEn: 'South Florida & Puerto Rico are Archipelago (North Florida transitions to Modern).',
  },
  {
    tokens: ['california', 'los angeles', 'san francisco', 'san diego', 'oregon', 'portland', 'washington', 'seattle', 'nevada', 'las vegas', 'arizona', 'phoenix', 'utah', 'idaho', 'montana', 'wyoming', 'colorado', 'denver', 'new mexico', 'nuevo mexico'],
    primaryId: 'high-plains',
    confidence: 'exact',
    reasonEs: 'Costa oeste y estados montañosos de EE. UU. corresponden a Estepa.',
    reasonEn: 'US West Coast & Mountain West map to High Plains.',
  },
  {
    tokens: ['texas', 'dallas', 'houston', 'austin', 'san antonio', 'illinois', 'chicago', 'ohio', 'georgia', 'atlanta', 'north carolina', 'south carolina', 'virginia', 'maryland', 'indiana', 'tennessee', 'kentucky', 'alabama', 'louisiana', 'missouri', 'kansas', 'oklahoma', 'iowa', 'arkansas', 'mississippi', 'nebraska'],
    primaryId: 'modern',
    confidence: 'exact',
    reasonEs: 'Centro, este y sur de EE. UU. corresponden a Moderno.',
    reasonEn: 'Central, Eastern & Southern US map to Modern.',
  },

  // --- CANADA ---
  {
    tokens: ['yukon', 'nunavut', 'northwest territories', 'saskatoon', 'edmonton', 'winnipeg', 'alberta', 'manitoba', 'saskatchewan'],
    primaryId: 'icy-snow',
    altIds: ['polar'],
    confidence: 'possible',
    reasonEs: 'Norte y praderas de Canadá se reparten entre Polar y Taiga.',
    reasonEn: 'Northern & Prairie Canada split between Icy Snow and Polar.',
  },
  {
    tokens: ['ontario', 'toronto', 'ottawa', 'quebec', 'montreal', 'british columbia', 'vancouver', 'nova scotia', 'halifax', 'new brunswick'],
    primaryId: 'polar',
    altIds: ['icy-snow'],
    confidence: 'possible',
    reasonEs: 'Sur de Canadá es principalmente Taiga (zonas al norte pasan a Polar).',
    reasonEn: 'Southern Canada is primarily Polar (northern parts shift to Icy Snow).',
  },

  // --- BRAZIL ---
  {
    tokens: ['amazonas', 'manaus', 'para', 'belem', 'roraima', 'amapa', 'acre'],
    primaryId: 'jungle',
    confidence: 'exact',
    reasonEs: 'Norte de Brasil (Amazonia) corresponde a Jungla.',
    reasonEn: 'Northern Brazil (Amazon) maps to Jungle.',
  },
  {
    tokens: ['sao paulo', 'rio de janeiro', 'minas gerais', 'belo horizonte', 'brasilia', 'bahia', 'salvador', 'curitiba', 'parana', 'porto alegre', 'rio grande do sul', 'fortaleza', 'recife', 'pernambuco', 'santa catarina', 'goias'],
    primaryId: 'savanna',
    confidence: 'exact',
    reasonEs: 'Brasil centro y sur corresponden a Pantano.',
    reasonEn: 'Central & Southern Brazil map to Savanna.',
  },

  // --- AUSTRALIA ---
  {
    tokens: ['darwin', 'northern territory', 'cairns', 'townsville'],
    primaryId: 'sun',
    confidence: 'exact',
    reasonEs: 'Extremo norte tropical de Australia corresponde a Solar.',
    reasonEn: 'Tropical northern Australia maps to Sun.',
  },
  {
    tokens: ['sydney', 'sidney', 'melbourne', 'brisbane', 'perth', 'adelaide', 'canberra', 'hobart', 'new south wales', 'victoria', 'western australia', 'south australia', 'tasmania', 'queensland'],
    primaryId: 'river',
    altIds: ['sun'],
    confidence: 'exact',
    reasonEs: 'Australia (salvo el extremo norte tropical) corresponde a Oasis.',
    reasonEn: 'Australia (outside tropical far north) maps to River.',
  },

  // --- NORDICS ---
  {
    tokens: ['oslo', 'bergen', 'stavanger', 'trondheim', 'iceland', 'islandia', 'reykjavik', 'reikiavik', 'greenland', 'groenlandia'],
    primaryId: 'tundra',
    confidence: 'exact',
    reasonEs: 'Islandia, Groenlandia y sur/centro de Noruega son Tundra.',
    reasonEn: 'Iceland, Greenland & south/central Norway map to Tundra.',
  },
  {
    tokens: ['tromso', 'finland', 'finlandia', 'helsinki', 'tampere', 'oulu', 'rovaniemi', 'lapland', 'laponia'],
    primaryId: 'icy-snow',
    confidence: 'exact',
    reasonEs: 'Finlandia y norte ártico de Noruega/Suecia son Polar.',
    reasonEn: 'Finland & Arctic Norway/Sweden map to Icy Snow.',
  },

  // --- MEXICO ---
  {
    tokens: ['tijuana', 'mexicali', 'baja california', 'ciudad juarez', 'chihuahua', 'sonora', 'hermosillo'],
    primaryId: 'high-plains',
    altIds: ['sun'],
    confidence: 'possible',
    reasonEs: 'Norte fronterizo de México está entre Estepa y Solar.',
    reasonEn: 'Northern Mexican border sits between High Plains and Sun.',
  },
];

const COUNTRY_RULES: GeoVivillonRule[] = [
  {
    tokens: ['espana', 'spain'],
    primaryId: 'marine',
    altIds: ['meadow', 'river'],
    confidence: 'possible',
    reasonEs: 'España es Marino casi por completo (Cataluña: Floral · Canarias: Oasis).',
    reasonEn: 'Spain is mostly Marine (Catalonia: Meadow · Canary Islands: River).',
  },
  {
    tokens: ['portugal', 'greece', 'grecia', 'croatia', 'croacia', 'hungary', 'hungria', 'romania', 'rumania', 'bulgaria', 'chile', 'serbia', 'slovenia', 'eslovenia', 'albania', 'montenegro', 'bosnia'],
    primaryId: 'marine',
    confidence: 'exact',
    reasonEs: 'Esta región corresponde a Marino.',
    reasonEn: 'This country maps to Marine.',
  },
  {
    tokens: ['germany', 'alemania', 'deutschland'],
    primaryId: 'continental',
    altIds: ['meadow'],
    confidence: 'possible',
    reasonEs: 'Alemania es Continental en su mayoría y Floral en el sur/suroeste.',
    reasonEn: 'Germany is mostly Continental with Meadow in the south/southwest.',
  },
  {
    tokens: ['france', 'francia'],
    primaryId: 'meadow',
    altIds: ['continental', 'marine'],
    confidence: 'possible',
    reasonEs: 'Francia es mayormente Floral (norte: Continental · sur pirenaico: Marino).',
    reasonEn: 'France is mostly Meadow (north: Continental · SW border: Marine).',
  },
  {
    tokens: ['switzerland', 'suiza', 'schweiz', 'austria', 'osterreich', 'luxembourg', 'luxemburgo', 'monaco'],
    primaryId: 'meadow',
    confidence: 'exact',
    reasonEs: 'Zona alpina central corresponde a Floral.',
    reasonEn: 'Central Alpine Europe maps to Meadow.',
  },
  {
    tokens: ['italy', 'italia'],
    primaryId: 'marine',
    altIds: ['meadow'],
    confidence: 'possible',
    reasonEs: 'Italia es Marino en centro/sur y Floral en el norte.',
    reasonEn: 'Italy is Marine in center/south and Meadow in the north.',
  },
  {
    tokens: ['united kingdom', 'reino unido', 'england', 'inglaterra', 'scotland', 'escocia', 'wales', 'gales', 'ireland', 'irlanda', 'new zealand', 'nueva zelanda', 'london', 'londres', 'manchester', 'dublin', 'auckland', 'wellington'],
    primaryId: 'garden',
    confidence: 'exact',
    reasonEs: 'Reino Unido, Irlanda y Nueva Zelanda corresponden a Vergel.',
    reasonEn: 'UK, Ireland, and New Zealand map to Garden.',
  },
  {
    tokens: ['netherlands', 'paises bajos', 'holanda', 'belgium', 'belgica', 'poland', 'polonia', 'denmark', 'dinamarca', 'czech', 'chequia', 'republica checa', 'slovakia', 'eslovaquia', 'south korea', 'corea del sur', 'korea', 'seoul', 'seul', 'busan', 'amsterdam', 'brussels', 'bruselas', 'warsaw', 'varsovia', 'prague', 'praga', 'copenhagen', 'copenhague', 'argentina', 'buenos aires', 'uruguay', 'montevideo'],
    primaryId: 'continental',
    confidence: 'exact',
    reasonEs: 'Esta zona corresponde a Continental.',
    reasonEn: 'This region maps to Continental.',
  },
  {
    tokens: ['japan', 'japon', 'nippon'],
    primaryId: 'elegant',
    altIds: ['tundra', 'monsoon'],
    confidence: 'possible',
    reasonEs: 'Japón es Oriental casi en su totalidad (Hokkaido: Tundra · Okinawa: Monzón).',
    reasonEn: 'Japan is mostly Elegant (Hokkaido: Tundra · Okinawa: Monsoon).',
  },
  {
    tokens: ['united states', 'estados unidos', 'usa', 'ee uu'],
    primaryId: 'modern',
    altIds: ['high-plains', 'polar', 'archipelago', 'ocean'],
    confidence: 'possible',
    reasonEs: 'EE. UU. tiene varios motivos según el estado (Moderno este, Estepa oeste, Taiga noreste, Isleño sur Florida, Océano Hawái).',
    reasonEn: 'US spans multiple regions by state (Modern, High Plains, Polar, Archipelago, Ocean).',
  },
  {
    tokens: ['canada'],
    primaryId: 'polar',
    altIds: ['icy-snow'],
    confidence: 'possible',
    reasonEs: 'Canadá se reparte entre Taiga (sur) y Polar (norte/centro).',
    reasonEn: 'Canada splits between Polar (south) and Icy Snow (north/central).',
  },
  {
    tokens: ['sweden', 'suecia', 'stockholm', 'estocolmo', 'gothenburg'],
    primaryId: 'polar',
    altIds: ['icy-snow'],
    confidence: 'possible',
    reasonEs: 'Suecia es Taiga en el sur/centro y Polar en el norte.',
    reasonEn: 'Sweden is Polar in south/central and Icy Snow in the north.',
  },
  {
    tokens: ['norway', 'noruega'],
    primaryId: 'tundra',
    altIds: ['icy-snow', 'polar'],
    confidence: 'possible',
    reasonEs: 'Noruega es Tundra en la mayor parte y Polar en el extremo norte.',
    reasonEn: 'Norway is mostly Tundra with Icy Snow in the far north.',
  },
  {
    tokens: ['russia', 'rusia', 'moscow', 'moscu'],
    primaryId: 'continental',
    altIds: ['icy-snow', 'polar'],
    confidence: 'possible',
    reasonEs: 'Rusia es Continental en el oeste/sur y Polar/Taiga en el norte.',
    reasonEn: 'Russia is Continental in the west/south and Icy Snow/Polar in the north.',
  },
  {
    tokens: ['mexico', 'mejico', 'guadalajara', 'monterrey', 'cancun', 'cdmx', 'ciudad de mexico', 'guatemala', 'el salvador', 'honduras', 'nicaragua', 'belize', 'madagascar', 'zimbabwe', 'mozambique', 'zambia', 'botswana'],
    primaryId: 'sun',
    confidence: 'exact',
    reasonEs: 'Esta zona corresponde a Solar.',
    reasonEn: 'This region maps to Sun.',
  },
  {
    tokens: ['brazil', 'brasil', 'peru', 'lima', 'bolivia', 'paraguay'],
    primaryId: 'savanna',
    altIds: ['jungle'],
    confidence: 'possible',
    reasonEs: 'Principalmente Pantano (zonas amazónicas del norte son Jungla).',
    reasonEn: 'Primarily Savanna (northern Amazon regions are Jungle).',
  },
  {
    tokens: ['colombia', 'bogota', 'medellin', 'venezuela', 'ecuador', 'panama', 'costa rica', 'singapore', 'singapur', 'malaysia', 'malasia', 'indonesia', 'jakarta', 'bali', 'kenya', 'kenia', 'nigeria', 'ghana', 'uganda', 'tanzania'],
    primaryId: 'jungle',
    confidence: 'exact',
    reasonEs: 'Zona ecuatorial/tropical correspondiente a Jungla.',
    reasonEn: 'Equatorial/tropical region maps to Jungle.',
  },
  {
    tokens: ['india', 'taiwan', 'taipei', 'hong kong', 'thailand', 'tailandia', 'bangkok', 'vietnam', 'philippines', 'filipinas', 'manila', 'bangladesh', 'myanmar', 'cambodia', 'laos', 'nepal', 'sri lanka'],
    primaryId: 'monsoon',
    confidence: 'exact',
    reasonEs: 'Sudeste y sur de Asia corresponden a Monzón.',
    reasonEn: 'South & Southeast Asia map to Monsoon.',
  },
  {
    tokens: ['australia', 'south africa', 'sudafrica', 'johannesburg', 'cape town', 'ciudad del cabo', 'egypt', 'egipto', 'cairo', 'el cairo', 'morocco', 'marruecos', 'casablanca', 'algeria', 'argelia', 'tunisia', 'tunez', 'libya', 'namibia'],
    primaryId: 'river',
    confidence: 'exact',
    reasonEs: 'Norte/sur de África y Australia corresponden a Oasis.',
    reasonEn: 'North/South Africa & Australia map to River.',
  },
  {
    tokens: ['united arab emirates', 'emiratos arabes', 'dubai', 'abu dhabi', 'saudi arabia', 'arabia saudi', 'riyadh', 'qatar', 'doha', 'oman', 'kuwait', 'bahrain', 'barein', 'israel', 'tel aviv', 'jerusalem', 'jordan', 'jordania', 'lebanon', 'libano', 'iraq', 'yemen'],
    primaryId: 'sandstorm',
    confidence: 'exact',
    reasonEs: 'Oriente Medio corresponde a Desierto.',
    reasonEn: 'Middle East maps to Sandstorm.',
  },
  {
    tokens: ['cuba', 'dominican republic', 'republica dominicana', 'santo domingo', 'jamaica', 'bahamas', 'barbados', 'aruba', 'curacao', 'trinidad', 'haiti', 'cayman', 'bermuda', 'caribbean', 'caribe'],
    primaryId: 'archipelago',
    confidence: 'exact',
    reasonEs: 'El Caribe corresponde a Isleño.',
    reasonEn: 'The Caribbean maps to Archipelago.',
  },
  {
    tokens: ['fiji', 'fiyi', 'tahiti', 'french polynesia', 'polinesia', 'samoa', 'reunion', 'mauritius', 'mauricio', 'maldives', 'maldivas', 'seychelles', 'galapagos', 'new caledonia'],
    primaryId: 'ocean',
    confidence: 'exact',
    reasonEs: 'Islas oceánicas corresponden a Océano.',
    reasonEn: 'Oceanic islands map to Ocean.',
  },
  {
    tokens: ['turkey', 'turquia', 'istanbul', 'estambul', 'ankara', 'cyprus', 'chipre', 'armenia', 'georgia', 'azerbaijan'],
    primaryId: 'high-plains',
    altIds: ['marine'],
    confidence: 'possible',
    reasonEs: 'Turquía y Mediterráneo oriental suelen ser Estepa (costas occidentales pueden dar Marino).',
    reasonEn: 'Turkey & Eastern Med are mostly High Plains (western coasts can yield Marine).',
  },
];

function matchRuleList(normText: string, rules: GeoVivillonRule[]): GeoVivillonRule | null {
  const padded = ` ${normText} `;
  let bestRule: GeoVivillonRule | null = null;
  let bestTokenLen = 0;

  for (const rule of rules) {
    for (const tok of rule.tokens) {
      const nTok = normalizeToken(tok);
      if (nTok.length < 3) continue;
      if (padded.includes(` ${nTok} `) || (nTok.length >= 6 && normText.includes(nTok))) {
        if (nTok.length > bestTokenLen) {
          bestTokenLen = nTok.length;
          bestRule = rule;
        }
      }
    }
  }
  return bestRule;
}

function sanitizeHandleCandidate(raw: string): string {
  return raw.replace(/^[^A-Za-z0-9_.-]+|[^A-Za-z0-9_.-]+$/g, '').trim();
}

function isPostcardUiNoise(line: string): boolean {
  const n = normalizeToken(line);
  return (
    !n ||
    n === 'abrir' ||
    n === 'open' ||
    n === 'enviar' ||
    n === 'send' ||
    n === 'x' ||
    n.startsWith('saludos desde') ||
    n.startsWith('greetings from') ||
    /^\d{1,2}[:.]\d{2}/.test(line) ||
    /^\d{1,3}%?$/.test(line)
  );
}

/**
 * Resolves a postcard location string (or full OCR dump from a Pokémon GO Gift Postcard)
 * into its exact Vivillon pattern OR explicit primary + possible alternatives when near a border.
 * Optionally accepts `knownFriendNames` so sender nicknames are matched reliably even if ML Kit
 * reorders text blocks on tilted postcards.
 */
export function resolveVivillonFromPostcardText(
  rawText: string,
  knownFriendNames?: readonly string[]
): PostcardVivillonMatch | null {
  if (!rawText || rawText.trim().length < 2) return null;

  const rawLines = rawText
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter(Boolean);

  // Extract postcard fields if full OCR text was passed
  let pokestopName = '';
  let locationText = '';
  let senderName = '';

  const greetingsIdx = rawLines.findIndex((l) => {
    const n = normalizeToken(l);
    return n.startsWith('saludos desde') || n.startsWith('greetings from');
  });

  const cleanLines: string[] = [];
  let greetCleanIdx = -1;
  for (const l of rawLines) {
    const n = normalizeToken(l);
    if (n.startsWith('saludos desde') || n.startsWith('greetings from')) {
      greetCleanIdx = cleanLines.length;
      continue;
    }
    if (!isPostcardUiNoise(l)) {
      cleanLines.push(l);
    }
  }

  let locStartIdx = -1;
  let locEndIdx = -1;

  // 1. Prefer comma-containing location line after greeting, then fallback across all clean lines
  const searchFrom = greetCleanIdx >= 0 ? greetCleanIdx : 0;
  for (let pass = 0; pass < 2 && !locationText; pass++) {
    const start = pass === 0 ? searchFrom : 0;
    const endLimit = pass === 0 ? cleanLines.length : searchFrom;
    for (let i = start; i < endLimit; i++) {
      if (cleanLines[i].includes(',')) {
        let loc = cleanLines[i];
        let end = i;
        if (loc.endsWith(',') && i + 1 < cleanLines.length) {
          loc = `${loc} ${cleanLines[i + 1]}`;
          end = i + 1;
        }
        locationText = loc.replace(/\s+/g, ' ').trim();
        locStartIdx = i;
        locEndIdx = end;
        if (greetCleanIdx >= 0 && i > greetCleanIdx) {
          pokestopName = cleanLines.slice(greetCleanIdx, i).join(' ');
        }
        break;
      }
    }
  }

  // 2. Extract sender nickname:
  //    a) First check exact case-insensitive match against known tracked friend names
  if (knownFriendNames && knownFriendNames.length > 0) {
    const knownMap = new Map<string, string>();
    for (const name of knownFriendNames) {
      const clean = sanitizeHandleCandidate(name);
      if (clean.length >= 3) {
        knownMap.set(clean.toLowerCase(), name.trim());
      }
    }
    for (let i = 0; i < cleanLines.length; i++) {
      if (i >= locStartIdx && i <= locEndIdx) continue;
      const cand = sanitizeHandleCandidate(cleanLines[i]);
      const hit = knownMap.get(cand.toLowerCase());
      if (hit) {
        senderName = hit;
        break;
      }
    }
  }

  //    b) Fallback: single-word alphanumeric handle after location (typical bottom-right position)
  const isSenderHandleCandidate = (line: string): boolean => {
    const cand = sanitizeHandleCandidate(line);
    if (cand.length < 3 || cand.length > 24 || cand.includes(' ') || cand.includes(',')) {
      return false;
    }
    if (!/[A-Za-z]/.test(cand)) return false;
    const nCand = normalizeToken(cand);
    if (matchRuleList(nCand, SUBREGION_RULES) || matchRuleList(nCand, COUNTRY_RULES)) {
      return false;
    }
    return true;
  };

  if (!senderName && locEndIdx >= 0) {
    for (let i = cleanLines.length - 1; i > locEndIdx; i--) {
      if (isSenderHandleCandidate(cleanLines[i])) {
        senderName = sanitizeHandleCandidate(cleanLines[i]);
        break;
      }
    }
  }

  //    c) Fallback when ML Kit reordered the bottom-right sender block before location
  if (!senderName && greetingsIdx >= 0 && locStartIdx >= 0) {
    for (let i = cleanLines.length - 1; i >= 0; i--) {
      if (i >= locStartIdx && i <= locEndIdx) continue;
      if (greetCleanIdx >= 0 && i === greetCleanIdx && i < locStartIdx) continue; // likely PokéStop title
      if (isSenderHandleCandidate(cleanLines[i])) {
        senderName = sanitizeHandleCandidate(cleanLines[i]);
        break;
      }
    }
  }

  if (!locationText) {
    if (greetCleanIdx >= 0 && cleanLines.length > 0) {
      locationText = cleanLines.slice(greetCleanIdx).join(', ');
    } else {
      locationText = rawLines.join(', ');
    }
  }

  const cleanLocText = locationText || rawText.trim();
  const normLoc = normalizePostcardLocationKey(cleanLocText);

  // 0. Check user-confirmed / community-learned exact overrides FIRST!
  const learnedMap = loadLearnedPostcardOverrides();
  const exactLearnedId = learnedMap[normLoc];
  if (exactLearnedId && VIVILLON_PATTERNS.some((p) => p.id === exactLearnedId)) {
    return {
      locationText: cleanLocText,
      senderName,
      pokestopName,
      confidence: 'exact',
      primary: getPattern(exactLearnedId),
      alternatives: [],
      reasonEs: 'Confirmado por corrección guardada para esta ubicación.',
      reasonEn: 'Confirmed by saved correction for this location.',
      learnedFromCorrection: true,
    };
  }

  // 1. Check high-precision subregion/city rules next
  const subMatch = matchRuleList(normLoc, SUBREGION_RULES);
  const matched = subMatch ?? matchRuleList(normLoc, COUNTRY_RULES);
  if (!matched) return null;

  const primary = getPattern(matched.primaryId);
  const alternatives = (matched.altIds ?? [])
    .filter((id) => id !== primary.id)
    .map(getPattern);

  return {
    locationText: cleanLocText,
    senderName,
    pokestopName,
    confidence: matched.confidence,
    primary,
    alternatives,
    reasonEs: matched.reasonEs,
    reasonEn: matched.reasonEn,
  };
}

export function formatPostcardVivillonVerdict(
  match: PostcardVivillonMatch,
  lang: 'es' | 'en' = 'es'
): string {
  const primaryName = getVivillonLocalizedName(match.primary, lang);
  if (match.confidence === 'exact' || match.alternatives.length === 0) {
    return primaryName;
  }
  const altNames = match.alternatives.map((a) => getVivillonLocalizedName(a, lang)).join(' / ');
  return lang === 'en'
    ? `${primaryName} (possible: ${altNames})`
    : `${primaryName} (posible: ${altNames})`;
}
