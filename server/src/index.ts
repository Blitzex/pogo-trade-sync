/**
 * TradeSync PG — Free-Tier Cloudflare Workers + D1 Backend
 * Implements the exact REST contract consumed by `CustomServerBackendProvider.ts` and `RoomSyncClient`:
 * - Room / Friends Sync:         GET/PUT /rooms/:room/members[.json | /:memberId.json]
 * - Profile Ownership Registry:  GET/POST /api/v1/profiles[/:name]
 * - Vivillon Friend Directory:   GET/PUT/DELETE /api/v1/vivillon-directory[/:profileId]
 * - Live Events & Bonus Catalog: GET /api/v1/catalog/manifest.json | PUT /api/v1/admin/catalog | POST /api/v1/admin/catalog/sync (+ daily cron 0 6 * * *)
 * - Diagnostic OCR Telemetry:    POST /api/v1/telemetry/batch | GET /api/v1/admin/telemetry
 * - Bug Reports:                 GET/POST /api/v1/bugs | POST /api/v1/bugs/:id/resolve
 */

export interface Env {
  DB: D1Database;
  ADMIN_TOKEN?: string;
  CATALOG_FALLBACK_URL?: string;
}

const CORS_HEADERS: Record<string, string> = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Authorization, X-Trainer-Username, X-Trainer-Profile-Id',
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
  // Fallback for users who updated before completing password setup
  const hdrUser = (request.headers.get('X-Trainer-Username') || '').trim();
  const hdrProfile = (request.headers.get('X-Trainer-Profile-Id') || '').trim();
  const norm = normalizeUsername(hdrUser);
  if (norm.length >= 2) {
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
    `INSERT INTO user_friend_profiles
       (normalized_username, display_username, profile_id, friend_code, pogo_friend_code, legacy_room_code, last_online_at)
     VALUES (?, ?, ?, ?, '', ?, ?)`
  )
    .bind(normalizedUsername, displayUsername, profileId, code, cleanLegacy, Date.now())
    .run();

  return {
    normalized_username: normalizedUsername,
    display_username: displayUsername,
    profile_id: profileId,
    friend_code: code,
    pogo_friend_code: '',
    legacy_room_code: cleanLegacy,
  };
}

async function autoLinkLegacyRoomFriends(
  env: Env,
  myNorm: string,
  legacyRoomCode: string
): Promise<void> {
  const cleanLegacy = legacyRoomCode.trim() ? safeSegment(legacyRoomCode) : '';
  if (!cleanLegacy || cleanLegacy.length < 4) return;
  const now = Date.now();

  // 1. Link any other user already registered with this same legacy_room_code
  const { results: peers } = await env.DB.prepare(
    `SELECT normalized_username FROM user_friend_profiles
     WHERE legacy_room_code = ? AND normalized_username != ?`
  )
    .bind(cleanLegacy, myNorm)
    .all<{ normalized_username: string }>();

  for (const peer of peers ?? []) {
    const [a, b] = canonicalFriendPair(myNorm, peer.normalized_username);
    await env.DB.prepare(
      'INSERT OR IGNORE INTO friendships (user_a, user_b, created_at) VALUES (?, ?, ?)'
    )
      .bind(a, b, now)
      .run();
  }

  // 2. Also inspect legacy room_members table in case a peer synced there on v3.1.4-v3.1.6
  const { results: legacyRows } = await env.DB.prepare(
    'SELECT member_id, payload_json, updated_at FROM room_members WHERE room_code = ?'
  )
    .bind(cleanLegacy)
    .all<{ member_id: string; payload_json: string; updated_at: number }>();

  for (const row of legacyRows ?? []) {
    try {
      const snap = JSON.parse(row.payload_json) as {
        profile?: { id?: string; username?: string; friendCodes?: Array<{ code?: string }> };
      };
      const peerDisplay = snap?.profile?.username?.trim();
      if (!peerDisplay) continue;
      const peerNorm = normalizeUsername(peerDisplay);
      if (peerNorm.length < 2 || peerNorm === myNorm) continue;
      await ensureFriendProfile(
        env,
        peerNorm,
        peerDisplay,
        snap?.profile?.id || row.member_id,
        cleanLegacy
      );
      await env.DB.prepare(
        `UPDATE user_friend_profiles
         SET snapshot_json = CASE WHEN snapshot_updated_at < ? THEN ? ELSE snapshot_json END,
             snapshot_updated_at = MAX(snapshot_updated_at, ?)
         WHERE normalized_username = ?`
      )
        .bind(row.updated_at, row.payload_json, row.updated_at, peerNorm)
        .run();
      const [a, b] = canonicalFriendPair(myNorm, peerNorm);
      await env.DB.prepare(
        'INSERT OR IGNORE INTO friendships (user_a, user_b, created_at) VALUES (?, ?, ?)'
      )
        .bind(a, b, now)
        .run();
    } catch {
      // ignore malformed legacy row
    }
  }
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

interface LiveCatalogManifest {
  catalogVersion?: string;
  updatedAt?: string;
  pokedexAdditions?: LivePokedexAddition[];
  costumeAdditions?: LiveCostumeAddition[];
  regionalLocations?: {
    species?: Record<string, string>;
    forms?: Record<string, string>;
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
  return out;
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

  const changed = upgradedIcons > 0 || addedCostumes > 0 || addedSpecies > 0 || updatedRegionals > 0;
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
    catalogVersion: nextVersion,
  };
}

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

        const sessionToken = await createSessionForUser(env, norm);
        return jsonResponse({
          ok: true,
          sessionToken,
          username: display,
          normalizedUsername: norm,
          profileId,
          vaultUpdatedAt: vaultCipher ? now : 0,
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

      // 2. Room / Friends Sync (matches RoomSyncClient REST format)
      // GET /rooms/:room/members.json
      const roomListMatch = path.match(/^\/rooms\/([^/]+)\/members\.json$/);
      if (roomListMatch && request.method === 'GET') {
        const room = safeSegment(roomListMatch[1]);
        const { results } = await env.DB.prepare(
          'SELECT member_id, payload_json FROM room_members WHERE room_code = ? ORDER BY updated_at DESC LIMIT 64'
        )
          .bind(room)
          .all<{ member_id: string; payload_json: string }>();

        const out: Record<string, unknown> = {};
        for (const row of results ?? []) {
          try {
            out[row.member_id] = JSON.parse(row.payload_json);
          } catch {
            // ignore corrupted row
          }
        }
        return jsonResponse(out, 200, { 'Cache-Control': 'no-store' });
      }

      // PUT /rooms/:room/members/:memberId.json
      const roomMemberMatch = path.match(/^\/rooms\/([^/]+)\/members\/([^/]+)\.json$/);
      if (roomMemberMatch && request.method === 'PUT') {
        const room = safeSegment(roomMemberMatch[1]);
        const memberId = safeSegment(roomMemberMatch[2]);
        const rawText = await request.text();
        if (rawText.length > 512_000) {
          return jsonResponse({ error: 'payload_too_large' }, 413);
        }
        // Validate JSON syntax
        JSON.parse(rawText);

        await env.DB.prepare(
          `INSERT INTO room_members (room_code, member_id, payload_json, updated_at)
           VALUES (?, ?, ?, ?)
           ON CONFLICT(room_code, member_id)
           DO UPDATE SET payload_json = excluded.payload_json, updated_at = excluded.updated_at`
        )
          .bind(room, memberId, rawText, Date.now())
          .run();

        return jsonResponse({ ok: true });
      }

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
        const profileId = decodeURIComponent(vivDelMatch[1]).slice(0, 80);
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
            mode = String(obj.mode || '').slice(0, 16);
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
        const id = decodeURIComponent(bugResolveMatch[1]).slice(0, 80);
        await env.DB.prepare('UPDATE bug_reports SET resolved = 1 WHERE id = ?').bind(id).run();
        return jsonResponse({ ok: true });
      }

      // 7b. Real Friends System (8-digit Friend Codes + Mutual Friendships + Live Snapshots, zero rooms!)
      if (path === '/api/v1/friends/state' && request.method === 'GET') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);

        const legacyRoom = url.searchParams.get('legacyRoom') || '';
        const myProfile = await ensureFriendProfile(
          env,
          caller.normalizedUsername,
          caller.displayUsername,
          caller.profileId,
          legacyRoom
        );
        const effectiveLegacy = legacyRoom || myProfile.legacy_room_code;
        if (effectiveLegacy) {
          await autoLinkLegacyRoomFriends(env, caller.normalizedUsername, effectiveLegacy);
        }

        const { results: links } = await env.DB.prepare(
          `SELECT CASE WHEN user_a = ? THEN user_b ELSE user_a END AS friend_norm, created_at
           FROM friendships
           WHERE user_a = ? OR user_b = ?`
        )
          .bind(caller.normalizedUsername, caller.normalizedUsername, caller.normalizedUsername)
          .all<{ friend_norm: string; created_at: number }>();

        const friends: Array<{
          normalizedUsername: string;
          username: string;
          profileId: string;
          friendCode: string;
          pogoFriendCode: string;
          lastOnlineAt: number;
          snapshotUpdatedAt: number;
          snapshot: unknown | null;
          addedAt: number;
        }> = [];

        for (const link of links ?? []) {
          const row = await env.DB.prepare(
            `SELECT normalized_username, display_username, profile_id, friend_code, pogo_friend_code,
                    snapshot_json, snapshot_updated_at, last_online_at
             FROM user_friend_profiles WHERE normalized_username = ?`
          )
            .bind(link.friend_norm)
            .first<{
              normalized_username: string;
              display_username: string;
              profile_id: string;
              friend_code: string;
              pogo_friend_code: string;
              snapshot_json: string | null;
              snapshot_updated_at: number;
              last_online_at: number;
            }>();
          if (!row) continue;
          let parsedSnap: unknown = null;
          if (row.snapshot_json) {
            try {
              parsedSnap = JSON.parse(row.snapshot_json);
            } catch {
              parsedSnap = null;
            }
          }
          friends.push({
            normalizedUsername: row.normalized_username,
            username: row.display_username,
            profileId: row.profile_id,
            friendCode: row.friend_code,
            pogoFriendCode: row.pogo_friend_code,
            lastOnlineAt: row.last_online_at,
            snapshotUpdatedAt: row.snapshot_updated_at,
            snapshot: parsedSnap,
            addedAt: link.created_at,
          });
        }

        return jsonResponse(
          {
            ok: true,
            myFriendCode: myProfile.friend_code,
            friends,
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
        const now = Date.now();
        await env.DB.prepare(
          `UPDATE user_friend_profiles
           SET display_username = ?,
               pogo_friend_code = ?,
               snapshot_json = ?,
               snapshot_updated_at = ?,
               last_online_at = ?
           WHERE normalized_username = ?`
        )
          .bind(
            (body.snapshot.profile?.username?.trim() || caller.displayUsername).slice(0, 32),
            pogoCodeDigits,
            snapStr,
            Number(body.snapshot.updatedAt) || now,
            now,
            caller.normalizedUsername
          )
          .run();

        if (body.legacyRoom || myProfile.legacy_room_code) {
          await autoLinkLegacyRoomFriends(
            env,
            caller.normalizedUsername,
            body.legacyRoom || myProfile.legacy_room_code
          );
        }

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

      const friendDelMatch = path.match(/^\/api\/v1\/friends\/([^/]+)$/);
      if (friendDelMatch && request.method === 'DELETE') {
        const caller = await resolveFriendCaller(request, env);
        if (!caller) return jsonResponse({ error: 'unauthorized' }, 401);
        const targetNorm = normalizeUsername(decodeURIComponent(friendDelMatch[1]));
        if (targetNorm.length < 2) return jsonResponse({ error: 'invalid_target' }, 400);
        const [a, b] = canonicalFriendPair(caller.normalizedUsername, targetNorm);
        await env.DB.prepare('DELETE FROM friendships WHERE user_a = ? AND user_b = ?')
          .bind(a, b)
          .run();
        return jsonResponse({ ok: true });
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
              'SELECT normalized_username, display_username, friend_code, last_online_at, snapshot_updated_at FROM user_friend_profiles ORDER BY last_online_at DESC LIMIT 200'
            ).all<{
              normalized_username: string;
              display_username: string;
              friend_code: string;
              last_online_at: number;
              snapshot_updated_at: number;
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
            { friend_code: string; last_online_at: number; snapshot_updated_at: number }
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
                  };
                }),
              },
              bugs,
            },
            200,
            { 'Cache-Control': 'no-store' }
          );
        }

        if (path === '/api/v1/dev/catalog/sync' && request.method === 'POST') {
          const summary = await syncLiveCatalogFromUpstream(env);
          return jsonResponse(summary);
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
