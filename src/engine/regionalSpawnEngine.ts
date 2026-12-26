import type { PrivateGeoLocation } from '../types/appTypes';
import {
  VIVILLON_PATTERNS,
  normalizeToken,
  type VivillonPattern,
} from '../data/vivillon';
import { getAppLanguage } from '../i18n/es';

export type LocalRegionalAvailabilityKind = 'wild' | 'egg' | 'raid' | 'trim';

export interface LocalRegionalSpawn {
  dexId: number;
  formLabel?: string;
  /** Additional forms of the same species that spawn globally (not region-locked) */
  globalForms?: string;
  kind: LocalRegionalAvailabilityKind;
  note?: string;
}

export interface GeoPlaceSuggestion {
  label: string;
  subtitle: string;
  lat: number;
  lon: number;
  countryCode: string;
  admin1?: string;
}

/**
 * Offline fast-lookup table of common cities & Pokémon GO regional hotspots
 * (zero network required for instant matches; augmented online via Open-Meteo Geocoding).
 */
export const OFFLINE_GEO_PLACES: readonly GeoPlaceSuggestion[] = [
  // España (regiones clave de Pokémon GO: Península, Sur/Andalucía, Ceuta/Melilla, Canarias, Este meridiano, Frontera Francia)
  { label: 'Ceuta', subtitle: 'Ciudad Autónoma de Ceuta, España', lat: 35.889, lon: -5.32, countryCode: 'ES', admin1: 'Ceuta' },
  { label: 'Melilla', subtitle: 'Ciudad Autónoma de Melilla, España', lat: 35.292, lon: -2.938, countryCode: 'ES', admin1: 'Melilla' },
  { label: 'Madrid', subtitle: 'Comunidad de Madrid, España', lat: 40.416, lon: -3.703, countryCode: 'ES', admin1: 'Madrid' },
  { label: 'Barcelona', subtitle: 'Cataluña, España', lat: 41.387, lon: 2.168, countryCode: 'ES', admin1: 'Cataluña' },
  { label: 'Valencia', subtitle: 'Comunidad Valenciana, España', lat: 39.469, lon: -0.376, countryCode: 'ES', admin1: 'Comunidad Valenciana' },
  { label: 'Alicante', subtitle: 'Comunidad Valenciana, España', lat: 38.345, lon: -0.481, countryCode: 'ES', admin1: 'Comunidad Valenciana' },
  { label: 'Sevilla', subtitle: 'Andalucía, España', lat: 37.389, lon: -5.984, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Málaga', subtitle: 'Andalucía, España', lat: 36.721, lon: -4.421, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Cádiz', subtitle: 'Andalucía, España', lat: 36.527, lon: -6.288, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Algeciras', subtitle: 'Andalucía, España', lat: 36.14, lon: -5.456, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Granada', subtitle: 'Andalucía, España', lat: 37.177, lon: -3.598, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Córdoba', subtitle: 'Andalucía, España', lat: 37.888, lon: -4.779, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Almería', subtitle: 'Andalucía, España', lat: 36.834, lon: -2.463, countryCode: 'ES', admin1: 'Andalucía' },
  { label: 'Bilbao', subtitle: 'País Vasco, España', lat: 43.263, lon: -2.935, countryCode: 'ES', admin1: 'País Vasco' },
  { label: 'San Sebastián', subtitle: 'País Vasco, España (frontera Francia)', lat: 43.318, lon: -1.981, countryCode: 'ES', admin1: 'País Vasco' },
  { label: 'Girona', subtitle: 'Cataluña, España (frontera Francia)', lat: 41.979, lon: 2.821, countryCode: 'ES', admin1: 'Cataluña' },
  { label: 'Zaragoza', subtitle: 'Aragón, España', lat: 41.648, lon: -0.889, countryCode: 'ES', admin1: 'Aragón' },
  { label: 'A Coruña', subtitle: 'Galicia, España', lat: 43.362, lon: -8.411, countryCode: 'ES', admin1: 'Galicia' },
  { label: 'Murcia', subtitle: 'Región de Murcia, España', lat: 37.992, lon: -1.13, countryCode: 'ES', admin1: 'Murcia' },
  { label: 'Palma de Mallorca', subtitle: 'Islas Baleares, España', lat: 39.569, lon: 2.65, countryCode: 'ES', admin1: 'Islas Baleares' },
  { label: 'Tenerife', subtitle: 'Islas Canarias, España', lat: 28.463, lon: -16.251, countryCode: 'ES', admin1: 'Canarias' },
  { label: 'Las Palmas de Gran Canaria', subtitle: 'Islas Canarias, España', lat: 28.123, lon: -15.436, countryCode: 'ES', admin1: 'Canarias' },
  { label: 'Canarias', subtitle: 'Islas Canarias, España', lat: 28.291, lon: -16.629, countryCode: 'ES', admin1: 'Canarias' },

  // Europa & Mediterráneo
  { label: 'Lisboa', subtitle: 'Portugal', lat: 38.722, lon: -9.139, countryCode: 'PT', admin1: 'Lisboa' },
  { label: 'Oporto', subtitle: 'Portugal', lat: 41.157, lon: -8.629, countryCode: 'PT', admin1: 'Porto' },
  { label: 'París', subtitle: 'Francia', lat: 48.856, lon: 2.352, countryCode: 'FR', admin1: 'Île-de-France' },
  { label: 'Londres', subtitle: 'Reino Unido', lat: 51.507, lon: -0.128, countryCode: 'GB', admin1: 'England' },
  { label: 'Edimburgo', subtitle: 'Reino Unido', lat: 55.953, lon: -3.188, countryCode: 'GB', admin1: 'Scotland' },
  { label: 'Dublín', subtitle: 'Irlanda', lat: 53.349, lon: -6.26, countryCode: 'IE', admin1: 'Leinster' },
  { label: 'Roma', subtitle: 'Italia', lat: 41.902, lon: 12.496, countryCode: 'IT', admin1: 'Lazio' },
  { label: 'Berlín', subtitle: 'Alemania', lat: 52.52, lon: 13.405, countryCode: 'DE', admin1: 'Berlin' },
  { label: 'Atenas', subtitle: 'Grecia', lat: 37.983, lon: 23.727, countryCode: 'GR', admin1: 'Attica' },
  { label: 'El Cairo', subtitle: 'Egipto', lat: 30.044, lon: 31.235, countryCode: 'EG', admin1: 'Cairo' },
  { label: 'Tel Aviv', subtitle: 'Israel', lat: 32.085, lon: 34.781, countryCode: 'IL', admin1: 'Tel Aviv' },

  // América
  { label: 'Nueva York', subtitle: 'Estados Unidos', lat: 40.712, lon: -74.006, countryCode: 'US', admin1: 'New York' },
  { label: 'Miami', subtitle: 'Florida, Estados Unidos', lat: 25.761, lon: -80.191, countryCode: 'US', admin1: 'Florida' },
  { label: 'Orlando', subtitle: 'Florida, Estados Unidos', lat: 28.538, lon: -81.379, countryCode: 'US', admin1: 'Florida' },
  { label: 'Los Ángeles', subtitle: 'California, Estados Unidos', lat: 34.052, lon: -118.243, countryCode: 'US', admin1: 'California' },
  { label: 'Honolulu', subtitle: 'Hawái, Estados Unidos', lat: 21.306, lon: -157.858, countryCode: 'US', admin1: 'Hawaii' },
  { label: 'Anchorage', subtitle: 'Alaska, Estados Unidos', lat: 61.218, lon: -149.9, countryCode: 'US', admin1: 'Alaska' },
  { label: 'Edmonton', subtitle: 'Alberta, Canadá', lat: 53.546, lon: -113.493, countryCode: 'CA', admin1: 'Alberta' },
  { label: 'Toronto', subtitle: 'Ontario, Canadá', lat: 43.653, lon: -79.383, countryCode: 'CA', admin1: 'Ontario' },
  { label: 'Ciudad de México', subtitle: 'México', lat: 19.432, lon: -99.133, countryCode: 'MX', admin1: 'Ciudad de México' },
  { label: 'Bogotá', subtitle: 'Colombia', lat: 4.711, lon: -74.072, countryCode: 'CO', admin1: 'Bogotá' },
  { label: 'Lima', subtitle: 'Perú', lat: -12.046, lon: -77.042, countryCode: 'PE', admin1: 'Lima' },
  { label: 'Buenos Aires', subtitle: 'Argentina', lat: -34.603, lon: -58.381, countryCode: 'AR', admin1: 'Buenos Aires' },
  { label: 'Santiago', subtitle: 'Chile', lat: -33.448, lon: -70.669, countryCode: 'CL', admin1: 'Santiago' },
  { label: 'São Paulo', subtitle: 'Brasil', lat: -23.55, lon: -46.633, countryCode: 'BR', admin1: 'São Paulo' },

  // Asia-Pacífico y África
  { label: 'Tokio', subtitle: 'Japón', lat: 35.676, lon: 139.65, countryCode: 'JP', admin1: 'Tokyo' },
  { label: 'Seúl', subtitle: 'Corea del Sur', lat: 37.566, lon: 126.978, countryCode: 'KR', admin1: 'Seoul' },
  { label: 'Taipéi', subtitle: 'Taiwán', lat: 25.033, lon: 121.565, countryCode: 'TW', admin1: 'Taipei' },
  { label: 'Nueva Delhi', subtitle: 'India', lat: 28.613, lon: 77.209, countryCode: 'IN', admin1: 'Delhi' },
  { label: 'Bangkok', subtitle: 'Tailandia', lat: 13.756, lon: 100.501, countryCode: 'TH', admin1: 'Bangkok' },
  { label: 'Dubái', subtitle: 'Emiratos Árabes Unidos', lat: 25.204, lon: 55.27, countryCode: 'AE', admin1: 'Dubai' },
  { label: 'Sídney', subtitle: 'Australia', lat: -33.868, lon: 151.209, countryCode: 'AU', admin1: 'New South Wales' },
  { label: 'Auckland', subtitle: 'Nueva Zelanda', lat: -36.848, lon: 174.763, countryCode: 'NZ', admin1: 'Auckland' },
  { label: 'Ciudad del Cabo', subtitle: 'Sudáfrica', lat: -33.924, lon: 18.424, countryCode: 'ZA', admin1: 'Western Cape' },
];

export function searchOfflineGeoPlaces(query: string): GeoPlaceSuggestion[] {
  const q = normalizeToken(query);
  if (!q) return OFFLINE_GEO_PLACES.slice(0, 8);
  return OFFLINE_GEO_PLACES.filter(
    (p) => normalizeToken(p.label).includes(q) || normalizeToken(p.subtitle).includes(q)
  ).slice(0, 6);
}

/**
 * Searches any city/region worldwide via the free, keyless Open-Meteo Geocoding API
 * with instant offline fallback if unreachable.
 */
export async function searchGeoPlaces(query: string): Promise<GeoPlaceSuggestion[]> {
  const clean = query.trim();
  const offline = searchOfflineGeoPlaces(clean);
  if (clean.length < 2) return offline;

  try {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 4500);
    const apiLang = getAppLanguage() === 'en' ? 'en' : 'es';
    const url = `https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(clean)}&count=6&language=${apiLang}&format=json`;
    const res = await fetch(url, { signal: controller.signal });
    clearTimeout(timer);
    if (!res.ok) return offline;
    const data = (await res.json()) as {
      results?: Array<{
        name?: string;
        admin1?: string;
        country?: string;
        country_code?: string;
        latitude?: number;
        longitude?: number;
      }>;
    };
    const remote: GeoPlaceSuggestion[] = (data.results ?? [])
      .filter((r) => typeof r.name === 'string' && typeof r.latitude === 'number' && typeof r.longitude === 'number')
      .map((r) => ({
        label: r.name!,
        subtitle: [r.admin1, r.country].filter(Boolean).join(', ') || (r.country_code ?? ''),
        lat: Number(r.latitude!.toFixed(3)),
        lon: Number(r.longitude!.toFixed(3)),
        countryCode: (r.country_code || '').toUpperCase(),
        admin1: r.admin1,
      }));

    // Merge offline exact hits first, then deduplicate remote by label + country
    const merged: GeoPlaceSuggestion[] = [];
    const seen = new Set<string>();
    for (const item of [...offline, ...remote]) {
      const k = `${normalizeToken(item.label)}|${item.countryCode}|${Math.round(item.lat)}`;
      if (seen.has(k)) continue;
      seen.add(k);
      merged.push(item);
      if (merged.length >= 6) break;
    }
    return merged;
  } catch {
    return offline;
  }
}

/**
 * Computes the exact Pokémon GO real-world geographic regional species & forms
 * spawning at the given private coordinate (lat, lon, countryCode, admin1).
 */
export function getRegionalSpawnsForLocation(loc: PrivateGeoLocation): LocalRegionalSpawn[] {
  const { lat, lon } = loc;
  const cc = (loc.countryCode || '').toUpperCase();
  const admin = normalizeToken(loc.admin1 || '');
  const labelNorm = normalizeToken(loc.label || '');

  const out: LocalRegionalSpawn[] = [];
  const added = new Set<string>();
  const add = (
    dexId: number,
    formLabel?: string,
    kind: LocalRegionalAvailabilityKind = 'wild',
    note?: string,
    globalForms?: string
  ) => {
    const key = `${dexId}|${formLabel || ''}`;
    if (added.has(key)) return;
    added.add(key);
    out.push({ dexId, formLabel, globalForms, kind, note });
  };

  // Macro-regions (Pokémon GO geographic boundaries)
  const isCanaryIslands =
    (cc === 'ES' && lat >= 27.5 && lat <= 29.6 && lon >= -18.5 && lon <= -13.0) ||
    admin.includes('canarias') ||
    labelNorm.includes('tenerife') ||
    labelNorm.includes('las palmas') ||
    labelNorm.includes('canarias');

  const isSpanishNorthAfrica =
    (cc === 'ES' && !isCanaryIslands && lat < 36.0) ||
    admin.includes('ceuta') ||
    admin.includes('melilla') ||
    labelNorm.includes('ceuta') ||
    labelNorm.includes('melilla');

  const isHawaii =
    (cc === 'US' && lat >= 18.8 && lat <= 22.5 && lon >= -161.0 && lon <= -154.5) ||
    admin.includes('hawaii') ||
    admin.includes('hawai');

  const isAmericas = lon < -25 && !isHawaii; // Includes Greenland, North/Central/South America
  const isAsiaPacific = lon >= 66 && !isAmericas && !(cc === 'IN' || cc === 'PK' || cc === 'AE');

  // East vs West for Volbeat/Illumise, Zangoose/Seviper, Sawk/Throh, Heatmor/Durant
  // Pokémon GO splits Europe + Asia + Oceania vs Americas + Africa (note: Ceuta/Melilla/Canarias sit at the Europe-Africa border; Europe mainland & Ceuta get Europe pool, sub-Saharan Africa gets Africa pool)
  const isMainlandAfrica =
    lat < 35.0 && lon >= -18 && lon <= 52 && !isCanaryIslands && cc !== 'ES' && cc !== 'PT' && cc !== 'IL' && cc !== 'AE' && cc !== 'SA' && cc !== 'IN';
  const isEurope =
    !isCanaryIslands &&
    !isSpanishNorthAfrica &&
    ((lat >= 36.0 && lat <= 72.0 && lon >= -11.0 && lon <= 45.0) ||
      ['ES', 'PT', 'FR', 'GB', 'IE', 'DE', 'IT', 'NL', 'BE', 'CH', 'AT', 'PL', 'SE', 'NO', 'FI', 'DK', 'GR', 'CZ', 'RO', 'HU', 'HR', 'UA'].includes(cc));
  const isAustralia =
    cc === 'AU' || (lat >= -44.0 && lat <= -10.0 && lon >= 112.0 && lon <= 154.5);
  const isNewZealandFiji =
    cc === 'NZ' || cc === 'FJ' || (lat >= -47.5 && lat <= -15.5 && (lon >= 165.0 || lon <= -175.0));

  const isEuropeAsiaAustralia =
    (isEurope || isSpanishNorthAfrica || isAsiaPacific || isAustralia) &&
    !isMainlandAfrica &&
    !isAmericas;
  const isAmericasOrAfrica = isAmericas || isMainlandAfrica || isHawaii;

  // True prime-meridian split (Shellos) vs Pokémon GO Eastern/Western Hemisphere (Solrock/Lunatone, Basculin, Paldean Tauros, Squawkabilly, Stakataka/Blacephalon)
  // Note: In Pokémon GO, Spain/UK/Portugal are in the Eastern Hemisphere for Solrock/Basculin/Paldean Tauros/Squawkabilly/Stakataka,
  // while Shellos splits strictly at the Prime Meridian (lon = 0°: Madrid/Ceuta/London = West Sea Pink; Barcelona/Paris/Rome = East Sea Blue!).
  const isPogoEasternHemisphere = !isAmericas && !isHawaii;
  const isShellosEast = lon >= 0;
  const isNorthernHemisphere = lat >= 0;

  // --- Specific Country / Regional Exclusive Species ---

  // #83 Farfetch'd (East Asia: Japan, South Korea, Taiwan, Hong Kong)
  if (
    ['JP', 'KR', 'TW', 'HK', 'MO'].includes(cc) ||
    (lat >= 21.5 && lat <= 46.0 && lon >= 113.5 && lon <= 146.0)
  ) {
    add(83, 'Kanto');
  }

  // #115 Kangaskhan (Australia)
  if (isAustralia) {
    add(115);
  }

  // #122 Mr. Mime & #439 Mime Jr. (Europe, excluding Canary Islands)
  if (isEurope && !isCanaryIslands) {
    add(122, 'Kanto');
    add(439, undefined, 'egg', 'Huevos 5 km');
  }

  // #128 Tauros (Kanto: North America; Paldea Combat: Iberian Peninsula; Blaze: Eastern; Aqua: Western)
  if (
    (cc === 'US' && !isHawaii && lat >= 29.0 && lat <= 52.0) ||
    (cc === 'CA' && lat <= 52.5)
  ) {
    add(128, 'Kanto');
  }
  const isIberianPeninsula =
    ((cc === 'ES' || cc === 'PT' || cc === 'AD' || cc === 'GI') && !isCanaryIslands) ||
    (lat >= 35.1 && lat <= 43.9 && lon >= -9.6 && lon <= 3.5);
  if (isIberianPeninsula) {
    add(128, 'Paldea Combate', 'raid', 'Península Ibérica');
  }
  if (isPogoEasternHemisphere) {
    add(128, 'Paldea Ardiente', 'raid');
  } else {
    add(128, 'Paldea Acuática', 'raid');
  }

  // #214 Heracross (Mexico, Central & South America, South Florida & South Texas)
  if (
    (isAmericas && lat <= 29.0) ||
    cc === 'MX' ||
    ['BR', 'AR', 'CL', 'CO', 'PE', 'VE', 'EC', 'UY', 'PY', 'BO', 'CR', 'PA', 'GT', 'HN', 'SV', 'NI', 'CU', 'DO', 'PR'].includes(cc)
  ) {
    add(214);
  }

  // #222 Corsola (Tropical belt ~31°N to ~26°S, including Canary Islands)
  if (lat >= -26.5 && lat <= 31.2) {
    add(222, 'Johto');
  }

  // #313 Volbeat / #314 Illumise
  if (isEuropeAsiaAustralia) add(313);
  else if (isAmericasOrAfrica) add(314);
  else add(313); // Canary islands borderline defaults to Europe/Africa overlap

  // #324 Torkoal (India, SE Asia, UAE)
  if (
    ['IN', 'TH', 'MY', 'ID', 'VN', 'SG', 'KH', 'LA', 'MM', 'AE', 'OM', 'LK', 'BD', 'PK'].includes(cc) ||
    (lat >= -8.0 && lat <= 32.0 && lon >= 51.0 && lon <= 118.0 && !['CN', 'TW', 'HK'].includes(cc))
  ) {
    add(324);
  }

  // #335 Zangoose / #336 Seviper
  if (isEuropeAsiaAustralia) add(335);
  else add(336);

  // #337 Lunatone / #338 Solrock
  if (isPogoEasternHemisphere) add(338);
  else add(337);

  // #357 Tropius (Africa, Middle East/Levant, Malta, Canary Islands, Ceuta, Melilla, Southern Spain / Andalusia <= 37.95°N)
  const isSouthernSpainTropius =
    cc === 'ES' &&
    (isCanaryIslands ||
      lat <= 37.95 ||
      admin.includes('ceuta') ||
      admin.includes('melilla') ||
      admin.includes('andalucia'));
  if (
    isSouthernSpainTropius ||
    isMainlandAfrica ||
    ['MA', 'DZ', 'TN', 'LY', 'EG', 'ZA', 'KE', 'NG', 'GH', 'SN', 'MT', 'IL', 'JO', 'LB', 'CY', 'GI'].includes(cc) ||
    (lat >= -35.5 && lat <= 36.2 && lon >= -18.0 && lon <= 52.0 && !isAmericas)
  ) {
    add(357);
  }

  // #369 Relicanth (New Zealand, Fiji, South Pacific UTC+13)
  if (isNewZealandFiji) {
    add(369);
  }

  // #417 Pachirisu (Alaska, Northern Canada >= 52°N, Russia >= 52°N)
  if (
    (cc === 'US' && (admin.includes('alaska') || lat >= 54.0)) ||
    (cc === 'CA' && lat >= 52.0) ||
    (cc === 'RU' && lat >= 52.0)
  ) {
    add(417);
  }

  // #422 Shellos & #423 Gastrodon (rotated across the Prime Meridian 0°: West of 0° gets East/Blue, East of 0° gets West/Pink)
  add(422, isShellosEast ? 'Oeste (Rosa)' : 'Este (Azul)');
  add(423, isShellosEast ? 'Oeste (Rosa)' : 'Este (Azul)');

  // #441 Chatot (Southern Hemisphere)
  if (!isNorthernHemisphere) {
    add(441);
  }

  // #455 Carnivine (Southeastern US & Bahamas)
  if (
    cc === 'BS' ||
    (cc === 'US' && lat >= 24.5 && lat <= 36.8 && lon >= -88.5 && lon <= -75.0)
  ) {
    add(455);
  }

  // #480 Uxie / #481 Mesprit / #482 Azelf (Lake Trio — Raids & rare wild)
  if (isAsiaPacific || isAustralia || isNewZealandFiji) add(480, undefined, 'raid');
  else if (isAmericas || isHawaii) add(482, undefined, 'raid');
  else add(481, undefined, 'raid');

  // #511 Pansage / #513 Pansear / #515 Panpour (+ evolutions)
  if (isAsiaPacific || isAustralia || isNewZealandFiji) {
    add(511);
    add(512);
  } else if (isAmericas || isHawaii) {
    add(515);
    add(516);
  } else {
    add(513);
    add(514);
  }

  // #538 Throh / #539 Sawk
  if (isEuropeAsiaAustralia) add(539);
  else add(538);

  // #550 Basculin (Red-striped Eastern / Blue-striped Western + global White-striped via Mateo)
  add(
    550,
    isPogoEasternHemisphere ? 'Raya Roja' : 'Raya Azul',
    'wild',
    undefined,
    'Raya Blanca (Rutas Mateo)'
  );

  // #556 Maractus (Southern US, Mexico, Central America, Caribbean, South America)
  if (isAmericas && lat <= 31.5) {
    add(556);
  }

  // #561 Sigilyph (Egypt, Greece, Israel)
  if (
    ['EG', 'GR', 'IL', 'CY'].includes(cc) ||
    (lat >= 22.0 && lat <= 41.5 && lon >= 19.5 && lon <= 36.0)
  ) {
    add(561);
  }

  // #626 Bouffalant (New York Tri-State & surrounding area)
  if (cc === 'US' && lat >= 38.5 && lat <= 42.5 && lon >= -77.8 && lon <= -71.5) {
    add(626);
  }

  // #631 Heatmor / #632 Durant
  if (isEuropeAsiaAustralia) add(631);
  else add(632);

  // #669 Flabébé / #670 Floette / #671 Florges (+ global rare White & Orange)
  const flabebeForm =
    isAsiaPacific || isAustralia || isNewZealandFiji
      ? 'Flor Azul'
      : isAmericas || isHawaii
        ? 'Flor Amarilla'
        : 'Flor Roja';
  add(669, flabebeForm, 'wild', undefined, 'Blanca, Naranja');
  add(670, flabebeForm, 'wild', undefined, 'Blanca, Naranja');
  add(671, flabebeForm, 'wild', undefined, 'Blanca, Naranja');

  // #676 Furfrou regional trims (+ global trims Salvaje, Dama, Caballero)
  const furfrouTrims: string[] = [];
  if (isAsiaPacific || isAustralia || isNewZealandFiji) furfrouTrims.push('Estrella');
  else if (isAmericas || isHawaii) furfrouTrims.push('Señorita');
  else furfrouTrims.push('Rombo');
  if (cc === 'FR') furfrouTrims.push('Aristócrata');
  if (cc === 'JP') furfrouTrims.push('Kabuki');
  if (cc === 'EG') furfrouTrims.push('Faraón');
  add(676, furfrouTrims.join(' / '), 'trim', undefined, 'Salvaje, Dama, Caballero');

  // #701 Hawlucha (Mexico & immediate border)
  if (cc === 'MX' || (lat >= 14.5 && lat <= 32.6 && lon >= -117.2 && lon <= -86.7)) {
    add(701);
  }

  // #707 Klefki (France + border zone: northern Spain border, southern England coast, Belgium, Switzerland)
  const isFranceBorderKlefki =
    cc === 'FR' ||
    cc === 'MC' ||
    cc === 'LU' ||
    cc === 'BE' ||
    (lat >= 41.8 && lat <= 51.2 && lon >= -5.2 && lon <= 8.5);
  if (isFranceBorderKlefki) {
    add(707);
  }

  // #741 Oricorio
  const isOricorioPauIsland =
    isCanaryIslands ||
    isHawaii ||
    ['CU', 'DO', 'PR', 'JM', 'BS', 'MG', 'MU', 'RE', 'CV', 'PH', 'ID', 'FJ', 'PF'].includes(cc);
  if (isOricorioPauIsland) {
    add(741, 'Plácido');
  } else if (isAsiaPacific || isAustralia || isNewZealandFiji) {
    add(741, 'Refinado');
  } else if (isAmericas) {
    add(741, 'Animado');
  } else {
    add(741, 'Apasionado');
  }

  // #764 Comfey (Hawaii)
  if (isHawaii) {
    add(764);
  }

  // #774 Minior (Northern Red vs Southern Blue + remaining rainbow cores)
  add(
    774,
    isNorthernHemisphere ? 'Núcleo Rojo' : 'Núcleo Azul',
    'wild',
    undefined,
    'Naranja, Amarillo, Verde, Añil, Violeta'
  );

  // Ultra Beasts (Raids)
  if (isAsiaPacific || isAustralia || isNewZealandFiji) add(796, undefined, 'raid');
  else if (isAmericas || isHawaii) add(794, undefined, 'raid');
  else add(795, undefined, 'raid');

  add(isNorthernHemisphere ? 798 : 797, undefined, 'raid');
  add(isPogoEasternHemisphere ? 805 : 806, undefined, 'raid');

  // #874 Stonjourner (UK & Ireland)
  if (cc === 'GB' || cc === 'IE' || (lat >= 49.8 && lat <= 60.9 && lon >= -10.5 && lon <= 1.8)) {
    add(874);
  }

  // #931 Squawkabilly (Eastern Green vs Western Blue + global Yellow & White)
  add(
    931,
    isPogoEasternHemisphere ? 'Plumaje Verde' : 'Plumaje Azul',
    'wild',
    undefined,
    'Amarillo, Blanco'
  );

  // #978 Tatsugiri (Curly EMEA, Droopy Americas, Stretchy Asia-Pacific)
  const tatsugiriForm =
    isAsiaPacific || isAustralia || isNewZealandFiji
      ? 'Forma Recta'
      : isAmericas || isHawaii
        ? 'Forma Lánguida'
        : 'Forma Curvada';
  add(978, tatsugiriForm);

  return out.sort((a, b) => a.dexId - b.dexId);
}

function getPatternById(id: string): VivillonPattern {
  return VIVILLON_PATTERNS.find((p) => p.id === id) ?? VIVILLON_PATTERNS[8]; // fallback Marine
}

/**
 * Estimates the official Pokémon GO Vivillon postcard pattern produced by PokéStops/Gyms
 * at the given private city/coordinate (used in Profile & Pokédex → Regionales).
 */
export function getVivillonPatternForLocation(loc: PrivateGeoLocation): VivillonPattern {
  const { lat, lon } = loc;
  const cc = (loc.countryCode || '').toUpperCase();
  const admin = normalizeToken(loc.admin1 || '');
  const label = normalizeToken(loc.label || '');

  // Spain special splits: Canary Islands = Oasis (River), Catalonia = Floral (Meadow), rest including Ceuta/Melilla/Madrid = Marino (Marine)
  const isCanary =
    (cc === 'ES' && lat >= 27.5 && lat <= 29.6 && lon <= -13.0) ||
    admin.includes('canarias') ||
    label.includes('tenerife') ||
    label.includes('las palmas') ||
    label.includes('canarias');
  if (isCanary) return getPatternById('river');
  if (
    cc === 'ES' &&
    (admin.includes('catalu') || label.includes('barcelona') || label.includes('girona'))
  ) {
    return getPatternById('meadow');
  }
  if (cc === 'ES' || cc === 'PT' || cc === 'GR' || cc === 'HR' || cc === 'HU' || cc === 'RO' || cc === 'BG') {
    return getPatternById('marine');
  }

  // Hawaii / Reunion / Pacific Islands -> Océano
  const isHawaii =
    (cc === 'US' && lat >= 18.8 && lat <= 22.5 && lon <= -154.5) ||
    admin.includes('hawaii') ||
    admin.includes('hawai');
  if (isHawaii || cc === 'RE' || cc === 'PF' || cc === 'FJ' || cc === 'GU') {
    return getPatternById('ocean');
  }

  // Japan: Hokkaido -> Tundra, rest -> Oriental (Elegant)
  if (cc === 'JP') {
    return lat >= 41.5 ? getPatternById('tundra') : getPatternById('elegant');
  }

  // UK, Ireland, New Zealand -> Vergel (Garden)
  if (cc === 'GB' || cc === 'IE' || cc === 'NZ') {
    return getPatternById('garden');
  }

  // France, Switzerland, Austria, Luxembourg -> Floral (Meadow)
  if (cc === 'FR' || cc === 'CH' || cc === 'AT' || cc === 'LU' || cc === 'MC') {
    return getPatternById('meadow');
  }
  if (cc === 'IT') {
    return lat >= 43.5 ? getPatternById('meadow') : getPatternById('marine');
  }

  // Nordics & Arctic
  if (cc === 'IS') return getPatternById('tundra');
  if (cc === 'FI') return getPatternById('icy-snow');
  if (cc === 'NO') return lat >= 65.0 ? getPatternById('icy-snow') : getPatternById('tundra');
  if (cc === 'SE') return lat >= 63.0 ? getPatternById('icy-snow') : getPatternById('polar');
  if (cc === 'RU') return lat >= 60.0 ? getPatternById('icy-snow') : getPatternById('continental');

  // Central Europe & South Korea -> Continental
  if (['DE', 'BE', 'NL', 'PL', 'DK', 'CZ', 'SK', 'KR'].includes(cc)) {
    return getPatternById('continental');
  }

  // Middle East -> Desierto (Sandstorm)
  if (['AE', 'SA', 'OM', 'QA', 'KW', 'BH', 'IL', 'JO', 'LB', 'YE', 'SO'].includes(cc)) {
    return getPatternById('sandstorm');
  }

  // Egypt, South Africa, Morocco, Australia (non-tropical) -> Oasis (River)
  if (['EG', 'ZA', 'MA', 'DZ', 'TN', 'LY', 'NA', 'BW'].includes(cc)) {
    return getPatternById('river');
  }
  if (cc === 'AU') {
    return lat >= -20.0 ? getPatternById('sun') : getPatternById('river');
  }

  // Monsoon Asia
  if (['IN', 'TW', 'HK', 'MO', 'TH', 'VN', 'KH', 'LA', 'MM', 'BD', 'LK', 'PH'].includes(cc)) {
    return getPatternById('monsoon');
  }

  // Jungle SE Asia & Equatorial Americas/Africa
  if (['SG', 'MY', 'ID', 'CO', 'EC', 'PA', 'VE', 'GY', 'SR', 'KE', 'NG', 'GH', 'CM', 'UG'].includes(cc)) {
    return getPatternById('jungle');
  }

  // Caribbean -> Isleño (Archipelago)
  if (['CU', 'DO', 'PR', 'JM', 'BS', 'HT', 'BB', 'TT', 'LC'].includes(cc)) {
    return getPatternById('archipelago');
  }

  // Mexico & Central America
  if (cc === 'MX') {
    return lat >= 25.0 ? getPatternById('high-plains') : getPatternById('sun');
  }
  if (['GT', 'CR', 'HN', 'SV', 'NI', 'BZ'].includes(cc)) {
    return getPatternById('sun');
  }

  // South America
  if (['BR', 'PE', 'UY', 'PY', 'BO'].includes(cc)) return getPatternById('savanna');
  if (cc === 'CL') return lat <= -45.0 ? getPatternById('polar') : getPatternById('marine');
  if (cc === 'AR') return lat >= -31.0 ? getPatternById('savanna') : getPatternById('continental');

  // Canada
  if (cc === 'CA') {
    if (lat >= 58.0) return getPatternById('icy-snow');
    if (lon <= -100.0) return getPatternById('high-plains');
    return getPatternById('polar');
  }

  // United States
  if (cc === 'US') {
    if (admin.includes('alaska') || lat >= 54.0) return getPatternById('icy-snow');
    if (lat <= 27.5 && lon >= -83.0) return getPatternById('archipelago'); // South Florida (Miami)
    if (lon <= -102.0) return getPatternById('high-plains'); // West US
    if (lat >= 40.0 && lon >= -85.0) return getPatternById('polar'); // Northeast US (New York, New England)
    return getPatternById('modern'); // Central & Southeast US
  }

  // Coordinate fallback for any other location on Earth
  if (lat >= 60.0) return getPatternById('icy-snow');
  if (lon < -25) return lat >= 0 ? getPatternById('modern') : getPatternById('savanna');
  if (lon >= 66) return lat >= 0 ? getPatternById('monsoon') : getPatternById('river');
  return lat >= 35 ? getPatternById('marine') : getPatternById('river');
}
