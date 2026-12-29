/**
 * TradeSync PG — Free-Tier Cloudflare Workers + D1 Backend
 * Dedicated Friends, Private Accounts (E2EE Vaults), Live Events/Catalog, Vivillon Directory & Dev Tools.
 */

export interface Env {
  DB: D1Database;
  ADMIN_TOKEN?: string;
  CATALOG_FALLBACK_URL?: string;
}

const CORS_HEADERS: Record<string, string> = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, PUT, PATCH, DELETE, OPTIONS',
  'Access-Control-Allow-Headers':
    'Content-Type, Authorization, X-Trainer-Username, X-Trainer-Profile-Id, X-App-Version, X-Device-Platform, X-Device-Label',
  'Access-Control-Expose-Headers': 'X-Server-Time',
};

const THIRTY_DAYS_MS = 30 * 24 * 60 * 60 * 1000;
const NINETY_DAYS_MS = 90 * 24 * 60 * 60 * 1000;
const MAX_TELEMETRY_ROWS = 20_000;
const PBKDF2_ITERATIONS = 100_000;

function bytesToHex(bytes: Uint8Array): string {
  return Array.from(bytes)
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
}

function hexToBytes(hex: string): Uint8Array {
  const out = new Uint8Array(hex.length / 2);
  for (let i = 0; i < out.length; i++) {
    out[i] = parseInt(hex.slice(i * 2, i * 2 + 2), 16);
  }
  return out;
}

function constantTimeEqualHex(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) {
    diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  }
  return diff === 0;
}

async function sha256Hex(input: string): Promise<string> {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(input));
  return bytesToHex(new Uint8Array(digest));
}

async function hashPasswordPbkdf2(password: string, saltHex: string): Promise<string> {
  const keyMat = await crypto.subtle.importKey(
    'raw',
    new TextEncoder().encode(password),
    { name: 'PBKDF2' },
    false,
    ['deriveBits']
  );
  const bits = await crypto.subtle.deriveBits(
    {
      name: 'PBKDF2',
      salt: hexToBytes(saltHex),
      iterations: PBKDF2_ITERATIONS,
      hash: 'SHA-256',
    },
    keyMat,
    256
  );
  return bytesToHex(new Uint8Array(bits));
}

function generateRandomHex(byteLen = 16): string {
  const buf = new Uint8Array(byteLen);
  crypto.getRandomValues(buf);
  return bytesToHex(buf);
}

function normalizeUsername(raw: string): string {
  return raw
    .trim()
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9_.-]/g, '')
    .slice(0, 32);
}

async function createSessionForUser(env: Env, normalizedUsername: string): Promise<string> {
  const rawToken = generateRandomHex(32);
  const tokenHash = await sha256Hex(rawToken);
  const now = Date.now();
  await env.DB.prepare('DELETE FROM auth_sessions WHERE expires_at < ?').bind(now).run();
  await env.DB.prepare(
    'INSERT INTO auth_sessions (token_hash, normalized_username, expires_at, created_at) VALUES (?, ?, ?, ?)'
  )
    .bind(tokenHash, normalizedUsername, now + NINETY_DAYS_MS, now)
    .run();
  return rawToken;
}

async function resolveAuthenticatedUser(
  request: Request,
  env: Env
): Promise<{ normalizedUsername: string; tokenHash: string } | null> {
  const auth = request.headers.get('Authorization') || '';
  if (!auth.startsWith('Bearer ')) return null;
  const rawToken = auth.slice(7).trim();
  if (!rawToken || rawToken.length < 32) return null;
  const tokenHash = await sha256Hex(rawToken);
  const row = await env.DB.prepare(
    'SELECT normalized_username, expires_at FROM auth_sessions WHERE token_hash = ?'
  )
    .bind(tokenHash)
    .first<{ normalized_username: string; expires_at: number }>();
  if (!row || row.expires_at < Date.now()) return null;
  return { normalizedUsername: row.normalized_username, tokenHash };
}

function jsonResponse(body: unknown, status = 200, extraHeaders?: Record<string, string>): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'X-Server-Time': String(Date.now()),
      ...CORS_HEADERS,
      ...extraHeaders,
    },
  });
}

function isAuthorizedAdmin(request: Request, env: Env): boolean {
  const expected = env.ADMIN_TOKEN?.trim();
  if (!expected) return false;
  const auth = request.headers.get('Authorization') || '';
  return auth === `Bearer ${expected}`;
}

function safeSegment(raw: string): string {
  return decodeURIComponent(raw)
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9_-]/g, '-')
    .slice(0, 80);
}

function generateCleanFriendCode(): string {
  const bytes = new Uint8Array(8);
  crypto.getRandomValues(bytes);
  const digits = Array.from(bytes, (b) => String(b % 10)).join('');
  return `${digits.slice(0, 4)}-${digits.slice(4, 8)}`;
}

function normalizeFriendCodeInput(raw: string): string {
  const digits = raw.replace(/\D/g, '');
  if (digits.length === 8) {
    return `${digits.slice(0, 4)}-${digits.slice(4, 8)}`;
  }
  return '';
}

function canonicalFriendPair(a: string, b: string): [string, string] {
  return a < b ? [a, b] : [b, a];
}

async function resolveFriendCaller(
  request: Request,
  env: Env
): Promise<{ normalizedUsername: string; displayUsername: string; profileId: string } | null> {
  const auth = await resolveAuthenticatedUser(request, env);
  if (auth) {
    const acc = await env.DB.prepare(
      'SELECT display_username, profile_id FROM user_accounts WHERE normalized_username = ?'
    )
      .bind(auth.normalizedUsername)
      .first<{ display_username: string; profile_id: string }>();
    if (acc) {
      return {
        normalizedUsername: auth.normalizedUsername,
        displayUsername: acc.display_username,
        profileId: acc.profile_id,
      };
    }
  }
  // Fallback ONLY for legacy users who haven't set up a password account yet.
  // If the username already exists in `user_accounts`, reject unauthenticated header spoofing!
  const hdrUser = (request.headers.get('X-Trainer-Username') || '').trim();
  const hdrProfile = (request.headers.get('X-Trainer-Profile-Id') || '').trim();
  const norm = normalizeUsername(hdrUser);
  if (norm.length >= 2) {
    const protectedAcc = await env.DB.prepare(
      'SELECT 1 AS exists_flag FROM user_accounts WHERE normalized_username = ?'
    )
      .bind(norm)
      .first<{ exists_flag: number }>();
    if (protectedAcc) {
      return null;
    }
    return {
      normalizedUsername: norm,
      displayUsername: hdrUser.slice(0, 32),
      profileId: (hdrProfile || `p-${norm}`).slice(0, 80),
    };
  }
  return null;
}

async function ensureFriendProfile(
  env: Env,
  normalizedUsername: string,
  displayUsername: string,
  profileId: string,
  legacyRoomCode = ''
): Promise<{
  normalized_username: string;
  display_username: string;
  profile_id: string;
  friend_code: string;
  pogo_friend_code: string;
  legacy_room_code: string;
}> {
  const cleanLegacy = legacyRoomCode.trim() ? safeSegment(legacyRoomCode) : '';
  const existing = await env.DB.prepare(
    `SELECT normalized_username, display_username, profile_id, friend_code, pogo_friend_code, legacy_room_code
     FROM user_friend_profiles WHERE normalized_username = ?`
  )
    .bind(normalizedUsername)
    .first<{
      normalized_username: string;
      display_username: string;
      profile_id: string;
      friend_code: string;
      pogo_friend_code: string;
      legacy_room_code: string;
    }>();

  if (existing) {
    if (cleanLegacy && !existing.legacy_room_code) {
      await env.DB.prepare(
        'UPDATE user_friend_profiles SET legacy_room_code = ?, display_username = ? WHERE normalized_username = ?'
      )
        .bind(cleanLegacy, displayUsername, normalizedUsername)
        .run();
      existing.legacy_room_code = cleanLegacy;
    }
    return existing;
  }

  let code = generateCleanFriendCode();
  for (let attempt = 0; attempt < 8; attempt++) {
    const taken = await env.DB.prepare(
      'SELECT friend_code FROM user_friend_profiles WHERE friend_code = ?'
    )
      .bind(code)
      .first();
    if (!taken) break;
    code = generateCleanFriendCode();
  }

  await env.DB.prepare(
    `INSERT OR IGNORE INTO user_friend_profiles
       (normalized_username, display_username, profile_id, friend_code, pogo_friend_code, legacy_room_code, last_online_at)
     VALUES (?, ?, ?, ?, '', ?, ?)`
  )
    .bind(normalizedUsername, displayUsername, profileId, code, cleanLegacy, Date.now())
    .run();

  const ensured = await env.DB.prepare(
    `SELECT normalized_username, display_username, profile_id, friend_code, pogo_friend_code, legacy_room_code
     FROM user_friend_profiles WHERE normalized_username = ?`
  )
    .bind(normalizedUsername)
    .first<{
      normalized_username: string;
      display_username: string;
      profile_id: string;
      friend_code: string;
      pogo_friend_code: string;
      legacy_room_code: string;
    }>();

  return (
    ensured ?? {
      normalized_username: normalizedUsername,
      display_username: displayUsername,
      profile_id: profileId,
      friend_code: code,
      pogo_friend_code: '',
      legacy_room_code: cleanLegacy,
    }
  );
}

interface LiveCostumeAddition {
  id: string;
  dexId: number;
  label: string;
  event: string;
  eventYear?: number;
  iconFile: string;
  shinyIconFile?: string;
  shinyEligible: boolean;
  evolvable?: boolean;
}

interface LivePokedexAddition {
  dexId: number;
  name: string;
  region?: string;
  regionalForms?: string[];
}

interface LivePvpMetaPayload {
  updatedAt?: string;
  totals?: { great: number; ultra: number; master: number };
  entries: Record<string, { g?: [number, number]; u?: [number, number]; m?: [number, number] }>;
}

interface LiveCatalogManifest {
  catalogVersion?: string;
  updatedAt?: string;
  pokedexAdditions?: LivePokedexAddition[];
  costumeAdditions?: LiveCostumeAddition[];
  regionalLocations?: {
    species?: Record<string, string>;
    forms?: Record<string, string>;
  };
  pvpMetaRankings?: LivePvpMetaPayload;
  availability?: {
    updatedAt?: string;
    releasedDexIds: number[];
    shinyReleasedDexIds: number[];
  };
  [key: string]: unknown;
}

function cleanWikiRegionDescriptionToSpanish(raw: string): string {
  let s = raw
    .replace(/<ref[^>]*>[\s\S]*?<\/ref>/gi, '')
    .replace(/<ref[^>]*\/>/gi, '')
    .replace(/\[\[wikipedia:[^|\]]+\|([^\]]+)\]\]/gi, '$1')
    .replace(/\[\[[^|\]]+\|([^\]]+)\]\]/g, '$1')
    .replace(/\[\[([^\]]+)\]\]/g, '$1')
    .replace(/\s+/g, ' ')
    .trim();

  s = s.replace(/^Exclusive for\s+(the\s+)?/i, '').trim();
  const replacements: Array<[RegExp, string]> = [
    [/Oceanic\s+region\s+within\s+the\s+UTC\+13:00\s+timezone\s+including\s+New\s+Zealand\s+and\s+Fiji/gi, 'Oceanía (Nueva Zelanda, Fiyi e islas del Pacífico Sur)'],
    [/South\s+Asian\s+region\s+including\s+India,\s*Malaysia,\s*Indonesia,\s*Thailand,?\s*and\s*(the\s+)?United\s+Arab\s+Emirates/gi, 'Sur de Asia (India, Malasia, Indonesia, Tailandia y Emiratos Árabes)'],
    [/African,\s*Asian,\s*Pacific\s+and\s+Caribbean\s+islands/gi, 'Islas de África, Asia, Pacífico, Caribe y Canarias'],
    [/Mexico,\s*Central\s+and\s+South\s+America\s+regions\.?\s*Can\s+be\s+found\s+as\s+far\s+north\s+as\s+deep-south\s+Texas\s+and\s+southern\s+Florida/gi, 'México, Centroamérica, Sudamérica y sur de Texas y Florida'],
    [/Southern\s+United\s+States,\s*Mexico,\s*Central\s+America,\s*(the\s+)?Caribbean,?\s*and\s+South\s+America/gi, 'Sur de EE. UU., México, Centroamérica, el Caribe y Sudamérica'],
    [/Africa,\s*(the\s+)?Levant,\s*Malta\s+and\s+southern\s+Spain/gi, 'África, Oriente Medio, Malta, Canarias y sur de España (Andalucía)'],
    [/Europe,\s*(the\s+)?Middle East,\s*Africa,?\s*and\s*India/gi, 'Europa, Oriente Medio, África e India'],
    [/Europe,\s*(the\s+)?Middle East,?\s*and\s*Africa/gi, 'Europa, Oriente Medio y África'],
    [/Europe,\s*Asia,?\s*and\s*Australia/gi, 'Europa, Asia y Australia'],
    [/Americas\s+and\s+Greenland/gi, 'América y Groenlandia'],
    [/Americas\s+and\s+Africa/gi, 'América y África'],
    [/Asia-Pacific\s+region/gi, 'Asia-Pacífico'],
    [/Eastern\s+Hemisphere/gi, 'Hemisferio Oriental'],
    [/Western\s+Hemisphere/gi, 'Hemisferio Occidental'],
    [/Northern\s+Hemisphere/gi, 'Hemisferio Norte'],
    [/Southern\s+Hemisphere/gi, 'Hemisferio Sur'],
    [/Iberian\s+Peninsula/gi, 'Península Ibérica (España y Portugal)'],
    [/United\s+Kingdom/gi, 'Reino Unido e Irlanda'],
    [/Eastern\s+Asia\s+regions?/gi, 'Asia Oriental (Japón, Corea, Taiwán)'],
    [/North\s+America\s+region/gi, 'Norteamérica'],
    [/North\s+Arctic\s+countries/gi, 'Canadá, Alaska y Rusia'],
    [/South\s+East\s+US/gi, 'Sureste de EE. UU. y Bahamas'],
    [/Eggs\s+obtained\s+in\s+Europe\s+region/gi, 'Europa (Huevos 5 km)'],
    [/Europe\s+region/gi, 'Europa'],
    [/Australia\s+region/gi, 'Australia'],
    [/Egypt\s+and\s+Greece/gi, 'Egipto, Grecia e Israel'],
    [/New\s+York\s+and\s+surrounding\s+areas/gi, 'Nueva York y alrededores (EE. UU.)'],
    [/tropical\s+regions.*/gi, 'Zonas tropicales (Canarias, Caribe, SE Asia)'],
    [/\bthe\s+Caribbean\b/gi, 'el Caribe'],
    [/\bCaribbean\b/gi, 'Caribe'],
    [/\bUnited\s+Arab\s+Emirates\b/gi, 'Emiratos Árabes Unidos'],
    [/\bSouthern\s+United\s+States\b/gi, 'Sur de EE. UU.'],
    [/\bUnited\s+States\b/gi, 'EE. UU.'],
    [/\bSouth\s+America\b/gi, 'Sudamérica'],
    [/\bCentral\s+America\b/gi, 'Centroamérica'],
    [/\bNew\s+Zealand\b/gi, 'Nueva Zelanda'],
    [/\bThailand\b/gi, 'Tailandia'],
    [/\bMalaysia\b/gi, 'Malasia'],
    [/\bFiji\b/gi, 'Fiyi'],
    [/\bMexico\b/gi, 'México'],
    [/\bFrance\b/gi, 'Francia'],
    [/\bHawaii\b/gi, 'Hawái'],
    [/\bSpain\b/gi, 'España'],
    [/\bAfrica\b/gi, 'África'],
    [/\bregions?\b/gi, 'región'],
    [/\band\b/gi, 'y'],
  ];
  for (const [pat, rep] of replacements) {
    s = s.replace(pat, rep);
  }
  return s.replace(/\s+/g, ' ').replace(/\.$/, '').trim();
}

function shortenRegionalVariantLabel(variantName: string, baseName: string): string {
  const cleaned = variantName
    .replace(new RegExp(baseName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'i'), '')
    .replace(/\b(Form|Style|Flower|Breed|Sea|Plumage|Core)\b/gi, '')
    .replace(/\s+/g, ' ')
    .trim();
  const map: Record<string, string> = {
    'combat paldean': 'Paldea Combate',
    'blaze paldean': 'Paldea Ardiente',
    'aqua paldean': 'Paldea Acuática',
    'west': 'Oeste',
    'east': 'Este',
    'red-striped': 'Raya Roja',
    'blue-striped': 'Raya Azul',
    'red': 'Roja',
    'blue': 'Azul',
    'yellow': 'Amarilla',
    'green': 'Verde',
    'baile': 'Apasionado',
    'pom-pom': 'Animado',
    "pa'u": 'Plácido',
    'sensu': 'Refinado',
    'curly': 'Curvada',
    'droopy': 'Lánguida',
    'stretchy': 'Recta',
  };
  return map[cleaned.toLowerCase()] || cleaned;
}

/**
 * Parses live geographic region-exclusive Pokémon from the structured Pokémon GO Wiki
 * (`Region-exclusive_Pokémon` `{{RE|...}}` templates) so any newly added real-world
 * regional species or regional split form is picked up automatically without an APK update.
 */
async function fetchLiveGeographicRegionals(): Promise<Record<string, string>> {
  const out: Record<string, string> = {};
  const res = await fetch(
    'https://pokemongo.fandom.com/api.php?action=parse&page=Region-exclusive_Pok%C3%A9mon&prop=wikitext&format=json',
    { headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' } }
  );
  if (!res.ok) return out;
  const json = (await res.json()) as { parse?: { wikitext?: { '*'?: string } } };
  const wt = json.parse?.wikitext?.['*'] || '';
  if (!wt) return out;

  const grouped = new Map<number, Array<{ label: string; desc: string }>>();
  for (const line of wt.split('\n')) {
    const trimmed = line.trim();
    if (!trimmed.startsWith('{{RE|')) continue;
    // Strip <ref>...</ref> and flatten [[wikipedia:Target|Label]] -> Label BEFORE splitting by '|'
    const body = trimmed
      .slice(5, trimmed.endsWith('}}') ? -2 : undefined)
      .replace(/<ref[^>]*>[\s\S]*?<\/ref>/gi, '')
      .replace(/<ref[^>]*\/>/gi, '')
      .replace(/\[\[(?:wikipedia:)?[^|\]]+\|([^\]]+)\]\]/gi, '$1')
      .replace(/\[\[([^\]]+)\]\]/g, '$1');
    const parts = body.split('|');
    let dexId = 0;
    let displayName = '';
    let baseName = '';
    let descRaw = '';
    for (const part of parts) {
      const p = part.trim();
      if (/^\d{3,4}$/.test(p) && !dexId) {
        dexId = Number(p);
      } else if (p.startsWith('cl=')) {
        baseName = p.slice(3).trim();
      } else if (p.startsWith('d=')) {
        descRaw = p.slice(2).trim();
      } else if (!p.includes('=') && !displayName) {
        displayName = p;
      }
    }
    if (!dexId || !descRaw) continue;
    const desc = cleanWikiRegionDescriptionToSpanish(descRaw);
    if (!desc) continue;
    const label = baseName ? shortenRegionalVariantLabel(displayName, baseName) : '';
    const arr = grouped.get(dexId) ?? [];
    arr.push({ label, desc });
    grouped.set(dexId, arr);
  }

  for (const [dexId, items] of grouped.entries()) {
    if (items.length === 1 && !items[0].label) {
      out[String(dexId)] = items[0].desc;
    } else {
      out[String(dexId)] = items
        .map((it) => (it.label ? `${it.label}: ${it.desc}` : it.desc))
        .join(' · ');
    }
  }

  // Verified Spanish overrides (rotated Shellos hemispheres, Raid/Ultra Beast clarity, global+exclusive forms)
  const verifiedOverrides: Record<string, string> = {
    '422': 'Oeste (Rosa): Hemisferio Oriental (este del Meridiano) · Este (Azul): Hemisferio Occidental (oeste del Meridiano)',
    '423': 'Oeste (Rosa): Hemisferio Oriental (este del Meridiano) · Este (Azul): Hemisferio Occidental (oeste del Meridiano)',
    '480': 'Asia-Pacífico (Incursiones · salvaje muy raro)',
    '481': 'Europa, Oriente Medio, África e India (Incursiones · salvaje muy raro)',
    '482': 'América y Groenlandia (Incursiones · salvaje muy raro)',
    '676': 'Globales: Salvaje, Dama, Caballero · Exclusivos: Rombo (Europa/África/O. Medio), Estrella (Asia-Pacífico), Señorita (América), Faraón (Egipto), Kabuki (Japón), Aristócrata (Francia)',
    '794': 'América y Groenlandia (Incursiones)',
    '795': 'Europa, Oriente Medio, África e India (Incursiones)',
    '796': 'Asia-Pacífico (Incursiones)',
    '797': 'Hemisferio Sur (Incursiones)',
    '798': 'Hemisferio Norte (Incursiones)',
    '805': 'Hemisferio Oriental (Incursiones)',
    '806': 'Hemisferio Occidental (Incursiones)',
    '931': 'Globales: Pluma Verde y Azul · Exclusivos: Amarilla (Hemisferio Oriental), Blanca (Hemisferio Occidental)',
  };
  for (const [k, v] of Object.entries(verifiedOverrides)) {
    out[k] = v;
  }
  return out;
}

interface ScrapedDuckEvent {
  eventID?: string;
  name?: string;
  eventType?: string;
  heading?: string;
  link?: string;
  start?: string;
  end?: string;
  extraData?: {
    spotlight?: {
      name?: string;
      bonus?: string;
      canBeShiny?: boolean;
      image?: string;
      list?: Array<{ name?: string; image?: string; canBeShiny?: boolean }>;
    };
    communityday?: {
      spawns?: Array<{ name?: string; image?: string }>;
      bonuses?: Array<{ text?: string }>;
    };
    raidbattles?: {
      bosses?: Array<{ name?: string; image?: string; canBeShiny?: boolean }>;
    };
  };
}

interface ScrapedDuckRaid {
  name?: string;
  tier?: string;
  canBeShiny?: boolean;
  image?: string;
}

interface LiveEventCustomEntry {
  markKey: string;
  dexId: number;
  displayName: string;
  subtitle?: string;
  missionTask?: string;
  maxCp100?: number;
  access?: 'free' | 'ticket' | 'exclusive';
  canBeShiny?: boolean;
  boostedShiny?: boolean;
  shinyRateLabel?: string;
  defaultInterested?: boolean;
  defaultTags?: ('100%' | 'Shiny' | 'Shundo' | 'PvP' | 'XXL')[];
  iconUrl?: string;
}

interface LiveEventMissionItemReward {
  task: string;
  rewards: string[];
}

interface LiveEventSection {
  id: string;
  title: string;
  subtitle?: string;
  access?: 'free' | 'ticket' | 'exclusive';
  dexIds: number[];
  customEntries?: LiveEventCustomEntry[];
  missionItemRewards?: LiveEventMissionItemReward[];
  pokemonMeta?: Record<
    number,
    {
      access?: 'free' | 'ticket' | 'exclusive';
      canBeShiny?: boolean;
      boostedShiny?: boolean;
      shinyRateLabel?: string;
      note?: string;
    }
  >;
}

interface LiveEventTemplate {
  id: string;
  name: string;
  dateRange: string;
  category: 'gofest' | 'gotour' | 'wildarea' | 'weekly' | 'community' | 'raidday' | 'spotlight' | 'custom';
  startsAt?: string;
  endsAt?: string;
  isTemporaryEvent?: boolean;
  bonuses?: {
    free: string[];
    ticket: string[];
    freeShinyRate: string;
    ticketShinyRate: string;
  };
  sections: LiveEventSection[];
}

function extractDexIdFromImageUrl(url?: string): number {
  if (!url) return 0;
  const m = url.match(/(?:pokemon_icon_|pm)(\d+)/i);
  if (!m) return 0;
  const n = Number(m[1]);
  return Number.isInteger(n) && n >= 1 && n <= 1200 ? n : 0;
}

function isRegionalFormImageOrName(url: string, name: string): boolean {
  const filename = (url.split('/').pop() || '').trim();
  if (/\.f(?:ALOLA|ALOLAN|GALAR|GALARIAN|HISUI|HISUIAN|PALDEA|PALDEAN|MEGA|PRIMAL)(?:[._]|$)/i.test(filename)) {
    return true;
  }
  if (/pokemon_icon_\d+_(?:31|61|62)\b/i.test(filename)) {
    return true;
  }
  return /^(Alolan|Galarian|Hisuian|Paldean|Mega|Primal)\s+/i.test(name.trim());
}

function isCostumeOrSpecialImage(url: string, name: string): boolean {
  const filename = (url.split('/').pop() || '').trim();
  if (/\.c[A-Z0-9_]+/i.test(filename)) return true;
  if (/\.f(?:WINTER|HOLIDAY|XMAS|FESTIVE|HALLOWEEN|COSTUME|FASHION|PARTY|NEW_YEAR|SUMMER|SPRING|AUTUMN|FALL|GOFEST|TOUR|PALDEA_WINTER|ALOLA_WINTER|GALAR_WINTER)/i.test(filename)) {
    return true;
  }
  return /\b(wearing|attire|hat|costume|crown|scarf|bow|glasses|tiara|visor|holiday|winter|festive|party)\b/i.test(
    name
  );
}

function finalizeSpanishEventPhrase(s: string): string {
  return s
    .replace(/\bWinter Holiday\b/gi, 'Fiestas de Invierno')
    .replace(/\bNew Year'?s\b/gi, 'Año Nuevo')
    .replace(/\bTherian Formes\b/gi, 'Formas Tótem')
    .replace(/\bTherian Forme\b/gi, 'Forma Tótem')
    .replace(/\bIncarnate Formes\b/gi, 'Formas Avatar')
    .replace(/\bIncarnate Forme\b/gi, 'Forma Avatar')
    .replace(/\bShadow\s+/gi, '')
    .replace(/,\s*and\s+/gi, ' y ')
    .replace(/\s+and\s+/gi, ' y ')
    .replace(/\s+/g, ' ')
    .trim();
}

function translateEventTitleToSpanish(raw: string): string {
  const s = raw.trim();
  const cdayClassic = s.match(/^(.+?)\s+Community Day Classic$/i);
  if (cdayClassic) return finalizeSpanishEventPhrase(`Día de la Comunidad Clásico: ${cdayClassic[1]}`);
  const cday = s.match(/^(.+?)\s+Community Day$/i);
  if (cday) return finalizeSpanishEventPhrase(`Día de la Comunidad: ${cday[1]}`);
  const spot = s.match(/^(.+?)\s+Spotlight Hour$/i);
  if (spot) return finalizeSpanishEventPhrase(`Hora Destacada: ${spot[1]}`);
  const raidHour = s.match(/^(.+?)\s+Raid Hour$/i);
  if (raidHour) return finalizeSpanishEventPhrase(`Hora de Incursiones: ${raidHour[1]}`);
  const hatchDay = s.match(/^(.+?)\s+Hatch Day$/i);
  if (hatchDay) return finalizeSpanishEventPhrase(`Día de Eclosión: ${hatchDay[1]}`);
  const raidDay = s.match(/^(.+?)\s+(?:Super Mega\s+)?Raid Day$/i);
  if (raidDay) return finalizeSpanishEventPhrase(`Día de Incursiones: ${raidDay[1]}`);
  const maxDay = s.match(/^(?:\[Makeup\]\s*)?(.+?)\s+Max Battle Day$/i);
  if (maxDay) return finalizeSpanishEventPhrase(`Día de Combates Max: ${maxDay[1]}`);
  const maxMon = s.match(/^Dynamax\s+(.+?)\s+during Max Monday$/i);
  if (maxMon) return finalizeSpanishEventPhrase(`Lunes Max: ${maxMon[1]} Dinamax`);
  const fiveStar = s.match(/^(.+?)\s+in\s+5-star Raid Battles$/i);
  if (fiveStar) return finalizeSpanishEventPhrase(`Incursiones 5★: ${fiveStar[1]}`);
  const megaRaids = s.match(/^(.+?)\s+in\s+Mega Raids$/i);
  if (megaRaids) return finalizeSpanishEventPhrase(`Megaincursiones: ${megaRaids[1]}`);
  const shadowRaids = s.match(/^(.+?)\s+in\s+Shadow Raids$/i);
  if (shadowRaids) return finalizeSpanishEventPhrase(`Incursiones Oscuras: ${shadowRaids[1]}`);
  return finalizeSpanishEventPhrase(s);
}

function translateBonusToSpanish(raw: string): string {
  return raw
    .replace(/\s+/g, ' ')
    .trim()
    .replace(/\bGO Pass Deluxe:\s*/gi, 'Pase Deluxe: ')
    .replace(/\bIncreased Spawns\b/gi, 'Mayor aparición salvaje')
    .replace(/\b1\/2 Egg Hatch Distance when Eggs are placed in an Incubator during the event\b/gi, '1/2 distancia de eclosión al incubar Huevos durante el evento')
    .replace(/\b1\/2 Egg Hatch Distance\b/gi, '1/2 distancia de eclosión de Huevos')
    .replace(/\b1\/4 Egg Hatch Distance\b/gi, '1/4 distancia de eclosión de Huevos')
    .replace(/\b(\d+[×x])\s+Catch XP\b/gi, '$1 PX por captura')
    .replace(/\b(\d+[×x])\s+Catch Stardust\b/gi, '$1 Polvos Estelares por captura')
    .replace(/\b(\d+[×x])\s+Catch Candy\b/gi, '$1 Caramelos por captura')
    .replace(/\b(\d+[×x])\s+Transfer Candy\b/gi, '$1 Caramelos por transferencia')
    .replace(/\b(\d+[×x])\s+Evolution XP\b/gi, '$1 PX por evolución')
    .replace(/\b(\d+[×x])\s+Hatch Stardust\b/gi, '$1 Polvos Estelares al eclosionar')
    .replace(/\b(\d+[×x])\s+Hatch XP\b/gi, '$1 PX al eclosionar')
    .replace(/\b(\d+[×x])\s+Stardust from opening Gifts\b/gi, '$1 Polvos Estelares al abrir regalos')
    .replace(/\b(\d+[×x])\s+XP from opening Gifts\b/gi, '$1 PX al abrir regalos')
    .replace(/\b3-hour Incense\b/gi, 'Incienso de 3 horas')
    .replace(/\b3-hour Lure Modules\b/gi, 'Módulos Cebo de 3 horas')
    .replace(/\b1-hour Lure Modules\b/gi, 'Módulos Cebo de 1 hora')
    .replace(/\b50% less Stardust for trades\b/gi, '50 % menos de Polvos Estelares en intercambios')
    .replace(/\bOne additional Special Trade\b/gi, '1 intercambio especial adicional al día')
    .replace(/\bDouble chance for Trainers level 31 and up to receive Candy XL from catching Pokémon\b/gi, 'Doble probabilidad de Caramelos ++ al capturar (Nv. 31+)')
    .replace(/\bIncreased chance of encountering Shiny\b/gi, 'Mayor probabilidad de variocolor en');
}

function decodeHtmlEntities(raw: string): string {
  return raw
    .replace(/&#8209;|&#x2011;/gi, '-')
    .replace(/&nbsp;|&#160;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&apos;|&#8217;|&rsquo;/gi, "'")
    .replace(/&#8211;|&ndash;/gi, '–')
    .replace(/&#8212;|&mdash;/gi, '—')
    .replace(/&times;/gi, '×')
    .replace(/&#(\d+);/g, (_m, dec) => {
      const code = Number(dec);
      return Number.isFinite(code) && code > 0 ? String.fromCodePoint(code) : '';
    })
    .replace(/&#x([0-9a-f]+);/gi, (_m, hex) => {
      const code = parseInt(hex, 16);
      return Number.isFinite(code) && code > 0 ? String.fromCodePoint(code) : '';
    })
    .replace(/\s+/g, ' ')
    .trim();
}

const POKEMON_TYPE_ES_MAP: Record<string, string> = {
  bug: 'Bicho',
  dark: 'Siniestro',
  dragon: 'Dragón',
  electric: 'Eléctrico',
  fairy: 'Hada',
  fighting: 'Lucha',
  fire: 'Fuego',
  flying: 'Volador',
  ghost: 'Fantasma',
  grass: 'Planta',
  ground: 'Tierra',
  ice: 'Hielo',
  normal: 'Normal',
  poison: 'Veneno',
  psychic: 'Psíquico',
  rock: 'Roca',
  steel: 'Acero',
  water: 'Agua',
};

function translateTypeToSpanish(rawType: string): string {
  return POKEMON_TYPE_ES_MAP[rawType.trim().toLowerCase()] ?? rawType.trim();
}

function translateThrowQualityEs(rawQuality: string, plural: boolean): string {
  const low = rawQuality.trim().toLowerCase();
  if (low === 'nice') return plural ? 'Buenos' : 'Bueno';
  if (low === 'great') return plural ? 'Grandes' : 'Grande';
  if (low === 'excellent') return plural ? 'Excelentes' : 'Excelente';
  return rawQuality;
}

function translateResearchTaskToSpanish(rawTask: string): string {
  const s = decodeHtmlEntities(rawTask);
  if (!s || /^\?+$/.test(s)) return 'Misión por confirmar';

  let out = s
    .replace(
      /^Catch\s+(\d+)\s+([A-Za-z]+)-?\s+or\s+([A-Za-z]+)-type\s+Pok[eé]mon$/i,
      (_m, n, t1, t2) =>
        `Captura ${n} Pokémon de tipo ${translateTypeToSpanish(t1)} o ${translateTypeToSpanish(t2)}`
    )
    .replace(
      /^Catch\s+(\d+)\s+([A-Za-z]+)-type\s+Pok[eé]mon$/i,
      (_m, n, t) => `Captura ${n} Pokémon de tipo ${translateTypeToSpanish(t)}`
    )
    .replace(/^Catch\s+(\d+)\s+Pok[eé]mon\s+while\s+in\s+a\s+Party$/i, 'Captura $1 Pokémon en equipo')
    .replace(/^Catch\s+(\d+)\s+Pok[eé]mon\s+with\s+Weather\s+Boost$/i, 'Captura $1 Pokémon potenciados por el clima')
    .replace(/^Catch\s+(\d+)\s+different\s+species\s+of\s+Pok[eé]mon$/i, 'Captura $1 especies distintas de Pokémon')
    .replace(/^Catch\s+a\s+Pok[eé]mon$/i, 'Captura un Pokémon')
    .replace(/^Catch\s+(\d+)\s+Pok[eé]mon$/i, 'Captura $1 Pokémon')
    .replace(/^Catch\s+(\d+)\s+(.+)$/i, 'Captura $1 $2')
    .replace(/^Spin\s+a\s+Pok[eé]Stop\s+or\s+Gym$/i, 'Gira una Poképarada o Gimnasio')
    .replace(/^Spin\s+(\d+)\s+Pok[eé]Stops?\s+or\s+Gyms?$/i, 'Gira $1 Poképaradas o Gimnasios')
    .replace(/^Spin\s+(\d+)\s+Pok[eé]Stops?$/i, 'Gira $1 Poképaradas')
    .replace(/^Spin\s+Pok[eé]Stops?$/i, 'Gira Poképaradas')
    .replace(/^Send\s+(\d+)\s+Gifts?\s+and\s+add\s+a\s+sticker\s+to\s+each$/i, 'Envía $1 regalos con pegatina')
    .replace(/^Send\s+(\d+)\s+Gifts?\s+to\s+friends$/i, 'Envía $1 regalos a amigos')
    .replace(/^Send\s+(\d+)\s+Gifts?$/i, 'Envía $1 regalos')
    .replace(/^Open\s+(\d+)\s+Gifts?$/i, 'Abre $1 regalos')
    .replace(
      /^Power\s+up\s+([A-Za-z]+)-type\s+Pok[eé]mon\s+(\d+)\s+times?$/i,
      (_m, t, n) => `Da más poder a Pokémon de tipo ${translateTypeToSpanish(t)} ${n} veces`
    )
    .replace(/^Power\s+up\s+Pok[eé]mon\s+(\d+)\s+times?$/i, 'Da más poder a un Pokémon $1 veces')
    .replace(/^Win\s+a\s+(\d+)-star\s+or\s+higher\s+raid$/i, 'Gana una incursión de $1★ o superior')
    .replace(/^Win\s+a\s+raid$/i, 'Gana una incursión')
    .replace(/^Win\s+(\d+)\s+raids?$/i, 'Gana $1 incursiones')
    .replace(/^Battle\s+in\s+a\s+raid$/i, 'Combate en una incursión')
    .replace(/^Battle\s+in\s+(\d+)\s+raids?$/i, 'Combate en $1 incursiones')
    .replace(/^Win\s+a\s+Max\s+Battle$/i, 'Gana un Combate Max')
    .replace(/^Win\s+(\d+)\s+Max\s+Battles?$/i, 'Gana $1 Combates Max')
    .replace(/^Hatch\s+an\s+Egg$/i, 'Eclosiona un Huevo')
    .replace(/^Hatch\s+(\d+)\s+Eggs?$/i, 'Eclosiona $1 Huevos')
    .replace(/^(?:Explore|Walk)\s+(\d+(?:\.\d+)?)\s*km$/i, 'Explora $1 km')
    .replace(
      /^Make\s+(\d+)\s+(Nice|Great|Excellent)\s+Curveball\s+Throws?\s+in\s+a\s+row$/i,
      (_m, n, q) =>
        `Haz ${n} ${Number(n) === 1 ? 'lanzamiento' : 'lanzamientos'} ${translateThrowQualityEs(q, Number(n) !== 1)} de bola curva ${Number(n) === 1 ? 'seguido' : 'seguidos'}`
    )
    .replace(
      /^Make\s+(\d+)\s+(Nice|Great|Excellent)\s+Curveball\s+Throws?$/i,
      (_m, n, q) =>
        `Haz ${n} ${Number(n) === 1 ? 'lanzamiento' : 'lanzamientos'} ${translateThrowQualityEs(q, Number(n) !== 1)} de bola curva`
    )
    .replace(
      /^Make\s+(\d+)\s+(Nice|Great|Excellent)\s+Throws?\s+in\s+a\s+row$/i,
      (_m, n, q) =>
        `Haz ${n} ${Number(n) === 1 ? 'lanzamiento' : 'lanzamientos'} ${translateThrowQualityEs(q, Number(n) !== 1)} ${Number(n) === 1 ? 'seguido' : 'seguidos'}`
    )
    .replace(
      /^Make\s+(\d+)\s+(Nice|Great|Excellent)\s+Throws?$/i,
      (_m, n, q) =>
        `Haz ${n} ${Number(n) === 1 ? 'lanzamiento' : 'lanzamientos'} ${translateThrowQualityEs(q, Number(n) !== 1)}`
    )
    .replace(/^Make\s+(\d+)\s+Curveball\s+Throws?\s+in\s+a\s+row$/i, 'Haz $1 lanzamientos de bola curva seguidos')
    .replace(/^Make\s+(\d+)\s+Curveball\s+Throws?$/i, 'Haz $1 lanzamientos de bola curva')
    .replace(/^Throw\s+Curveballs$/i, 'Lanza bolas curvas')
    .replace(/^Use\s+(\d+)\s+Pinap\s+Berries\s+to\s+help\s+catch\s+Pok[eé]mon$/i, 'Usa $1 bayas Pinia para capturar Pokémon')
    .replace(/^Use\s+(\d+)\s+Razz\s+Berries\s+to\s+help\s+catch\s+Pok[eé]mon$/i, 'Usa $1 bayas Frambu para capturar Pokémon')
    .replace(/^Use\s+(\d+)\s+Berries\s+to\s+(?:help\s+)?catch\s+Pok[eé]mon$/i, 'Usa $1 bayas para capturar Pokémon')
    .replace(/^Use\s+Berries\s+to\s+(?:help\s+)?catch\s+Pok[eé]mon$/i, 'Usa bayas para capturar Pokémon')
    .replace(
      /^Evolve\s+(\d+)\s+([A-Za-z]+)-type\s+Pok[eé]mon$/i,
      (_m, n, t) => `Evoluciona ${n} Pokémon de tipo ${translateTypeToSpanish(t)}`
    )
    .replace(/^Evolve\s+a\s+Pok[eé]mon$/i, 'Evoluciona un Pokémon')
    .replace(/^Evolve\s+(\d+)\s+Pok[eé]mon$/i, 'Evoluciona $1 Pokémon')
    .replace(/^Trade\s+a\s+Pok[eé]mon$/i, 'Intercambia un Pokémon')
    .replace(/^Trade\s+(\d+)\s+Pok[eé]mon$/i, 'Intercambia $1 Pokémon')
    .replace(/^Earn\s+(\d+)\s+Cand(?:y|ies)\s+walking\s+with\s+your\s+buddy$/i, 'Consigue $1 caramelos caminando con tu compañero')
    .replace(/^Earn\s+(\d+)\s+Hearts?\s+with\s+your\s+buddy$/i, 'Consigue $1 corazones con tu compañero')
    .replace(/^Take\s+a\s+snapshot\s+of\s+a\s+wild\s+Pok[eé]mon$/i, 'Saca una instantánea de un Pokémon salvaje')
    .replace(/^Take\s+(\d+)\s+snapshots?\s+of\s+wild\s+Pok[eé]mon$/i, 'Saca $1 instantáneas de Pokémon salvajes')
    .replace(/^Take\s+(\d+)\s+snapshots?\s+of\s+(.+)$/i, 'Saca $1 instantáneas de $2')
    .replace(/^Defeat\s+(\d+)\s+Team\s+GO\s+Rocket\s+Grunts?$/i, 'Derrota a $1 Reclutas del Team GO Rocket')
    .replace(/^Purify\s+(\d+)\s+Shadow\s+Pok[eé]mon$/i, 'Purifica $1 Pokémon oscuros')
    .replace(/^Transfer\s+(\d+)\s+Pok[eé]mon$/i, 'Transfiere $1 Pokémon')
    .replace(/^Earn\s+([\d,]+)\s+Stardust$/i, 'Consigue $1 Polvos Estelares')
    .replace(/^Earn\s+([\d,]+)\s+XP$/i, 'Consigue $1 PX')
    .replace(/^Complete\s+(\d+)\s+Field\s+Research\s+tasks?$/i, 'Completa $1 tareas de investigación de campo')
    .replace(/^Complete\s+(\d+)\s+Party\s+Challenges?$/i, 'Completa $1 desafíos en equipo')
    .replace(/^Use\s+an\s+Incense$/i, 'Usa un Incienso')
    .replace(/^Make\s+a\s+new\s+friend$/i, 'Haz un nuevo amigo')
    .replace(/^Make\s+(\d+)\s+new\s+friends?$/i, 'Haz $1 nuevos amigos')
    .replace(/^Give\s+your\s+buddy\s+(\d+)\s+treats?$/i, 'Da $1 golosinas a tu compañero')
    .replace(/^Play\s+with\s+your\s+buddy$/i, 'Juega con tu compañero');

  out = out
    .replace(/\b1 veces\b/g, '1 vez')
    .replace(/\b1 regalos\b/g, '1 regalo')
    .replace(/\b1 incursiones\b/g, '1 incursión')
    .replace(/\b1 Huevos\b/g, '1 Huevo')
    .replace(/\b1 bayas\b/g, '1 baya')
    .replace(/\b1 caramelos\b/g, '1 caramelo')
    .replace(/\b1 corazones\b/g, '1 corazón')
    .replace(/\b1 instantáneas\b/g, '1 instantánea')
    .replace(/\b1 golosinas\b/g, '1 golosina')
    .replace(/\b1 nuevos amigos\b/g, '1 nuevo amigo')
    .replace(/\b1 Combates Max\b/g, '1 Combate Max')
    .replace(/\b1 Poképaradas\b/g, '1 Poképarada');

  return out;
}

function translateItemRewardToSpanish(rawReward: string): string {
  const s = decodeHtmlEntities(rawReward);
  if (!s) return '';
  return s
    .replace(/^(.+?)\s+Mega\s+Energy(\s*×\s*[\d,]+)?$/i, (_m, mon, qty) => `Megaenergía de ${mon.trim()}${qty || ''}`)
    .replace(/\bStardust\b/gi, 'Polvos Estelares')
    .replace(/\bRare Candy XL\b/gi, 'Caramelo Raro ++')
    .replace(/\bRare Candy\b/gi, 'Caramelo Raro')
    .replace(/\bPremium Battle Pass\b/gi, 'Pase de combate prémium')
    .replace(/\bRemote Raid Pass\b/gi, 'Pase de incursión remota')
    .replace(/\bSuper Incubator\b/gi, 'Superincubadora')
    .replace(/\bEgg Incubator\b/gi, 'Incubadora')
    .replace(/\bIncubator\b/gi, 'Incubadora')
    .replace(/\bStar Piece\b/gi, 'Trozo Estrella')
    .replace(/\bLucky Egg\b/gi, 'Huevo Suerte')
    .replace(/\bGolden Razz Berry\b/gi, 'Baya Frambu Dorada')
    .replace(/\bSilver Pinap Berry\b/gi, 'Baya Pinia Plateada')
    .replace(/\bPinap Berry\b/gi, 'Baya Pinia')
    .replace(/\bRazz Berry\b/gi, 'Baya Frambu')
    .replace(/\bNanab Berry\b/gi, 'Baya Latano')
    .replace(/\bGreat Ball\b/gi, 'Super Ball')
    .replace(/\bElite Fast TM\b/gi, 'MT élite rápido')
    .replace(/\bElite Charged TM\b/gi, 'MT élite cargado')
    .replace(/\bFast TM\b/gi, 'MT ataque rápido')
    .replace(/\bCharged TM\b/gi, 'MT ataque cargado')
    .replace(/\bXP\b/g, 'PX');
}

function buildCustomMarkKey(dexId: number, rawName: string): string {
  const slug = rawName
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 28);
  return slug ? `${dexId}-${slug}` : String(dexId);
}

function translateCostumeNameToSpanish(raw: string): string {
  return decodeHtmlEntities(raw)
    .replace(/^Winter Attire\s+Paldean\s+(.+)$/i, '$1 de Paldea (Atuendo invernal)')
    .replace(/^Holiday Attire\s+Paldean\s+(.+)$/i, '$1 de Paldea (Atuendo festivo)')
    .replace(/^Winter Attire\s+(.+)$/i, '$1 (Atuendo invernal)')
    .replace(/^Holiday Attire\s+(.+)$/i, '$1 (Atuendo festivo)')
    .replace(/^Holiday\s+(.+)$/i, '$1 (Atuendo festivo)')
    .replace(/^(.+?)\s+wearing Holiday Attire$/i, '$1 (Atuendo festivo)')
    .replace(/^(.+?)\s+wearing winter attire$/i, '$1 (Atuendo invernal)')
    .replace(/^(.+?)\s+wearing a Holiday Hat$/i, '$1 (Gorro festivo)')
    .replace(/^(.+?)\s+wearing a Party Hat$/i, '$1 (Gorro de fiesta)')
    .replace(/^(.+?)\s+wearing a Ribbon$/i, '$1 (Lazo festivo)')
    .replace(/^(.+?)\s+wearing a Holiday Ribbon$/i, '$1 (Lazo festivo)')
    .replace(/^Paldean\s+(.+)$/i, '$1 de Paldea')
    .replace(/^Alolan\s+(.+)$/i, '$1 de Alola')
    .replace(/^Galarian\s+(.+)$/i, '$1 de Galar')
    .replace(/^Hisuian\s+(.+)$/i, '$1 de Hisui');
}

function formatEventDateRangeEs(startRaw?: string, endRaw?: string): string {
  if (!startRaw || !endRaw) return 'Evento temporal';
  const months = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
  const sm = startRaw.match(/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})/);
  const em = endRaw.match(/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})/);
  if (!sm || !em) return `${startRaw.slice(0, 10)} – ${endRaw.slice(0, 10)}`;
  const sDay = Number(sm[3]);
  const sMon = months[Number(sm[2]) - 1] || sm[2];
  const eDay = Number(em[3]);
  const eMon = months[Number(em[2]) - 1] || em[2];
  const sTime = `${sm[4]}:${sm[5]}`;
  const eTime = `${em[4]}:${em[5]}`;
  if (sm[2] === em[2] && sm[3] === em[3]) {
    return `${sDay} ${sMon} · ${sTime}–${eTime}`;
  }
  if (sm[2] === em[2]) {
    return `${sDay}–${eDay} ${sMon} · ${sTime}–${eTime}`;
  }
  return `${sDay} ${sMon} – ${eDay} ${eMon}`;
}

async function parseLeekDuckEventPage(
  link: string,
  eventId: string
): Promise<{ sections: LiveEventSection[]; bonuses: string[] }> {
  const sections: LiveEventSection[] = [];
  const bonuses: string[] = [];
  try {
    const res = await fetch(link, {
      headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' },
    });
    if (!res.ok) return { sections, bonuses };
    const html = await res.text();

    // Extract bonuses
    const seenBonuses = new Set<string>();
    for (const bm of html.matchAll(/class="bonus-text"[^>]*>([\s\S]*?)<\/div>/gi)) {
      const txt = decodeHtmlEntities(bm[1].replace(/<[^>]+>/g, ''));
      const es = translateBonusToSpanish(txt);
      if (es && !seenBonuses.has(es) && bonuses.length < 8) {
        seenBonuses.add(es);
        bonuses.push(es);
      }
    }

    // Split page by <h2> headings
    const h2Matches = [...html.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/gi)];
    for (let i = 0; i < h2Matches.length; i++) {
      const headingRaw = decodeHtmlEntities(h2Matches[i][1].replace(/<[^>]+>/g, ''));
      const headingLower = headingRaw.toLowerCase();
      const startIdx = (h2Matches[i].index ?? 0) + h2Matches[i][0].length;
      const endIdx = i + 1 < h2Matches.length ? (h2Matches[i + 1].index ?? html.length) : html.length;
      const block = html.slice(startIdx, endIdx);

      let sectionTitle = '';
      let sectionSubtitle = '';
      let sectionAccess: 'free' | 'ticket' | 'exclusive' = 'free';
      let isShinyBoostedSection = false;
      let rateLabel: string | undefined;
      let isResearchSection = false;

      if (/debut|costume/.test(headingLower) && !/shiny.*debut/.test(headingLower)) {
        sectionTitle = 'Estrenos y Disfraces del evento';
        sectionSubtitle = 'Nuevas formas/disfraces destacados (marcados como Interesa por defecto)';
      } else if (/featured pok/.test(headingLower) && /hatch/i.test(eventId)) {
        sectionTitle = 'Huevos (Día de Eclosión)';
        sectionSubtitle = 'Eclosiones con probabilidad variocolor potenciada';
        isShinyBoostedSection = true;
        rateLabel = '1/10';
      } else if (/wild encounter|spawns|featured pok/.test(headingLower)) {
        sectionTitle = 'Salvaje';
        sectionSubtitle = 'Encuentros salvajes durante el evento';
      } else if (/raid/.test(headingLower) && !/web store|sales/.test(headingLower)) {
        sectionTitle = 'Incursiones';
        sectionSubtitle = 'Jefes de incursión destacados del evento';
        isShinyBoostedSection = true;
        rateLabel = '1/20–1/64';
      } else if (/egg|hatch/.test(headingLower)) {
        sectionTitle = 'Huevos';
        sectionSubtitle = 'Eclosiones destacadas durante el evento';
      } else if (/field research/.test(headingLower)) {
        sectionTitle = 'Investigación de campo';
        sectionSubtitle = 'Qué sale en cada tarea de Poképaradas (Nv. 15)';
        isResearchSection = true;
      } else if (
        /timed research|special research|masterwork research/.test(headingLower) ||
        (headingLower === 'research' &&
          (/event-field-research-list|special-research-list/i.test(block)))
      ) {
        isResearchSection = true;
        const isTicketed = /premium|paid|ticket|us\$|\$\d/i.test(
          `${headingRaw} ${block.slice(0, 700).replace(/<[^>]+>/g, ' ')}`
        );
        sectionAccess = isTicketed ? 'ticket' : 'free';
        if (/special research|masterwork/.test(headingLower)) {
          sectionTitle = 'Investigación especial';
          sectionSubtitle = isTicketed
            ? 'Recompensas por tarea de investigación especial (con entrada)'
            : 'Recompensas por tarea de investigación especial';
        } else {
          sectionTitle = 'Investigación temporal';
          sectionSubtitle = isTicketed
            ? 'Recompensas por tarea de investigación temporal (con entrada)'
            : 'Recompensas por tarea de investigación temporal';
        }
      } else if (/max battle|dynamax|gigantamax/.test(headingLower)) {
        sectionTitle = 'Combates Max';
        sectionSubtitle = 'Jefes Dinamax / Gigamax destacados';
      } else {
        continue;
      }

      const dexIds: number[] = [];
      const seenDex = new Set<number>();
      const customEntries: LiveEventCustomEntry[] = [];
      const seenCustom = new Set<string>();
      const missionItemMap = new Map<string, string[]>();
      const pokemonMeta: LiveEventSection['pokemonMeta'] = {};

      const addMissionItemReward = (taskEs: string, rawRewardLabel: string) => {
        const rewardEs = translateItemRewardToSpanish(rawRewardLabel);
        if (!rewardEs) return;
        const list = missionItemMap.get(taskEs) ?? [];
        if (!list.includes(rewardEs)) list.push(rewardEs);
        missionItemMap.set(taskEs, list);
      };

      const pushMissionPokemon = (opts: {
        missionTaskEs: string;
        imgUrl: string;
        rawName: string;
        canBeShiny: boolean;
        maxCp100?: number;
      }) => {
        const dexId = extractDexIdFromImageUrl(opts.imgUrl);
        if (!dexId) return false;
        const cleanName = decodeHtmlEntities(opts.rawName);
        const isCostume = isCostumeOrSpecialImage(opts.imgUrl, cleanName);
        const isRegionalForm = isRegionalFormImageOrName(opts.imgUrl, cleanName);
        const markKey =
          isCostume || isRegionalForm
            ? buildCustomMarkKey(dexId, cleanName)
            : String(dexId);
        const dedupKey = `${opts.missionTaskEs}::${markKey}`;
        if (seenCustom.has(dedupKey)) return true;
        seenCustom.add(dedupKey);
        customEntries.push({
          markKey,
          dexId,
          displayName: translateCostumeNameToSpanish(cleanName || `#${dexId}`),
          subtitle: isCostume
            ? 'Disfraz en misión'
            : isRegionalForm
              ? 'Forma regional en misión'
              : 'Encuentro de misión',
          missionTask: opts.missionTaskEs,
          ...(opts.maxCp100 && opts.maxCp100 > 0 ? { maxCp100: opts.maxCp100 } : {}),
          access: sectionAccess,
          ...(opts.canBeShiny ? { canBeShiny: true } : {}),
          boostedShiny: opts.canBeShiny && isShinyBoostedSection,
          shinyRateLabel: opts.canBeShiny ? rateLabel : undefined,
          defaultInterested: isCostume,
          ...(isCostume ? { defaultTags: opts.canBeShiny ? ['100%', 'Shiny'] : ['100%'] } : {}),
          iconUrl: opts.imgUrl || undefined,
        });
        return true;
      };

      // Format A: Field Research tasks (<ul class="event-field-research-list">)
      if (/event-field-research-list/i.test(block)) {
        for (const ulM of block.matchAll(/<ul[^>]*class="[^"]*event-field-research-list[^"]*"[^>]*>([\s\S]*?)<\/ul>/gi)) {
          for (const liM of ulM[1].matchAll(/<li[^>]*>([\s\S]*?)<\/li>/gi)) {
            const liInner = liM[1];
            const taskM = liInner.match(/<span[^>]*class="[^"]*\btask\b[^"]*"[^>]*>([\s\S]*?)<\/span>/i);
            const missionTaskEs = translateResearchTaskToSpanish(
              (taskM?.[1] || '').replace(/<[^>]+>/g, '')
            );

            // Split cleanly on each <div class="reward ..."> (avoids nested <div>Max CP</div> truncation)
            const rewardChunks = liInner
              .split(/<div[^>]*class="[^"]*\breward\b(?![-\w])[^"]*"[^>]*>/i)
              .slice(1);
            for (const chunk of rewardChunks) {
              const imgM =
                chunk.match(/<img[^>]*class="[^"]*reward-image[^"]*"[^>]*src="([^"]+)"/i) ||
                chunk.match(/<img[^>]*src="([^"]+)"[^>]*class="[^"]*reward-image[^"]*"/i);
              const labelM = chunk.match(
                /class="[^"]*reward-label[^"]*"[^>]*>([\s\S]*?)(?:<span[^>]*class="[^"]*cp-values|<\/div>|$)/i
              );
              const maxCpM = chunk.match(/class="[^"]*max-cp[^"]*"[^>]*>[\s\S]*?(\d{2,4})/i);
              const imgUrl = imgM?.[1] || '';
              const rawLabel = decodeHtmlEntities((labelM?.[1] || '').replace(/<[^>]+>/g, ''));
              const isResourceReward =
                /\bresource-reward\b|\/mega_energy\/|\/items\/|\bMega\s+Energy\b|\bCandy\b|\bStardust\b/i.test(
                  `${chunk} ${rawLabel}`
                );
              const canBeShiny = /shiny-icon|Can be Shiny/i.test(chunk);
              const maxCp100 = maxCpM ? Number(maxCpM[1]) : undefined;

              const addedMon = isResourceReward
                ? false
                : pushMissionPokemon({
                    missionTaskEs,
                    imgUrl,
                    rawName: rawLabel,
                    canBeShiny,
                    maxCp100,
                  });
              if (!addedMon && rawLabel) {
                addMissionItemReward(missionTaskEs, rawLabel);
              }
            }
          }
        }
      }

      // Format B: Timed / Special Research steps (<div class="special-research-list">)
      if (/special-research-list/i.test(block)) {
        const stepChunks = block
          .split(/<div[^>]*class="[^"]*\bstep-item\b[^"]*"[^>]*>/i)
          .slice(1);
        for (let sIdx = 0; sIdx < stepChunks.length; sIdx++) {
          const stepChunk = stepChunks[sIdx];
          const stepNameM = stepChunk.match(/class="[^"]*step-name[^"]*"[^>]*>([\s\S]*?)<\/div>/i);
          const stepNameRaw = decodeHtmlEntities((stepNameM?.[1] || '').replace(/<[^>]+>/g, ''));
          const fracM = stepNameRaw.match(/\((\d+)\/(\d+)\)/);
          const showStepPrefix =
            stepChunks.length > 1 || (fracM && Number(fracM[2]) > 1);
          const stepPrefix = showStepPrefix
            ? `Paso ${fracM ? fracM[1] : sIdx + 1} · `
            : '';

          const trChunks = stepChunk
            .split(/<div[^>]*class="[^"]*\btask-reward\b(?![-\w])[^"]*"[^>]*>/i)
            .slice(1);
          for (const rawTr of trChunks) {
            const trChunk = rawTr.split(/<div[^>]*class="[^"]*page-reward/i)[0] || rawTr;
            const taskM = trChunk.match(/class="[^"]*task-text[^"]*"[^>]*>([\s\S]*?)<\/span>/i);
            const taskBase = translateResearchTaskToSpanish(
              (taskM?.[1] || '').replace(/<[^>]+>/g, '')
            );
            const missionTaskEs = `${stepPrefix}${taskBase}`;
            const imgM =
              trChunk.match(/<img[^>]*class="[^"]*reward-image[^"]*"[^>]*src="([^"]+)"/i) ||
              trChunk.match(/<img[^>]*src="([^"]+)"[^>]*class="[^"]*reward-image[^"]*"/i);
            const labelM = trChunk.match(
              /class="[^"]*reward-label[^"]*"[^>]*>([\s\S]*?)(?:<span[^>]*class="[^"]*cp-values|<\/div>|$)/i
            );
            const maxCpM = trChunk.match(/class="[^"]*max-cp[^"]*"[^>]*>[\s\S]*?(\d{2,4})/i);
            const imgUrl = imgM?.[1] || '';
            const rawLabel = decodeHtmlEntities((labelM?.[1] || '').replace(/<[^>]+>/g, ''));
            const isResourceReward =
              /\bresource-reward\b|\/mega_energy\/|\/items\/|\bMega\s+Energy\b|\bCandy\b|\bStardust\b/i.test(
                `${trChunk} ${rawLabel}`
              );
            const canBeShiny = /shiny-icon|Can be Shiny/i.test(trChunk);
            const maxCp100 = maxCpM ? Number(maxCpM[1]) : undefined;

            const addedMon = isResourceReward
              ? false
              : pushMissionPokemon({
                  missionTaskEs,
                  imgUrl,
                  rawName: rawLabel,
                  canBeShiny,
                  maxCp100,
                });
            if (!addedMon && rawLabel) {
              addMissionItemReward(missionTaskEs, rawLabel);
            }
          }
        }
      }

      // Format C: Branching Timed Research (<h3>Path</h3> + <li class="pkmn-list-item">)
      if (isResearchSection && customEntries.length === 0 && /pkmn-list-item/i.test(block)) {
        const h3Matches = [...block.matchAll(/<h3[^>]*>([\s\S]*?)<\/h3>/gi)];
        if (h3Matches.length > 0) {
          for (let hIdx = 0; hIdx < h3Matches.length; hIdx++) {
            const branchRaw = decodeHtmlEntities(h3Matches[hIdx][1].replace(/<[^>]+>/g, ''));
            const branchTask = `Ruta: ${translateResearchTaskToSpanish(branchRaw)}`;
            const bStart = (h3Matches[hIdx].index ?? 0) + h3Matches[hIdx][0].length;
            const bEnd =
              hIdx + 1 < h3Matches.length
                ? (h3Matches[hIdx + 1].index ?? block.length)
                : block.length;
            const bChunk = block.slice(bStart, bEnd);
            for (const li of bChunk.matchAll(/<li[^>]*class="[^"]*pkmn-list-item[^"]*"[^>]*>([\s\S]*?)<\/li>/gi)) {
              const inner = li[1];
              const imgM = inner.match(/<img[^>]*src="([^"]+)"/i);
              const nameM = inner.match(/class="pkmn-name"[^>]*>([\s\S]*?)<\/div>/i);
              pushMissionPokemon({
                missionTaskEs: branchTask,
                imgUrl: imgM?.[1] || '',
                rawName: (nameM?.[1] || '').replace(/<[^>]+>/g, ''),
                canBeShiny: /pokemon-cutout-shiny|shiny-icon|Can be Shiny/i.test(inner),
              });
            }
          }
        }
      }

      // Format D: Standard Pokémon cards (<li class="pkmn-list-item">) for Wild, Raids, Eggs, Debuts, Max
      if (!isResearchSection || customEntries.length === 0) {
        for (const li of block.matchAll(/<li[^>]*class="[^"]*pkmn-list-item[^"]*"[^>]*>([\s\S]*?)<\/li>/gi)) {
          const inner = li[1];
          const imgM = inner.match(/<img[^>]*src="([^"]+)"/i);
          const nameM = inner.match(/class="pkmn-name"[^>]*>([\s\S]*?)<\/div>/i);
          const imgUrl = imgM?.[1] || '';
          const rawName = decodeHtmlEntities((nameM?.[1] || '').replace(/<[^>]+>/g, ''));
          const dexId = extractDexIdFromImageUrl(imgUrl);
          if (!dexId) continue;
          const canBeShiny = /pokemon-cutout-shiny|shiny-icon|Can be Shiny/i.test(inner);

          const isCostume = isCostumeOrSpecialImage(imgUrl, rawName);
          const isRegionalForm = isRegionalFormImageOrName(imgUrl, rawName);

          if (isCostume || isRegionalForm || sectionTitle.startsWith('Estrenos')) {
            const markKey = buildCustomMarkKey(dexId, rawName);
            if (!seenCustom.has(markKey)) {
              seenCustom.add(markKey);
              const shouldDefaultInterested = isCostume || sectionTitle.startsWith('Estrenos');
              customEntries.push({
                markKey,
                dexId,
                displayName: translateCostumeNameToSpanish(rawName || `#${dexId}`),
                subtitle: isCostume
                  ? sectionTitle === 'Incursiones'
                    ? 'Incursión del evento (disfraz/especial)'
                    : 'Disfraz o estreno del evento'
                  : isRegionalForm
                    ? 'Forma regional del evento'
                    : 'Estreno del evento',
                access: sectionAccess,
                ...(canBeShiny ? { canBeShiny: true } : {}),
                boostedShiny: canBeShiny && isShinyBoostedSection,
                shinyRateLabel: canBeShiny ? rateLabel : undefined,
                defaultInterested: shouldDefaultInterested,
                ...(shouldDefaultInterested
                  ? { defaultTags: canBeShiny ? ['100%', 'Shiny'] : ['100%'] }
                  : {}),
                iconUrl: imgUrl || undefined,
              });
            }
          } else if (!seenDex.has(dexId)) {
            seenDex.add(dexId);
            dexIds.push(dexId);
            if (canBeShiny && isShinyBoostedSection) {
              pokemonMeta[dexId] = {
                access: sectionAccess,
                canBeShiny: true,
                boostedShiny: true,
                shinyRateLabel: rateLabel,
              };
            } else {
              pokemonMeta[dexId] = {
                access: sectionAccess,
                ...(canBeShiny ? { canBeShiny: true } : {}),
              };
            }
          }
        }
      }

      const missionItemRewards: LiveEventMissionItemReward[] = Array.from(missionItemMap.entries()).map(
        ([task, rewards]) => ({ task, rewards })
      );

      if (dexIds.length > 0 || customEntries.length > 0 || missionItemRewards.length > 0) {
        // Merge into existing section of same title if already added
        const existing = sections.find((s) => s.title === sectionTitle);
        if (existing) {
          for (const d of dexIds) {
            if (!existing.dexIds.includes(d)) existing.dexIds.push(d);
          }
          if (customEntries.length > 0) {
            existing.customEntries = existing.customEntries ?? [];
            for (const c of customEntries) {
              if (
                !existing.customEntries.some(
                  (x) => x.markKey === c.markKey && (x.missionTask || '') === (c.missionTask || '')
                )
              ) {
                existing.customEntries.push(c);
              }
            }
          }
          if (missionItemRewards.length > 0) {
            existing.missionItemRewards = existing.missionItemRewards ?? [];
            for (const item of missionItemRewards) {
              const prevItem = existing.missionItemRewards.find((x) => x.task === item.task);
              if (prevItem) {
                for (const r of item.rewards) {
                  if (!prevItem.rewards.includes(r)) prevItem.rewards.push(r);
                }
              } else {
                existing.missionItemRewards.push(item);
              }
            }
          }
        } else {
          sections.push({
            id: `${eventId}-sec-${sections.length + 1}`,
            title: sectionTitle,
            subtitle: sectionSubtitle,
            access: sectionAccess,
            dexIds,
            ...(customEntries.length > 0 ? { customEntries } : {}),
            ...(missionItemRewards.length > 0 ? { missionItemRewards } : {}),
            ...(Object.keys(pokemonMeta).length > 0 ? { pokemonMeta } : {}),
          });
        }
      }
    }
  } catch {
    // Non-fatal fallback
  }
  return { sections, bonuses };
}

async function fetchLiveScrapedDuckEventsAndRaids(): Promise<{
  events: LiveEventTemplate[];
  featuredRaidBosses: Array<{
    dexId: number;
    formLabel?: string;
    tier: '5star' | 'mega' | 'shadow5' | '3star' | '1star';
    shinyEligible?: boolean;
  }>;
}> {
  const events: LiveEventTemplate[] = [];
  const featuredRaidBosses: Array<{
    dexId: number;
    formLabel?: string;
    tier: '5star' | 'mega' | 'shadow5' | '3star' | '1star';
    shinyEligible?: boolean;
  }> = [];

  const [evRes, raidRes, researchRes] = await Promise.all([
    fetch('https://raw.githubusercontent.com/bigfoott/ScrapedDuck/data/events.min.json', {
      headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' },
    }).catch(() => null),
    fetch('https://raw.githubusercontent.com/bigfoott/ScrapedDuck/data/raids.min.json', {
      headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' },
    }).catch(() => null),
    fetch('https://raw.githubusercontent.com/bigfoott/ScrapedDuck/data/research.min.json', {
      headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' },
    }).catch(() => null),
  ]);

  const liveRaids: ScrapedDuckRaid[] = raidRes?.ok ? ((await raidRes.json()) as ScrapedDuckRaid[]) : [];
  const seenBossKey = new Set<string>();
  for (const r of liveRaids) {
    const dexId = extractDexIdFromImageUrl(r.image);
    if (!dexId) continue;
    const tLow = (r.tier || '').toLowerCase();
    const tier: '5star' | 'mega' | 'shadow5' | '3star' | '1star' = tLow.includes('mega')
      ? 'mega'
      : tLow.includes('shadow')
        ? 'shadow5'
        : tLow.includes('5')
          ? '5star'
          : tLow.includes('3')
            ? '3star'
            : '1star';
    const key = `${dexId}-${tier}`;
    if (seenBossKey.has(key)) continue;
    seenBossKey.add(key);
    featuredRaidBosses.push({
      dexId,
      formLabel: r.name && r.name.includes('(') ? r.name : undefined,
      tier,
      shinyEligible: Boolean(r.canBeShiny),
    });
  }

  if (!evRes?.ok) {
    return { events, featuredRaidBosses };
  }

  const rawEvents = (await evRes.json()) as ScrapedDuckEvent[];
  const now = Date.now();
  const SKIP_TYPES = new Set([
    'go-battle-league',
    'pokestop-showcase',
    'season',
    'go-pass',
    'timed-research',
    'choose-your-path',
    'research',
    'ticketed-event',
  ]);

  const candidates = rawEvents
    .filter((e) => {
      if (!e.eventID || !e.name || !e.start || !e.end) return false;
      if (SKIP_TYPES.has((e.eventType || '').toLowerCase())) return false;
      const startMs = Date.parse(e.start);
      const endMs = Date.parse(e.end);
      if (!Number.isFinite(startMs) || !Number.isFinite(endMs)) return false;
      // Keep events ending no more than 2h ago and starting within the next 10 days
      return endMs > now - 2 * 3600 * 1000 && startMs < now + 10 * 86400 * 1000;
    })
    .sort((a, b) => Date.parse(a.start || '') - Date.parse(b.start || ''))
    .slice(0, 14);

  let detailFetches = 0;

  for (const e of candidates) {
    const id = `live-${e.eventID}`;
    const typeLow = (e.eventType || '').toLowerCase();
    const category: LiveEventTemplate['category'] =
      typeLow === 'community-day'
        ? 'community'
        : typeLow === 'pokemon-spotlight-hour'
          ? 'spotlight'
          : typeLow === 'raid-day' || typeLow === 'raid-hour' || typeLow === 'raid-battles'
            ? 'raidday'
            : 'weekly';

    const sections: LiveEventSection[] = [];
    const freeBonuses: string[] = [];

    // 1. Structured spotlight data
    if (e.extraData?.spotlight) {
      const sp = e.extraData.spotlight;
      const dexIds = (sp.list ?? [])
        .map((x) => extractDexIdFromImageUrl(x.image))
        .filter((n, idx, arr) => n > 0 && arr.indexOf(n) === idx);
      if (dexIds.length === 0) {
        const single = extractDexIdFromImageUrl(sp.image);
        if (single > 0) dexIds.push(single);
      }
      if (dexIds.length > 0) {
        sections.push({
          id: `${id}-spotlight`,
          title: 'Salvaje (Hora Destacada)',
          subtitle: 'Aparición masiva durante 1 hora',
          access: 'free',
          dexIds,
        });
      }
      if (sp.bonus) freeBonuses.push(translateBonusToSpanish(sp.bonus));
    }

    // 2. Structured Community Day data
    if (e.extraData?.communityday) {
      const cd = e.extraData.communityday;
      const dexIds = (cd.spawns ?? [])
        .map((x) => extractDexIdFromImageUrl(x.image))
        .filter((n, idx, arr) => n > 0 && arr.indexOf(n) === idx);
      if (dexIds.length > 0) {
        const meta: LiveEventSection['pokemonMeta'] = {};
        for (const d of dexIds) {
          meta[d] = { access: 'free', boostedShiny: true, shinyRateLabel: '1/25' };
        }
        sections.push({
          id: `${id}-cday`,
          title: 'Salvaje (Día de la Comunidad)',
          subtitle: 'Ratio variocolor potenciado 1/25 durante el evento',
          access: 'free',
          dexIds,
          pokemonMeta: meta,
        });
      }
      for (const b of cd.bonuses ?? []) {
        if (b.text) freeBonuses.push(translateBonusToSpanish(b.text));
      }
    }

    // 3. Structured Raid Battles data (preserving alternate forms like Origin Forme / Therian / Galarian!)
    if (e.extraData?.raidbattles?.bosses?.length) {
      const bosses = e.extraData.raidbattles.bosses;
      const dexIds: number[] = [];
      const customEntries: LiveEventCustomEntry[] = [];
      const meta: LiveEventSection['pokemonMeta'] = {};
      const isMega = /mega/i.test(e.name || '');
      for (const b of bosses) {
        const d = extractDexIdFromImageUrl(b.image);
        if (!d) continue;
        const rawBossName = decodeHtmlEntities(b.name || '');
        const isSpecialForm =
          !isMega &&
          (/\b(origin|altered|therian|incarnate|alolan|galarian|hisuian|paldean|dusk|dawn|crowned|hero|ice rider|shadow rider)\b/i.test(
            rawBossName
          ) ||
            isRegionalFormImageOrName(b.image || '', rawBossName));
        if (isSpecialForm) {
          const markKey = buildCustomMarkKey(d, rawBossName);
          if (!customEntries.some((c) => c.markKey === markKey)) {
            customEntries.push({
              markKey,
              dexId: d,
              displayName: translateCostumeNameToSpanish(rawBossName),
              subtitle: 'Incursión 5★ (Forma especial)',
              access: 'free',
              boostedShiny: Boolean(b.canBeShiny),
              shinyRateLabel: b.canBeShiny ? '1/20' : undefined,
              iconUrl: b.image || undefined,
            });
          }
          continue;
        }
        if (dexIds.includes(d)) continue;
        dexIds.push(d);
        if (b.canBeShiny) {
          meta[d] = {
            access: 'free',
            boostedShiny: true,
            shinyRateLabel: isMega ? '1/64' : '1/20',
          };
        }
      }
      if (dexIds.length > 0 || customEntries.length > 0) {
        sections.push({
          id: `${id}-raids`,
          title: isMega ? 'Megaincursiones' : 'Incursiones destacadas',
          subtitle: isMega ? 'Ratio variocolor 1/64 en Megaincursiones' : 'Ratio variocolor 1/20 en Incursiones 5★',
          access: 'free',
          dexIds,
          ...(customEntries.length > 0 ? { customEntries } : {}),
          pokemonMeta: meta,
        });
      }
    }

    // 4. Scrape LeekDuck event page for full sections + Field/Timed/Special Research missions
    // (also runs on Community Days / Raid Days so they get their Field & Special Research tasks!)
    const startMs = Date.parse(e.start || '');
    const wantsDetailPage =
      sections.length === 0 ||
      typeLow === 'community-day' ||
      typeLow === 'raid-day' ||
      typeLow === 'event';
    if (wantsDetailPage && e.link && detailFetches < 8 && startMs < now + 7 * 86400 * 1000) {
      detailFetches++;
      const parsed = await parseLeekDuckEventPage(e.link, id);
      const hasStructuredWild = sections.some((s) => s.title.startsWith('Salvaje'));
      const hasStructuredRaids = sections.some((s) => s.title.includes('Incursiones'));
      for (const sec of parsed.sections) {
        if (hasStructuredWild && sec.title === 'Salvaje') continue;
        if (hasStructuredRaids && sec.title === 'Incursiones') continue;
        sections.push(sec);
      }
      for (const b of parsed.bonuses) {
        if (!freeBonuses.includes(b)) freeBonuses.push(b);
      }
    }

    // 5. Fallback for Raid Hours whose page didn't list <li> cards: match against active raids.min.json
    if (sections.length === 0 && typeLow === 'raid-hour' && liveRaids.length > 0) {
      const lowName = (e.name || '').toLowerCase();
      const matched = liveRaids
        .filter((r) => r.name && lowName.includes(r.name.toLowerCase().split(' ')[0]))
        .map((r) => extractDexIdFromImageUrl(r.image))
        .filter((n, idx, arr) => n > 0 && arr.indexOf(n) === idx);
      if (matched.length > 0) {
        const meta: LiveEventSection['pokemonMeta'] = {};
        for (const d of matched) {
          meta[d] = { access: 'free', boostedShiny: true, shinyRateLabel: '1/20' };
        }
        sections.push({
          id: `${id}-raidhour`,
          title: 'Incursiones 5★ (Hora de Incursiones)',
          subtitle: 'Ratio variocolor 1/20 durante 18:00–19:00',
          access: 'free',
          dexIds: matched,
          pokemonMeta: meta,
        });
      }
    }

    if (sections.length === 0) continue;

    events.push({
      id,
      name: translateEventTitleToSpanish(e.name || ''),
      dateRange: formatEventDateRangeEs(e.start, e.end),
      category,
      startsAt: e.start,
      endsAt: e.end,
      isTemporaryEvent: true,
      ...(freeBonuses.length > 0
        ? {
            bonuses: {
              free: freeBonuses.slice(0, 8),
              ticket: [],
              freeShinyRate:
                category === 'community'
                  ? '1/25 (Día de la Comunidad)'
                  : category === 'raidday'
                    ? '1/20 en 5★ · 1/64 en Megas'
                    : 'Estándar del evento',
              ticketShinyRate: 'Igual que gratis (sin entrada especial)',
            },
          }
        : {}),
      sections,
    });
  }

  // Append active Seasonal Field Research missions from ScrapedDuck research.min.json
  // (automatically bundled into "Rotación activa" in Events and surfaced in Radar active missions!)
  if (researchRes?.ok) {
    try {
      const rawResearch = (await researchRes.json()) as Array<{
        text?: string;
        type?: string;
        rewards?: Array<{
          name?: string;
          image?: string;
          canBeShiny?: boolean;
          combatPower?: { min?: number; max?: number };
        }>;
      }>;
      const seasonalEntries: LiveEventCustomEntry[] = [];
      const seenSeasonal = new Set<string>();
      for (const taskItem of rawResearch ?? []) {
        // ScrapedDuck marks pure seasonal Field Research with a category `type`
        // (catch, throw, battle, explore, training, buddy, rocket), while event-specific
        // tasks omit `type` or set `type: "event"`. Keep event tasks strictly inside their own Event!
        const taskType = String(taskItem.type || '').trim().toLowerCase();
        if (!taskType || taskType === 'event') continue;
        const rawText = String(taskItem.text || '').replace(/<[^>]+>/g, '').trim();
        if (!rawText || !Array.isArray(taskItem.rewards) || taskItem.rewards.length === 0) continue;
        const taskEs = translateResearchTaskToSpanish(rawText);
        for (const rew of taskItem.rewards) {
          const imgUrl = String(rew.image || '').trim();
          const dexId = extractDexIdFromImageUrl(imgUrl);
          if (!dexId) continue;
          const cleanName = decodeHtmlEntities(rew.name || '');
          const isCostume = isCostumeOrSpecialImage(imgUrl, cleanName);
          const isRegionalForm = isRegionalFormImageOrName(imgUrl, cleanName);
          const markKey =
            isCostume || isRegionalForm
              ? buildCustomMarkKey(dexId, cleanName)
              : `seasonal-${dexId}`;
          const dedupKey = `${taskEs}::${markKey}`;
          if (seenSeasonal.has(dedupKey)) continue;
          seenSeasonal.add(dedupKey);
          const maxCp =
            typeof rew.combatPower?.max === 'number' && rew.combatPower.max > 0
              ? rew.combatPower.max
              : undefined;
          seasonalEntries.push({
            markKey,
            dexId,
            displayName: translateCostumeNameToSpanish(cleanName || `#${dexId}`),
            subtitle: isCostume
              ? 'Disfraz en misión de temporada'
              : isRegionalForm
                ? 'Forma regional en misión'
                : 'Misión de temporada (Poképarada)',
            missionTask: taskEs,
            ...(maxCp ? { maxCp100: maxCp } : {}),
            access: 'free',
            ...(rew.canBeShiny === true ? { canBeShiny: true } : {}),
            boostedShiny: false,
            iconUrl: imgUrl || undefined,
          });
        }
      }
      if (seasonalEntries.length > 0) {
        events.push({
          id: 'live-seasonal-field-research',
          name: 'Misiones de temporada',
          dateRange: 'En curso · Investigación de campo',
          category: 'weekly',
          startsAt: new Date(now - 3_600_000).toISOString(),
          endsAt: new Date(now + 7 * 86_400_000).toISOString(),
          isTemporaryEvent: true,
          sections: [
            {
              id: 'seasonal-field-research',
              title: 'Misiones de temporada (Poképaradas)',
              subtitle: 'Investigación de campo activa esta temporada · PC 100% (Nv. 15)',
              access: 'free',
              dexIds: [],
              customEntries: seasonalEntries,
            },
          ],
        });
      }
    } catch {
      // Non-fatal if research.min.json temporarily unavailable
    }
  }

  return { events, featuredRaidBosses };
}

function formatCatalogStamp(d: Date): string {
  const yyyy = d.getUTCFullYear();
  const mm = String(d.getUTCMonth() + 1).padStart(2, '0');
  const dd = String(d.getUTCDate()).padStart(2, '0');
  return `${yyyy}${mm}${dd}`;
}

function humanizeCostumeToken(token: string): { label: string; event: string; year?: number } {
  const clean = token.replace(/^c/i, '').toUpperCase();
  const yearMatch = clean.match(/(202[6-9]|203\d)/);
  const year = yearMatch ? Number(yearMatch[1]) : undefined;
  if (/WINTER|HOLIDAY|XMAS|FESTIVE/.test(clean)) {
    return {
      label: year ? `Atuendo festivo (${year})` : 'Atuendo festivo',
      event: year ? `Fiestas de Invierno ${year}` : 'Fiestas de Invierno',
      year,
    };
  }
  if (/HALLOWEEN|SPOOKY/.test(clean)) {
    return {
      label: year ? `Disfraz de Halloween (${year})` : 'Disfraz de Halloween',
      event: year ? `Halloween ${year}` : 'Halloween',
      year,
    };
  }
  if (/FASHION|STYLE/.test(clean)) {
    return {
      label: year ? `Semana de la Moda (${year})` : 'Semana de la Moda',
      event: year ? `Semana de la Moda ${year}` : 'Semana de la Moda',
      year,
    };
  }
  if (/GOFEST|FEST/.test(clean)) {
    return {
      label: year ? `GO Fest (${year})` : 'GO Fest',
      event: year ? `Pokémon GO Fest ${year}` : 'Pokémon GO Fest',
      year,
    };
  }
  if (/TOUR/.test(clean)) {
    return {
      label: year ? `Tour de GO (${year})` : 'Tour de GO',
      event: year ? `Tour de Pokémon GO ${year}` : 'Tour de Pokémon GO',
      year,
    };
  }
  const readable = clean
    .replace(/_/g, ' ')
    .toLowerCase()
    .replace(/\b\w/g, (ch) => ch.toUpperCase());
  return {
    label: readable,
    event: year ? `Evento ${year}` : 'Evento especial',
    year,
  };
}

/**
 * Fetches live official PvPoke global rankings (Great 1500, Ultra 2500, Master ∞)
 * and packs them into the compact dex/form dictionary consumed by the client.
 */
async function fetchLivePvpMetaRankings(): Promise<LivePvpMetaPayload | null> {
  const baseUrl = 'https://raw.githubusercontent.com/pvpoke/pvpoke/master/src/data';
  const headers = { 'User-Agent': 'TradeSyncPG-Worker/3.5' };
  const [gmRes, gRes, uRes, mRes] = await Promise.all([
    fetch(`${baseUrl}/gamemaster/pokemon.json`, { headers }),
    fetch(`${baseUrl}/rankings/all/overall/rankings-1500.json`, { headers }),
    fetch(`${baseUrl}/rankings/all/overall/rankings-2500.json`, { headers }),
    fetch(`${baseUrl}/rankings/all/overall/rankings-10000.json`, { headers }),
  ]);
  if (!gmRes.ok || !gRes.ok || !uRes.ok || !mRes.ok) return null;

  const gm = (await gmRes.json()) as Array<{ speciesId?: string; dex?: number }>;
  const dexBySpeciesId = new Map<string, number>();
  for (const p of gm) {
    if (p.speciesId && typeof p.dex === 'number' && p.dex > 0) {
      dexBySpeciesId.set(p.speciesId, p.dex);
    }
  }

  const formSuffixMap: Record<string, string> = {
    alolan: 'alola',
    galarian: 'galar',
    hisuian: 'hisui',
    paldean: 'paldea',
    paldean_combat: 'paldea_combat',
    paldean_blaze: 'paldea_blaze',
    paldean_aqua: 'paldea_aqua',
    armored: 'armored',
    attack: 'attack',
    defense: 'defense',
    speed: 'speed',
    origin: 'origin',
    sky: 'sky',
    therian: 'therian',
    black: 'black',
    white: 'white',
    unbound: 'unbound',
    dawn_wings: 'dawn_wings',
    dusk_mane: 'dusk_mane',
    crowned_sword: 'crowned',
    crowned_shield: 'crowned',
    midday: 'midday',
    midnight: 'midnight',
    dusk: 'dusk',
    female: 'female',
    small: 'small',
    average: 'average',
    large: 'large',
    super: 'super',
  };

  const toKey = (speciesId: string): string | null => {
    if (speciesId.endsWith('_shadow') || speciesId.includes('_mega')) return null;
    const dex = dexBySpeciesId.get(speciesId);
    if (!dex) return null;
    for (const [suffix, formId] of Object.entries(formSuffixMap)) {
      if (speciesId.endsWith(`_${suffix}`)) {
        return `${dex}:${formId}`;
      }
    }
    return String(dex);
  };

  const entries: Record<string, { g?: [number, number]; u?: [number, number]; m?: [number, number] }> = {};
  const ingest = (
    list: Array<{ speciesId?: string; score?: number }>,
    slot: 'g' | 'u' | 'm'
  ): number => {
    for (let i = 0; i < list.length; i++) {
      const sid = list[i]?.speciesId;
      const score = list[i]?.score;
      if (!sid || typeof score !== 'number') continue;
      const key = toKey(sid);
      if (!key) continue;
      const rec = entries[key] ?? (entries[key] = {});
      if (!rec[slot]) {
        rec[slot] = [i + 1, Math.round(score * 10) / 10];
      }
    }
    return list.length;
  };

  const greatList = (await gRes.json()) as Array<{ speciesId?: string; score?: number }>;
  const ultraList = (await uRes.json()) as Array<{ speciesId?: string; score?: number }>;
  const masterList = (await mRes.json()) as Array<{ speciesId?: string; score?: number }>;

  const totals = {
    great: ingest(greatList, 'g'),
    ultra: ingest(ultraList, 'u'),
    master: ingest(masterList, 'm'),
  };

  if (Object.keys(entries).length < 100) return null;
  return {
    updatedAt: new Date().toISOString(),
    totals,
    entries,
  };
}

/**
 * Automatic daily catalog refresher (invoked by Cloudflare Cron `0 6 * * *` and admin sync endpoint).
 * Non-destructively merges newly released PokeMiners 2026+ costume icons (and upgrades placeholders
 * like Winter Holiday 2026 Tangela/Paldean Wooper as soon as official assets drop) plus any #1026+
 * PokéAPI species into D1 `catalog_state`.
 */
async function syncLiveCatalogFromUpstream(env: Env): Promise<{
  ok: boolean;
  changed: boolean;
  upgradedIcons: number;
  addedCostumes: number;
  addedSpecies: number;
  updatedRegionals: number;
  liveEventsCount: number;
  liveRaidsCount: number;
  catalogVersion: string;
}> {
  let manifest: LiveCatalogManifest | null = null;
  const row = await env.DB.prepare('SELECT manifest_json FROM catalog_state WHERE id = ?')
    .bind('live')
    .first<{ manifest_json: string }>();
  if (row?.manifest_json) {
    try {
      manifest = JSON.parse(row.manifest_json) as LiveCatalogManifest;
    } catch {
      manifest = null;
    }
  }
  if (!manifest) {
    const fallbackUrl =
      env.CATALOG_FALLBACK_URL ||
      'https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/data-version.json';
    const upstream = await fetch(fallbackUrl, {
      headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' },
    });
    if (upstream.ok) {
      manifest = (await upstream.json()) as LiveCatalogManifest;
    }
  }
  if (!manifest || typeof manifest !== 'object') {
    return {
      ok: false,
      changed: false,
      upgradedIcons: 0,
      addedCostumes: 0,
      addedSpecies: 0,
      updatedRegionals: 0,
      liveEventsCount: 0,
      liveRaidsCount: 0,
      catalogVersion: '',
    };
  }

  const costumes: LiveCostumeAddition[] = Array.isArray(manifest.costumeAdditions)
    ? [...manifest.costumeAdditions]
    : [];
  const pokedexAdditions: LivePokedexAddition[] = Array.isArray(manifest.pokedexAdditions)
    ? [...manifest.pokedexAdditions]
    : [];
  const regionalSpecies: Record<string, string> = {
    ...(manifest.regionalLocations?.species ?? {}),
  };
  const regionalForms: Record<string, string> = {
    ...(manifest.regionalLocations?.forms ?? {}),
  };

  let upgradedIcons = 0;
  let addedCostumes = 0;
  let addedSpecies = 0;
  let updatedRegionals = 0;
  let liveEventsCount = 0;
  let liveRaidsCount = 0;
  let eventsOrRaidsChanged = false;
  let pvpMetaChanged = false;

  // 1. Scan PokeMiners Addressable Assets tree for 2026+ costumes & icon upgrades
  try {
    const contentsRes = await fetch(
      'https://api.github.com/repos/PokeMiners/pogo_assets/contents/Images/Pokemon%20-%20256x256',
      { headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5', Accept: 'application/vnd.github+json' } }
    );
    if (contentsRes.ok) {
      const dirEntries = (await contentsRes.json()) as Array<{ name?: string; sha?: string }>;
      const addrDir = dirEntries.find((e) => e.name === 'Addressable Assets' && e.sha);
      if (addrDir?.sha) {
        const treeRes = await fetch(
          `https://api.github.com/repos/PokeMiners/pogo_assets/git/trees/${addrDir.sha}`,
          { headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5', Accept: 'application/vnd.github+json' } }
        );
        if (treeRes.ok) {
          const treeJson = (await treeRes.json()) as { tree?: Array<{ path?: string }> };
          const grouped = new Map<
            string,
            { dexId: number; formToken: string; costumeToken: string; normal?: string; shiny?: string }
          >();

          for (const item of treeJson.tree ?? []) {
            const p = item.path || '';
            const m = p.match(/^pm(\d+)(?:\.f([A-Z0-9_]+))?\.c([A-Z0-9_]+)(\.s)?\.icon\.png$/);
            if (!m) continue;
            const dexId = Number(m[1]);
            const formToken = m[2] || '';
            const costumeToken = m[3];
            const isShiny = Boolean(m[4]);
            if (!/(202[6-9]|203\d)/.test(costumeToken)) continue;
            const key = `${dexId}|${formToken}|${costumeToken}`;
            const cur = grouped.get(key) ?? { dexId, formToken, costumeToken };
            if (isShiny) cur.shiny = p;
            else cur.normal = p;
            grouped.set(key, cur);
          }

          const existingIconFiles = new Set(costumes.map((c) => c.iconFile));

          for (const asset of grouped.values()) {
            if (!asset.normal) continue;
            const isWinter2026 = /WINTER_2026|HOLIDAY_2026|XMAS_2026/.test(asset.costumeToken);
            // Upgrade placeholder Winter 2026 entries once PokeMiners uploads their icons
            if (isWinter2026) {
              const placeholder = costumes.find(
                (c) =>
                  c.dexId === asset.dexId &&
                  c.id.includes('winter-2026') &&
                  !c.iconFile.includes('.c')
              );
              if (placeholder) {
                placeholder.iconFile = asset.normal;
                if (asset.shiny) {
                  placeholder.shinyIconFile = asset.shiny;
                  placeholder.shinyEligible = true;
                }
                existingIconFiles.add(asset.normal);
                upgradedIcons++;
                continue;
              }
            }

            if (existingIconFiles.has(asset.normal)) continue;
            const slug = asset.costumeToken.toLowerCase().replace(/[^a-z0-9]+/g, '-');
            const formSlug = asset.formToken ? `-${asset.formToken.toLowerCase()}` : '';
            const id = `c-${asset.dexId}${formSlug}-${slug}`;
            if (costumes.some((c) => c.id === id)) continue;

            const info = humanizeCostumeToken(asset.costumeToken);
            costumes.push({
              id,
              dexId: asset.dexId,
              label: info.label,
              event: info.event,
              eventYear: info.year,
              iconFile: asset.normal,
              shinyIconFile: asset.shiny,
              shinyEligible: Boolean(asset.shiny),
              evolvable: false,
            });
            existingIconFiles.add(asset.normal);
            addedCostumes++;
          }
        }
      }
    }
  } catch {
    // Non-fatal: keep existing costumes untouched if GitHub rate-limits
  }

  // 2. Check PokéAPI for brand-new official species #1026+
  try {
    const speciesRes = await fetch('https://pokeapi.co/api/v2/pokemon-species?limit=30&offset=1025', {
      headers: { 'User-Agent': 'TradeSyncPG-Worker/3.5' },
    });
    if (speciesRes.ok) {
      const data = (await speciesRes.json()) as { results?: Array<{ name?: string; url?: string }> };
      const existingDex = new Set(pokedexAdditions.map((p) => p.dexId));
      for (const entry of data.results ?? []) {
        const idMatch = (entry.url || '').match(/\/(\d+)\/?$/);
        const dexId = idMatch ? Number(idMatch[1]) : 0;
        if (dexId <= 1025 || existingDex.has(dexId) || !entry.name) continue;
        const displayName = entry.name
          .split('-')
          .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
          .join(' ');
        pokedexAdditions.push({ dexId, name: displayName });
        existingDex.add(dexId);
        addedSpecies++;
      }
    }
  } catch {
    // Non-fatal: keep existing pokedexAdditions untouched
  }

  // 3. Refresh geographic region-exclusive Pokémon from Pokémon GO Wiki (real-world exclusives)
  try {
    const liveGeoRegionals = await fetchLiveGeographicRegionals();
    for (const [dexKey, hint] of Object.entries(liveGeoRegionals)) {
      if (hint && regionalSpecies[dexKey] !== hint) {
        regionalSpecies[dexKey] = hint;
        updatedRegionals++;
      }
    }
  } catch {
    // Non-fatal: preserve existing geographic regionals
  }

  // 4. Refresh real-time temporary events (weekly, Community Day, Raid Hour, Spotlight, Hatch Day) & active raids
  try {
    const liveFeed = await fetchLiveScrapedDuckEventsAndRaids();
    if (liveFeed.events.length > 0) {
      const existingEvents = Array.isArray(manifest.events)
        ? (manifest.events as LiveEventTemplate[])
        : [];
      const preservedManual = existingEvents.filter((ev) => ev && !String(ev.id || '').startsWith('live-'));
      const nextEvents = [...preservedManual, ...liveFeed.events];
      if (JSON.stringify(existingEvents) !== JSON.stringify(nextEvents)) {
        manifest.events = nextEvents;
        eventsOrRaidsChanged = true;
      }
      liveEventsCount = liveFeed.events.length;
    }
    if (liveFeed.featuredRaidBosses.length > 0) {
      const prevRaids = JSON.stringify(manifest.featuredRaidBosses ?? []);
      const nextRaids = JSON.stringify(liveFeed.featuredRaidBosses);
      if (prevRaids !== nextRaids) {
        manifest.featuredRaidBosses = liveFeed.featuredRaidBosses;
        eventsOrRaidsChanged = true;
      }
      liveRaidsCount = liveFeed.featuredRaidBosses.length;
    }
  } catch {
    // Non-fatal: preserve existing live events/raids if upstream is temporarily unavailable
  }

  // 5. Refresh live PvPoke global meta rankings (Great 1500, Ultra 2500, Master ∞)
  try {
    const livePvpMeta = await fetchLivePvpMetaRankings();
    if (livePvpMeta) {
      const prevEntries = JSON.stringify(manifest.pvpMetaRankings?.entries ?? {});
      const nextEntries = JSON.stringify(livePvpMeta.entries);
      if (prevEntries !== nextEntries) {
        manifest.pvpMetaRankings = livePvpMeta;
        pvpMetaChanged = true;
      }
    }
  } catch {
    // Non-fatal: preserve existing PvPoke rankings if upstream is temporarily unavailable
  }

  // 6. Refresh live Pokémon GO released species & shiny availability from Pokémon GO Wiki (Fandom)
  let availabilityChanged = false;
  try {
    const parseFandomAvailabilityHtml = (html: string): { released: Set<number>; unavailable: Set<number> } => {
      const released = new Set<number>();
      const unavailable = new Set<number>();
      const blocks = html.split(/<div class="pogo-list-item(?=[\s"])/);
      for (let i = 1; i < blocks.length; i += 1) {
        const b = blocks[i];
        const numMatch = b.match(/class="pogo-list-item-number"[^>]*>#(\d{4})</);
        if (!numMatch) continue;
        const id = parseInt(numMatch[1], 10);
        if (!Number.isInteger(id) || id <= 0 || released.has(id) || unavailable.has(id)) continue;
        const tagEnd = b.indexOf('>');
        const classPart = tagEnd > 0 ? b.slice(0, tagEnd) : '';
        if (/greyed-out/i.test(classPart)) {
          unavailable.add(id);
        } else {
          released.add(id);
        }
      }
      return { released, unavailable };
    };

    const [relRes, shinyRes] = await Promise.all([
      fetch(
        'https://pokemongo.fandom.com/api.php?action=parse&page=List_of_Pok%C3%A9mon&prop=text&format=json',
        { headers: { 'User-Agent': 'TradeSync-PG-Worker/3.5' } }
      ),
      fetch(
        'https://pokemongo.fandom.com/api.php?action=parse&page=List_of_Shiny_Pok%C3%A9mon&prop=text&format=json',
        { headers: { 'User-Agent': 'TradeSync-PG-Worker/3.5' } }
      ),
    ]);
    if (relRes.ok && shinyRes.ok) {
      const relJson = (await relRes.json()) as { parse?: { text?: { '*'?: string } } };
      const shinyJson = (await shinyRes.json()) as { parse?: { text?: { '*'?: string } } };
      const relHtml = relJson.parse?.text?.['*'] ?? '';
      const shinyHtml = shinyJson.parse?.text?.['*'] ?? '';
      if (relHtml.length > 10_000 && shinyHtml.length > 10_000) {
        const baseParsed = parseFandomAvailabilityHtml(relHtml);
        const shinyParsed = parseFandomAvailabilityHtml(shinyHtml);
        const shinyIds = Array.from(shinyParsed.released).sort((a, b) => a - b);
        const relSet = new Set<number>(baseParsed.released);
        for (const sid of shinyIds) relSet.add(sid);
        const releasedDexIds = Array.from(relSet).sort((a, b) => a - b);
        if (releasedDexIds.length >= 800 && shinyIds.length >= 700) {
          const prevKey = JSON.stringify({
            r: manifest.availability?.releasedDexIds ?? [],
            s: manifest.availability?.shinyReleasedDexIds ?? [],
          });
          const nextKey = JSON.stringify({ r: releasedDexIds, s: shinyIds });
          if (prevKey !== nextKey) {
            manifest.availability = {
              updatedAt: new Date().toISOString(),
              releasedDexIds,
              shinyReleasedDexIds: shinyIds,
            };
            availabilityChanged = true;
          }
        }
      }
    }
  } catch {
    // Non-fatal: keep embedded/previous availability snapshot if Pokémon GO Wiki is temporarily unavailable
  }

  const changed =
    upgradedIcons > 0 ||
    addedCostumes > 0 ||
    addedSpecies > 0 ||
    updatedRegionals > 0 ||
    eventsOrRaidsChanged ||
    pvpMetaChanged ||
    availabilityChanged;
  const now = new Date();
  const baseVersion = (manifest.catalogVersion || '3.5.0').split('-')[0] || '3.5.0';
  const nextVersion = changed ? `${baseVersion}-${formatCatalogStamp(now)}` : (manifest.catalogVersion || `${baseVersion}-${formatCatalogStamp(now)}`);

  if (changed) {
    manifest.catalogVersion = nextVersion;
    manifest.updatedAt = now.toISOString();
    manifest.costumeAdditions = costumes;
    manifest.pokedexAdditions = pokedexAdditions;
    manifest.regionalLocations = {
      species: regionalSpecies,
      forms: regionalForms,
    };
    await env.DB.prepare(
      `INSERT INTO catalog_state (id, manifest_json, updated_at)
       VALUES ('live', ?, ?)
       ON CONFLICT(id) DO UPDATE SET manifest_json = excluded.manifest_json, updated_at = excluded.updated_at`
    )
      .bind(JSON.stringify(manifest), Date.now())
      .run();
  }

  return {
    ok: true,
    changed,
    upgradedIcons,
    addedCostumes,
    addedSpecies,
    updatedRegionals,
    liveEventsCount,
    liveRaidsCount,
    catalogVersion: nextVersion,
  };
}

let friendRequestsTableReady = false;

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method === 'OPTIONS') {
      return new Response(null, { status: 204, headers: CORS_HEADERS });
    }

    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, '') || '/';

    try {
      // 1. Health check
      if (path === '/health' && request.method === 'GET') {
        return jsonResponse({
          ok: true,
          service: 'tradesync-pg-api',
          version: '1.0.0',
          timestamp: Date.now(),
        });
      }

      // 1b. Private User Accounts (Username + Password + E2EE Cloud Vault)
      if (path === '/api/v1/auth/status' && request.method === 'GET') {
        const q = normalizeUsername(url.searchParams.get('username') || '');
        if (q.length < 2) return jsonResponse({ exists: false });
        const row = await env.DB.prepare(
          'SELECT display_username, created_at FROM user_accounts WHERE normalized_username = ?'
        )
          .bind(q)
          .first<{ display_username: string; created_at: number }>();
        return jsonResponse({
          exists: Boolean(row),
          displayUsername: row?.display_username ?? null,
        });
      }

      if (path === '/api/v1/auth/register' && request.method === 'POST') {
        const body = (await request.json()) as {
          username?: string;
          password?: string;
          profileId?: string;
          vaultCipher?: string;
          referrerUsername?: string;
        };
        const display = (body.username || '').trim().slice(0, 32);
        const norm = normalizeUsername(display);
        const password = body.password || '';
        if (norm.length < 2) {
          return jsonResponse({ error: 'invalid_username', message: 'El usuario debe tener al menos 2 caracteres.' }, 400);
        }
        if (password.length < 6 || password.length > 128) {
          return jsonResponse({ error: 'invalid_password', message: 'La contraseña debe tener al menos 6 caracteres.' }, 400);
        }
        const existing = await env.DB.prepare(
          'SELECT normalized_username FROM user_accounts WHERE normalized_username = ?'
        )
          .bind(norm)
          .first();
        if (existing) {
          return jsonResponse(
            {
              error: 'username_taken',
              message: 'Ese usuario ya está registrado. Inicia sesión con tu contraseña.',
            },
            409
          );
        }

        const salt = generateRandomHex(16);
        const hash = await hashPasswordPbkdf2(password, salt);
        const now = Date.now();
        const vaultCipher =
          typeof body.vaultCipher === 'string' && body.vaultCipher.length <= 1_500_000
            ? body.vaultCipher
            : null;
        const profileId = (body.profileId || `p-${norm}`).slice(0, 80);

        await env.DB.prepare(
          `INSERT INTO user_accounts
             (normalized_username, display_username, password_hash, password_salt, profile_id, vault_cipher, vault_updated_at, created_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
        )
          .bind(norm, display, hash, salt, profileId, vaultCipher, vaultCipher ? now : 0, now)
          .run();

        // Ensure friend profile exists and auto-add the inviter as a mutual friend when registered via a share link
        await ensureFriendProfile(env, norm, display, profileId, '');
        let referredByDisplay: string | null = null;
        const refNorm = normalizeUsername(body.referrerUsername || '');
        if (refNorm.length >= 2 && refNorm !== norm) {
          try {
            const refAcc = await env.DB.prepare(
              'SELECT normalized_username, display_username, profile_id FROM user_accounts WHERE normalized_username = ?'
            )
              .bind(refNorm)
              .first<{ normalized_username: string; display_username: string; profile_id: string }>();
            if (refAcc) {
              await ensureFriendProfile(
                env,
                refAcc.normalized_username,
                refAcc.display_username,
                refAcc.profile_id || `p-${refAcc.normalized_username}`,
                ''
              );
              const [a, b] =
                norm < refAcc.normalized_username
                  ? [norm, refAcc.normalized_username]
                  : [refAcc.normalized_username, norm];
              await env.DB.prepare(
                'INSERT OR IGNORE INTO friendships (user_a, user_b, created_at) VALUES (?, ?, ?)'
              )
                .bind(a, b, now)
                .run();
              referredByDisplay = refAcc.display_username;
            }
          } catch {
            // Non-fatal: registration still succeeds even if referral linking fails
          }
        }

        const sessionToken = await createSessionForUser(env, norm);
        return jsonResponse({
          ok: true,
          sessionToken,
          username: display,
          normalizedUsername: norm,
          profileId,
          vaultUpdatedAt: vaultCipher ? now : 0,
          referredFriend: referredByDisplay,
        });
      }

      if (path === '/api/v1/auth/login' && request.method === 'POST') {
        const body = (await request.json()) as { username?: string; password?: string };
        const norm = normalizeUsername(body.username || '');
        const password = body.password || '';
        if (norm.length < 2 || password.length < 1) {
          return jsonResponse({ error: 'invalid_credentials', message: 'Introduce tu usuario y contraseña.' }, 400);
        }
        const row = await env.DB.prepare(
          `SELECT normalized_username, display_username, password_hash, password_salt, profile_id, vault_cipher, vault_updated_at
           FROM user_accounts WHERE normalized_username = ?`
        )
          .bind(norm)
          .first<{
            normalized_username: string;
            display_username: string;
            password_hash: string;
            password_salt: string;
            profile_id: string;
            vault_cipher: string | null;
            vault_updated_at: number;
          }>();

        if (!row) {
          return jsonResponse({ error: 'invalid_credentials', message: 'Usuario o contraseña incorrectos.' }, 401);
        }

        const candidateHash = await hashPasswordPbkdf2(password, row.password_salt);
        if (!constantTimeEqualHex(candidateHash, row.password_hash)) {
          return jsonResponse({ error: 'invalid_credentials', message: 'Usuario o contraseña incorrectos.' }, 401);
        }

        const sessionToken = await createSessionForUser(env, norm);
        return jsonResponse({
          ok: true,
          sessionToken,
          username: row.display_username,
          normalizedUsername: row.normalized_username,
          profileId: row.profile_id,
          vaultCipher: row.vault_cipher,
          vaultUpdatedAt: row.vault_updated_at,
        });
      }

      if (path === '/api/v1/auth/me' && request.method === 'GET') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth) return jsonResponse({ error: 'unauthorized' }, 401);
        const row = await env.DB.prepare(
          'SELECT display_username, profile_id, vault_updated_at FROM user_accounts WHERE normalized_username = ?'
        )
          .bind(auth.normalizedUsername)
          .first<{ display_username: string; profile_id: string; vault_updated_at: number }>();
        if (!row) return jsonResponse({ error: 'unauthorized' }, 401);
        return jsonResponse({
          ok: true,
          username: row.display_username,
          normalizedUsername: auth.normalizedUsername,
          profileId: row.profile_id,
          vaultUpdatedAt: row.vault_updated_at,
        });
      }

      if (path === '/api/v1/auth/vault' && request.method === 'GET') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth) return jsonResponse({ error: 'unauthorized' }, 401);
        const row = await env.DB.prepare(
          'SELECT vault_cipher, vault_updated_at FROM user_accounts WHERE normalized_username = ?'
        )
          .bind(auth.normalizedUsername)
          .first<{ vault_cipher: string | null; vault_updated_at: number }>();
        return jsonResponse({
          ok: true,
          vaultCipher: row?.vault_cipher ?? null,
          vaultUpdatedAt: row?.vault_updated_at ?? 0,
        });
      }

      if (path === '/api/v1/auth/vault' && request.method === 'PUT') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth) return jsonResponse({ error: 'unauthorized' }, 401);
        const body = (await request.json()) as { vaultCipher?: string; updatedAt?: number };
        if (typeof body.vaultCipher !== 'string' || body.vaultCipher.length === 0) {
          return jsonResponse({ error: 'invalid_vault' }, 400);
        }
        if (body.vaultCipher.length > 1_500_000) {
          return jsonResponse({ error: 'vault_too_large' }, 413);
        }
        const now = Number(body.updatedAt) || Date.now();
        await env.DB.prepare(
          'UPDATE user_accounts SET vault_cipher = ?, vault_updated_at = ? WHERE normalized_username = ?'
        )
          .bind(body.vaultCipher, now, auth.normalizedUsername)
          .run();
        return jsonResponse({ ok: true, vaultUpdatedAt: now });
      }

      if (path === '/api/v1/auth/change-password' && request.method === 'POST') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth) return jsonResponse({ error: 'unauthorized' }, 401);
        const body = (await request.json()) as {
          currentPassword?: string;
          newPassword?: string;
          newVaultCipher?: string;
        };
        const currentPassword = body.currentPassword || '';
        const newPassword = body.newPassword || '';
        if (newPassword.length < 6 || newPassword.length > 128) {
          return jsonResponse({ error: 'invalid_password', message: 'La nueva contraseña debe tener al menos 6 caracteres.' }, 400);
        }
        const row = await env.DB.prepare(
          'SELECT password_hash, password_salt FROM user_accounts WHERE normalized_username = ?'
        )
          .bind(auth.normalizedUsername)
          .first<{ password_hash: string; password_salt: string }>();
        if (!row) return jsonResponse({ error: 'unauthorized' }, 401);

        const curHash = await hashPasswordPbkdf2(currentPassword, row.password_salt);
        if (!constantTimeEqualHex(curHash, row.password_hash)) {
          return jsonResponse({ error: 'wrong_password', message: 'La contraseña actual no es correcta.' }, 401);
        }

        const nextSalt = generateRandomHex(16);
        const nextHash = await hashPasswordPbkdf2(newPassword, nextSalt);
        const now = Date.now();

        if (typeof body.newVaultCipher === 'string' && body.newVaultCipher.length <= 1_500_000) {
          await env.DB.prepare(
            'UPDATE user_accounts SET password_hash = ?, password_salt = ?, vault_cipher = ?, vault_updated_at = ? WHERE normalized_username = ?'
          )
            .bind(nextHash, nextSalt, body.newVaultCipher, now, auth.normalizedUsername)
            .run();
        } else {
          await env.DB.prepare(
            'UPDATE user_accounts SET password_hash = ?, password_salt = ? WHERE normalized_username = ?'
          )
            .bind(nextHash, nextSalt, auth.normalizedUsername)
            .run();
        }

        // Rotate sessions so old tokens are invalidated
        await env.DB.prepare('DELETE FROM auth_sessions WHERE normalized_username = ?')
          .bind(auth.normalizedUsername)
          .run();
        const sessionToken = await createSessionForUser(env, auth.normalizedUsername);
        return jsonResponse({ ok: true, sessionToken });
      }

      if (path === '/api/v1/auth/logout' && request.method === 'POST') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (auth) {
          await env.DB.prepare('DELETE FROM auth_sessions WHERE token_hash = ?')
            .bind(auth.tokenHash)
            .run();
        }
        return jsonResponse({ ok: true });
      }

      // Permanent self-service account & cloud data deletion (Google Play User Data Policy compliance)
      if (path === '/api/v1/auth/account' && request.method === 'DELETE') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth) {
          return jsonResponse({ ok: false, message: 'Sesión no válida o caducada.' }, 401);
        }
        const body = (await request.json().catch(() => ({}))) as { password?: string };
        const accountRow = await env.DB.prepare(
          'SELECT normalized_username, password_hash, password_salt, profile_id FROM user_accounts WHERE normalized_username = ?'
        )
          .bind(auth.normalizedUsername)
          .first<{
            normalized_username: string;
            password_hash: string;
            password_salt: string;
            profile_id: string;
          }>();

        if (!accountRow) {
          return jsonResponse({ ok: false, message: 'Cuenta no encontrada.' }, 404);
        }

        const pwd = typeof body.password === 'string' ? body.password : '';
        if (!pwd) {
          return jsonResponse(
            { ok: false, message: 'Introduce tu contraseña para confirmar la eliminación permanente.' },
            400
          );
        }
        const candidateHash = await hashPasswordPbkdf2(pwd, accountRow.password_salt);
        if (candidateHash !== accountRow.password_hash) {
          return jsonResponse({ ok: false, message: 'Contraseña incorrecta.' }, 403);
        }

        const norm = accountRow.normalized_username;
        const pid = accountRow.profile_id || '';
        const delStmts: D1PreparedStatement[] = [
          env.DB.prepare('DELETE FROM auth_sessions WHERE normalized_username = ?').bind(norm),
          env.DB.prepare('DELETE FROM friendships WHERE user_a = ? OR user_b = ?').bind(norm, norm),
          env.DB.prepare('DELETE FROM friend_requests WHERE requester = ? OR recipient = ?').bind(norm, norm),
          env.DB.prepare('DELETE FROM friend_sightings WHERE reporter_norm = ?').bind(norm),
          env.DB.prepare('DELETE FROM shared_friendship_progress WHERE user_a = ? OR user_b = ?').bind(norm, norm),
          env.DB.prepare('DELETE FROM user_friend_profiles WHERE normalized_username = ?').bind(norm),
          env.DB.prepare('DELETE FROM profile_claims WHERE normalized_name = ?').bind(norm),
          env.DB.prepare('DELETE FROM user_accounts WHERE normalized_username = ?').bind(norm),
        ];
        if (pid) {
          delStmts.push(env.DB.prepare('DELETE FROM vivillon_directory WHERE profile_id = ?').bind(pid));
        }
        await env.DB.batch(delStmts);

        return jsonResponse({ ok: true, deleted: true });
      }

      // (Legacy /rooms/* endpoints permanently retired — all sync uses /api/v1/friends/*)

      // 3. Profile Registry
      const profileGetMatch = path.match(/^\/api\/v1\/profiles\/([^/]+)$/);
      if (profileGetMatch && request.method === 'GET') {
        const norm = safeSegment(profileGetMatch[1]);
        const row = await env.DB.prepare(
          'SELECT normalized_name, display_name, owner_public_key, claimed_at FROM profile_claims WHERE normalized_name = ?'
        )
          .bind(norm)
          .first<{
            normalized_name: string;
            display_name: string;
            owner_public_key: string;
            claimed_at: number;
          }>();

        if (!row) return jsonResponse({ error: 'not_found' }, 404);
        return jsonResponse({
          normalizedName: row.normalized_name,
          displayName: row.display_name,
          ownerPublicKey: row.owner_public_key,
          claimedAt: row.claimed_at,
        });
      }

      if (path === '/api/v1/profiles' && request.method === 'POST') {
        const body = (await request.json()) as {
          normalizedName?: string;
          displayName?: string;
          ownerPublicKey?: string;
          claimedAt?: number;
        };
        const norm = safeSegment(body.normalizedName || '');
        if (!norm || !body.displayName || !body.ownerPublicKey) {
          return jsonResponse({ error: 'invalid_profile_claim' }, 400);
        }
        const existing = await env.DB.prepare(
          'SELECT owner_public_key FROM profile_claims WHERE normalized_name = ?'
        )
          .bind(norm)
          .first<{ owner_public_key: string }>();

        if (existing && existing.owner_public_key !== body.ownerPublicKey) {
          return jsonResponse({ error: 'already_claimed' }, 409);
        }

        await env.DB.prepare(
          `INSERT INTO profile_claims (normalized_name, display_name, owner_public_key, claimed_at)
           VALUES (?, ?, ?, ?)
           ON CONFLICT(normalized_name)
           DO UPDATE SET display_name = excluded.display_name`
        )
          .bind(norm, body.displayName.trim().slice(0, 32), body.ownerPublicKey, body.claimedAt || Date.now())
          .run();

        return jsonResponse({ ok: true });
      }

      // 4. Vivillon Friend Directory (strict privacy: zero city/country/location, auto-expiry >30 days)
      if (path === '/api/v1/vivillon-directory' && request.method === 'GET') {
        const cutoff = Date.now() - THIRTY_DAYS_MS;
        await env.DB.prepare('DELETE FROM vivillon_directory WHERE last_active_at < ?').bind(cutoff).run();

        const { results } = await env.DB.prepare(
          `SELECT profile_id, username, vivillon_pattern_id, friend_code,
                  wanted_hundo_json, wanted_shiny_json, offer_json, direct_room_code, last_active_at
           FROM vivillon_directory
           WHERE last_active_at >= ?
           ORDER BY last_active_at DESC
           LIMIT 300`
        )
          .bind(cutoff)
          .all<{
            profile_id: string;
            username: string;
            vivillon_pattern_id: string;
            friend_code: string;
            wanted_hundo_json: string;
            wanted_shiny_json: string;
            offer_json: string;
            direct_room_code: string | null;
            last_active_at: number;
          }>();

        const entries = (results ?? []).map((r) => ({
          profileId: r.profile_id,
          username: r.username,
          vivillonPatternId: r.vivillon_pattern_id,
          friendCode: r.friend_code,
          wantedHundoDexIds: JSON.parse(r.wanted_hundo_json || '[]'),
          wantedShinyDexIds: JSON.parse(r.wanted_shiny_json || '[]'),
          offerDexIds: JSON.parse(r.offer_json || '[]'),
          directRoomCode: r.direct_room_code || undefined,
          lastActiveAt: r.last_active_at,
        }));
        return jsonResponse(entries, 200, { 'Cache-Control': 'no-store' });
      }

      if (path === '/api/v1/vivillon-directory' && request.method === 'PUT') {
        const body = (await request.json()) as {
          profileId?: string;
          username?: string;
          vivillonPatternId?: string;
          friendCode?: string;
          wantedHundoDexIds?: number[];
          wantedShinyDexIds?: number[];
          offerDexIds?: number[];
          directRoomCode?: string;
          lastActiveAt?: number;
        };
        if (!body.profileId || !body.username || !body.vivillonPatternId) {
          return jsonResponse({ error: 'invalid_vivillon_entry' }, 400);
        }

        const cleanNumList = (arr: unknown): number[] =>
          Array.isArray(arr)
            ? arr.filter((n): n is number => typeof n === 'number' && Number.isInteger(n) && n >= 1 && n <= 1025).slice(0, 120)
            : [];

        const caller = await resolveFriendCaller(request, env);
        if (caller && caller.normalizedUsername !== 'blitzex' && caller.profileId !== body.profileId.slice(0, 80)) {
          return jsonResponse({ error: 'forbidden' }, 403);
        }

        await env.DB.prepare(
          `INSERT INTO vivillon_directory
             (profile_id, username, vivillon_pattern_id, friend_code, wanted_hundo_json, wanted_shiny_json, offer_json, direct_room_code, last_active_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(profile_id)
           DO UPDATE SET
             username = excluded.username,
             vivillon_pattern_id = excluded.vivillon_pattern_id,
             friend_code = excluded.friend_code,
             wanted_hundo_json = excluded.wanted_hundo_json,
             wanted_shiny_json = excluded.wanted_shiny_json,
             offer_json = excluded.offer_json,
             direct_room_code = excluded.direct_room_code,
             last_active_at = excluded.last_active_at`
        )
          .bind(
            body.profileId.slice(0, 80),
            body.username.trim().slice(0, 32),
            body.vivillonPatternId.trim().slice(0, 32),
            (body.friendCode || '').trim().slice(0, 24),
            JSON.stringify(cleanNumList(body.wantedHundoDexIds)),
            JSON.stringify(cleanNumList(body.wantedShinyDexIds)),
            JSON.stringify(cleanNumList(body.offerDexIds)),
            body.directRoomCode ? body.directRoomCode.trim().slice(0, 48) : null,
            body.lastActiveAt || Date.now()
          )
          .run();

        return jsonResponse({ ok: true });
      }

      const vivDelMatch = path.match(/^\/api\/v1\/vivillon-directory\/([^/]+)$/);
      if (vivDelMatch && request.method === 'DELETE') {
        const caller = await resolveFriendCaller(request, env);
        const profileId = decodeURIComponent(vivDelMatch[1]).slice(0, 80);
        if (!caller || (caller.normalizedUsername !== 'blitzex' && caller.profileId !== profileId)) {
          return jsonResponse({ error: 'forbidden' }, 403);
        }
        await env.DB.prepare('DELETE FROM vivillon_directory WHERE profile_id = ?').bind(profileId).run();
        return jsonResponse({ ok: true });
      }

      // 5. Live Official Events & Daily Bonuses Catalog
      if (path === '/api/v1/catalog/manifest.json' && request.method === 'GET') {
        const row = await env.DB.prepare('SELECT manifest_json FROM catalog_state WHERE id = ?')
          .bind('live')
          .first<{ manifest_json: string }>();

        if (row?.manifest_json) {
          return new Response(row.manifest_json, {
            status: 200,
            headers: {
              'Content-Type': 'application/json; charset=utf-8',
              'Cache-Control': 'public, max-age=300',
              ...CORS_HEADERS,
            },
          });
        }

        // Seamless fallback to GitHub `dist-apk/data-version.json` until overridden via admin endpoint
        const fallbackUrl =
          env.CATALOG_FALLBACK_URL ||
          'https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/data-version.json';
        const upstream = await fetch(fallbackUrl);
        if (upstream.ok) {
          const text = await upstream.text();
          return new Response(text, {
            status: 200,
            headers: {
              'Content-Type': 'application/json; charset=utf-8',
              'Cache-Control': 'public, max-age=300',
              ...CORS_HEADERS,
            },
          });
        }
        return jsonResponse({ error: 'catalog_unavailable' }, 503);
      }

      if (path === '/api/v1/admin/catalog' && request.method === 'PUT') {
        if (!isAuthorizedAdmin(request, env)) {
          return jsonResponse({ error: 'unauthorized' }, 401);
        }
        const rawText = await request.text();
        const parsed = JSON.parse(rawText) as { catalogVersion?: string; updatedAt?: string };
        if (!parsed.catalogVersion || !parsed.updatedAt) {
          return jsonResponse({ error: 'invalid_manifest' }, 400);
        }
        await env.DB.prepare(
          `INSERT INTO catalog_state (id, manifest_json, updated_at)
           VALUES ('live', ?, ?)
           ON CONFLICT(id) DO UPDATE SET manifest_json = excluded.manifest_json, updated_at = excluded.updated_at`
        )
          .bind(rawText, Date.now())
          .run();
        return jsonResponse({ ok: true, catalogVersion: parsed.catalogVersion });
      }

      if (path === '/api/v1/admin/catalog/sync' && request.method === 'POST') {
        if (!isAuthorizedAdmin(request, env)) {
          return jsonResponse({ error: 'unauthorized' }, 401);
        }
        const summary = await syncLiveCatalogFromUpstream(env);
        return jsonResponse(summary);
      }

      // 6. Diagnostic Scanner Telemetry (JSONL text only — zero images, zero PII)
      if (path === '/api/v1/telemetry/batch' && request.method === 'POST') {
        const body = (await request.json()) as {
          appVersion?: string;
          sentAt?: number;
          entries?: string[];
        };
        const entries = Array.isArray(body.entries) ? body.entries.slice(0, 200) : [];
        if (entries.length === 0) {
          return jsonResponse({ ok: true, inserted: 0 });
        }

        const appVersion = String(body.appVersion || 'unknown').slice(0, 24);
        const sentAt = Number(body.sentAt) || Date.now();
        const stmts: D1PreparedStatement[] = [];

        for (const line of entries) {
          if (typeof line !== 'string' || line.length === 0 || line.length > 4096) continue;
          let mode = '';
          let dexId = 0;
          let species = '';
          let ok = 1;
          try {
            const obj = JSON.parse(line) as {
              mode?: string;
              dexId?: number;
              species?: string;
              ok?: boolean;
            };
            mode = String(obj.mode || '').slice(0, 24);
            dexId = Number(obj.dexId) || 0;
            species = String(obj.species || '').slice(0, 64);
            ok = obj.ok === false ? 0 : 1;
          } catch {
            // store raw text line anyway for diagnosis
          }
          stmts.push(
            env.DB.prepare(
              'INSERT INTO telemetry_events (app_version, sent_at, mode, dex_id, species, ok, entry_json) VALUES (?, ?, ?, ?, ?, ?, ?)'
            ).bind(appVersion, sentAt, mode, dexId, species, ok, line)
          );
        }

        if (stmts.length > 0) {
          await env.DB.batch(stmts);
          // Keep D1 bounded well within free-tier limits
          await env.DB.prepare(
            `DELETE FROM telemetry_events WHERE id NOT IN (
               SELECT id FROM telemetry_events ORDER BY id DESC LIMIT ?
             )`
          )
            .bind(MAX_TELEMETRY_ROWS)
            .run();
        }

        return jsonResponse({ ok: true, inserted: stmts.length });
      }

      if (path === '/api/v1/admin/telemetry' && request.method === 'GET') {
        if (!isAuthorizedAdmin(request, env)) {
          return jsonResponse({ error: 'unauthorized' }, 401);
        }
        const onlyErrors = url.searchParams.get('onlyErrors') === '1';
        const limit = Math.min(500, Math.max(1, Number(url.searchParams.get('limit') || '200')));
        const sql = onlyErrors
          ? 'SELECT id, app_version, sent_at, mode, dex_id, species, ok, entry_json FROM telemetry_events WHERE ok = 0 ORDER BY id DESC LIMIT ?'
          : 'SELECT id, app_version, sent_at, mode, dex_id, species, ok, entry_json FROM telemetry_events ORDER BY id DESC LIMIT ?';

        const { results } = await env.DB.prepare(sql).bind(limit).all();
        return jsonResponse({ count: results?.length ?? 0, items: results ?? [] });
      }

      if (path === '/api/v1/admin/telemetry' && request.method === 'DELETE') {
        if (!isAuthorizedAdmin(request, env)) {
          return jsonResponse({ error: 'unauthorized' }, 401);
        }
        const upToIdRaw = url.searchParams.get('upToId');
        if (upToIdRaw) {
          const upToId = Number(upToIdRaw);
          if (!Number.isInteger(upToId) || upToId <= 0) {
            return jsonResponse({ error: 'invalid_upToId' }, 400);
          }
          const res = await env.DB.prepare('DELETE FROM telemetry_events WHERE id <= ?')
            .bind(upToId)
            .run();
          return jsonResponse({ ok: true, deleted: res.meta?.changes ?? 0, upToId });
        }
        const res = await env.DB.prepare('DELETE FROM telemetry_events').run();
        return jsonResponse({ ok: true, deleted: res.meta?.changes ?? 0 });
      }

      if (path === '/api/v1/admin/feedback' && request.method === 'GET') {
        if (!isAuthorizedAdmin(request, env)) {
          return jsonResponse({ error: 'unauthorized' }, 401);
        }
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS dev_feedback (
             id TEXT PRIMARY KEY,
             sender_username TEXT NOT NULL,
             category TEXT NOT NULL,
             message TEXT NOT NULL,
             app_version TEXT NOT NULL DEFAULT '',
             is_read INTEGER NOT NULL DEFAULT 0,
             created_at INTEGER NOT NULL
           )`
        ).run();
        const unreadOnly = url.searchParams.get('unreadOnly') === '1';
        const limit = Math.min(200, Math.max(1, Number(url.searchParams.get('limit') || '100')));
        const sql = unreadOnly
          ? 'SELECT id, sender_username, category, message, app_version, is_read, created_at FROM dev_feedback WHERE is_read = 0 ORDER BY created_at DESC LIMIT ?'
          : 'SELECT id, sender_username, category, message, app_version, is_read, created_at FROM dev_feedback ORDER BY created_at DESC LIMIT ?';
        const { results } = await env.DB.prepare(sql).bind(limit).all<{
          id: string;
          sender_username: string;
          category: string;
          message: string;
          app_version: string;
          is_read: number;
          created_at: number;
        }>();
        const items = (results ?? []).map((r) => ({
          id: r.id,
          senderUsername: r.sender_username,
          category: r.category,
          message: r.message,
          appVersion: r.app_version,
          isRead: Boolean(r.is_read),
          createdAt: r.created_at,
        }));
        return jsonResponse({ ok: true, count: items.length, items });
      }

      // 7. Bug Reports
      if (path === '/api/v1/bugs' && request.method === 'POST') {
        const body = (await request.json()) as { id?: string; createdAt?: number };
        const id = (body.id || `bug-${Date.now()}`).slice(0, 80);
        await env.DB.prepare(
          `INSERT OR REPLACE INTO bug_reports (id, payload_json, resolved, created_at)
           VALUES (?, ?, 0, ?)`
        )
          .bind(id, JSON.stringify(body).slice(0, 16_000), body.createdAt || Date.now())
          .run();
        return jsonResponse({ ok: true, id });
      }

      if (path === '/api/v1/bugs' && request.method === 'GET') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth || auth.normalizedUsername !== 'blitzex') {
          return jsonResponse({ error: 'forbidden' }, 403);
        }
        const { results } = await env.DB.prepare(
          'SELECT payload_json, resolved FROM bug_reports ORDER BY created_at DESC LIMIT 100'
        ).all<{ payload_json: string; resolved: number }>();

        const items = (results ?? [])
          .map((r) => {
            try {
              return { ...JSON.parse(r.payload_json), resolved: Boolean(r.resolved) };
            } catch {
              return null;
            }
          })
          .filter(Boolean);
        return jsonResponse(items);
      }

      const bugResolveMatch = path.match(/^\/api\/v1\/bugs\/([^/]+)\/resolve$/);
      if (bugResolveMatch && request.method === 'POST') {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth || auth.normalizedUsername !== 'blitzex') {
          return jsonResponse({ error: 'forbidden' }, 403);
        }
        const id = decodeURIComponent(bugResolveMatch[1]).slice(0, 80);
        await env.DB.prepare('UPDATE bug_reports SET resolved = 1 WHERE id = ?').bind(id).run();
        return jsonResponse({ ok: true });
      }

async function ensureFriendRequestsTable(env: Env): Promise<void> {
  if (friendRequestsTableReady) return;
  await env.DB.prepare(
    `CREATE TABLE IF NOT EXISTS friend_requests (
       requester TEXT NOT NULL,
       recipient TEXT NOT NULL,
       created_at INTEGER NOT NULL,
       PRIMARY KEY (requester, recipient)
     )`
  ).run();
  friendRequestsTableReady = true;
}

interface DeveloperSocialItem {
  id: string;
  label: string;
  handle: string;
  url: string;
  enabled: boolean;
}

interface DeveloperCardConfig {
  visible: boolean;
  role: string;
  description: string;
  showTrainerStats: boolean;
  socials: DeveloperSocialItem[];
  updatedAt: number;
}

interface PublicDeveloperCard {
  username: string;
  role: string;
  description: string;
  appFriendCode: string;
  team: string;
  trainerLevel?: number;
  avatarId?: string;
  vivillonPatternId?: string;
  stats?: {
    hundoMissingCount: number;
    shinyMissingCount: number;
    shundosCount: number;
    nundosCount: number;
  };
  socials: DeveloperSocialItem[];
  updatedAt: number;
}

const DEFAULT_DEV_CARD_CONFIG: DeveloperCardConfig = {
  visible: false,
  role: 'Creador y desarrollador de TradeSync PG',
  description: '',
  showTrainerStats: true,
  socials: [
    { id: 'github', label: 'GitHub', handle: '@Blitzex', url: 'https://github.com/Blitzex', enabled: false },
    { id: 'x', label: 'X / Twitter', handle: '@Blitzex', url: 'https://x.com', enabled: false },
  ],
  updatedAt: 0,
};

function sanitizeDeveloperCardConfig(raw: unknown): DeveloperCardConfig {
  if (!raw || typeof raw !== 'object') return { ...DEFAULT_DEV_CARD_CONFIG };
  const obj = raw as Record<string, unknown>;
  const rawSocials = Array.isArray(obj.socials) ? obj.socials : DEFAULT_DEV_CARD_CONFIG.socials;
  const socials: DeveloperSocialItem[] = rawSocials
    .filter((s): s is Record<string, unknown> => Boolean(s && typeof s === 'object'))
    .slice(0, 6)
    .map((s, idx) => ({
      id: String(s.id || `social-${idx}`).slice(0, 32),
      label: String(s.label || 'Enlace').trim().slice(0, 40),
      handle: String(s.handle || '').trim().slice(0, 60),
      url: String(s.url || '').trim().slice(0, 200),
      enabled: Boolean(s.enabled),
    }));
  return {
    visible: Boolean(obj.visible),
    role: String(obj.role ?? DEFAULT_DEV_CARD_CONFIG.role).trim().slice(0, 90),
    description: String(obj.description ?? '').trim().slice(0, 500),
    showTrainerStats: obj.showTrainerStats !== false,
    socials: socials.length > 0 ? socials : DEFAULT_DEV_CARD_CONFIG.socials,
    updatedAt: Number(obj.updatedAt) || 0,
  };
}

function extractSanitizedProfilePreview(snapshotJson: string | null): {
  team: string;
  trainerLevel?: number;
  avatarId?: string;
  vivillonPatternId?: string;
  stats: {
    hundoMissingCount: number;
    shinyMissingCount: number;
    shundosCount: number;
    nundosCount: number;
  };
} {
  const emptyStats = { hundoMissingCount: 0, shinyMissingCount: 0, shundosCount: 0, nundosCount: 0 };
  if (!snapshotJson) return { team: 'harmony', stats: emptyStats };
  try {
    const snap = JSON.parse(snapshotJson) as {
      profile?: {
        team?: string;
        trainerLevel?: number;
        avatarId?: string;
        vivillonPatternId?: string;
      };
      hundo?: { filter?: { dexEntries?: unknown[] } };
      shiny?: { filter?: { dexEntries?: unknown[] } };
      shundos?: unknown[];
      nundos?: unknown[];
    };
    const p = snap.profile ?? {};
    return {
      team: typeof p.team === 'string' && p.team ? p.team : 'harmony',
      trainerLevel:
        typeof p.trainerLevel === 'number' && Number.isFinite(p.trainerLevel)
          ? p.trainerLevel
          : undefined,
      avatarId: typeof p.avatarId === 'string' && p.avatarId ? p.avatarId : undefined,
      vivillonPatternId:
        typeof p.vivillonPatternId === 'string' && p.vivillonPatternId
          ? p.vivillonPatternId
          : undefined,
      stats: {
        hundoMissingCount: Array.isArray(snap.hundo?.filter?.dexEntries)
          ? snap.hundo.filter.dexEntries.length
          : 0,
        shinyMissingCount: Array.isArray(snap.shiny?.filter?.dexEntries)
          ? snap.shiny.filter.dexEntries.length
          : 0,
        shundosCount: Array.isArray(snap.shundos) ? snap.shundos.length : 0,
        nundosCount: Array.isArray(snap.nundos) ? snap.nundos.length : 0,
      },
    };
  } catch {
    return { team: 'harmony', stats: emptyStats };
  }
}

async function loadDeveloperCardAndPreview(env: Env): Promise<{
  config: DeveloperCardConfig;
  card: PublicDeveloperCard;
}> {
  const [cfgRow, devProfile] = await Promise.all([
    env.DB.prepare('SELECT manifest_json FROM catalog_state WHERE id = ?')
      .bind('dev_card')
      .first<{ manifest_json: string }>(),
    env.DB.prepare(
      `SELECT display_username, friend_code, snapshot_json
       FROM user_friend_profiles WHERE normalized_username = 'blitzex'`
    ).first<{ display_username: string; friend_code: string; snapshot_json: string | null }>(),
  ]);

  let config = { ...DEFAULT_DEV_CARD_CONFIG };
  if (cfgRow?.manifest_json) {
    try {
      config = sanitizeDeveloperCardConfig(JSON.parse(cfgRow.manifest_json));
    } catch {
      config = { ...DEFAULT_DEV_CARD_CONFIG };
    }
  }

  const parsed = extractSanitizedProfilePreview(devProfile?.snapshot_json ?? null);
  // STRICTLY NO location, NO city, NO Pokémon GO friend code!
  const card: PublicDeveloperCard = {
    username: devProfile?.display_username || 'Blitzex',
    role: config.role || DEFAULT_DEV_CARD_CONFIG.role,
    description: config.description,
    appFriendCode: devProfile?.friend_code || '',
    team: parsed.team,
    trainerLevel: parsed.trainerLevel,
    avatarId: parsed.avatarId,
    vivillonPatternId: parsed.vivillonPatternId,
    ...(config.showTrainerStats ? { stats: parsed.stats } : {}),
    socials: config.socials.filter((s) => s.enabled && s.url.startsWith('http')),
    updatedAt: config.updatedAt,
  };

  return { config, card };
}

      // 7b. Real Friends System (8-digit Friend Codes + Pending Friend Requests + Mutual Friendships)
      if (path === '/api/v1/friends/state' && request.method === 'GET') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await ensureFriendRequestsTable(env);

        const myProfile = await ensureFriendProfile(
          env,
          caller.normalizedUsername,
          caller.displayUsername,
          caller.profileId
        );

        const hdrVersion = (request.headers.get('X-App-Version') || '').trim().slice(0, 24);
        const hdrPlatform = (request.headers.get('X-Device-Platform') || '').trim().slice(0, 16);
        const hdrDevice = (request.headers.get('X-Device-Label') || '')
          .replace(/\uFFFD/g, '-')
          .trim()
          .slice(0, 64);
        if (hdrVersion || hdrPlatform || hdrDevice) {
          try {
            await env.DB.prepare(
              `UPDATE user_friend_profiles
               SET app_version = CASE WHEN ? != '' THEN ? ELSE app_version END,
                   device_platform = CASE WHEN ? != '' THEN ? ELSE device_platform END,
                   device_label = CASE WHEN ? != '' THEN ? ELSE device_label END,
                   last_online_at = ?
               WHERE normalized_username = ?`
            )
              .bind(
                hdrVersion,
                hdrVersion,
                hdrPlatform,
                hdrPlatform,
                hdrDevice,
                hdrDevice,
                Date.now(),
                caller.normalizedUsername
              )
              .run();
          } catch {
            // columns not yet migrated on old DB — ignore gracefully
          }
        }

        const [linksRes, incomingRes, outgoingRes] = await Promise.all([
          env.DB.prepare(
            `SELECT CASE WHEN user_a = ? THEN user_b ELSE user_a END AS friend_norm, created_at
             FROM friendships
             WHERE user_a = ? OR user_b = ?`
          )
            .bind(caller.normalizedUsername, caller.normalizedUsername, caller.normalizedUsername)
            .all<{ friend_norm: string; created_at: number }>(),
          env.DB.prepare(
            `SELECT r.requester AS norm, r.created_at, p.display_username, p.friend_code, p.snapshot_json
             FROM friend_requests r
             LEFT JOIN user_friend_profiles p ON p.normalized_username = r.requester
             WHERE r.recipient = ?
             ORDER BY r.created_at DESC LIMIT 60`
          )
            .bind(caller.normalizedUsername)
            .all<{
              norm: string;
              created_at: number;
              display_username: string | null;
              friend_code: string | null;
              snapshot_json: string | null;
            }>(),
          env.DB.prepare(
            `SELECT r.recipient AS norm, r.created_at, p.display_username, p.friend_code
             FROM friend_requests r
             LEFT JOIN user_friend_profiles p ON p.normalized_username = r.recipient
             WHERE r.requester = ?
             ORDER BY r.created_at DESC LIMIT 60`
          )
            .bind(caller.normalizedUsername)
            .all<{
              norm: string;
              created_at: number;
              display_username: string | null;
              friend_code: string | null;
            }>(),
        ]);

        const links = linksRes.results ?? [];
        const friendRowsRes =
          links.length > 0
            ? await env.DB.prepare(
                `SELECT ufp.normalized_username, ufp.display_username, ufp.profile_id, ufp.friend_code,
                        ufp.pogo_friend_code, ufp.snapshot_json, ufp.snapshot_updated_at, ufp.last_online_at,
                        f.created_at AS added_at
                 FROM friendships f
                 JOIN user_friend_profiles ufp
                   ON ufp.normalized_username = CASE WHEN f.user_a = ? THEN f.user_b ELSE f.user_a END
                 WHERE f.user_a = ? OR f.user_b = ?`
              )
                .bind(caller.normalizedUsername, caller.normalizedUsername, caller.normalizedUsername)
                .all<{
                  normalized_username: string;
                  display_username: string;
                  profile_id: string;
                  friend_code: string;
                  pogo_friend_code: string;
                  snapshot_json: string | null;
                  snapshot_updated_at: number;
                  last_online_at: number;
                  added_at: number;
                }>()
            : { results: [] };

        const friends = (friendRowsRes.results ?? []).map((row) => {
          let parsedSnap: unknown = null;
          if (row.snapshot_json) {
            try {
              parsedSnap = JSON.parse(row.snapshot_json);
            } catch {
              parsedSnap = null;
            }
          }
          return {
            normalizedUsername: row.normalized_username,
            username: row.display_username,
            profileId: row.profile_id,
            friendCode: row.friend_code,
            pogoFriendCode: row.pogo_friend_code,
            lastOnlineAt: row.last_online_at,
            snapshotUpdatedAt: row.snapshot_updated_at,
            snapshot: parsedSnap,
            addedAt: row.added_at,
          };
        });

        const incomingRequests = (incomingRes.results ?? []).map((r) => {
          const preview = extractSanitizedProfilePreview(r.snapshot_json);
          return {
            normalizedUsername: r.norm,
            username: r.display_username || r.norm,
            friendCode: r.friend_code || '',
            team: preview.team,
            trainerLevel: preview.trainerLevel,
            vivillonPatternId: preview.vivillonPatternId,
            createdAt: r.created_at,
          };
        });

        const outgoingRequests = (outgoingRes.results ?? []).map((r) => ({
          normalizedUsername: r.norm,
          username: r.display_username || r.norm,
          friendCode: r.friend_code || '',
          createdAt: r.created_at,
        }));

        const v4Row = await env.DB.prepare(
          "SELECT manifest_json FROM catalog_state WHERE id = 'v4_sprites_testers'"
        ).first<{ manifest_json: string }>();
        const classicRow = await env.DB.prepare(
          "SELECT manifest_json FROM catalog_state WHERE id = 'classic_sprites_testers'"
        ).first<{ manifest_json: string }>();
        const parseTesterList = (raw?: string | null): string[] => {
          if (!raw) return [];
          try {
            const p = JSON.parse(raw) as { testers?: unknown };
            return Array.isArray(p.testers)
              ? p.testers
                  .filter((x): x is string => typeof x === 'string')
                  .map((x) => x.trim().toLowerCase())
              : [];
          } catch {
            return [];
          }
        };
        const callerKey = caller.normalizedUsername.trim().toLowerCase();
        const v4SpritesEnabled = parseTesterList(v4Row?.manifest_json).includes(callerKey);
        const classicSpritesEnabled = parseTesterList(classicRow?.manifest_json).includes(callerKey);

        return jsonResponse(
          {
            ok: true,
            myFriendCode: myProfile.friend_code,
            friends,
            incomingRequests,
            outgoingRequests,
            v4SpritesEnabled,
            classicSpritesEnabled,
          },
          200,
          { 'Cache-Control': 'no-store' }
        );
      }

      if (path === '/api/v1/friends/my-snapshot' && request.method === 'PUT') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);

        const body = (await request.json()) as {
          snapshot?: {
            profile?: { username?: string; friendCodes?: Array<{ code?: string }> };
            updatedAt?: number;
          };
          legacyRoom?: string;
          appVersion?: string;
          devicePlatform?: string;
          deviceLabel?: string;
        };
        if (!body.snapshot || typeof body.snapshot !== 'object') {
          return jsonResponse({ error: 'invalid_snapshot' }, 400);
        }
        const snapStr = JSON.stringify(body.snapshot);
        if (snapStr.length > 900_000) {
          return jsonResponse({ error: 'snapshot_too_large' }, 413);
        }
        const myProfile = await ensureFriendProfile(
          env,
          caller.normalizedUsername,
          body.snapshot.profile?.username?.trim() || caller.displayUsername,
          caller.profileId,
          body.legacyRoom || ''
        );
        const pogoCodeDigits = (body.snapshot.profile?.friendCodes?.[0]?.code || '')
          .replace(/\D/g, '')
          .slice(0, 12);
        const appVersion = String(
          body.appVersion || request.headers.get('X-App-Version') || ''
        )
          .trim()
          .slice(0, 24);
        const devicePlatform = String(
          body.devicePlatform || request.headers.get('X-Device-Platform') || ''
        )
          .trim()
          .slice(0, 16);
        const deviceLabel = String(
          body.deviceLabel || request.headers.get('X-Device-Label') || ''
        )
          .replace(/\uFFFD/g, '-')
          .trim()
          .slice(0, 64);
        const now = Date.now();
        await env.DB.prepare(
          `UPDATE user_friend_profiles
           SET display_username = ?,
               pogo_friend_code = ?,
               snapshot_json = ?,
               snapshot_updated_at = ?,
               last_online_at = ?,
               app_version = CASE WHEN ? != '' THEN ? ELSE app_version END,
               device_platform = CASE WHEN ? != '' THEN ? ELSE device_platform END,
               device_label = CASE WHEN ? != '' THEN ? ELSE device_label END
           WHERE normalized_username = ?`
        )
          .bind(
            (body.snapshot.profile?.username?.trim() || caller.displayUsername).slice(0, 32),
            pogoCodeDigits,
            snapStr,
            Number(body.snapshot.updatedAt) || now,
            now,
            appVersion,
            appVersion,
            devicePlatform,
            devicePlatform,
            deviceLabel,
            deviceLabel,
            caller.normalizedUsername
          )
          .run();

        return jsonResponse({ ok: true, myFriendCode: myProfile.friend_code, syncedAt: now });
      }

      if (path === '/api/v1/friends/add' && request.method === 'POST') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);

        const body = (await request.json()) as { query?: string };
        const rawQuery = (body.query || '').trim();
        if (rawQuery.length < 2) {
          return jsonResponse(
            { ok: false, error: 'invalid_query', message: 'Introduce un código de amigo (XXXX-XXXX), @usuario o código de Pokémon GO.' },
            400
          );
        }

        await ensureFriendProfile(
          env,
          caller.normalizedUsername,
          caller.displayUsername,
          caller.profileId
        );

        const formattedCode = normalizeFriendCodeInput(rawQuery);
        const digitsOnly = rawQuery.replace(/\D/g, '');
        const normUserQuery = normalizeUsername(rawQuery.replace(/^@+/, ''));

        let target = formattedCode
          ? await env.DB.prepare(
              `SELECT normalized_username, display_username, profile_id, friend_code, pogo_friend_code,
                      snapshot_json, snapshot_updated_at, last_online_at
               FROM user_friend_profiles WHERE friend_code = ?`
            )
              .bind(formattedCode)
              .first<{
                normalized_username: string;
                display_username: string;
                profile_id: string;
                friend_code: string;
                pogo_friend_code: string;
                snapshot_json: string | null;
                snapshot_updated_at: number;
                last_online_at: number;
              }>()
          : null;

        if (!target && digitsOnly.length === 12) {
          target = await env.DB.prepare(
            `SELECT normalized_username, display_username, profile_id, friend_code, pogo_friend_code,
                    snapshot_json, snapshot_updated_at, last_online_at
             FROM user_friend_profiles WHERE pogo_friend_code = ?`
          )
            .bind(digitsOnly)
            .first();
        }

        if (!target && normUserQuery.length >= 2) {
          target = await env.DB.prepare(
            `SELECT normalized_username, display_username, profile_id, friend_code, pogo_friend_code,
                    snapshot_json, snapshot_updated_at, last_online_at
             FROM user_friend_profiles WHERE normalized_username = ?`
          )
            .bind(normUserQuery)
            .first();
        }

        // Also check user_accounts in case the friend registered an account but hasn't opened Friends yet
        if (!target && normUserQuery.length >= 2) {
          const acc = await env.DB.prepare(
            'SELECT normalized_username, display_username, profile_id FROM user_accounts WHERE normalized_username = ?'
          )
            .bind(normUserQuery)
            .first<{ normalized_username: string; display_username: string; profile_id: string }>();
          if (acc) {
            const created = await ensureFriendProfile(
              env,
              acc.normalized_username,
              acc.display_username,
              acc.profile_id
            );
            target = {
              ...created,
              snapshot_json: null,
              snapshot_updated_at: 0,
              last_online_at: 0,
            };
          }
        }

        if (!target) {
          return jsonResponse(
            {
              ok: false,
              error: 'not_found',
              message:
                'No se encontró ningún entrenador con ese código o usuario. Comprueba que haya actualizado TradeSync PG.',
            },
            404
          );
        }

        if (target.normalized_username === caller.normalizedUsername) {
          return jsonResponse(
            { ok: false, error: 'self_add', message: 'Ese es tu propio código de amigo.' },
            400
          );
        }

        const [a, b] = canonicalFriendPair(caller.normalizedUsername, target.normalized_username);
        const now = Date.now();
        await ensureFriendRequestsTable(env);

        // 1. Check if already mutual friends
        const already = await env.DB.prepare(
          'SELECT 1 AS ok FROM friendships WHERE user_a = ? AND user_b = ?'
        )
          .bind(a, b)
          .first();
        if (already) {
          return jsonResponse({
            ok: true,
            status: 'already_friends',
            targetUsername: target.display_username,
            message: `${target.display_username} ya está en tu lista de amigos.`,
          });
        }

        // 2. If target had ALREADY sent a pending request to caller -> accept immediately!
        const reciprocal = await env.DB.prepare(
          'SELECT 1 AS ok FROM friend_requests WHERE requester = ? AND recipient = ?'
        )
          .bind(target.normalized_username, caller.normalizedUsername)
          .first();

        if (reciprocal) {
          await env.DB.prepare(
            'DELETE FROM friend_requests WHERE (requester = ? AND recipient = ?) OR (requester = ? AND recipient = ?)'
          )
            .bind(
              target.normalized_username,
              caller.normalizedUsername,
              caller.normalizedUsername,
              target.normalized_username
            )
            .run();
          await env.DB.prepare(
            'INSERT OR IGNORE INTO friendships (user_a, user_b, created_at) VALUES (?, ?, ?)'
          )
            .bind(a, b, now)
            .run();

          let parsedSnap: unknown = null;
          if (target.snapshot_json) {
            try {
              parsedSnap = JSON.parse(target.snapshot_json);
            } catch {
              parsedSnap = null;
            }
          }
          return jsonResponse({
            ok: true,
            status: 'accepted',
            message: `¡Solicitud aceptada! Ahora tú y ${target.display_username} sois amigos.`,
            friend: {
              normalizedUsername: target.normalized_username,
              username: target.display_username,
              profileId: target.profile_id,
              friendCode: target.friend_code,
              pogoFriendCode: target.pogo_friend_code,
              lastOnlineAt: target.last_online_at,
              snapshotUpdatedAt: target.snapshot_updated_at,
              snapshot: parsedSnap,
              addedAt: now,
            },
          });
        }

        // 3. Otherwise create/refresh a pending friend request (ZERO private data or PoGO code leaked!)
        await env.DB.prepare(
          `INSERT INTO friend_requests (requester, recipient, created_at)
           VALUES (?, ?, ?)
           ON CONFLICT(requester, recipient) DO UPDATE SET created_at = excluded.created_at`
        )
          .bind(caller.normalizedUsername, target.normalized_username, now)
          .run();

        return jsonResponse({
          ok: true,
          status: 'requested',
          targetUsername: target.display_username,
          targetNormalizedUsername: target.normalized_username,
          message: `Solicitud de amistad enviada a ${target.display_username}. Cuando la acepte veréis vuestras listas y códigos.`,
        });
      }

      if (path === '/api/v1/friends/requests/accept' && request.method === 'POST') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await ensureFriendRequestsTable(env);

        const body = (await request.json()) as { requesterNormalizedUsername?: string };
        const reqNorm = normalizeUsername(body.requesterNormalizedUsername || '');
        if (reqNorm.length < 2) {
          return jsonResponse({ ok: false, error: 'invalid_requester' }, 400);
        }

        const pending = await env.DB.prepare(
          'SELECT 1 AS ok FROM friend_requests WHERE requester = ? AND recipient = ?'
        )
          .bind(reqNorm, caller.normalizedUsername)
          .first();
        if (!pending) {
          return jsonResponse(
            { ok: false, error: 'request_not_found', message: 'La solicitud ya no existe.' },
            404
          );
        }

        const now = Date.now();
        const [a, b] = canonicalFriendPair(caller.normalizedUsername, reqNorm);
        await env.DB.prepare(
          'DELETE FROM friend_requests WHERE (requester = ? AND recipient = ?) OR (requester = ? AND recipient = ?)'
        )
          .bind(reqNorm, caller.normalizedUsername, caller.normalizedUsername, reqNorm)
          .run();
        await env.DB.prepare(
          'INSERT OR IGNORE INTO friendships (user_a, user_b, created_at) VALUES (?, ?, ?)'
        )
          .bind(a, b, now)
          .run();

        return jsonResponse({ ok: true, accepted: reqNorm });
      }

      if (path === '/api/v1/friends/requests/decline' && request.method === 'POST') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await ensureFriendRequestsTable(env);

        const body = (await request.json()) as {
          username?: string;
          direction?: 'incoming' | 'outgoing';
        };
        const otherNorm = normalizeUsername(body.username || '');
        if (otherNorm.length < 2) {
          return jsonResponse({ ok: false, error: 'invalid_username' }, 400);
        }
        if (body.direction === 'outgoing') {
          await env.DB.prepare(
            'DELETE FROM friend_requests WHERE requester = ? AND recipient = ?'
          )
            .bind(caller.normalizedUsername, otherNorm)
            .run();
        } else {
          await env.DB.prepare(
            'DELETE FROM friend_requests WHERE requester = ? AND recipient = ?'
          )
            .bind(otherNorm, caller.normalizedUsername)
            .run();
        }
        return jsonResponse({ ok: true });
      }

      // 7c. Public Sanitized Developer Credits Card (zero location, zero Pokémon GO code)
      if (path === '/api/v1/public/developer-card' && request.method === 'GET') {
        const { config, card } = await loadDeveloperCardAndPreview(env);
        if (!config.visible) {
          return jsonResponse(
            { ok: true, visible: false, card: null },
            200,
            { 'Cache-Control': 'public, max-age=30' }
          );
        }
        return jsonResponse(
          { ok: true, visible: true, card },
          200,
          { 'Cache-Control': 'public, max-age=30' }
        );
      }

      // 7d. Internal 1-way Developer Feedback Mailbox (strictly private: readable ONLY by Blitzex & Admin)
      if (path === '/api/v1/public/developer-feedback' && request.method === 'POST') {
        const body = (await request.json().catch(() => null)) as {
          category?: string;
          message?: string;
          appVersion?: string;
          senderUsername?: string;
        } | null;
        const allowedCategories = new Set(['bug', 'suggestion', 'thanks']);
        const category = allowedCategories.has(String(body?.category || ''))
          ? String(body?.category)
          : 'suggestion';
        const message = String(body?.message || '').trim().slice(0, 1000);
        if (message.length < 3) {
          return jsonResponse({ error: 'message_too_short' }, 400);
        }
        const auth = await resolveAuthenticatedUser(request, env);
        let authDisplay = '';
        if (auth) {
          const row = await env.DB.prepare(
            'SELECT display_username FROM user_accounts WHERE normalized_username = ?'
          )
            .bind(auth.normalizedUsername)
            .first<{ display_username: string }>();
          authDisplay = row?.display_username || auth.normalizedUsername;
        }
        const senderUsername = (
          authDisplay ||
          String(body?.senderUsername || '').trim() ||
          'Anónimo'
        ).slice(0, 40);
        const appVersion = String(body?.appVersion || '').trim().slice(0, 24);
        const id = `fb-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
        const createdAt = Date.now();
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS dev_feedback (
             id TEXT PRIMARY KEY,
             sender_username TEXT NOT NULL,
             category TEXT NOT NULL,
             message TEXT NOT NULL,
             app_version TEXT NOT NULL DEFAULT '',
             is_read INTEGER NOT NULL DEFAULT 0,
             created_at INTEGER NOT NULL
           )`
        ).run();
        await env.DB.prepare(
          `INSERT INTO dev_feedback (id, sender_username, category, message, app_version, is_read, created_at)
           VALUES (?, ?, ?, ?, ?, 0, ?)`
        )
          .bind(id, senderUsername, category, message, appVersion, createdAt)
          .run();
        return jsonResponse({ ok: true, id, createdAt }, 201);
      }

      const friendDelMatch = path.match(/^\/api\/v1\/friends\/([^/]+)$/);
      if (friendDelMatch && request.method === 'DELETE') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        const targetNorm = normalizeUsername(decodeURIComponent(friendDelMatch[1]));
        if (targetNorm.length < 2) return jsonResponse({ error: 'invalid_target' }, 400);
        const [a, b] = canonicalFriendPair(caller.normalizedUsername, targetNorm);
        await Promise.all([
          env.DB.prepare('DELETE FROM friendships WHERE user_a = ? AND user_b = ?')
            .bind(a, b)
            .run(),
          env.DB.prepare(
            'DELETE FROM friend_requests WHERE (requester = ? AND recipient = ?) OR (requester = ? AND recipient = ?)'
          )
            .bind(a, b, b, a)
            .run()
            .catch(() => null),
          env.DB.prepare(
            'DELETE FROM shared_friendship_progress WHERE user_a = ? AND user_b = ?'
          )
            .bind(a, b)
            .run()
            .catch(() => null),
        ]);
        return jsonResponse({ ok: true });
      }

      // 7a. Discover Trainers (Friends-of-Friends with mutual counts + Most Active Trainers)
      if (path === '/api/v1/friends/discover' && request.method === 'GET') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await ensureFriendRequestsTable(env);

        const [allLinksRes, allProfilesRes, outgoingRes] = await Promise.all([
          env.DB.prepare('SELECT user_a, user_b FROM friendships').all<{
            user_a: string;
            user_b: string;
          }>(),
          env.DB.prepare(
            `SELECT normalized_username, display_username, friend_code, snapshot_json, last_online_at
             FROM user_friend_profiles
             WHERE normalized_username != ?
             ORDER BY last_online_at DESC
             LIMIT 120`
          )
            .bind(caller.normalizedUsername)
            .all<{
              normalized_username: string;
              display_username: string;
              friend_code: string;
              snapshot_json: string | null;
              last_online_at: number;
            }>(),
          env.DB.prepare(
            'SELECT recipient FROM friend_requests WHERE requester = ?'
          )
            .bind(caller.normalizedUsername)
            .all<{ recipient: string }>(),
        ]);

        const myFriends = new Set<string>();
        const adj = new Map<string, Set<string>>();
        for (const row of allLinksRes.results ?? []) {
          const a = row.user_a;
          const b = row.user_b;
          if (!a || !b) continue;
          if (!adj.has(a)) adj.set(a, new Set());
          if (!adj.has(b)) adj.set(b, new Set());
          adj.get(a)!.add(b);
          adj.get(b)!.add(a);
          if (a === caller.normalizedUsername) myFriends.add(b);
          if (b === caller.normalizedUsername) myFriends.add(a);
        }

        const pendingOut = new Set<string>((outgoingRes.results ?? []).map((r) => r.recipient));
        const displayByNorm = new Map<string, string>();
        for (const p of allProfilesRes.results ?? []) {
          displayByNorm.set(p.normalized_username, p.display_username);
        }

        const mutualMap = new Map<string, string[]>();
        for (const fNorm of myFriends) {
          const fofSet = adj.get(fNorm);
          if (!fofSet) continue;
          const fDisplay = displayByNorm.get(fNorm) || fNorm;
          for (const cand of fofSet) {
            if (cand === caller.normalizedUsername || myFriends.has(cand)) continue;
            const list = mutualMap.get(cand) ?? [];
            if (!list.includes(fDisplay)) list.push(fDisplay);
            mutualMap.set(cand, list);
          }
        }

        interface DiscoverItem {
          normalizedUsername: string;
          username: string;
          friendCode: string;
          team?: string;
          trainerLevel?: number;
          vivillonPatternId?: string;
          avatarId?: string;
          lastOnlineAt: number;
          mutualFriendsCount: number;
          mutualFriendNames: string[];
          wantedHundoCount: number;
          wantedShinyCount: number;
          requestPending: boolean;
        }

        const buildItem = (p: {
          normalized_username: string;
          display_username: string;
          friend_code: string;
          snapshot_json: string | null;
          last_online_at: number;
        }): DiscoverItem | null => {
          if (myFriends.has(p.normalized_username)) return null;
          if (p.normalized_username === 'studio_preview' || p.normalized_username === 'studiopreview') {
            return null;
          }
          let team: string | undefined;
          let trainerLevel: number | undefined;
          let vivillonPatternId: string | undefined;
          let avatarId: string | undefined;
          let wantedHundoCount = 0;
          let wantedShinyCount = 0;
          if (p.snapshot_json) {
            try {
              const snap = JSON.parse(p.snapshot_json) as {
                profile?: {
                  team?: string;
                  trainerLevel?: number;
                  vivillonPatternId?: string;
                  avatarId?: string;
                };
                hundo?: { filter?: { dexEntries?: unknown[] } };
                shiny?: { filter?: { dexEntries?: unknown[] } };
              };
              team = snap.profile?.team;
              trainerLevel = snap.profile?.trainerLevel;
              vivillonPatternId = snap.profile?.vivillonPatternId;
              avatarId = snap.profile?.avatarId;
              wantedHundoCount = Array.isArray(snap.hundo?.filter?.dexEntries)
                ? snap.hundo!.filter!.dexEntries!.length
                : 0;
              wantedShinyCount = Array.isArray(snap.shiny?.filter?.dexEntries)
                ? snap.shiny!.filter!.dexEntries!.length
                : 0;
            } catch {
              // ignore snapshot parse errors
            }
          }
          const mutualNames = mutualMap.get(p.normalized_username) ?? [];
          return {
            normalizedUsername: p.normalized_username,
            username: p.display_username,
            friendCode: p.friend_code,
            team,
            trainerLevel,
            vivillonPatternId,
            avatarId,
            lastOnlineAt: Number(p.last_online_at || 0),
            mutualFriendsCount: mutualNames.length,
            mutualFriendNames: mutualNames.slice(0, 3),
            wantedHundoCount,
            wantedShinyCount,
            requestPending: pendingOut.has(p.normalized_username),
          };
        };

        const candidates: DiscoverItem[] = [];
        for (const p of allProfilesRes.results ?? []) {
          const item = buildItem(p);
          if (item) candidates.push(item);
        }

        const friendsOfFriends = candidates
          .filter((c) => c.mutualFriendsCount > 0)
          .sort((a, b) => b.mutualFriendsCount - a.mutualFriendsCount || b.lastOnlineAt - a.lastOnlineAt)
          .slice(0, 25);

        const mostActive = [...candidates]
          .sort((a, b) => b.lastOnlineAt - a.lastOnlineAt)
          .slice(0, 30);

        return jsonResponse({ ok: true, friendsOfFriends, mostActive });
      }

      // 7b. Friend-Only Collaborative Sightings Radar (100% wild & PokéStop quests; auto-expiring)
      if (path === '/api/v1/sightings' && request.method === 'GET') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS friend_sightings (
             id TEXT PRIMARY KEY,
             reporter_norm TEXT NOT NULL,
             reporter_username TEXT NOT NULL,
             kind TEXT NOT NULL,
             dex_id INTEGER NOT NULL,
             pokemon_name TEXT NOT NULL,
             lat REAL NOT NULL,
             lng REAL NOT NULL,
             task_text TEXT NOT NULL DEFAULT '',
             stop_name TEXT NOT NULL DEFAULT '',
             note TEXT NOT NULL DEFAULT '',
             created_at INTEGER NOT NULL,
             expires_at INTEGER NOT NULL
           )`
        ).run();

        const now = Date.now();
        await env.DB.prepare('DELETE FROM friend_sightings WHERE expires_at <= ?')
          .bind(now)
          .run();

        const linksRes = await env.DB.prepare(
          `SELECT CASE WHEN user_a = ? THEN user_b ELSE user_a END AS friend_norm
           FROM friendships
           WHERE user_a = ? OR user_b = ?`
        )
          .bind(caller.normalizedUsername, caller.normalizedUsername, caller.normalizedUsername)
          .all<{ friend_norm: string }>();

        const allowed = new Set<string>([caller.normalizedUsername]);
        for (const r of linksRes.results ?? []) {
          if (r.friend_norm) allowed.add(r.friend_norm);
        }

        const allowedList = Array.from(allowed).slice(0, 120);
        const placeholders = allowedList.map(() => '?').join(',');
        const rows = await env.DB.prepare(
          `SELECT id, reporter_norm, reporter_username, kind, dex_id, pokemon_name, lat, lng,
                  task_text, stop_name, note, created_at, expires_at
           FROM friend_sightings
           WHERE expires_at > ? AND reporter_norm IN (${placeholders})
           ORDER BY created_at DESC
           LIMIT 100`
        )
          .bind(now, ...allowedList)
          .all<{
            id: string;
            reporter_norm: string;
            reporter_username: string;
            kind: string;
            dex_id: number;
            pokemon_name: string;
            lat: number;
            lng: number;
            task_text: string;
            stop_name: string;
            note: string;
            created_at: number;
            expires_at: number;
          }>();

        const sightings = (rows.results ?? []).map((r) => ({
          id: r.id,
          reporterNormalized: r.reporter_norm,
          reporterUsername: r.reporter_username,
          kind: r.kind === 'mission' ? 'mission' : 'hundo',
          dexId: Number(r.dex_id),
          pokemonName: r.pokemon_name,
          lat: Number(r.lat),
          lng: Number(r.lng),
          taskText: r.task_text || '',
          stopName: r.stop_name || '',
          note: r.note || '',
          createdAt: Number(r.created_at),
          expiresAt: Number(r.expires_at),
        }));

        return jsonResponse({ ok: true, sightings });
      }

      if (path === '/api/v1/sightings' && request.method === 'POST') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS friend_sightings (
             id TEXT PRIMARY KEY,
             reporter_norm TEXT NOT NULL,
             reporter_username TEXT NOT NULL,
             kind TEXT NOT NULL,
             dex_id INTEGER NOT NULL,
             pokemon_name TEXT NOT NULL,
             lat REAL NOT NULL,
             lng REAL NOT NULL,
             task_text TEXT NOT NULL DEFAULT '',
             stop_name TEXT NOT NULL DEFAULT '',
             note TEXT NOT NULL DEFAULT '',
             created_at INTEGER NOT NULL,
             expires_at INTEGER NOT NULL
           )`
        ).run();

        const body = (await request.json().catch(() => null)) as {
          kind?: string;
          dexId?: number;
          pokemonName?: string;
          lat?: number;
          lng?: number;
          taskText?: string;
          stopName?: string;
          note?: string;
          expiresAt?: number;
        } | null;

        const kind = body?.kind === 'mission' ? 'mission' : 'hundo';
        const dexId = Number(body?.dexId);
        const pokemonName = String(body?.pokemonName || '').trim().slice(0, 48);
        const lat = Number(body?.lat);
        const lng = Number(body?.lng);
        if (
          !Number.isInteger(dexId) ||
          dexId < 1 ||
          dexId > 2000 ||
          !pokemonName ||
          !Number.isFinite(lat) ||
          !Number.isFinite(lng) ||
          Math.abs(lat) > 90 ||
          Math.abs(lng) > 180
        ) {
          return jsonResponse({ error: 'invalid_sighting' }, 400);
        }

        const now = Date.now();
        const maxTtlMs = kind === 'mission' ? 24 * 3_600_000 : 45 * 60_000;
        const defaultTtlMs = kind === 'mission' ? 12 * 3_600_000 : 30 * 60_000;
        const requestedExp = Number(body?.expiresAt);
        const expiresAt =
          Number.isFinite(requestedExp) && requestedExp > now + 60_000
            ? Math.min(now + maxTtlMs, Math.round(requestedExp))
            : now + defaultTtlMs;

        const taskText = String(body?.taskText || '').trim().slice(0, 120);
        const stopName = String(body?.stopName || '').trim().slice(0, 80);
        const note = String(body?.note || '').trim().slice(0, 140);
        const id = `sg-${now}-${Math.random().toString(36).slice(2, 8)}`;

        await env.DB.prepare('DELETE FROM friend_sightings WHERE expires_at <= ?')
          .bind(now)
          .run();

        await env.DB.prepare(
          `INSERT INTO friend_sightings
             (id, reporter_norm, reporter_username, kind, dex_id, pokemon_name, lat, lng,
              task_text, stop_name, note, created_at, expires_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
        )
          .bind(
            id,
            caller.normalizedUsername,
            caller.displayUsername,
            kind,
            dexId,
            pokemonName,
            Number(lat.toFixed(6)),
            Number(lng.toFixed(6)),
            taskText,
            stopName,
            note,
            now,
            expiresAt
          )
          .run();

        // Keep at most 25 active sightings per reporter to avoid clutter
        await env.DB.prepare(
          `DELETE FROM friend_sightings
           WHERE reporter_norm = ?
             AND id NOT IN (
               SELECT id FROM friend_sightings
               WHERE reporter_norm = ?
               ORDER BY created_at DESC LIMIT 25
             )`
        )
          .bind(caller.normalizedUsername, caller.normalizedUsername)
          .run();

        return jsonResponse(
          {
            ok: true,
            sighting: {
              id,
              reporterNormalized: caller.normalizedUsername,
              reporterUsername: caller.displayUsername,
              kind,
              dexId,
              pokemonName,
              lat: Number(lat.toFixed(6)),
              lng: Number(lng.toFixed(6)),
              taskText,
              stopName,
              note,
              createdAt: now,
              expiresAt,
            },
          },
          201
        );
      }

      const sightingDelMatch = path.match(/^\/api\/v1\/sightings\/([^/]+)$/);
      if (sightingDelMatch && request.method === 'DELETE') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        const sightingId = decodeURIComponent(sightingDelMatch[1]);
        await env.DB.prepare(
          'DELETE FROM friend_sightings WHERE id = ? AND reporter_norm = ?'
        )
          .bind(sightingId, caller.normalizedUsername)
          .run();
        return jsonResponse({ ok: true });
      }

      // 7c. Learned Postcard Location -> Vivillon Pattern Overrides (global defaults + dispute reports)
      if (path === '/api/v1/vivillon/overrides' && request.method === 'GET') {
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS postcard_vivillon_overrides (
             location_key TEXT PRIMARY KEY,
             pattern_id TEXT NOT NULL,
             votes INTEGER NOT NULL DEFAULT 1,
             updated_at INTEGER NOT NULL
           )`
        ).run();
        const rows = await env.DB.prepare(
          'SELECT location_key, pattern_id FROM postcard_vivillon_overrides ORDER BY updated_at DESC LIMIT 2000'
        ).all<{ location_key: string; pattern_id: string }>();
        const overrides: Record<string, string> = {};
        for (const r of rows.results ?? []) {
          if (r.location_key && r.pattern_id) overrides[r.location_key] = r.pattern_id;
        }
        return jsonResponse({ ok: true, overrides });
      }

      if (path === '/api/v1/vivillon/overrides' && request.method === 'POST') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        const body = (await request.json().catch(() => null)) as {
          locationKey?: string;
          patternId?: string;
          appVersion?: string;
        } | null;
        const locationKey = String(body?.locationKey || '')
          .trim()
          .toLowerCase()
          .replace(/\s+/g, ' ')
          .slice(0, 120);
        const patternId = String(body?.patternId || '').trim().toLowerCase().slice(0, 24);
        const appVersion = String(body?.appVersion || '').trim().slice(0, 24);
        const validPatterns = new Set([
          'icy-snow', 'polar', 'tundra', 'continental', 'garden', 'elegant',
          'meadow', 'modern', 'marine', 'archipelago', 'high-plains', 'sandstorm',
          'river', 'monsoon', 'savanna', 'sun', 'ocean', 'jungle',
        ]);
        if (locationKey.length < 3 || !validPatterns.has(patternId)) {
          return jsonResponse({ error: 'invalid_override' }, 400);
        }
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS postcard_vivillon_overrides (
             location_key TEXT PRIMARY KEY,
             pattern_id TEXT NOT NULL,
             votes INTEGER NOT NULL DEFAULT 1,
             updated_at INTEGER NOT NULL
           )`
        ).run();

        const existing = await env.DB.prepare(
          'SELECT pattern_id, votes FROM postcard_vivillon_overrides WHERE location_key = ?'
        )
          .bind(locationKey)
          .first<{ pattern_id: string; votes: number }>();

        const isDeveloper = caller.normalizedUsername === 'blitzex';
        const now = Date.now();

        // If another user disputes an already saved global pattern, keep the global default intact
        // and file a structured manual review report in dev_feedback for Blitzex.
        if (existing && existing.pattern_id !== patternId && !isDeveloper) {
          await env.DB.prepare(
            `CREATE TABLE IF NOT EXISTS dev_feedback (
               id TEXT PRIMARY KEY,
               sender_username TEXT NOT NULL,
               category TEXT NOT NULL,
               message TEXT NOT NULL,
               app_version TEXT NOT NULL DEFAULT '',
               is_read INTEGER NOT NULL DEFAULT 0,
               created_at INTEGER NOT NULL
             )`
          ).run();
          const reportId = `viv-${now.toString(36)}-${Math.random().toString(36).slice(2, 8)}`;
          const reportMsg =
            `Disputa Vivillon para "${locationKey}": ` +
            `guardado por defecto = ${existing.pattern_id} (votos: ${existing.votes}) · ` +
            `propuesto por @${caller.displayUsername} = ${patternId}`;
          await env.DB.prepare(
            `INSERT INTO dev_feedback (id, sender_username, category, message, app_version, is_read, created_at)
             VALUES (?, ?, 'vivillon_dispute', ?, ?, 0, ?)`
          )
            .bind(reportId, caller.displayUsername, reportMsg, appVersion, now)
            .run();
          return jsonResponse({
            ok: true,
            status: 'disputed',
            locationKey,
            patternId: existing.pattern_id,
            proposedPatternId: patternId,
          });
        }

        const status = existing && existing.pattern_id === patternId ? 'confirmed' : 'applied';
        await env.DB.prepare(
          `INSERT INTO postcard_vivillon_overrides (location_key, pattern_id, votes, updated_at)
           VALUES (?, ?, 1, ?)
           ON CONFLICT(location_key) DO UPDATE SET
             pattern_id = excluded.pattern_id,
             votes = CASE
               WHEN postcard_vivillon_overrides.pattern_id = excluded.pattern_id
                 THEN postcard_vivillon_overrides.votes + 1
               ELSE 1
             END,
             updated_at = excluded.updated_at`
        )
          .bind(locationKey, patternId, now)
          .run();
        return jsonResponse({ ok: true, status, locationKey, patternId });
      }

      // 7d. Shared Bidirectional Friendship XP Progress between linked TradeSync PG friends
      if (path === '/api/v1/friends/xp-sync' && request.method === 'GET') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS shared_friendship_progress (
             pair_key TEXT PRIMARY KEY,
             user_a TEXT NOT NULL,
             user_b TEXT NOT NULL,
             target_tier TEXT NOT NULL,
             points_remaining INTEGER NOT NULL,
             is_lucky INTEGER NOT NULL DEFAULT 0,
             updated_at INTEGER NOT NULL,
             updated_by TEXT NOT NULL
           )`
        ).run();
        const rows = await env.DB.prepare(
          `SELECT user_a, user_b, target_tier, points_remaining, is_lucky, updated_at, updated_by
           FROM shared_friendship_progress
           WHERE user_a = ? OR user_b = ?`
        )
          .bind(caller.normalizedUsername, caller.normalizedUsername)
          .all<{
            user_a: string;
            user_b: string;
            target_tier: string;
            points_remaining: number;
            is_lucky: number;
            updated_at: number;
            updated_by: string;
          }>();
        const items = (rows.results ?? []).map((r) => ({
          friendNormalizedUsername:
            r.user_a === caller.normalizedUsername ? r.user_b : r.user_a,
          targetTier: r.target_tier,
          pointsRemaining: Number(r.points_remaining),
          isLuckyFriend: Boolean(r.is_lucky),
          updatedAt: Number(r.updated_at),
          updatedBy: r.updated_by,
        }));
        return jsonResponse({ ok: true, items });
      }

      if (path === '/api/v1/friends/xp-sync' && request.method === 'PUT') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        const body = (await request.json().catch(() => null)) as {
          friendNormalizedUsername?: string;
          targetTier?: string;
          pointsRemaining?: number;
          isLuckyFriend?: boolean;
          updatedAt?: number;
        } | null;
        const targetNorm = normalizeUsername(body?.friendNormalizedUsername || '');
        const validTiers = new Set(['good', 'great', 'ultra', 'best', 'forever', 'forever_repeat']);
        const tier = String(body?.targetTier || '');
        const pts = Number(body?.pointsRemaining);
        if (
          targetNorm.length < 2 ||
          targetNorm === caller.normalizedUsername ||
          !validTiers.has(tier) ||
          !Number.isFinite(pts) ||
          pts < 1 ||
          pts > 90
        ) {
          return jsonResponse({ error: 'invalid_payload' }, 400);
        }
        const [a, b] = canonicalFriendPair(caller.normalizedUsername, targetNorm);
        const isFriend = await env.DB.prepare(
          'SELECT 1 AS ok FROM friendships WHERE user_a = ? AND user_b = ?'
        )
          .bind(a, b)
          .first<{ ok: number }>();
        if (!isFriend) {
          return jsonResponse({ error: 'not_friends' }, 403);
        }
        await env.DB.prepare(
          `CREATE TABLE IF NOT EXISTS shared_friendship_progress (
             pair_key TEXT PRIMARY KEY,
             user_a TEXT NOT NULL,
             user_b TEXT NOT NULL,
             target_tier TEXT NOT NULL,
             points_remaining INTEGER NOT NULL,
             is_lucky INTEGER NOT NULL DEFAULT 0,
             updated_at INTEGER NOT NULL,
             updated_by TEXT NOT NULL
           )`
        ).run();
        const pairKey = `${a}|${b}`;
        const updatedAt = Number.isFinite(Number(body?.updatedAt))
          ? Math.min(Date.now() + 60_000, Math.max(0, Number(body!.updatedAt)))
          : Date.now();
        await env.DB.prepare(
          `INSERT INTO shared_friendship_progress
             (pair_key, user_a, user_b, target_tier, points_remaining, is_lucky, updated_at, updated_by)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(pair_key) DO UPDATE SET
             target_tier = CASE WHEN excluded.updated_at >= shared_friendship_progress.updated_at THEN excluded.target_tier ELSE shared_friendship_progress.target_tier END,
             points_remaining = CASE WHEN excluded.updated_at >= shared_friendship_progress.updated_at THEN excluded.points_remaining ELSE shared_friendship_progress.points_remaining END,
             is_lucky = CASE WHEN excluded.updated_at >= shared_friendship_progress.updated_at THEN excluded.is_lucky ELSE shared_friendship_progress.is_lucky END,
             updated_at = MAX(shared_friendship_progress.updated_at, excluded.updated_at),
             updated_by = CASE WHEN excluded.updated_at >= shared_friendship_progress.updated_at THEN excluded.updated_by ELSE shared_friendship_progress.updated_by END`
        )
          .bind(
            pairKey,
            a,
            b,
            tier,
            Math.round(pts),
            body?.isLuckyFriend ? 1 : 0,
            updatedAt,
            caller.displayUsername
          )
          .run();
        return jsonResponse({ ok: true, updatedAt });
      }

      // 8. Developer-Only Internal Dashboard (strictly gated to authenticated `blitzex` session)
      if (path.startsWith('/api/v1/dev/')) {
        const auth = await resolveAuthenticatedUser(request, env);
        if (!auth || auth.normalizedUsername !== 'blitzex') {
          return jsonResponse({ error: 'forbidden' }, 403);
        }

        if (path === '/api/v1/dev/dashboard' && request.method === 'GET') {
          const now = Date.now();
          const [
            accountsRes,
            sessionsRes,
            friendProfilesRes,
            friendshipsRow,
            vivillonRow,
            catalogRow,
            telemetrySummaryRow,
            telemetryModesRes,
            telemetryVersionsRes,
            telemetryFailsRes,
            telemetryRecentRes,
            bugsRes,
          ] = await Promise.all([
            env.DB.prepare(
              `SELECT normalized_username, display_username, profile_id,
                      CASE WHEN vault_cipher IS NOT NULL AND length(vault_cipher) > 0 THEN 1 ELSE 0 END AS has_vault,
                      vault_updated_at, created_at
               FROM user_accounts ORDER BY created_at DESC LIMIT 200`
            ).all<{
              normalized_username: string;
              display_username: string;
              profile_id: string;
              has_vault: number;
              vault_updated_at: number;
              created_at: number;
            }>(),
            env.DB.prepare(
              'SELECT normalized_username, COUNT(*) AS cnt FROM auth_sessions WHERE expires_at >= ? GROUP BY normalized_username'
            )
              .bind(now)
              .all<{ normalized_username: string; cnt: number }>(),
            env.DB.prepare(
              'SELECT normalized_username, display_username, friend_code, last_online_at, snapshot_updated_at, app_version, device_platform, device_label FROM user_friend_profiles ORDER BY last_online_at DESC LIMIT 200'
            ).all<{
              normalized_username: string;
              display_username: string;
              friend_code: string;
              last_online_at: number;
              snapshot_updated_at: number;
              app_version?: string;
              device_platform?: string;
              device_label?: string;
            }>(),
            env.DB.prepare('SELECT COUNT(*) AS cnt FROM friendships').first<{ cnt: number }>(),
            env.DB.prepare('SELECT COUNT(*) AS cnt FROM vivillon_directory WHERE last_active_at >= ?')
              .bind(now - THIRTY_DAYS_MS)
              .first<{ cnt: number }>(),
            env.DB.prepare('SELECT manifest_json, updated_at FROM catalog_state WHERE id = ?')
              .bind('live')
              .first<{ manifest_json: string; updated_at: number }>(),
            env.DB.prepare(
              `SELECT COUNT(*) AS total,
                      SUM(CASE WHEN ok = 1 THEN 1 ELSE 0 END) AS ok_count,
                      SUM(CASE WHEN ok = 0 THEN 1 ELSE 0 END) AS fail_count,
                      COALESCE(MAX(id), 0) AS max_id
               FROM telemetry_events`
            ).first<{ total: number; ok_count: number | null; fail_count: number | null; max_id: number }>(),
            env.DB.prepare(
              'SELECT mode, COUNT(*) AS cnt, SUM(CASE WHEN ok = 0 THEN 1 ELSE 0 END) AS fails FROM telemetry_events GROUP BY mode ORDER BY cnt DESC'
            ).all<{ mode: string; cnt: number; fails: number | null }>(),
            env.DB.prepare(
              'SELECT app_version, COUNT(*) AS cnt, SUM(CASE WHEN ok = 0 THEN 1 ELSE 0 END) AS fails FROM telemetry_events GROUP BY app_version ORDER BY cnt DESC LIMIT 12'
            ).all<{ app_version: string; cnt: number; fails: number | null }>(),
            env.DB.prepare(
              `SELECT CASE WHEN species = '' THEN '(sin detectar)' ELSE species END AS sp, COUNT(*) AS fails
               FROM telemetry_events WHERE ok = 0 GROUP BY sp ORDER BY fails DESC LIMIT 10`
            ).all<{ sp: string; fails: number }>(),
            env.DB.prepare(
              'SELECT id, app_version, sent_at, mode, dex_id, species, ok, entry_json FROM telemetry_events ORDER BY id DESC LIMIT 40'
            ).all<{
              id: number;
              app_version: string;
              sent_at: number;
              mode: string;
              dex_id: number;
              species: string;
              ok: number;
              entry_json: string;
            }>(),
            env.DB.prepare(
              'SELECT payload_json, resolved FROM bug_reports ORDER BY created_at DESC LIMIT 40'
            ).all<{ payload_json: string; resolved: number }>(),
          ]);

          const sessionByUser = new Map<string, number>();
          let totalActiveSessions = 0;
          for (const s of sessionsRes.results ?? []) {
            sessionByUser.set(s.normalized_username, s.cnt);
            totalActiveSessions += s.cnt;
          }
          const fpByUser = new Map<
            string,
            {
              friend_code: string;
              last_online_at: number;
              snapshot_updated_at: number;
              app_version?: string;
              device_platform?: string;
              device_label?: string;
            }
          >();
          for (const fp of friendProfilesRes.results ?? []) {
            fpByUser.set(fp.normalized_username, fp);
          }

          const accounts = (accountsRes.results ?? []).map((a) => {
            const fp = fpByUser.get(a.normalized_username);
            return {
              username: a.display_username,
              normalizedUsername: a.normalized_username,
              createdAt: a.created_at,
              hasVault: Boolean(a.has_vault),
              vaultUpdatedAt: a.vault_updated_at,
              activeSessions: sessionByUser.get(a.normalized_username) ?? 0,
              friendCode: fp?.friend_code || '',
              lastOnlineAt: fp?.last_online_at || 0,
              snapshotUpdatedAt: fp?.snapshot_updated_at || 0,
              appVersion: fp?.app_version || '',
              devicePlatform: fp?.device_platform || '',
              deviceLabel: fp?.device_label || '',
            };
          });

          // Include any friend profiles that haven't set up a password account yet
          const accountNorms = new Set(accounts.map((a) => a.normalizedUsername));
          const legacyOnlyProfiles = (friendProfilesRes.results ?? [])
            .filter((fp) => !accountNorms.has(fp.normalized_username))
            .map((fp) => ({
              username: fp.display_username,
              normalizedUsername: fp.normalized_username,
              createdAt: 0,
              hasVault: false,
              vaultUpdatedAt: 0,
              activeSessions: 0,
              friendCode: fp.friend_code || '',
              lastOnlineAt: fp.last_online_at || 0,
              snapshotUpdatedAt: fp.snapshot_updated_at || 0,
              appVersion: fp.app_version || '',
              devicePlatform: fp.device_platform || '',
              deviceLabel: fp.device_label || '',
              pendingPasswordSetup: true,
            }));

          let catalogSummary: {
            catalogVersion: string;
            updatedAt: string;
            costumeAdditions: number;
            geographicRegionals: number;
            featuredRaidBosses: number;
            events: number;
          } | null = null;
          if (catalogRow?.manifest_json) {
            try {
              const c = JSON.parse(catalogRow.manifest_json) as {
                catalogVersion?: string;
                updatedAt?: string;
                costumeAdditions?: unknown[];
                regionalLocations?: { species?: Record<string, string> };
                featuredRaidBosses?: unknown[];
                events?: unknown[];
              };
              catalogSummary = {
                catalogVersion: c.catalogVersion || '',
                updatedAt: c.updatedAt || '',
                costumeAdditions: Array.isArray(c.costumeAdditions) ? c.costumeAdditions.length : 0,
                geographicRegionals: c.regionalLocations?.species
                  ? Object.keys(c.regionalLocations.species).length
                  : 0,
                featuredRaidBosses: Array.isArray(c.featuredRaidBosses) ? c.featuredRaidBosses.length : 0,
                events: Array.isArray(c.events) ? c.events.length : 0,
              };
            } catch {
              catalogSummary = null;
            }
          }

          const bugs = (bugsRes.results ?? [])
            .map((r) => {
              try {
                return { ...JSON.parse(r.payload_json), resolved: Boolean(r.resolved) };
              } catch {
                return null;
              }
            })
            .filter(Boolean);
          const openBugs = bugs.filter((b: { resolved?: boolean }) => !b.resolved).length;
          const resolvedBugs = bugs.length - openBugs;

          const totalTel = telemetrySummaryRow?.total ?? 0;
          const okTel = telemetrySummaryRow?.ok_count ?? 0;
          const failTel = telemetrySummaryRow?.fail_count ?? 0;

          return jsonResponse(
            {
              ok: true,
              generatedAt: now,
              stats: {
                totalAccounts: accounts.length,
                legacyOnlyProfiles: legacyOnlyProfiles.length,
                activeSessions: totalActiveSessions,
                totalFriendships: friendshipsRow?.cnt ?? 0,
                vivillonDirectoryCount: vivillonRow?.cnt ?? 0,
                openBugs,
                resolvedBugs,
                unreadFeedback: await (async () => {
                  try {
                    const row = await env.DB.prepare(
                      'SELECT COUNT(*) AS cnt FROM dev_feedback WHERE is_read = 0'
                    ).first<{ cnt: number }>();
                    return row?.cnt ?? 0;
                  } catch {
                    return 0;
                  }
                })(),
                totalFeedback: await (async () => {
                  try {
                    const row = await env.DB.prepare(
                      'SELECT COUNT(*) AS cnt FROM dev_feedback'
                    ).first<{ cnt: number }>();
                    return row?.cnt ?? 0;
                  } catch {
                    return 0;
                  }
                })(),
              },
              accounts: [...accounts, ...legacyOnlyProfiles],
              catalog: catalogSummary,
              telemetry: {
                total: totalTel,
                okCount: okTel,
                failCount: failTel,
                successRatePct: totalTel > 0 ? Math.round((okTel / totalTel) * 100) : 100,
                maxId: telemetrySummaryRow?.max_id ?? 0,
                byMode: (telemetryModesRes.results ?? []).map((m) => ({
                  mode: m.mode || 'unknown',
                  count: m.cnt,
                  fails: m.fails ?? 0,
                })),
                byVersion: (telemetryVersionsRes.results ?? []).map((v) => ({
                  version: v.app_version || 'unknown',
                  count: v.cnt,
                  fails: v.fails ?? 0,
                })),
                topFailingSpecies: (telemetryFailsRes.results ?? []).map((f) => ({
                  species: f.sp,
                  fails: f.fails,
                })),
                recent: (telemetryRecentRes.results ?? []).map((item) => {
                  let parsed: Record<string, unknown> = {};
                  try {
                    parsed = JSON.parse(item.entry_json) as Record<string, unknown>;
                  } catch {
                    parsed = {};
                  }
                  return {
                    id: item.id,
                    appVersion: item.app_version,
                    sentAt: item.sent_at,
                    mode: item.mode,
                    dexId: item.dex_id,
                    species: item.species,
                    ok: Boolean(item.ok),
                    iv: typeof parsed.iv === 'string' ? parsed.iv : undefined,
                    res: typeof parsed.res === 'string' ? parsed.res : undefined,
                    h: typeof parsed.h === 'number' ? parsed.h : undefined,
                    w: typeof parsed.w === 'number' ? parsed.w : undefined,
                    priorNick: typeof parsed.priorNick === 'string' ? parsed.priorNick : undefined,
                    errOcr: typeof parsed.errOcr === 'string' ? parsed.errOcr : undefined,
                    lang: typeof parsed.lang === 'string' ? parsed.lang : undefined,
                    platform: typeof parsed.platform === 'string' ? parsed.platform : undefined,
                    formId: typeof parsed.formId === 'string' ? parsed.formId : undefined,
                    imgSize: typeof parsed.imgSize === 'string' ? parsed.imgSize : undefined,
                    filledAfterScan: parsed.filledAfterScan === true ? true : undefined,
                  };
                }),
              },
              bugs,
              v4SpritesTesters: await (async () => {
                const row = await env.DB.prepare(
                  "SELECT manifest_json FROM catalog_state WHERE id = 'v4_sprites_testers'"
                ).first<{ manifest_json: string }>();
                if (!row?.manifest_json) return [] as string[];
                try {
                  const p = JSON.parse(row.manifest_json) as { testers?: unknown };
                  return Array.isArray(p.testers)
                    ? p.testers.filter((x): x is string => typeof x === 'string')
                    : [];
                } catch {
                  return [] as string[];
                }
              })(),
              classicSpritesTesters: await (async () => {
                const row = await env.DB.prepare(
                  "SELECT manifest_json FROM catalog_state WHERE id = 'classic_sprites_testers'"
                ).first<{ manifest_json: string }>();
                if (!row?.manifest_json) return [] as string[];
                try {
                  const p = JSON.parse(row.manifest_json) as { testers?: unknown };
                  return Array.isArray(p.testers)
                    ? p.testers.filter((x): x is string => typeof x === 'string')
                    : [];
                } catch {
                  return [] as string[];
                }
              })(),
            },
            200,
            { 'Cache-Control': 'no-store' }
          );
        }

        if (path === '/api/v1/dev/feedback' && request.method === 'GET') {
          await env.DB.prepare(
            `CREATE TABLE IF NOT EXISTS dev_feedback (
               id TEXT PRIMARY KEY,
               sender_username TEXT NOT NULL,
               category TEXT NOT NULL,
               message TEXT NOT NULL,
               app_version TEXT NOT NULL DEFAULT '',
               is_read INTEGER NOT NULL DEFAULT 0,
               created_at INTEGER NOT NULL
             )`
          ).run();
          const { results } = await env.DB.prepare(
            `SELECT id, sender_username, category, message, app_version, is_read, created_at
             FROM dev_feedback ORDER BY created_at DESC LIMIT 200`
          ).all<{
            id: string;
            sender_username: string;
            category: string;
            message: string;
            app_version: string;
            is_read: number;
            created_at: number;
          }>();
          const items = (results ?? []).map((r) => ({
            id: r.id,
            senderUsername: r.sender_username,
            category: r.category,
            message: r.message,
            appVersion: r.app_version,
            isRead: Boolean(r.is_read),
            createdAt: r.created_at,
          }));
          return jsonResponse({ ok: true, items }, 200, { 'Cache-Control': 'no-store' });
        }

        const fbMatch = path.match(/^\/api\/v1\/dev\/feedback\/([^/]+)$/);
        if (fbMatch && request.method === 'PATCH') {
          const fbId = decodeURIComponent(fbMatch[1]);
          const body = (await request.json().catch(() => null)) as { isRead?: boolean } | null;
          const isRead = body?.isRead ? 1 : 0;
          await env.DB.prepare('UPDATE dev_feedback SET is_read = ? WHERE id = ?')
            .bind(isRead, fbId)
            .run();
          return jsonResponse({ ok: true, id: fbId, isRead: Boolean(isRead) });
        }

        if (fbMatch && request.method === 'DELETE') {
          const fbId = decodeURIComponent(fbMatch[1]);
          await env.DB.prepare('DELETE FROM dev_feedback WHERE id = ?').bind(fbId).run();
          return jsonResponse({ ok: true, id: fbId });
        }

        if (path === '/api/v1/dev/credits' && request.method === 'GET') {
          const { config, card } = await loadDeveloperCardAndPreview(env);
          return jsonResponse(
            { ok: true, config, previewCard: card },
            200,
            { 'Cache-Control': 'no-store' }
          );
        }

        if (path === '/api/v1/dev/credits' && request.method === 'PUT') {
          const body = await request.json();
          const nextConfig = sanitizeDeveloperCardConfig({
            ...(typeof body === 'object' && body !== null ? body : {}),
            updatedAt: Date.now(),
          });
          await env.DB.prepare(
            `INSERT INTO catalog_state (id, manifest_json, updated_at)
             VALUES ('dev_card', ?, ?)
             ON CONFLICT(id) DO UPDATE SET manifest_json = excluded.manifest_json, updated_at = excluded.updated_at`
          )
            .bind(JSON.stringify(nextConfig), nextConfig.updatedAt)
            .run();
          const { config, card } = await loadDeveloperCardAndPreview(env);
          return jsonResponse({ ok: true, config, previewCard: card });
        }

        if (path === '/api/v1/dev/catalog/sync' && request.method === 'POST') {
          const summary = await syncLiveCatalogFromUpstream(env);
          return jsonResponse(summary);
        }

        // Admin-only per-account classic-sprites override for Play Store builds (Play Store defaults to v4 SVGs)
        if (path === '/api/v1/dev/classic-sprites/toggle' && request.method === 'POST') {
          let body: { normalizedUsername?: string; enabled?: boolean } | null = null;
          try {
            body = (await request.json()) as { normalizedUsername?: string; enabled?: boolean };
          } catch {
            body = null;
          }
          const target = String(body?.normalizedUsername || '').trim().toLowerCase();
          if (!target || target.length > 64) {
            return jsonResponse({ error: 'invalid_username' }, 400);
          }
          const enabled = Boolean(body?.enabled);
          const row = await env.DB.prepare(
            "SELECT manifest_json FROM catalog_state WHERE id = 'classic_sprites_testers'"
          ).first<{ manifest_json: string }>();
          let current: string[] = [];
          if (row?.manifest_json) {
            try {
              const p = JSON.parse(row.manifest_json) as { testers?: unknown };
              if (Array.isArray(p.testers)) {
                current = p.testers
                  .filter((x): x is string => typeof x === 'string')
                  .map((x) => x.trim().toLowerCase());
              }
            } catch {
              current = [];
            }
          }
          const nextSet = new Set(current);
          if (enabled) nextSet.add(target);
          else nextSet.delete(target);
          const nextList = Array.from(nextSet).sort();
          await env.DB.prepare(
            `INSERT INTO catalog_state (id, manifest_json, updated_at)
             VALUES ('classic_sprites_testers', ?, ?)
             ON CONFLICT(id) DO UPDATE SET manifest_json = excluded.manifest_json, updated_at = excluded.updated_at`
          )
            .bind(JSON.stringify({ testers: nextList }), Date.now())
            .run();
          return jsonResponse({ ok: true, testers: nextList });
        }

        // Temporary admin-only v4 SVG per-account preview toggle (strictly @Blitzex)
        if (path === '/api/v1/dev/v4-sprites/toggle' && request.method === 'POST') {
          let body: { normalizedUsername?: string; enabled?: boolean } | null = null;
          try {
            body = (await request.json()) as { normalizedUsername?: string; enabled?: boolean };
          } catch {
            body = null;
          }
          const target = String(body?.normalizedUsername || '').trim().toLowerCase();
          if (!target || target.length > 64) {
            return jsonResponse({ error: 'invalid_username' }, 400);
          }
          const enabled = Boolean(body?.enabled);
          const row = await env.DB.prepare(
            "SELECT manifest_json FROM catalog_state WHERE id = 'v4_sprites_testers'"
          ).first<{ manifest_json: string }>();
          let current: string[] = [];
          if (row?.manifest_json) {
            try {
              const p = JSON.parse(row.manifest_json) as { testers?: unknown };
              if (Array.isArray(p.testers)) {
                current = p.testers
                  .filter((x): x is string => typeof x === 'string')
                  .map((x) => x.trim().toLowerCase());
              }
            } catch {
              current = [];
            }
          }
          const nextSet = new Set(current);
          if (enabled) nextSet.add(target);
          else nextSet.delete(target);
          const nextList = Array.from(nextSet).sort();
          await env.DB.prepare(
            `INSERT INTO catalog_state (id, manifest_json, updated_at)
             VALUES ('v4_sprites_testers', ?, ?)
             ON CONFLICT(id) DO UPDATE SET manifest_json = excluded.manifest_json, updated_at = excluded.updated_at`
          )
            .bind(JSON.stringify({ testers: nextList }), Date.now())
            .run();
          return jsonResponse({ ok: true, testers: nextList }, 200, { 'Cache-Control': 'no-store' });
        }

        // Opt-in temporary developer diagnostic snapshot (strictly @Blitzex only, deletable in 1 tap)
        if (path === '/api/v1/dev/diagnostics/friendships' && request.method === 'POST') {
          let body: {
            appVersion?: string;
            exportedAt?: number;
            entries?: unknown[];
            overrides?: Record<string, string>;
          } | null = null;
          try {
            body = (await request.json()) as {
              appVersion?: string;
              exportedAt?: number;
              entries?: unknown[];
              overrides?: Record<string, string>;
            };
          } catch {
            body = null;
          }
          if (!body || !Array.isArray(body.entries)) {
            return jsonResponse({ error: 'invalid_diagnostic_payload' }, 400);
          }
          const payload = {
            owner: auth.normalizedUsername,
            appVersion: String(body.appVersion || '').slice(0, 32),
            exportedAt: Number(body.exportedAt) || Date.now(),
            entryCount: body.entries.length,
            entries: body.entries.slice(0, 1000),
            overrides: body.overrides && typeof body.overrides === 'object' ? body.overrides : {},
          };
          await env.DB.prepare(
            `INSERT INTO catalog_state (id, manifest_json, updated_at)
             VALUES ('dev_diag_friendships', ?, ?)
             ON CONFLICT(id) DO UPDATE SET manifest_json = excluded.manifest_json, updated_at = excluded.updated_at`
          )
            .bind(JSON.stringify(payload), Date.now())
            .run();
          return jsonResponse({ ok: true, entryCount: payload.entryCount, exportedAt: payload.exportedAt });
        }

        if (path === '/api/v1/dev/diagnostics/friendships' && request.method === 'GET') {
          const row = await env.DB.prepare(
            "SELECT manifest_json, updated_at FROM catalog_state WHERE id = 'dev_diag_friendships'"
          ).first<{ manifest_json: string; updated_at: number }>();
          if (!row?.manifest_json) {
            return jsonResponse({ ok: true, hasSnapshot: false, snapshot: null });
          }
          return jsonResponse({
            ok: true,
            hasSnapshot: true,
            updatedAt: row.updated_at,
            snapshot: JSON.parse(row.manifest_json),
          });
        }

        if (path === '/api/v1/dev/diagnostics/friendships' && request.method === 'DELETE') {
          await env.DB.prepare("DELETE FROM catalog_state WHERE id = 'dev_diag_friendships'").run();
          return jsonResponse({ ok: true, deleted: true });
        }

        if (path === '/api/v1/dev/telemetry' && request.method === 'DELETE') {
          const upToIdRaw = url.searchParams.get('upToId');
          if (upToIdRaw) {
            const upToId = Number(upToIdRaw);
            if (!Number.isInteger(upToId) || upToId <= 0) {
              return jsonResponse({ error: 'invalid_upToId' }, 400);
            }
            const res = await env.DB.prepare('DELETE FROM telemetry_events WHERE id <= ?')
              .bind(upToId)
              .run();
            return jsonResponse({ ok: true, deleted: res.meta?.changes ?? 0, upToId });
          }
          const res = await env.DB.prepare('DELETE FROM telemetry_events').run();
          return jsonResponse({ ok: true, deleted: res.meta?.changes ?? 0 });
        }

        return jsonResponse({ error: 'not_found', path }, 404);
      }

      return jsonResponse({ error: 'not_found', path }, 404);
    } catch (err) {
      return jsonResponse(
        { error: 'internal_error', message: err instanceof Error ? err.message : 'unknown' },
        500
      );
    }
  },

  async scheduled(_event: ScheduledEvent, env: Env, ctx: ExecutionContext): Promise<void> {
    ctx.waitUntil(syncLiveCatalogFromUpstream(env));
  },
};
