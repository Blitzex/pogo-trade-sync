import type { FriendshipTargetTier, FriendshipTrackerEntry } from '../../types/appTypes';

export interface FriendshipTierInfo {
  id: FriendshipTargetTier;
  labelEs: string;
  labelEn: string;
  shortEs: string;
  shortEn: string;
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
    shortEs: 'Buena',
    shortEn: 'Good',
    baseXp: 3_000,
    luckyEggXp: 6_000,
    totalPointsToReach: 1,
  },
  great: {
    id: 'great',
    labelEs: 'Gran Amistad',
    labelEn: 'Great Friend',
    shortEs: 'Gran',
    shortEn: 'Great',
    baseXp: 10_000,
    luckyEggXp: 20_000,
    totalPointsToReach: 7,
  },
  ultra: {
    id: 'ultra',
    labelEs: 'Ultraamistad',
    labelEn: 'Ultra Friend',
    shortEs: 'Ultra',
    shortEn: 'Ultra',
    baseXp: 50_000,
    luckyEggXp: 100_000,
    totalPointsToReach: 30,
  },
  best: {
    id: 'best',
    labelEs: 'Amistad sin Igual',
    labelEn: 'Best Friend',
    shortEs: 'Sin Igual',
    shortEn: 'Best',
    baseXp: 100_000,
    luckyEggXp: 200_000,
    totalPointsToReach: 90,
  },
  forever: {
    id: 'forever',
    labelEs: 'Amistad Inquebrantable',
    labelEn: 'Forever Friend',
    shortEs: 'Inquebrantable',
    shortEn: 'Forever',
    baseXp: 150_000,
    luckyEggXp: 300_000,
    totalPointsToReach: 90,
    unlocksRemoteTrade: true,
  },
  forever_repeat: {
    id: 'forever_repeat',
    labelEs: 'Inquebrantable (Bonus 90 pts)',
    labelEn: 'Forever (90-pt Bonus)',
    shortEs: 'Inqueb. +',
    shortEn: 'Forever +',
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
];

function extractTrainerNameFromLines(lines: string[]): string {
  // First try the line immediately above the tier ribbon or "amistad con suerte"
  const anchorIdx = lines.findIndex((line) => {
    const n = stripDiacritics(line);
    return (
      n.includes('amistad con suerte') ||
      n.includes('lucky friend') ||
      detectTierFromFragment(line) !== null
    );
  });

  const isValidHandle = (raw: string): boolean => {
    const clean = raw.replace(/^[^A-Za-z0-9_]+|[^A-Za-z0-9_]+$/g, '').trim();
    if (clean.length < 3 || clean.length > 24) return false;
    if (clean.includes(' ')) return false;
    if (!/[A-Za-z]/.test(clean)) return false;
    for (const rx of IGNORED_NAME_PATTERNS) {
      if (rx.test(clean) || rx.test(raw.trim())) return false;
    }
    return true;
  };

  if (anchorIdx > 0) {
    for (let i = anchorIdx - 1; i >= Math.max(0, anchorIdx - 3); i--) {
      const candidate = lines[i].replace(/^[^A-Za-z0-9_]+|[^A-Za-z0-9_]+$/g, '').trim();
      if (isValidHandle(candidate)) return candidate;
    }
  }

  for (const line of lines) {
    const candidate = line.replace(/^[^A-Za-z0-9_]+|[^A-Za-z0-9_]+$/g, '').trim();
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
  const normFull = stripDiacritics(full);

  const isLuckyFriend =
    /amistad\s+con\s+suerte|proximo\s+intercambio.*suerte|lucky\s+friend|next\s+trade.*lucky/i.test(
      normFull
    );

  let targetTier: FriendshipTargetTier | null = null;
  let pointsRemaining: number | null = null;

  // Pattern A: Already 5 hearts (Amistad Inquebrantable) cycling 90-point bar for +150k XP + Remote Trade
  const repeatEs = normFull.match(
    /ganar\s+(\d{1,2})\s+puntos?\s+de\s+amistad\s+mas\s+y\s+obtener\s+bonus/
  );
  const repeatEn = normFull.match(
    /earn\s+(\d{1,2})\s+more\s+friendship\s+points?\s+(?:for|to\s+(?:earn|get))\s+additional\s+bonus/
  );
  if (repeatEs || repeatEn) {
    targetTier = 'forever_repeat';
    pointsRemaining = Number((repeatEs ?? repeatEn)![1]);
  }

  // Pattern B: Standard level-up sentence (ES: "Consigue X puntos de amistad más... para alcanzar una <Tier>!")
  if (pointsRemaining == null) {
    const levelEs = normFull.match(
      /(?:consigue|juega)\s+(\d{1,2})\s+(?:puntos?\s+de\s+amistad|dias?)\s+mas[\s\S]{0,90}?alcanzar\s+(?:una?\s+)?([^!.]{3,45})/
    );
    const levelEn = normFull.match(
      /play\s+together\s+for\s+(\d{1,2})\s+more\s+(?:days?|friendship\s+points?)[\s\S]{0,90}?(?:become|reach)\s+([^!.]{3,45})/
    );
    const m = levelEs ?? levelEn;
    if (m) {
      pointsRemaining = Number(m[1]);
      targetTier = detectTierFromFragment(m[2]);
    }
  }

  // Fallback: number + "puntos de amistad" anywhere + ribbon tier detection
  if (pointsRemaining == null) {
    const looseNum = normFull.match(/(\d{1,2})\s+(?:puntos?\s+de\s+amistad|friendship\s+points?|dias?\s+mas|more\s+days?)/);
    if (looseNum) {
      pointsRemaining = Number(looseNum[1]);
    }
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

  if (targetTier == null || pointsRemaining == null || !Number.isFinite(pointsRemaining)) {
    return null;
  }

  const clampedPoints = Math.max(1, Math.min(90, Math.round(pointsRemaining)));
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
  const sorted = [...entries].sort((a, b) => {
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

export function upsertFriendshipEntry(
  existing: readonly FriendshipTrackerEntry[],
  incoming: Omit<FriendshipTrackerEntry, 'id'> & { id?: string }
): FriendshipTrackerEntry[] {
  const cleanName = incoming.trainerName.trim();
  if (!cleanName) return [...existing];
  const id = incoming.id || normalizeFriendHandle(cleanName);
  const prev = existing.find((e) => e.id === id);
  const nextEntry: FriendshipTrackerEntry = {
    id,
    trainerName: cleanName,
    targetTier: incoming.targetTier,
    pointsRemaining: Math.max(1, Math.min(90, Math.round(incoming.pointsRemaining))),
    isLuckyFriend: Boolean(incoming.isLuckyFriend),
    updatedAt: incoming.updatedAt || Date.now(),
    source: incoming.source,
    vivillonPatternId: incoming.vivillonPatternId ?? prev?.vivillonPatternId,
    linkedAccountUsername: incoming.linkedAccountUsername ?? prev?.linkedAccountUsername,
    lastSyncedBy: incoming.lastSyncedBy ?? prev?.lastSyncedBy,
  };
  const filtered = existing.filter((e) => e.id !== id);
  return [nextEntry, ...filtered];
}

/**
 * Attaches a Vivillon pattern learned from a gift postcard to a trainer's internal XP entry.
 * If the trainer is not yet tracked, creates a placeholder entry so their Vivillon pattern is remembered.
 */
export function attachPostcardVivillonToFriend(
  existing: readonly FriendshipTrackerEntry[],
  senderName: string,
  patternId: string,
  nowMs = Date.now()
): FriendshipTrackerEntry[] {
  const clean = senderName.trim();
  if (!clean || !patternId) return [...existing];
  const id = normalizeFriendHandle(clean);
  const prev = existing.find((e) => e.id === id);
  if (prev) {
    return existing.map((e) =>
      e.id === id ? { ...e, vivillonPatternId: patternId } : e
    );
  }
  return [
    {
      id,
      trainerName: clean,
      targetTier: 'good',
      pointsRemaining: 1,
      isLuckyFriend: false,
      updatedAt: nowMs,
      source: 'ocr_screenshot',
      vivillonPatternId: patternId,
    },
    ...existing,
  ];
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
  };
}

export function formatLastUpdatedFreshness(
  updatedAt: number,
  nowMs = Date.now(),
  isEn = false
): { label: string; staleLevel: 'fresh' | 'aging' | 'stale' } {
  const diffMs = Math.max(0, nowMs - updatedAt);
  const diffHours = diffMs / 3_600_000;
  const diffDays = Math.floor(diffMs / 86_400_000);

  if (diffHours < 1) {
    const mins = Math.max(1, Math.floor(diffMs / 60_000));
    return {
      label: isEn ? `Updated ${mins}m ago` : `Actualizado hace ${mins} min`,
      staleLevel: 'fresh',
    };
  }
  if (diffHours < 24) {
    const d = new Date(updatedAt);
    const hh = String(d.getHours()).padStart(2, '0');
    const mm = String(d.getMinutes()).padStart(2, '0');
    return {
      label: isEn ? `Updated today · ${hh}:${mm}` : `Actualizado hoy · ${hh}:${mm}`,
      staleLevel: 'fresh',
    };
  }
  if (diffDays <= 2) {
    return {
      label: isEn
        ? `Updated ${diffDays}d ago`
        : `Actualizado hace ${diffDays} día${diffDays === 1 ? '' : 's'}`,
      staleLevel: 'aging',
    };
  }
  return {
    label: isEn
      ? `Updated ${diffDays}d ago · check in GO`
      : `Hace ${diffDays} días · revisa en GO`,
    staleLevel: 'stale',
  };
}
