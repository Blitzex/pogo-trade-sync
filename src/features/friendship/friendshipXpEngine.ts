import type {
  FriendshipLevel,
  FriendshipTargetTier,
  FriendshipTrackerEntry,
} from '../../types/appTypes';

/** Minimum time without friendship progress before confirming an inactivity alert (1 week) */
export const STAGNANT_FRIENDSHIP_MS = 7 * 86_400_000;

export interface FriendshipTierInfo {
  id: FriendshipTargetTier;
  labelEs: string;
  labelEn: string;
  labelJa: string;
  shortEs: string;
  shortEn: string;
  shortJa: string;
  baseXp: number;
  luckyEggXp: number;
  totalPointsToReach: number;
  unlocksRemoteTrade?: boolean;
}

export const FRIENDSHIP_TIERS: Record<FriendshipTargetTier, FriendshipTierInfo> = {
  good: {
    id: 'good',
    labelEs: 'Buena Amistad',
    labelEn: 'Good Friend',
    labelJa: '友達',
    shortEs: 'Buena',
    shortEn: 'Good',
    shortJa: '友達',
    baseXp: 3_000,
    luckyEggXp: 6_000,
    totalPointsToReach: 1,
  },
  great: {
    id: 'great',
    labelEs: 'Gran Amistad',
    labelEn: 'Great Friend',
    labelJa: '仲良し',
    shortEs: 'Gran',
    shortEn: 'Great',
    shortJa: '仲良し',
    baseXp: 10_000,
    luckyEggXp: 20_000,
    totalPointsToReach: 7,
  },
  ultra: {
    id: 'ultra',
    labelEs: 'Ultraamistad',
    labelEn: 'Ultra Friend',
    labelJa: '親友',
    shortEs: 'Ultra',
    shortEn: 'Ultra',
    shortJa: '親友',
    baseXp: 50_000,
    luckyEggXp: 100_000,
    totalPointsToReach: 30,
  },
  best: {
    id: 'best',
    labelEs: 'Amistad sin Igual',
    labelEn: 'Best Friend',
    labelJa: '大親友',
    shortEs: 'Sin Igual',
    shortEn: 'Best',
    shortJa: '大親友',
    baseXp: 100_000,
    luckyEggXp: 200_000,
    totalPointsToReach: 90,
  },
  forever: {
    id: 'forever',
    labelEs: 'Amistad Inquebrantable',
    labelEn: 'Forever Friend',
    labelJa: '永遠のフレンド',
    shortEs: 'Inquebrantable',
    shortEn: 'Forever',
    shortJa: '永遠',
    baseXp: 150_000,
    luckyEggXp: 300_000,
    totalPointsToReach: 90,
  },
  forever_repeat: {
    id: 'forever_repeat',
    labelEs: 'Inquebrantable (Bonus 90 pts)',
    labelEn: 'Forever (90-pt Bonus)',
    labelJa: '永遠のフレンド（90ptボーナス）',
    shortEs: 'Inqueb. +',
    shortEn: 'Forever +',
    shortJa: '永遠+',
    baseXp: 150_000,
    luckyEggXp: 300_000,
    totalPointsToReach: 90,
    unlocksRemoteTrade: true,
  },
};

export const FRIENDSHIP_TIER_ORDER: FriendshipTargetTier[] = [
  'good',
  'great',
  'ultra',
  'best',
  'forever',
  'forever_repeat',
];

/** Display order from highest friendship level (Level 5 bar + Remote) down to Good Friend */
export const FRIENDSHIP_TIER_DISPLAY_ORDER: FriendshipTargetTier[] = [
  'forever_repeat',
  'forever',
  'best',
  'ultra',
  'great',
  'good',
];

export interface FriendshipTierGroup {
  tier: FriendshipTargetTier;
  entries: FriendshipTrackerEntry[];
  readyCount: number;
  luckyCount: number;
  remoteAvailableCount: number;
}

/**
 * Remote Trade is ONLY unlocked once Level 5 (Amistad Inquebrantable) has been reached
 * for the first time (hearts turn into the 90-point repeat bar: `forever_repeat`).
 * Within `forever_repeat`, users can toggle it off once spent for the current iteration
 * and back on if still unused (defaults to true).
 */
export function isRemoteTradeAvailable(entry: FriendshipTrackerEntry): boolean {
  if (entry.targetTier !== 'forever_repeat') return false;
  return entry.remoteTradeAvailable !== false;
}

export function groupFriendshipsByTier(
  entries: readonly FriendshipTrackerEntry[]
): FriendshipTierGroup[] {
  const groups: FriendshipTierGroup[] = [];
  const activeEntries = entries.filter((e) => !e.friendshipLevelPending);
  for (const tier of FRIENDSHIP_TIER_DISPLAY_ORDER) {
    const tierEntries = activeEntries
      .filter((e) => e.targetTier === tier)
      .sort((a, b) => {
        if (a.pointsRemaining !== b.pointsRemaining) return a.pointsRemaining - b.pointsRemaining;
        if (a.isLuckyFriend !== b.isLuckyFriend) return a.isLuckyFriend ? -1 : 1;
        return b.updatedAt - a.updatedAt;
      });
    if (tierEntries.length === 0) continue;
    groups.push({
      tier,
      entries: tierEntries,
      readyCount: tierEntries.filter((e) => e.pointsRemaining <= 1).length,
      luckyCount: tierEntries.filter((e) => e.isLuckyFriend).length,
      remoteAvailableCount: tierEntries.filter((e) => isRemoteTradeAvailable(e)).length,
    });
  }
  return groups;
}

export interface ParsedFriendshipScan {
  trainerName: string;
  targetTier: FriendshipTargetTier;
  pointsRemaining: number;
  isLuckyFriend: boolean;
}

export interface LuckyEggSummary {
  readyNow: FriendshipTrackerEntry[];
  soon: FriendshipTrackerEntry[];
  later: FriendshipTrackerEntry[];
  readyCount: number;
  readyBaseXp: number;
  readyLuckyEggXp: number;
  soonCount: number;
  soonBaseXp: number;
  soonLuckyEggXp: number;
  totalCount: number;
  totalBaseXp: number;
  totalLuckyEggXp: number;
}

export function normalizeFriendHandle(name: string): string {
  return name.trim().toLowerCase().replace(/\s+/g, '');
}

/** Canonical OCR-tolerant skeleton (`O/0`, `I/l/1/j`, `S/5`, `B/8`, `vw/w`) to match minor postcard vs heart typos. */
function ocrSkeleton(handle: string): string {
  return normalizeFriendHandle(handle)
    .replace(/vw/g, 'w')
    .replace(/0/g, 'o')
    .replace(/[1lj]/g, 'i')
    .replace(/5/g, 's')
    .replace(/8/g, 'b');
}

function differsOnlyByTrailingDigits(a: string, b: string): boolean {
  const ma = normalizeFriendHandle(a).match(/^([a-z]+)(\d+)$/);
  const mb = normalizeFriendHandle(b).match(/^([a-z]+)(\d+)$/);
  return Boolean(ma && mb && ma[1] === mb[1] && ma[2] !== mb[2]);
}

function isWithinEditDistanceOne(a: string, b: string): boolean {
  if (a === b) return true;
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  let j = 0;
  let edits = 0;
  while (i < a.length && j < b.length) {
    if (a[i] === b[j]) {
      i++;
      j++;
    } else {
      edits++;
      if (edits > 1) return false;
      if (a.length > b.length) i++;
      else if (b.length > a.length) j++;
      else {
        i++;
        j++;
      }
    }
  }
  return edits + (a.length - i) + (b.length - j) <= 1;
}

export function areOcrLookalikeHandles(
  a: string,
  b: string,
  options?: { allowTruncatedPrefix?: boolean }
): boolean {
  const na = normalizeFriendHandle(a);
  const nb = normalizeFriendHandle(b);
  if (!na || !nb) return false;
  if (na === nb) return true;
  if (differsOnlyByTrailingDigits(na, nb)) return false;

  const sa = ocrSkeleton(na);
  const sb = ocrSkeleton(nb);
  if (sa === sb) return true;

  if (Math.min(na.length, nb.length) >= 6 && isWithinEditDistanceOne(sa, sb)) {
    return true;
  }

  // Handle long nicknames truncated by ML Kit on postcards (e.g. 9-char prefix of a 15-char handle)
  if (options?.allowTruncatedPrefix) {
    const [shorter, longer] = sa.length <= sb.length ? [sa, sb] : [sb, sa];
    if (shorter.length >= 7 && longer.length >= shorter.length + 2) {
      const prefix = longer.slice(0, shorter.length);
      const prefixPlus = longer.slice(0, shorter.length + 1);
      if (isWithinEditDistanceOne(shorter, prefix) || isWithinEditDistanceOne(shorter, prefixPlus)) {
        return true;
      }
    }
  }
  return false;
}

/**
 * Finds an existing tracked friendship entry by exact normalized handle first,
 * then by OCR-lookalike skeleton (`CaricasO0` ↔ `Caricas00`, `I/l/1/j`, `W/VW`),
 * then by edit distance ≤ 1 for handles ≥ 6 chars (never merging handles that only differ by trailing digits).
 */
export function findMatchingFriendshipEntry(
  existing: readonly FriendshipTrackerEntry[],
  trainerName: string
): FriendshipTrackerEntry | undefined {
  const id = normalizeFriendHandle(trainerName);
  if (!id) return undefined;
  const exact = existing.find((e) => e.id === id);
  if (exact) return exact;
  const skel = ocrSkeleton(trainerName);
  const skelHit = existing.find(
    (e) => !differsOnlyByTrailingDigits(e.trainerName, trainerName) && ocrSkeleton(e.trainerName) === skel
  );
  if (skelHit) return skelHit;
  if (id.length >= 6) {
    return existing.find(
      (e) =>
        e.id.length >= 6 &&
        !differsOnlyByTrailingDigits(e.trainerName, trainerName) &&
        isWithinEditDistanceOne(ocrSkeleton(e.trainerName), skel)
    );
  }
  return undefined;
}

export interface OcrDuplicateMergeResult {
  entries: FriendshipTrackerEntry[];
  mergedCount: number;
  mergedPairs: Array<{ absorbed: string; kept: string }>;
}

function mergeLocations(a?: string[], b?: string[]): string[] | undefined {
  const out: string[] = [];
  for (const raw of [...(a ?? []), ...(b ?? [])]) {
    const clean = raw.trim();
    if (clean && !out.some((x) => x.toLowerCase() === clean.toLowerCase())) {
      out.push(clean);
    }
  }
  return out.length > 0 ? out.slice(-5) : undefined;
}

/**
 * Safely reconciles OCR-split duplicate friendship entries:
 * 1) Merges `friendshipLevelPending` (postcard-only) entries into their matching heart-scanned friend
 *    using OCR lookalikes (`O↔0`, `l↔1`, `i↔j`, `W↔VW`, 1-char edit, or ≥7-char truncated prefix).
 * 2) Merges two heart-scanned entries ONLY when they are OCR lookalikes AND share the exact same
 *    `targetTier` AND differ by at most 1 friendship point (so distinct accounts like 46pt vs 60pt
 *    or trailing-number variants like `*17` vs `*18` are NEVER merged).
 */
export function mergeOcrDuplicateFriendships(
  entries: readonly FriendshipTrackerEntry[]
): OcrDuplicateMergeResult {
  const mergedPairs: Array<{ absorbed: string; kept: string }> = [];
  const hearts = entries.filter((e) => !e.friendshipLevelPending).map((e) => ({ ...e }));
  const pendings = entries.filter((e) => Boolean(e.friendshipLevelPending)).map((e) => ({ ...e }));

  // Phase 1: Merge pending postcard-only entries into their matching heart-scanned friend
  const remainingPending: FriendshipTrackerEntry[] = [];
  for (const p of pendings) {
    const match = hearts.find((h) =>
      areOcrLookalikeHandles(p.trainerName, h.trainerName, { allowTruncatedPrefix: true })
    );
    if (!match) {
      remainingPending.push(p);
      continue;
    }
    match.vivillonPatternId = match.vivillonPatternId ?? p.vivillonPatternId;
    match.vivillonLocations = mergeLocations(match.vivillonLocations, p.vivillonLocations);
    match.linkedAccountUsername = match.linkedAccountUsername ?? p.linkedAccountUsername;
    match.updatedAt = Math.max(match.updatedAt, p.updatedAt);
    mergedPairs.push({ absorbed: p.trainerName, kept: match.trainerName });
  }

  // Phase 2: Merge heart-scanned OCR duplicates strictly when tier matches and points diff <= 1
  const absorbedHeartIdx = new Set<number>();
  for (let i = 0; i < hearts.length; i++) {
    if (absorbedHeartIdx.has(i)) continue;
    const a = hearts[i];
    for (let j = i + 1; j < hearts.length; j++) {
      if (absorbedHeartIdx.has(j)) continue;
      const b = hearts[j];
      if (a.targetTier !== b.targetTier) continue;
      if (Math.abs(a.pointsRemaining - b.pointsRemaining) > 1) continue;
      if (!areOcrLookalikeHandles(a.trainerName, b.trainerName, { allowTruncatedPrefix: false })) {
        continue;
      }
      // Prefer keeping the entry that has Vivillon data or newer timestamp
      const keepA =
        Boolean(a.vivillonPatternId) !== Boolean(b.vivillonPatternId)
          ? Boolean(a.vivillonPatternId)
          : a.updatedAt >= b.updatedAt;
      const keeper = keepA ? a : b;
      const donor = keepA ? b : a;
      keeper.vivillonPatternId = keeper.vivillonPatternId ?? donor.vivillonPatternId;
      keeper.vivillonLocations = mergeLocations(keeper.vivillonLocations, donor.vivillonLocations);
      keeper.linkedAccountUsername = keeper.linkedAccountUsername ?? donor.linkedAccountUsername;
      keeper.isLuckyFriend = keeper.isLuckyFriend || donor.isLuckyFriend;
      keeper.updatedAt = Math.max(keeper.updatedAt, donor.updatedAt);
      absorbedHeartIdx.add(keepA ? j : i);
      mergedPairs.push({ absorbed: donor.trainerName, kept: keeper.trainerName });
      if (!keepA) break;
    }
  }

  const finalHearts = hearts.filter((_, idx) => !absorbedHeartIdx.has(idx));
  return {
    entries: [...finalHearts, ...remainingPending],
    mergedCount: mergedPairs.length,
    mergedPairs,
  };
}

function stripDiacritics(s: string): string {
  return s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase();
}

function detectTierFromFragment(fragment: string): FriendshipTargetTier | null {
  const norm = stripDiacritics(fragment);
  if (norm.includes('inquebrantable') || norm.includes('forever')) return 'forever';
  if (norm.includes('sin igual') || norm.includes('mejores amigos') || norm.includes('best friend')) {
    return 'best';
  }
  if (norm.includes('ultra')) return 'ultra';
  if (norm.includes('gran amistad') || norm.includes('great friend')) return 'great';
  if (norm.includes('buena amistad') || norm.includes('good friend')) return 'good';
  return null;
}

const IGNORED_NAME_PATTERNS: RegExp[] = [
  /^\d{1,2}[:.]\d{2}/, // clock 17:12
  /^\d{1,3}%?$/, // battery 98
  /^[?×xX•·]+$/,
  /^(buena|gran)\s+amistad$/i,
  /^ultra\s*amistad$/i,
  /^amistad\s+(sin\s+igual|inquebrantable|con\s+suerte)$/i,
  /^(good|great|ultra|best|forever|lucky)\s+friends?$/i,
  /^bonus$/i,
  /^intercambio/i,
  /^combate/i,
  /^descuento/i,
  /^solo\s+uno/i,
  /^se\s+desbloquea/i,
  /^consigue/i,
  /^jugad/i,
  /^play\s+together/i,
  /^tu\s+pr[oó]ximo/i,
  /^your\s+next/i,
  /^(amistad|igual|buena|gran|ultra|ultraamistad|inquebrantable|suerte|puntos?|alcanzar|adicionales|remoto|abrir|open|balls?|ataque|polvos|estelares|friends?|forever|best|great|good|lucky|remote|trade)$/i,
];

function extractTrainerNameFromLines(lines: string[]): string {
  // Anchor on the first tier ribbon, lucky banner, OR points sentence (in case light-gray ribbon was missed)
  const anchorIdx = lines.findIndex((line) => {
    const n = stripDiacritics(line);
    return (
      n.includes('amistad con suerte') ||
      n.includes('lucky friend') ||
      n.includes('consigue ') ||
      n.includes('jugad juntos') ||
      n.includes('play together') ||
      detectTierFromFragment(line) !== null
    );
  });

  const isValidHandle = (raw: string): boolean => {
    const trimmed = raw.trim();
    if (
      trimmed.endsWith('!') ||
      trimmed.endsWith('?') ||
      trimmed.endsWith('.') ||
      trimmed.startsWith('¡') ||
      trimmed.startsWith('¿')
    ) {
      return false;
    }
    if (trimmed.length < 3 || trimmed.length > 24) return false;
    if (trimmed.includes(' ')) return false;
    if (!/^[A-Za-z0-9_]+$/.test(trimmed)) return false;
    if (!/[A-Za-z]/.test(trimmed)) return false;
    for (const rx of IGNORED_NAME_PATTERNS) {
      if (rx.test(trimmed)) return false;
    }
    return true;
  };

  if (anchorIdx > 0) {
    for (let i = anchorIdx - 1; i >= Math.max(0, anchorIdx - 4); i--) {
      const candidate = lines[i].trim();
      if (isValidHandle(candidate)) return candidate;
    }
  }

  for (const line of lines) {
    const n = stripDiacritics(line);
    if (n === 'bonus' || n.startsWith('intercambio') || n.startsWith('combate')) break;
    const candidate = line.trim();
    if (isValidHandle(candidate)) return candidate;
  }

  return '';
}

/**
 * Parses raw OCR text (from Android ML Kit or pasted iOS Live Text) from a Pokémon GO
 * Friendship level popup screen (Good / Great / Ultra / Best / Forever / Forever 90-pt bonus).
 * Calibrated directly on real 2026 Spanish & English Pokémon GO screens.
 */
export function parseFriendshipOcrText(rawText: string): ParsedFriendshipScan | null {
  if (!rawText || rawText.trim().length < 8) return null;

  const lines = rawText
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter(Boolean);
  const full = lines.join(' ');
  const normFull = stripDiacritics(full).replace(
    /\b(consigue|ganar|juega|for|earn)\s+([0-9il|o]{1,2})\s+(punt|dias?|day|more|friend)/gi,
    (_m, lead: string, digits: string, tail: string) =>
      `${lead} ${digits.replace(/[il|]/gi, '1').replace(/o/gi, '0')} ${tail}`
  );

  const isLuckyFriend =
    /amistad\s+con\s+suerte|proximo\s+intercambio.*suerte|lucky\s+friend|next\s+trade.*lucky/i.test(
      normFull
    );

  let targetTier: FriendshipTargetTier | null = null;
  let pointsRemaining: number | null = null;

  // Pattern A: Already 5 hearts (Amistad Inquebrantable) cycling 90-point bar for +150k XP + Remote Trade
  const repeatEs = normFull.match(
    /(?:jugad\s+juntos\s+para\s+ganar|para\s+ganar|ganar)\s+(\d{1,2})\s+punt[oa0]s?\s*(?:de\s*)?am[i1l]stad(?:\s+mas)?(?:\s+y\s+obtener\s+bonus)?/
  );
  const repeatEn = normFull.match(
    /(?:play\s+together\s+to\s+earn|earn)\s+(\d{1,2})\s+more\s+friendship\s+points?(?:\s+(?:for|to\s+(?:earn|get))\s+additional\s+bonus)?/
  );
  if (repeatEs || repeatEn) {
    targetTier = 'forever_repeat';
    pointsRemaining = Number((repeatEs ?? repeatEn)![1]);
  }

  // Pattern B: Standard level-up sentence (ES: "Consigue X puntos de amistad más... para alcanzar una <Tier>!")
  if (pointsRemaining == null) {
    const levelEs = normFull.match(
      /(?:consigue|juega|conseguir)\s+(\d{1,2})\s+(?:punt[oa0]s?\s*(?:de\s*)?am[i1l]stad|dias?)(?:\s+mas)?[\s\S]{0,120}?alcanzar\s*(?:una?\s*)?([^!.]{3,45})/
    );
    const levelEn = normFull.match(
      /play\s+together\s+for\s+(\d{1,2})\s+more\s+(?:days?|friendship\s+points?)[\s\S]{0,120}?(?:become|reach)\s+([^!.]{3,45})/
    );
    const m = levelEs ?? levelEn;
    if (m) {
      pointsRemaining = Number(m[1]);
      targetTier = detectTierFromFragment(m[2]);
    }
  }

  // Fallback: number + "puntos de amistad" anywhere + ribbon tier detection
  if (pointsRemaining == null) {
    const looseNum = normFull.match(
      /(?:(?:consigue|ganar|juega|for|earn)\s+)?(\d{1,2})\s+(?:punt[oa0]s?\s*(?:de\s*)?(?:am[i1l]stad)?|friendship\s+points?|dias?\s+mas|more\s+days?)/
    );
    if (looseNum) {
      pointsRemaining = Number(looseNum[1]);
    }
  }

  if (
    targetTier == null &&
    (normFull.includes('jugad juntos') ||
      normFull.includes('bonus adicionales') ||
      normFull.includes('additional bonus'))
  ) {
    targetTier = 'forever_repeat';
  }

  if (targetTier == null) {
    targetTier = detectTierFromFragment(normFull);
  }

  if (targetTier == null) {
    for (const line of lines) {
      const detected = detectTierFromFragment(line);
      if (detected) {
        targetTier = detected;
        break;
      }
    }
  }

  // BONUS & points-range cross-validation (guards against faint ribbons or wrapped lines)
  const hasRemoteTradeBonus =
    normFull.includes('intercambio remoto') || normFull.includes('remote trade');
  if (hasRemoteTradeBonus && targetTier !== 'forever' && targetTier !== 'forever_repeat') {
    targetTier =
      normFull.includes('jugad juntos') ||
      normFull.includes('bonus adicionales') ||
      normFull.includes('additional bonus') ||
      normFull.includes('para ganar')
        ? 'forever_repeat'
        : 'forever';
  }
  if (targetTier == null) {
    if (/\+\s*4\s*balls?/i.test(normFull)) targetTier = 'best';
    else if (/\+\s*2\s*balls?/i.test(normFull)) targetTier = 'ultra';
    else if (/\+\s*1\s*ball\b/i.test(normFull)) targetTier = 'great';
    else if (
      normFull.includes('excepto los singulares') ||
      normFull.includes('except mythical')
    ) {
      targetTier = 'good';
    }
  }

  if (targetTier == null || pointsRemaining == null || !Number.isFinite(pointsRemaining)) {
    return null;
  }

  const clampedPoints = Math.max(1, Math.min(90, Math.round(pointsRemaining)));
  // Impossible points-vs-tier sanity repair using visible BONUS clues
  if (targetTier === 'good' && clampedPoints > 1) {
    if (hasRemoteTradeBonus) targetTier = 'forever';
    else if (/\+\s*4\s*balls?/i.test(normFull) || clampedPoints > 30) targetTier = 'best';
    else if (/\+\s*2\s*balls?/i.test(normFull) || clampedPoints > 7) targetTier = 'ultra';
    else targetTier = 'great';
  } else if (targetTier === 'great' && clampedPoints > 7) {
    if (hasRemoteTradeBonus) targetTier = 'forever';
    else if (/\+\s*4\s*balls?/i.test(normFull) || clampedPoints > 30) targetTier = 'best';
    else targetTier = 'ultra';
  } else if (targetTier === 'ultra' && clampedPoints > 30) {
    targetTier = hasRemoteTradeBonus ? 'forever' : 'best';
  }

  const trainerName = extractTrainerNameFromLines(lines);

  return {
    trainerName,
    targetTier,
    pointsRemaining: clampedPoints,
    isLuckyFriend,
  };
}

export function getTierXp(tier: FriendshipTargetTier): { base: number; luckyEgg: number } {
  const info = FRIENDSHIP_TIERS[tier] ?? FRIENDSHIP_TIERS.good;
  return { base: info.baseXp, luckyEgg: info.luckyEggXp };
}

export function computeLuckyEggSummary(
  entries: readonly FriendshipTrackerEntry[]
): LuckyEggSummary {
  const sorted = entries
    .filter((e) => !e.friendshipLevelPending)
    .sort((a, b) => {
    if (a.pointsRemaining !== b.pointsRemaining) return a.pointsRemaining - b.pointsRemaining;
    const xpDiff = getTierXp(b.targetTier).base - getTierXp(a.targetTier).base;
    if (xpDiff !== 0) return xpDiff;
    return b.updatedAt - a.updatedAt;
  });

  const readyNow: FriendshipTrackerEntry[] = [];
  const soon: FriendshipTrackerEntry[] = [];
  const later: FriendshipTrackerEntry[] = [];

  let readyBaseXp = 0;
  let soonBaseXp = 0;
  let totalBaseXp = 0;

  for (const e of sorted) {
    const xp = getTierXp(e.targetTier).base;
    totalBaseXp += xp;
    if (e.pointsRemaining <= 1) {
      readyNow.push(e);
      readyBaseXp += xp;
    } else if (e.pointsRemaining <= 5) {
      soon.push(e);
      soonBaseXp += xp;
    } else {
      later.push(e);
    }
  }

  return {
    readyNow,
    soon,
    later,
    readyCount: readyNow.length,
    readyBaseXp,
    readyLuckyEggXp: readyBaseXp * 2,
    soonCount: soon.length,
    soonBaseXp,
    soonLuckyEggXp: soonBaseXp * 2,
    totalCount: sorted.length,
    totalBaseXp,
    totalLuckyEggXp: totalBaseXp * 2,
  };
}

export interface UpsertFriendshipResult {
  entries: FriendshipTrackerEntry[];
  entry: FriendshipTrackerEntry;
  /** Days without progress confirmed by this update (>= 7 triggers alert, 0 otherwise) */
  stagnantDays: number;
}

/**
 * Maps a tracked friendship entry (whose `targetTier` is the NEXT level being worked toward)
 * to the CURRENT achieved 5-tier FriendshipLevel used in Trades / Stardust calculations.
 * Note: `forever` (working toward Level 5) is currently 4★ (`best`); only `forever_repeat`
 * (Level 5 already reached, hearts changed to bar) is 5★ (`forever`).
 */
export function targetTierToCurrentFriendshipLevel(
  targetTier: FriendshipTargetTier
): FriendshipLevel {
  switch (targetTier) {
    case 'forever_repeat':
      return 'forever';
    case 'forever':
      return 'best';
    case 'best':
      return 'ultra';
    case 'ultra':
      return 'great';
    case 'great':
    case 'good':
    default:
      return 'good';
  }
}

export function resolveKnownFriendshipForFriend(
  entries: readonly FriendshipTrackerEntry[],
  friendUsername: string,
  friendNormalizedUsername?: string
): { level: FriendshipLevel; entry: FriendshipTrackerEntry } | null {
  if (!entries || entries.length === 0) return null;
  const normUser = (friendNormalizedUsername || normalizeFriendHandle(friendUsername)).toLowerCase();
  const normHandle = normalizeFriendHandle(friendUsername);
  const found = entries.find((e) => {
    if (e.friendshipLevelPending) return false;
    if (e.linkedAccountUsername && e.linkedAccountUsername.toLowerCase() === normUser) {
      return true;
    }
    const entryNorm = normalizeFriendHandle(e.trainerName);
    return entryNorm === normHandle || entryNorm === normUser;
  });
  if (!found) return null;
  return {
    level: targetTierToCurrentFriendshipLevel(found.targetTier),
    entry: found,
  };
}

export function formatInactivityDuration(
  sinceMs: number,
  nowMs = Date.now(),
  langOrIsEn: 'es' | 'en' | 'ja' | boolean = false
): string {
  const lang = typeof langOrIsEn === 'boolean' ? (langOrIsEn ? 'en' : 'es') : langOrIsEn;
  const days = Math.max(7, Math.floor((nowMs - sinceMs) / 86_400_000));
  if (days >= 60) {
    const months = Math.floor(days / 30);
    if (lang === 'ja') return `${months}ヶ月`;
    return lang === 'en' ? `${months} months` : `${months} meses`;
  }
  if (days >= 14) {
    const weeks = Math.floor(days / 7);
    if (lang === 'ja') return `${weeks}週間`;
    return lang === 'en' ? `${weeks} weeks` : `${weeks} semanas`;
  }
  if (lang === 'ja') return `${days}日`;
  return lang === 'en' ? `${days} days` : `${days} días`;
}

export function upsertFriendshipEntryWithStatus(
  existing: readonly FriendshipTrackerEntry[],
  incoming: Omit<FriendshipTrackerEntry, 'id'> & { id?: string }
): UpsertFriendshipResult {
  const cleanName = incoming.trainerName.trim();
  const nowMs = incoming.updatedAt || Date.now();
  const clampedPoints = Math.max(1, Math.min(90, Math.round(incoming.pointsRemaining)));
  if (!cleanName) {
    const fallback: FriendshipTrackerEntry = {
      id: '',
      trainerName: '',
      targetTier: incoming.targetTier,
      pointsRemaining: clampedPoints,
      isLuckyFriend: Boolean(incoming.isLuckyFriend),
      updatedAt: nowMs,
      source: incoming.source,
    };
    return { entries: [...existing], entry: fallback, stagnantDays: 0 };
  }
  const matchedPrev = incoming.id
    ? existing.find((e) => e.id === incoming.id) ?? findMatchingFriendshipEntry(existing, cleanName)
    : findMatchingFriendshipEntry(existing, cleanName);
  const prev = matchedPrev;
  // Heart scans have crisp dark typography, so keep the heart scan's clean handle as canonical ID
  const id = incoming.id || normalizeFriendHandle(cleanName);

  let lastProgressChangedAt = prev?.lastProgressChangedAt ?? prev?.updatedAt ?? nowMs;
  let stagnantConfirmedSince: number | undefined = prev?.stagnantConfirmedSince;
  let stagnantDays = 0;

  if (prev && !prev.friendshipLevelPending) {
    const sameTier = prev.targetTier === incoming.targetTier;
    const samePoints = prev.pointsRemaining === clampedPoints;
    if (sameTier && samePoints) {
      const elapsedMs = Math.max(0, nowMs - lastProgressChangedAt);
      if (elapsedMs >= STAGNANT_FRIENDSHIP_MS) {
        stagnantConfirmedSince = lastProgressChangedAt;
        stagnantDays = Math.floor(elapsedMs / 86_400_000);
      }
    } else {
      // Progress detected (tier changed or points moved): reset inactivity tracker
      lastProgressChangedAt = nowMs;
      stagnantConfirmedSince = undefined;
    }
  } else {
    lastProgressChangedAt = incoming.lastProgressChangedAt ?? nowMs;
    stagnantConfirmedSince = incoming.stagnantConfirmedSince;
  }

  const nextRemoteAvailable =
    incoming.targetTier === 'forever_repeat'
      ? incoming.remoteTradeAvailable !== undefined
        ? incoming.remoteTradeAvailable
        : prev?.targetTier === 'forever_repeat'
          ? prev.remoteTradeAvailable !== false
          : true
      : undefined;

  const nextEntry: FriendshipTrackerEntry = {
    id,
    trainerName: cleanName,
    targetTier: incoming.targetTier,
    pointsRemaining: clampedPoints,
    isLuckyFriend: Boolean(incoming.isLuckyFriend),
    updatedAt: nowMs,
    source: incoming.source,
    vivillonPatternId: incoming.vivillonPatternId ?? prev?.vivillonPatternId,
    vivillonLocations: incoming.vivillonLocations ?? prev?.vivillonLocations,
    linkedAccountUsername: incoming.linkedAccountUsername ?? prev?.linkedAccountUsername,
    lastSyncedBy: incoming.lastSyncedBy ?? prev?.lastSyncedBy,
    remoteTradeAvailable: nextRemoteAvailable,
    lastProgressChangedAt,
    stagnantConfirmedSince,
  };
  const filtered = existing.filter((e) => e.id !== id && (!prev || e.id !== prev.id));
  return {
    entries: [nextEntry, ...filtered],
    entry: nextEntry,
    stagnantDays,
  };
}

export function upsertFriendshipEntry(
  existing: readonly FriendshipTrackerEntry[],
  incoming: Omit<FriendshipTrackerEntry, 'id'> & { id?: string }
): FriendshipTrackerEntry[] {
  return upsertFriendshipEntryWithStatus(existing, incoming).entries;
}

/**
 * Attaches a Vivillon pattern (and optional postcard location) learned from a gift postcard
 * to a trainer's internal XP entry.
 * If the trainer is not yet tracked, creates a placeholder entry so their Vivillon pattern is remembered.
 */
export function attachPostcardVivillonToFriend(
  existing: readonly FriendshipTrackerEntry[],
  senderName: string,
  patternId: string,
  nowMs = Date.now(),
  locationText?: string
): FriendshipTrackerEntry[] {
  const clean = senderName.replace(/^[^A-Za-z0-9_.-]+|[^A-Za-z0-9_.-]+$/g, '').trim();
  if (!clean || !patternId) return [...existing];
  const cleanLoc = (locationText || '').replace(/\s+/g, ' ').trim();
  const mergeLocations = (prevLocs?: string[]): string[] | undefined => {
    if (!cleanLoc) return prevLocs;
    const normNew = normalizeLocToken(cleanLoc);
    const filtered = (prevLocs ?? []).filter((l) => normalizeLocToken(l) !== normNew);
    return [cleanLoc, ...filtered].slice(0, 6);
  };
  const prev = findMatchingFriendshipEntry(existing, clean);
  if (prev) {
    return existing.map((e) =>
      e.id === prev.id
        ? {
            ...e,
            vivillonPatternId: patternId,
            vivillonLocations: mergeLocations(e.vivillonLocations),
          }
        : e
    );
  }
  const id = normalizeFriendHandle(clean);
  return [
    {
      id,
      trainerName: clean,
      targetTier: 'good',
      pointsRemaining: 0,
      isLuckyFriend: false,
      updatedAt: nowMs,
      source: 'ocr_screenshot',
      vivillonPatternId: patternId,
      ...(cleanLoc ? { vivillonLocations: [cleanLoc] } : {}),
      friendshipLevelPending: true,
    },
    ...existing,
  ];
}

function normalizeLocToken(raw: string): string {
  return raw
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9,\s-]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

export interface ParsedVivillonDispute {
  locationKey: string;
  currentPatternId: string;
  proposedPatternId: string;
  reporterUsername?: string;
}

/**
 * Extracts structured fields from an automated `vivillon_dispute` feedback report.
 */
export function parseVivillonDisputeMessage(message: string): ParsedVivillonDispute | null {
  const m = message.match(
    /Disputa Vivillon para "([^"]+)":\s*guardado por defecto\s*=\s*([a-z0-9_-]+)[^·]*·\s*propuesto por @([^\s=]+)\s*=\s*([a-z0-9_-]+)/i
  );
  if (!m) return null;
  return {
    locationKey: m[1].trim(),
    currentPatternId: m[2].trim().toLowerCase(),
    reporterUsername: m[3].trim(),
    proposedPatternId: m[4].trim().toLowerCase(),
  };
}

export interface VivillonDisputeFriendSuggestion {
  trainerName: string;
  matchKind: 'exact_location' | 'same_region' | 'same_pattern';
  matchedLocation?: string;
  vivillonPatternId?: string;
}

/**
 * Finds which of the user's own Pokémon GO friends are best to open a gift from
 * in order to manually verify a disputed Vivillon location.
 */
export function findFriendsToVerifyVivillonDispute(
  dispute: ParsedVivillonDispute,
  entries: readonly FriendshipTrackerEntry[],
  limit = 8
): VivillonDisputeFriendSuggestion[] {
  const normKey = normalizeLocToken(dispute.locationKey);
  const keySegments = normKey
    .split(',')
    .map((s) => s.trim())
    .filter((s) => s.length >= 3);
  const keyWords = new Set(
    normKey
      .split(/[\s,/-]+/)
      .map((w) => w.trim())
      .filter((w) => w.length >= 4)
  );

  const exact: VivillonDisputeFriendSuggestion[] = [];
  const region: VivillonDisputeFriendSuggestion[] = [];
  const pattern: VivillonDisputeFriendSuggestion[] = [];

  for (const entry of entries) {
    const locs = entry.vivillonLocations ?? [];
    let bestExactLoc: string | undefined;
    let bestRegionLoc: string | undefined;

    for (const loc of locs) {
      const normLoc = normalizeLocToken(loc);
      if (!normLoc) continue;
      if (
        normLoc === normKey ||
        (normKey.length >= 4 && (normLoc.includes(normKey) || normKey.includes(normLoc)))
      ) {
        bestExactLoc = loc;
        break;
      }
      const locSegments = normLoc
        .split(',')
        .map((s) => s.trim())
        .filter((s) => s.length >= 3);
      const sharedSegment =
        keySegments.some((ks) => locSegments.some((ls) => ls === ks || ls.includes(ks) || ks.includes(ls)));
      const sharedWord =
        !sharedSegment &&
        normLoc
          .split(/[\s,/-]+/)
          .some((w) => w.length >= 4 && keyWords.has(w));
      if (sharedSegment || sharedWord) {
        bestRegionLoc = bestRegionLoc ?? loc;
      }
    }

    if (bestExactLoc) {
      exact.push({
        trainerName: entry.trainerName,
        matchKind: 'exact_location',
        matchedLocation: bestExactLoc,
        vivillonPatternId: entry.vivillonPatternId,
      });
    } else if (bestRegionLoc) {
      region.push({
        trainerName: entry.trainerName,
        matchKind: 'same_region',
        matchedLocation: bestRegionLoc,
        vivillonPatternId: entry.vivillonPatternId,
      });
    } else if (
      entry.vivillonPatternId &&
      (entry.vivillonPatternId === dispute.currentPatternId ||
        entry.vivillonPatternId === dispute.proposedPatternId)
    ) {
      pattern.push({
        trainerName: entry.trainerName,
        matchKind: 'same_pattern',
        vivillonPatternId: entry.vivillonPatternId,
      });
    }
  }

  return [...exact, ...region, ...pattern].slice(0, limit);
}

/**
 * Resolves the effective Vivillon pattern to display on a friendship XP card:
 * - If linked to a TradeSync PG friend account that already sets a Vivillon pattern in their own profile,
 *   the account's own Vivillon pattern ALWAYS predominates.
 * - Otherwise falls back to the pattern learned from their gift postcards.
 */
export function resolveEffectiveFriendshipVivillon(
  entry: FriendshipTrackerEntry,
  linkedFriendProfileVivillon?: string | null
): { patternId: string | null; fromAccountProfile: boolean } {
  const fromProfile = (linkedFriendProfileVivillon || '').trim();
  if (fromProfile) {
    return { patternId: fromProfile, fromAccountProfile: true };
  }
  const fromPostcard = (entry.vivillonPatternId || '').trim();
  if (fromPostcard) {
    return { patternId: fromPostcard, fromAccountProfile: false };
  }
  return { patternId: null, fromAccountProfile: false };
}

export function advanceEntryAfterLevelUp(
  entry: FriendshipTrackerEntry,
  nowMs = Date.now()
): FriendshipTrackerEntry {
  const nextMap: Record<FriendshipTargetTier, { tier: FriendshipTargetTier; points: number }> = {
    good: { tier: 'great', points: 6 },
    great: { tier: 'ultra', points: 23 },
    ultra: { tier: 'best', points: 60 },
    best: { tier: 'forever', points: 90 },
    forever: { tier: 'forever_repeat', points: 90 },
    forever_repeat: { tier: 'forever_repeat', points: 90 },
  };
  const next = nextMap[entry.targetTier];
  return {
    ...entry,
    targetTier: next.tier,
    pointsRemaining: next.points,
    updatedAt: nowMs,
    source: 'manual',
    remoteTradeAvailable: next.tier === 'forever_repeat' ? true : undefined,
    lastProgressChangedAt: nowMs,
    stagnantConfirmedSince: undefined,
  };
}

export function formatLastUpdatedFreshness(
  updatedAt: number,
  nowMs = Date.now(),
  langOrIsEn: 'es' | 'en' | 'ja' | boolean = false
): { label: string; staleLevel: 'fresh' | 'aging' | 'stale' } {
  const lang = typeof langOrIsEn === 'boolean' ? (langOrIsEn ? 'en' : 'es') : langOrIsEn;
  const diffMs = Math.max(0, nowMs - updatedAt);
  const diffHours = diffMs / 3_600_000;
  const diffDays = Math.floor(diffMs / 86_400_000);

  if (diffHours < 1) {
    const mins = Math.max(1, Math.floor(diffMs / 60_000));
    return {
      label:
        lang === 'ja'
          ? `${mins}分前に更新`
          : lang === 'en'
            ? `Updated ${mins}m ago`
            : `Actualizado hace ${mins} min`,
      staleLevel: 'fresh',
    };
  }
  if (diffHours < 24) {
    const d = new Date(updatedAt);
    const hh = String(d.getHours()).padStart(2, '0');
    const mm = String(d.getMinutes()).padStart(2, '0');
    return {
      label:
        lang === 'ja'
          ? `本日更新 · ${hh}:${mm}`
          : lang === 'en'
            ? `Updated today · ${hh}:${mm}`
            : `Actualizado hoy · ${hh}:${mm}`,
      staleLevel: 'fresh',
    };
  }
  if (diffDays <= 2) {
    return {
      label:
        lang === 'ja'
          ? `${diffDays}日前に更新`
          : lang === 'en'
            ? `Updated ${diffDays}d ago`
            : `Actualizado hace ${diffDays} día${diffDays === 1 ? '' : 's'}`,
      staleLevel: 'aging',
    };
  }
  return {
    label:
      lang === 'ja'
        ? `${diffDays}日前 · GOで確認`
        : lang === 'en'
          ? `Updated ${diffDays}d ago · check in GO`
          : `Hace ${diffDays} días · revisa en GO`,
    staleLevel: 'stale',
  };
}
