import { POKEDEX_BY_ID } from '../data/pokedex';
import { VIVILLON_PATTERNS } from '../data/vivillon';
import { diffFilterConfigs } from './pogoFilterEngine';
import type { AppLanguage, CategoryState, MemberSnapshot } from '../types/appTypes';

export interface FriendChangeSummary {
  friendKey: string;
  username: string;
  category: 'hundo' | 'shiny' | 'costume' | 'sync';
  title: string;
  body: string;
  isBulk: boolean;
  totalChanges: number;
}

function speciesName(dexId: number): string {
  return POKEDEX_BY_ID.get(dexId)?.name ?? `#${dexId}`;
}

function vivillonName(patternId: string, lang: AppLanguage): string {
  const found = VIVILLON_PATTERNS.find((v) => v.id === patternId);
  if (!found) return patternId;
  return lang === 'en' ? found.enName || found.name : found.name;
}

function joinNames(names: string[], lang: AppLanguage): string {
  if (names.length === 0) return '';
  if (names.length === 1) return names[0];
  if (names.length === 2) return `${names[0]} ${lang === 'en' ? 'and' : 'y'} ${names[1]}`;
  return `${names.slice(0, -1).join(', ')} ${lang === 'en' ? 'and' : 'y'} ${names[names.length - 1]}`;
}

function diffUnownKeys(
  prevMap?: Record<string, boolean>,
  nextMap?: Record<string, boolean>
): { added: string[]; removed: string[] } {
  const prevKeys = new Set(Object.entries(prevMap ?? {}).filter(([, v]) => Boolean(v)).map(([k]) => k));
  const nextKeys = new Set(Object.entries(nextMap ?? {}).filter(([, v]) => Boolean(v)).map(([k]) => k));
  const added = [...nextKeys].filter((k) => !prevKeys.has(k));
  const removed = [...prevKeys].filter((k) => !nextKeys.has(k));
  return { added, removed };
}

function countCostumeChanges(
  prevMap?: Record<string, string>,
  nextMap?: Record<string, string>
): number {
  const keys = new Set([...Object.keys(prevMap ?? {}), ...Object.keys(nextMap ?? {})]);
  let changes = 0;
  for (const k of keys) {
    if ((prevMap?.[k] ?? 'missing') !== (nextMap?.[k] ?? 'missing')) {
      changes++;
    }
  }
  return changes;
}

function describeCategoryDiff(
  prevCat: CategoryState,
  nextCat: CategoryState,
  catLabelEs: string,
  catLabelEn: string,
  lang: AppLanguage
): {
  totalChanges: number;
  isBulk: boolean;
  phrase: string | null;
  bulkAreaLabel: string | null;
  costumeOnly: boolean;
} {
  const d = diffFilterConfigs(prevCat.filter, nextCat.filter);
  const unown = diffUnownKeys(prevCat.unownObtained, nextCat.unownObtained);
  const costumeChanges = countCostumeChanges(prevCat.costumeStatuses, nextCat.costumeStatuses);

  const dexTotal = d.addedDex.length + d.removedDex.length;
  const vivTotal = d.addedVivillon.length + d.removedVivillon.length;
  const unownTotal = unown.added.length + unown.removed.length;
  const totalChanges = dexTotal + vivTotal + unownTotal + costumeChanges;
  if (totalChanges === 0) {
    return { totalChanges: 0, isBulk: false, phrase: null, bulkAreaLabel: null, costumeOnly: false };
  }

  const label = lang === 'en' ? catLabelEn : catLabelEs;
  const isFromScratch = prevCat.filter.dexEntries.length === 0 && d.addedDex.length >= 4;
  const isBulk = totalChanges > 3 || isFromScratch;

  // Tailored bulk label so notifications accurately say what area was modified
  const onlyCostumes = dexTotal === 0 && vivTotal === 0 && unownTotal === 0 && costumeChanges > 0;
  const onlyVivillon = dexTotal === 0 && unownTotal === 0 && costumeChanges === 0 && vivTotal > 0;
  const onlyUnown = dexTotal === 0 && vivTotal === 0 && costumeChanges === 0 && unownTotal > 0;

  const bulkAreaLabel = onlyCostumes
    ? lang === 'en'
      ? `their ${label} costumes`
      : `sus disfraces de ${label}`
    : onlyVivillon
      ? lang === 'en'
        ? `their ${label} Vivillon list`
        : `sus Vivillon de ${label}`
      : onlyUnown
        ? lang === 'en'
          ? `their ${label} Unown list`
          : `sus Unown de ${label}`
        : lang === 'en'
          ? `their ${label} code`
          : `su código de ${label}`;

  if (isBulk) {
    return {
      totalChanges,
      isBulk: true,
      costumeOnly: onlyCostumes,
      bulkAreaLabel,
      phrase:
        lang === 'en'
          ? `updated ${bulkAreaLabel}`
          : `ha actualizado ${bulkAreaLabel}`,
    };
  }

  const parts: string[] = [];

  if (d.addedDex.length > 0) {
    const names = joinNames(d.addedDex.map(speciesName), lang);
    parts.push(
      lang === 'en'
        ? `added ${names} to ${label}`
        : `añadió a ${names} a ${label}`
    );
  }
  if (d.removedDex.length > 0) {
    const names = joinNames(d.removedDex.map(speciesName), lang);
    parts.push(
      lang === 'en'
        ? `removed ${names} from ${label}`
        : `quitó a ${names} de ${label}`
    );
  }
  if (d.addedVivillon.length > 0) {
    const names = joinNames(d.addedVivillon.map((v) => vivillonName(v, lang)), lang);
    parts.push(
      lang === 'en'
        ? `marked Vivillon ${names} in ${label}`
        : `marcó Vivillon ${names} en ${label}`
    );
  }
  if (d.removedVivillon.length > 0) {
    const names = joinNames(d.removedVivillon.map((v) => vivillonName(v, lang)), lang);
    parts.push(
      lang === 'en'
        ? `unmarked Vivillon ${names} in ${label}`
        : `desmarcó Vivillon ${names} en ${label}`
    );
  }
  if (unown.added.length > 0) {
    parts.push(
      lang === 'en'
        ? `marked Unown ${unown.added.join(', ')} in ${label}`
        : `marcó Unown ${unown.added.join(', ')} en ${label}`
    );
  }
  if (unown.removed.length > 0) {
    parts.push(
      lang === 'en'
        ? `unmarked Unown ${unown.removed.join(', ')} in ${label}`
        : `desmarcó Unown ${unown.removed.join(', ')} en ${label}`
    );
  }
  if (costumeChanges > 0) {
    parts.push(
      lang === 'en'
        ? `updated ${costumeChanges} costume${costumeChanges === 1 ? '' : 's'} in ${label}`
        : `actualizó ${costumeChanges} disfraz${costumeChanges === 1 ? '' : 'es'} en ${label}`
    );
  }

  return {
    totalChanges,
    isBulk: false,
    costumeOnly: onlyCostumes,
    bulkAreaLabel,
    phrase: parts.join(' · '),
  };
}

function diffDexArrays(prev?: number[], next?: number[]): { added: number[]; removed: number[] } {
  const prevSet = new Set(prev ?? []);
  const nextSet = new Set(next ?? []);
  return {
    added: [...nextSet].filter((x) => !prevSet.has(x)),
    removed: [...prevSet].filter((x) => !nextSet.has(x)),
  };
}

/**
 * Produces an exact, human-readable summary of what a friend actually changed between two snapshots.
 * - Punctual edits (1–3 items): names the exact Pokémon / Vivillon / Unown / Shundo added or removed.
 * - Bulk edits (>3 items or building a code from scratch): collapses cleanly into a single summary
 *   like "<User> ha actualizado su código de Cienes (100%)" — never 200 spam alerts!
 */
export function buildFriendChangeSummary(
  friendKey: string,
  prevSnap: MemberSnapshot,
  nextSnap: MemberSnapshot,
  lang: AppLanguage = 'es'
): FriendChangeSummary | null {
  const username = nextSnap.profile.username;
  const hundo = describeCategoryDiff(
    prevSnap.hundo,
    nextSnap.hundo,
    'Cienes (100%)',
    'Hundos (100%)',
    lang
  );
  const shiny = describeCategoryDiff(
    prevSnap.shiny,
    nextSnap.shiny,
    'Shinies',
    'Shinies',
    lang
  );
  const shundos = diffDexArrays(prevSnap.shundos, nextSnap.shundos);
  const nundos = diffDexArrays(prevSnap.nundos, nextSnap.nundos);
  const shundoChanges = shundos.added.length + shundos.removed.length;
  const nundoChanges = nundos.added.length + nundos.removed.length;

  const prevOffers = prevSnap.offers ?? [];
  const nextOffers = nextSnap.offers ?? [];
  const offerKey = (o: { dexId: number; shiny?: boolean; costumeNote?: string }) =>
    `${o.dexId}-${o.shiny ? 's' : 'n'}-${(o.costumeNote || '').trim().toLowerCase()}`;
  const prevOfferIds = new Set(prevOffers.map(offerKey));
  const nextOfferIds = new Set(nextOffers.map(offerKey));
  const addedOffers = nextOffers.filter((o) => !prevOfferIds.has(offerKey(o)));
  const removedOffers = prevOffers.filter((o) => !nextOfferIds.has(offerKey(o)));
  const offerChanges = addedOffers.length + removedOffers.length;

  const totalChanges =
    hundo.totalChanges +
    shiny.totalChanges +
    shundoChanges +
    nundoChanges +
    offerChanges;

  if (totalChanges === 0) return null;

  const isBulk = hundo.isBulk || shiny.isBulk || totalChanges > 4;

  // Bulk collapse adapted dynamically to every specific section touched by the friend
  if (isBulk) {
    const bulkAreas: string[] = [];
    if (hundo.totalChanges > 0 && shiny.totalChanges > 0 && !hundo.costumeOnly && !shiny.costumeOnly) {
      bulkAreas.push(
        lang === 'en' ? 'their Hundos and Shinies lists' : 'sus listas de Cienes y Shinies'
      );
    } else {
      if (hundo.bulkAreaLabel) bulkAreas.push(hundo.bulkAreaLabel);
      if (shiny.bulkAreaLabel) bulkAreas.push(shiny.bulkAreaLabel);
    }
    if (shundoChanges > 0) {
      bulkAreas.push(lang === 'en' ? 'their Shundos ★ collection' : 'su colección de Shundos ★');
    }
    if (nundoChanges > 0) {
      bulkAreas.push(lang === 'en' ? 'their 0% Nundos collection' : 'su colección de Nundos 0%');
    }
    if (offerChanges > 0) {
      bulkAreas.push(lang === 'en' ? 'their trade offers' : 'sus ofertas de intercambio');
    }

    const joinedAreas = joinNames(bulkAreas, lang);
    const body =
      lang === 'en'
        ? `${username} updated ${joinedAreas || 'their lists'}`
        : `${username} ha actualizado ${joinedAreas || 'sus listas'}`;

    const category: FriendChangeSummary['category'] =
      (hundo.costumeOnly && shiny.totalChanges === 0) ||
      (shiny.costumeOnly && hundo.totalChanges === 0)
        ? 'costume'
        : hundo.totalChanges >= shiny.totalChanges && hundo.totalChanges > 0
          ? 'hundo'
          : shiny.totalChanges > 0
            ? 'shiny'
            : 'sync';

    return {
      friendKey,
      username,
      category,
      title: `TradeSync PG — ${username}`,
      body,
      isBulk: true,
      totalChanges,
    };
  }

  // Exact punctual change description (<= 4 total changes)
  const segments: string[] = [];
  if (hundo.phrase) segments.push(hundo.phrase);
  if (shiny.phrase) segments.push(shiny.phrase);
  if (shundos.added.length > 0) {
    const names = joinNames(shundos.added.map(speciesName), lang);
    segments.push(
      lang === 'en' ? `added ${names} to Shundos ★` : `añadió a ${names} a Shundos ★`
    );
  }
  if (shundos.removed.length > 0) {
    const names = joinNames(shundos.removed.map(speciesName), lang);
    segments.push(
      lang === 'en' ? `removed ${names} from Shundos ★` : `quitó a ${names} de Shundos ★`
    );
  }
  if (nundos.added.length > 0) {
    const names = joinNames(nundos.added.map(speciesName), lang);
    segments.push(
      lang === 'en' ? `added ${names} to 0% Nundos` : `añadió a ${names} a Nundos 0%`
    );
  }
  if (nundos.removed.length > 0) {
    const names = joinNames(nundos.removed.map(speciesName), lang);
    segments.push(
      lang === 'en' ? `removed ${names} from 0% Nundos` : `quitó a ${names} de Nundos 0%`
    );
  }
  if (addedOffers.length > 0) {
    const names = joinNames(addedOffers.map((o) => speciesName(o.dexId)), lang);
    segments.push(
      lang === 'en'
        ? `offered ${names} for trade`
        : `ofreció a ${names} para intercambio`
    );
  }
  if (removedOffers.length > 0) {
    const names = joinNames(removedOffers.map((o) => speciesName(o.dexId)), lang);
    segments.push(
      lang === 'en'
        ? `removed ${names} from trade offers`
        : `retiró a ${names} de sus ofertas de intercambio`
    );
  }

  const category: FriendChangeSummary['category'] =
    hundo.costumeOnly || shiny.costumeOnly
      ? 'costume'
      : hundo.totalChanges > 0
        ? 'hundo'
        : shiny.totalChanges > 0
          ? 'shiny'
          : 'sync';

  return {
    friendKey,
    username,
    category,
    title: `TradeSync PG — ${username}`,
    body: `${username} ${segments.join(' · ')}`,
    isBulk: false,
    totalChanges,
  };
}

interface PendingFriendBurst {
  baselineSnap: MemberSnapshot;
  latestSnap: MemberSnapshot;
  firstChangeAt: number;
  lastChangeAt: number;
}

/**
 * Anti-spam quiet-window coalescer for friend updates:
 * Waits until a friend stops making rapid edits (`quietWindowMs`, default 45s) — or hits the
 * maximum wait (`maxWaitMs`, default 2 min) — then emits ONE consolidated diff from the baseline
 * state before the burst started to the final state after they finished!
 */
export class FriendNotificationBatcher {
  private readonly pending = new Map<string, PendingFriendBurst>();
  private readonly quietWindowMs: number;
  private readonly maxWaitMs: number;

  constructor(quietWindowMs = 45_000, maxWaitMs = 120_000) {
    this.quietWindowMs = quietWindowMs;
    this.maxWaitMs = maxWaitMs;
  }

  /** Records a new snapshot diff for an accepted friend without spamming immediately. */
  recordUpdate(
    friendKey: string,
    prevSnap: MemberSnapshot,
    nextSnap: MemberSnapshot,
    nowMs = Date.now()
  ): void {
    const existing = this.pending.get(friendKey);
    if (existing) {
      existing.latestSnap = nextSnap;
      existing.lastChangeAt = nowMs;
      return;
    }
    this.pending.set(friendKey, {
      baselineSnap: prevSnap,
      latestSnap: nextSnap,
      firstChangeAt: nowMs,
      lastChangeAt: nowMs,
    });
  }

  /**
   * Flushes any friends whose quiet window has elapsed (or hit maxWaitMs) and returns
   * their consolidated summaries ready to notify.
   */
  flushReady(nowMs = Date.now(), lang: AppLanguage = 'es', forceAll = false): FriendChangeSummary[] {
    const ready: FriendChangeSummary[] = [];
    for (const [friendKey, burst] of this.pending.entries()) {
      const quietElapsed = nowMs - burst.lastChangeAt >= this.quietWindowMs;
      const maxElapsed = nowMs - burst.firstChangeAt >= this.maxWaitMs;
      if (!forceAll && !quietElapsed && !maxElapsed) continue;

      this.pending.delete(friendKey);
      const summary = buildFriendChangeSummary(
        friendKey,
        burst.baselineSnap,
        burst.latestSnap,
        lang
      );
      if (summary) {
        ready.push(summary);
      }
    }
    return ready;
  }

  hasPending(): boolean {
    return this.pending.size > 0;
  }
}
