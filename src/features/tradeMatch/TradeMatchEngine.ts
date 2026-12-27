import { POKEDEX_BY_ID } from '../../data/pokedex';
import type {
  CategoryState,
  FriendshipLevel,
  MemberSnapshot,
  AppLanguage,
  TradeOfferEntry,
} from '../../types/appTypes';

export interface StardustCostResult {
  registeredNormal: number;
  registeredSpecial: number;
  unregisteredNormal: number;
  unregisteredSpecial: number;
}

export const FRIENDSHIP_LABELS: Record<FriendshipLevel, string> = {
  good: 'Buena Amistad (1★)',
  great: 'Gran Amistad (2★)',
  ultra: 'Ultraamistad (3★)',
  best: 'Amistad sin Igual (4★)',
  forever: 'Amistad Inquebrantable (5★ · Remoto)',
};

export const FRIENDSHIP_LABELS_EN: Record<FriendshipLevel, string> = {
  good: 'Good Friends (1★)',
  great: 'Great Friends (2★)',
  ultra: 'Ultra Friends (3★)',
  best: 'Best Friends (4★)',
  forever: 'Forever Friends (5★ · Remote)',
};

export const FRIENDSHIP_LABELS_JA: Record<FriendshipLevel, string> = {
  good: '友達 (1★)',
  great: '仲良し (2★)',
  ultra: '親友 (3★)',
  best: '大親友 (4★)',
  forever: '永遠のフレンド (5★ · リモート)',
};

export function getFriendshipLabel(level: FriendshipLevel, lang: AppLanguage = 'es'): string {
  if (lang === 'ja') return FRIENDSHIP_LABELS_JA[level];
  return lang === 'en' ? FRIENDSHIP_LABELS_EN[level] : FRIENDSHIP_LABELS[level];
}

/**
 * Official Pokémon GO Stardust trade costs by Friendship Level.
 * Normal registered is always 100 dust.
 * Special trade = Shiny, Legendary, Mythical/UB, or new Dex entry.
 */
export const STARDUST_COSTS: Record<FriendshipLevel, StardustCostResult> = {
  good: {
    registeredNormal: 100,
    registeredSpecial: 20_000,
    unregisteredNormal: 20_000,
    unregisteredSpecial: 1_000_000,
  },
  great: {
    registeredNormal: 100,
    registeredSpecial: 16_000,
    unregisteredNormal: 16_000,
    unregisteredSpecial: 800_000,
  },
  ultra: {
    registeredNormal: 100,
    registeredSpecial: 1_600,
    unregisteredNormal: 1_600,
    unregisteredSpecial: 80_000,
  },
  best: {
    registeredNormal: 100,
    registeredSpecial: 800,
    unregisteredNormal: 800,
    unregisteredSpecial: 40_000,
  },
  forever: {
    registeredNormal: 100,
    registeredSpecial: 800,
    unregisteredNormal: 800,
    unregisteredSpecial: 40_000,
  },
};

export function calculateTradeStardust(options: {
  friendship: FriendshipLevel;
  isShiny: boolean;
  isLegendaryOrSpecial: boolean;
  isRegistered: boolean;
}): number {
  const table = STARDUST_COSTS[options.friendship];
  const special = options.isShiny || options.isLegendaryOrSpecial;
  if (options.isRegistered) {
    return special ? table.registeredSpecial : table.registeredNormal;
  }
  return special ? table.unregisteredSpecial : table.unregisteredNormal;
}

export interface TradeMatchItem {
  dexId: number;
  pokemonName: string;
  shiny: boolean;
  category: 'hundo' | 'shiny';
  costumeNote?: string;
  wantedNotes?: string[];
  stardustRegistered: number;
  stardustUnregistered: number;
}

export interface FriendTradeMatchSummary {
  friendId: string;
  friendName: string;
  friendCity: string;
  effectiveFriendship: FriendshipLevel;
  friendshipAutoDetected: boolean;
  iCanGiveThem: TradeMatchItem[];
  theyCanGiveMe: TradeMatchItem[];
  totalMatches: number;
}

function buildWantedMap(state: CategoryState | undefined): Map<number, string[]> {
  const map = new Map<number, string[]>();
  if (!state?.filter?.dexEntries) return map;
  for (const e of state.filter.dexEntries) {
    map.set(e.dexId, e.notes ?? []);
  }
  return map;
}

function matchOffersAgainstWanted(
  offers: TradeOfferEntry[] | undefined,
  wantedHundo: Map<number, string[]>,
  wantedShiny: Map<number, string[]>,
  friendship: FriendshipLevel
): TradeMatchItem[] {
  if (!offers || offers.length === 0) return [];
  const results: TradeMatchItem[] = [];
  const seen = new Set<string>();

  for (const offer of offers) {
    const isShiny = Boolean(offer.shiny);
    const wantedNotes = isShiny ? wantedShiny.get(offer.dexId) : wantedHundo.get(offer.dexId);
    if (wantedNotes === undefined) continue;

    const key = `${offer.dexId}-${isShiny ? 's' : 'n'}-${offer.costumeNote ?? ''}`;
    if (seen.has(key)) continue;
    seen.add(key);

    const sp = POKEDEX_BY_ID.get(offer.dexId);
    const isLeg = Boolean(sp?.isLegendary || sp?.isMythical);
    results.push({
      dexId: offer.dexId,
      pokemonName: sp?.name ?? `#${offer.dexId}`,
      shiny: isShiny,
      category: isShiny ? 'shiny' : 'hundo',
      costumeNote: offer.costumeNote,
      wantedNotes: wantedNotes.length > 0 ? wantedNotes : undefined,
      stardustRegistered: calculateTradeStardust({
        friendship,
        isShiny,
        isLegendaryOrSpecial: isLeg,
        isRegistered: true,
      }),
      stardustUnregistered: calculateTradeStardust({
        friendship,
        isShiny,
        isLegendaryOrSpecial: isLeg,
        isRegistered: false,
      }),
    });
  }

  return results.sort((a, b) => a.dexId - b.dexId);
}

/**
 * Automatically cross-matches what I offer against what each room member wants,
 * and what each room member offers against my Hundo & Shiny wanted lists.
 */
export function computeRoomTradeMatches(params: {
  myHundo: CategoryState;
  myShiny: CategoryState;
  myOffers: TradeOfferEntry[];
  remoteMembers: Record<string, MemberSnapshot>;
  friendship: FriendshipLevel;
  friendshipByFriendId?: Record<string, FriendshipLevel>;
}): FriendTradeMatchSummary[] {
  const myWantedHundo = buildWantedMap(params.myHundo);
  const myWantedShiny = buildWantedMap(params.myShiny);

  const summaries: FriendTradeMatchSummary[] = [];
  for (const [id, member] of Object.entries(params.remoteMembers)) {
    const theirWantedHundo = buildWantedMap(member.hundo);
    const theirWantedShiny = buildWantedMap(member.shiny);
    const knownLevel = params.friendshipByFriendId?.[id];
    const effectiveFriendship = knownLevel ?? params.friendship;

    const iCanGiveThem = matchOffersAgainstWanted(
      params.myOffers,
      theirWantedHundo,
      theirWantedShiny,
      effectiveFriendship
    );
    const theyCanGiveMe = matchOffersAgainstWanted(
      member.offers,
      myWantedHundo,
      myWantedShiny,
      effectiveFriendship
    );

    summaries.push({
      friendId: id,
      friendName: member.profile.username,
      friendCity: '',
      effectiveFriendship,
      friendshipAutoDetected: Boolean(knownLevel),
      iCanGiveThem,
      theyCanGiveMe,
      totalMatches: iCanGiveThem.length + theyCanGiveMe.length,
    });
  }

  return summaries.sort((a, b) => b.totalMatches - a.totalMatches);
}
