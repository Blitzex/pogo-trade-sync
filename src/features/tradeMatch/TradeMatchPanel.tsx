import React, { useEffect, useMemo, useState } from 'react';
import {
  ArrowLeftRight,
  Sparkles,
  Plus,
  Trash2,
  Download,
  Search,
  CheckCircle2,
  Coins,
  X,
  Globe,
  Copy,
  Bug,
} from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesName,
  getLocalizedSpeciesNameById,
  getPokemonSpriteUrl,
} from '../../data/pokedex';
import { DEFAULT_COSTUMES, getCostumeIconUrl } from '../../data/costumes';
import { getSpeciesSpriteForNotes } from '../../data/pokemonForms';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { DailyBonusBanner } from '../bonuses/DailyBonusBanner';
import {
  getLocalDateKey,
  getSpecialTradesCapForDate,
  loadCachedBonusOverride,
} from '../bonuses/dailyBonusEngine';
import {
  isRemoteTradeAvailable,
  resolveKnownFriendshipForFriend,
} from '../friendship/friendshipXpEngine';
import {
  translateCostumeName as translateCostumeNameUnified,
  translateEventText,
} from '../../i18n/dynamicTranslator';
import { getDateLocale, useI18n } from '../../i18n/useI18n';
import { copyTextToClipboard } from '../../services/storageService';
import {
  FRIENDSHIP_LABELS,
  computeRoomTradeMatches,
  getFriendshipLabel,
  type TradeMatchItem,
} from './TradeMatchEngine';
import { downloadTradeCardPng } from './TradeCardExporter';
import type {
  CategoryState,
  DailyTradeSessionState,
  FriendshipLevel,
  FriendshipTrackerEntry,
  LuckyTradeEntry,
  MemberSnapshot,
  TradeOfferEntry,
  TrainerProfile,
} from '../../types/appTypes';
import { getTeamTheme } from '../../theme/teamTheme';

function translateCostumeName(raw: string, lang: 'es' | 'en' | 'ja'): string {
  if (lang === 'es' || !raw) return raw;
  if (lang === 'ja') return translateCostumeNameUnified(raw, 'ja');
  return translateEventText(raw, 'en')
    .replace(/\bGorro de fiesta\b/gi, 'Party Hat')
    .replace(/\bGorro de Navidad\b/gi, 'Santa Hat')
    .replace(/\bGorro navideño\b/gi, 'Holiday Hat')
    .replace(/\bGorro de invierno\b/gi, 'Winter Hat')
    .replace(/\bGorro festivo\b/gi, 'Holiday Hat')
    .replace(/\bGorro de dormir\b/gi, 'Nightcap')
    .replace(/\bGorro de Pikachu\b/gi, 'Pikachu Visor')
    .replace(/\bGorro Meloetta\b/gi, 'Meloetta Hat')
    .replace(/\bGorro Safari\b/gi, 'Safari Hat')
    .replace(/\bGorra de Ash\b/gi, 'Ash Hat')
    .replace(/\bGorra de (.+?)\b/gi, '$1 Hat')
    .replace(/\bGorra especial\b/gi, 'Special Cap')
    .replace(/\bGorra\b/gi, 'Cap')
    .replace(/\bSombrero de bruja\b/gi, 'Witch Hat')
    .replace(/\bSombrero de explorador\b/gi, 'Explorer Hat')
    .replace(/\bSombrero de cowboy\b/gi, 'Cowboy Hat')
    .replace(/\bSombrero tarta\b/gi, 'Cake Hat')
    .replace(/\bSombrero de verano\b/gi, 'Summer Hat')
    .replace(/\bSombrero floral de primavera\b/gi, 'Spring Flower Hat')
    .replace(/\bSombrero de paja y gafas\b/gi, 'Straw Hat & Sunglasses')
    .replace(/\bCorona de flores\b/gi, 'Flower Crown')
    .replace(/\bCorona de Luna\b/gi, 'Moon Crown')
    .replace(/\bCorona de Sol\b/gi, 'Sun Crown')
    .replace(/\bCorona real\b/gi, 'Royal Crown')
    .replace(/\bFlores de cerezo\b/gi, 'Cherry Blossoms')
    .replace(/\bGafas de sol\b/gi, 'Sunglasses')
    .replace(/\bGafas de aviador\b/gi, 'Aviator Goggles')
    .replace(/\bGafas elegantes\b/gi, 'Dapper Goggles')
    .replace(/\bMonóculo elegante\b/gi, 'Dapper Monocle')
    .replace(/\bGafas\b/gi, 'Glasses')
    .replace(/\bSemana de la Moda\b/gi, 'Fashion Week')
    .replace(/\bChaqueta de cuero\b/gi, 'Studded Jacket')
    .replace(/\bTraje navideño\b/gi, 'Holiday Attire')
    .replace(/\bTraje de invierno\b/gi, 'Winter Attire')
    .replace(/\bTraje festivo\b/gi, 'Holiday Attire')
    .replace(/\bLazo festivo\b/gi, 'Holiday Ribbon')
    .replace(/\bLazo\b/gi, 'Ribbon')
    .replace(/\bBufanda solar\b/gi, 'Sun Scarf')
    .replace(/\bBufanda lunar\b/gi, 'Moon Scarf')
    .replace(/\bFlotador de verano\b/gi, 'Summer Floatie')
    .replace(/\bDisfraz de Halloween\b/gi, 'Halloween Costume')
    .replace(/\bDisfraz de (.+?)\b/gi, '$1 Costume')
    .replace(/\bDisfraz\b/gi, 'Costume')
    .replace(/\bClon \(Película\)/gi, 'Clone (Movie)')
    .replace(/\bAcorazado \(Película\)/gi, 'Armored (Movie)')
    .replace(/\bOscuro Apex\b/gi, 'Apex Shadow')
    .replace(/\bAño Nuevo\b/gi, "New Year's")
    .replace(/\bPrimavera\b/gi, 'Spring')
    .replace(/\bVerano\b/gi, 'Summer')
    .replace(/\bOtoño\b/gi, 'Fall')
    .replace(/\bInvierno\b/gi, 'Winter')
    .replace(/\bAniversario\b/gi, 'Anniversary')
    .replace(/\bAniv\./gi, 'Anniv.');
}

interface TradeMatchPanelProps {
  profile: TrainerProfile;
  myHundo: CategoryState;
  myShiny: CategoryState;
  myOffers: TradeOfferEntry[];
  luckyTrades: LuckyTradeEntry[];
  friendshipEntries?: FriendshipTrackerEntry[];
  selectedOwnerId?: string;
  dailySession?: DailyTradeSessionState;
  remoteMembers: Record<string, MemberSnapshot>;
  onChangeOffers: (next: TradeOfferEntry[]) => void;
  onChangeLuckyTrades: (next: LuckyTradeEntry[]) => void;
  onChangeDailySession?: (next: DailyTradeSessionState) => void;
  onOpenVivillonFinder?: () => void;
  onOpenPokedex?: () => void;
  onToast: (msg: string) => void;
}

export const TradeMatchPanel: React.FC<TradeMatchPanelProps> = ({
  profile,
  myHundo,
  myShiny,
  myOffers,
  luckyTrades,
  friendshipEntries = [],
  selectedOwnerId,
  dailySession,
  remoteMembers,
  onChangeOffers,
  onChangeLuckyTrades,
  onChangeDailySession,
  onOpenVivillonFinder,
  onOpenPokedex,
  onToast,
}) => {
  const { lang, isEn, t, strings } = useI18n();
  const [tab, setTab] = useState<'matches' | 'wanted' | 'offers' | 'lucky'>('matches');
  const [matchCategoryFilter, setMatchCategoryFilter] = useState<'all' | 'hundo' | 'shiny'>('all');
  const [selectedTradeFriendId, setSelectedTradeFriendId] = useState<string>(() =>
    selectedOwnerId && selectedOwnerId !== 'me' && remoteMembers[selectedOwnerId]
      ? selectedOwnerId
      : 'all'
  );
  const [wantedCategoryTab, setWantedCategoryTab] = useState<'hundo' | 'shiny'>(() =>
    myHundo.filter.dexEntries.length === 0 && myShiny.filter.dexEntries.length > 0
      ? 'shiny'
      : 'hundo'
  );
  const [wantedSearch, setWantedSearch] = useState('');
  const [friendship, setFriendship] = useState<FriendshipLevel>('best');
  const [manualFriendshipOverride, setManualFriendshipOverride] = useState(false);
  const [offerSearch, setOfferSearch] = useState('');
  const [offerShiny, setOfferShiny] = useState(false);

  const knownFriendshipByMemberId = useMemo(() => {
    const map: Record<string, { level: FriendshipLevel; entry: FriendshipTrackerEntry }> = {};
    for (const [id, member] of Object.entries(remoteMembers)) {
      const resolved = resolveKnownFriendshipForFriend(
        friendshipEntries,
        member.profile.username,
        id
      );
      if (resolved) {
        map[id] = resolved;
      }
    }
    return map;
  }, [remoteMembers, friendshipEntries]);

  const friendshipLevelByMemberId = useMemo(() => {
    const out: Record<string, FriendshipLevel> = {};
    for (const [id, info] of Object.entries(knownFriendshipByMemberId)) {
      out[id] = info.level;
    }
    // If a specific friend is selected and user explicitly changed the dropdown, honor their manual override
    if (selectedTradeFriendId !== 'all' && manualFriendshipOverride) {
      out[selectedTradeFriendId] = friendship;
    }
    return out;
  }, [knownFriendshipByMemberId, selectedTradeFriendId, manualFriendshipOverride, friendship]);

  // Sync with top-bar selected friend if it changes to an actual friend
  useEffect(() => {
    if (selectedOwnerId && selectedOwnerId !== 'me' && remoteMembers[selectedOwnerId]) {
      setSelectedTradeFriendId(selectedOwnerId);
      setManualFriendshipOverride(false);
    }
  }, [selectedOwnerId, remoteMembers]);

  // Automatically set the friendship dropdown to the selected friend's known level from XP tracker
  useEffect(() => {
    if (selectedTradeFriendId === 'all') return;
    const known = knownFriendshipByMemberId[selectedTradeFriendId];
    if (known && !manualFriendshipOverride) {
      setFriendship(known.level);
    }
  }, [selectedTradeFriendId, knownFriendshipByMemberId, manualFriendshipOverride]);

  const luckyDetectedFriends = useMemo(
    () =>
      Object.entries(knownFriendshipByMemberId)
        .filter(([, info]) => info.entry.isLuckyFriend)
        .map(([memberId, info]) => ({
          id: memberId,
          trainerName: remoteMembers[memberId]?.profile.username ?? info.entry.trainerName,
        })),
    [knownFriendshipByMemberId, remoteMembers]
  );

  const unregisteredCostumes = useMemo(() => {
    const activeCat = wantedCategoryTab === 'hundo' ? myHundo : myShiny;
    const all = [...(activeCat.customCostumes ?? []), ...DEFAULT_COSTUMES];
    return all.filter((c) => activeCat.costumeStatuses?.[c.id] === 'unregistered');
  }, [wantedCategoryTab, myHundo, myShiny]);

  // Lucky trade form
  const [luckyFriend, setLuckyFriend] = useState('');
  const [luckyMine, setLuckyMine] = useState('');
  const [luckyTheirs, setLuckyTheirs] = useState('');

  const matches = useMemo(
    () =>
      computeRoomTradeMatches({
        myHundo,
        myShiny,
        myOffers,
        remoteMembers,
        friendship,
        friendshipByFriendId: friendshipLevelByMemberId,
      }),
    [myHundo, myShiny, myOffers, remoteMembers, friendship, friendshipLevelByMemberId]
  );

  const visibleMatches = useMemo(
    () =>
      selectedTradeFriendId === 'all'
        ? matches
        : matches.filter((m) => m.friendId === selectedTradeFriendId),
    [matches, selectedTradeFriendId]
  );

  const myWantedHundoEntries = myHundo.filter.dexEntries;
  const myWantedShinyEntries = myShiny.filter.dexEntries;
  const totalWantedCount = myWantedHundoEntries.length + myWantedShinyEntries.length;

  const filteredWantedEntries = useMemo(() => {
    const source = wantedCategoryTab === 'hundo' ? myWantedHundoEntries : myWantedShinyEntries;
    const q = normalizeToken(wantedSearch);
    if (!q) return source;
    return source.filter((e) => {
      const sp = POKEDEX_BY_ID.get(e.dexId);
      if (String(e.dexId) === q || formatDexNumber(e.dexId).includes(q)) return true;
      if (sp && (normalizeToken(sp.name).includes(q) || getLocalizedSpeciesName(sp, 'ja').includes(wantedSearch.trim()))) return true;
      if (e.notes.some((n) => normalizeToken(n).includes(q))) return true;
      return false;
    });
  }, [wantedCategoryTab, myWantedHundoEntries, myWantedShinyEntries, wantedSearch]);

  const normalOffers = useMemo(() => myOffers.filter((o) => !o.shiny), [myOffers]);
  const shinyOffers = useMemo(() => myOffers.filter((o) => Boolean(o.shiny)), [myOffers]);

  const searchResults = useMemo(() => {
    const q = normalizeToken(offerSearch);
    if (!q) return [];
    return POKEDEX.filter(
      (p) =>
        normalizeToken(p.name).includes(q) ||
        getLocalizedSpeciesName(p, 'ja').includes(offerSearch.trim()) ||
        String(p.id) === q ||
        formatDexNumber(p.id).includes(q)
    ).slice(0, 6);
  }, [offerSearch]);

  const addOffer = (dexId: number) => {
    const exists = myOffers.some((o) => o.dexId === dexId && Boolean(o.shiny) === offerShiny);
    if (exists) {
      onToast(t('Ya está en tu lista de Ofrezco', 'Already in your Offers list'));
      return;
    }
    onChangeOffers([{ dexId, shiny: offerShiny, quantity: 1 }, ...myOffers]);
    setOfferSearch('');
    const sp = POKEDEX_BY_ID.get(dexId);
    onToast(
      t(
        `Añadido a Ofrezco: ${offerShiny ? '★ ' : ''}${sp?.name ?? `#${dexId}`}`,
        `Added to Offers: ${offerShiny ? '★ ' : ''}${sp?.name ?? `#${dexId}`}`
      )
    );
  };

  const removeOffer = (dexId: number, shiny: boolean) => {
    onChangeOffers(myOffers.filter((o) => !(o.dexId === dexId && Boolean(o.shiny) === shiny)));
  };

  const addLuckyTrade = (e: React.FormEvent) => {
    e.preventDefault();
    if (!luckyFriend.trim() || !luckyMine.trim() || !luckyTheirs.trim()) return;
    const item: LuckyTradeEntry = {
      id: `lucky-${Date.now()}`,
      friendName: luckyFriend.trim(),
      myOffer: luckyMine.trim(),
      theirOffer: luckyTheirs.trim(),
      completed: false,
      updatedAt: Date.now(),
    };
    onChangeLuckyTrades([item, ...luckyTrades]);
    setLuckyFriend('');
    setLuckyMine('');
    setLuckyTheirs('');
    onToast(
      t(
        `Intercambio con Suerte guardado con ${item.friendName}`,
        `Lucky Trade saved with ${item.friendName}`
      )
    );
  };

  const handleExportPng = () => {
    const theme = getTeamTheme(profile.team);
    downloadTradeCardPng({
      profile,
      wantedDexIds: myWantedHundoEntries.map((e) => e.dexId),
      wantedShinyDexIds: myWantedShinyEntries.map((e) => e.dexId),
      wantedCategoryLabel: t('Cienes 100%', 'Hundos 100%'),
      offers: myOffers,
      teamAccentHex: theme.accentHex,
    });
    onToast(
      t(
        'Infografía PNG de Busco (100% / Shinies) y Ofrezco exportada',
        'Wanted (100% / Shinies) & Offers PNG card exported'
      )
    );
  };

  const totalMatchesCount = matches.reduce((acc, m) => acc + m.totalMatches, 0);

  // Daily Trade Session (automatically resets when date rolls over & adapts to Friendship Fridays cap)
  const todayKey = getLocalDateKey();
  const specialCap = useMemo(
    () => getSpecialTradesCapForDate(new Date(), loadCachedBonusOverride()),
    []
  );
  const [localSession, setLocalSession] = useState<DailyTradeSessionState>({
    dateKey: todayKey,
    specialTradesDone: 0,
    dailyLimitCompleted: false,
    luckyCount: 0,
  });
  const activeSession: DailyTradeSessionState =
    dailySession && dailySession.dateKey === todayKey
      ? dailySession
      : localSession.dateKey === todayKey
      ? localSession
      : { dateKey: todayKey, specialTradesDone: 0, dailyLimitCompleted: false, luckyCount: 0 };

  const updateSession = (patch: Partial<DailyTradeSessionState>) => {
    const next: DailyTradeSessionState = { ...activeSession, ...patch, dateKey: todayKey };
    setLocalSession(next);
    onChangeDailySession?.(next);
  };

  const handleCopyFriendWantedSearch = async (friendId: string, friendName: string) => {
    const snap = remoteMembers[friendId];
    if (!snap) return;
    const hundoIds = snap.hundo?.filter?.dexEntries?.map((e) => e.dexId) ?? [];
    const shinyIds = snap.shiny?.filter?.dexEntries?.map((e) => e.dexId) ?? [];
    const ids = Array.from(
      new Set(
        matchCategoryFilter === 'hundo'
          ? hundoIds
          : matchCategoryFilter === 'shiny'
          ? shinyIds
          : [...hundoIds, ...shinyIds]
      )
    ).sort((a, b) => a - b);
    if (ids.length === 0) {
      onToast(
        t(
          `${friendName} no tiene Pokémon pendientes en esta categoría.`,
          `${friendName} has no wanted Pokémon in this category.`
        )
      );
      return;
    }
    const prefix =
      matchCategoryFilter === 'shiny'
        ? lang === 'ja'
          ? '色違い&'
          : isEn
            ? 'shiny&'
            : 'variocolor&'
        : '';
    const myPersonalTags = Array.from(
      new Set(
        (matchCategoryFilter === 'hundo'
          ? myHundo.filter.customTags
          : matchCategoryFilter === 'shiny'
            ? myShiny.filter.customTags
            : [...myHundo.filter.customTags, ...myShiny.filter.customTags]
        )
          .filter((tag) => !tag.startsWith('='))
          .map((tag) => tag.replace(/^!+/, '').trim())
          .filter(Boolean)
      )
    );
    const extraExclusions = myPersonalTags.map((tag) => `&!${tag}`).join('');
    const favExclude = lang === 'ja' ? '!おきにいり' : isEn ? '!favorite' : '!favorito';
    const query = `${prefix}${ids.join(',')}&!4*&${favExclude}${extraExclusions}`;
    await copyTextToClipboard(query);
    onToast(strings.trades.copiedGoSearch(friendName));
  };

  const filterMatchItems = (items: TradeMatchItem[]) => {
    if (matchCategoryFilter === 'hundo') return items.filter((i) => !i.shiny);
    if (matchCategoryFilter === 'shiny') return items.filter((i) => i.shiny);
    return items;
  };

  const renderMatchRow = (keyPrefix: string, m: TradeMatchItem) => {
    const spriteUrl =
      m.wantedNotes && m.wantedNotes.length > 0
        ? getSpeciesSpriteForNotes(m.dexId, m.wantedNotes, m.shiny)
        : null;
    const fallbackUrl = getPokemonSpriteUrl(m.dexId, m.shiny);
    return (
      <div
        key={`${keyPrefix}-${m.dexId}-${m.shiny}`}
        className="p-2.5 rounded-2xl bg-zinc-100 flex items-center justify-between gap-2 text-xs"
      >
        <div className="flex items-center gap-2 min-w-0">
          {spriteUrl ? (
            <img
              src={spriteUrl}
              alt={getLocalizedSpeciesNameById(m.dexId, lang, m.pokemonName)}
              loading="lazy"
              className="w-8 h-8 object-contain shrink-0"
              onError={(e) => {
                const el = e.currentTarget;
                if (el.src !== fallbackUrl) el.src = fallbackUrl;
              }}
            />
          ) : (
            <CreatureAvatar
              dexId={m.dexId}
              name={getLocalizedSpeciesNameById(m.dexId, lang, m.pokemonName)}
              shiny={m.shiny}
              className="w-8 h-8"
            />
          )}
          <div className="min-w-0">
            <div className="flex items-center gap-1.5 min-w-0">
              <span
                className={`px-1.5 py-0.5 rounded-full text-[9px] font-extrabold shrink-0 ${
                  m.shiny
                    ? 'bg-amber-500/20 text-amber-500'
                    : 'bg-indigo-500/20 text-indigo-400'
                }`}
              >
                {m.shiny ? '★ Shiny' : '100%'}
              </span>
              <span className="font-bold text-zinc-900 truncate">
                {getLocalizedSpeciesNameById(m.dexId, lang, m.pokemonName)}
              </span>
            </div>
            {m.wantedNotes && m.wantedNotes.length > 0 && (
              <div className="flex flex-wrap gap-1 mt-0.5">
                {m.wantedNotes.slice(0, 2).map((n) => (
                  <span key={n} className="text-[9px] font-mono text-zinc-500">
                    //{n}
                  </span>
                ))}
              </div>
            )}
          </div>
        </div>
        <span className="text-[10px] font-mono font-bold text-amber-400 shrink-0">
          {m.stardustRegistered.toLocaleString(getDateLocale(lang))} /{' '}
          {m.stardustUnregistered.toLocaleString(getDateLocale(lang))} {t('polvo', 'dust')}
        </span>
      </div>
    );
  };

  const renderSeparatedMatchGroup = (
    keyPrefix: string,
    headerLabel: string,
    headerClass: string,
    items: TradeMatchItem[]
  ) => {
    const filtered = filterMatchItems(items);
    if (filtered.length === 0) return null;
    const hundoItems = filtered.filter((i) => !i.shiny);
    const shinyItems = filtered.filter((i) => i.shiny);
    return (
      <div className="space-y-2">
        <div className={`text-[10px] font-extrabold uppercase tracking-wider ${headerClass}`}>
          {headerLabel} ({filtered.length})
        </div>
        {hundoItems.length > 0 && (
          <div className="space-y-1.5">
            <div className="text-[10px] font-bold text-indigo-400 px-1">
              {t('Cienes (100%)', 'Hundos (100%)')} · {hundoItems.length}
            </div>
            {hundoItems.map((m) => renderMatchRow(`${keyPrefix}-h`, m))}
          </div>
        )}
        {shinyItems.length > 0 && (
          <div className="space-y-1.5">
            <div className="text-[10px] font-bold text-amber-400 px-1">
              ★ Shinies · {shinyItems.length}
            </div>
            {shinyItems.map((m) => renderMatchRow(`${keyPrefix}-s`, m))}
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="space-y-3">
      {/* Daily Bonus Banner */}
      <DailyBonusBanner compact />

      {/* Header + Direct CTAs (Zero dead space) */}
      <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
        <div className="flex items-center justify-between gap-2">
          <div className="min-w-0">
            <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
              <ArrowLeftRight className="w-3.5 h-3.5 shrink-0" />
              {t('Intercambios y Match Automático', 'Trades & Auto-Match')}
            </div>
            <h2 className="text-base font-black text-zinc-900">
              {t(
                `${totalMatchesCount} coincidencias con amigos`,
                `${totalMatchesCount} ${totalMatchesCount === 1 ? 'match' : 'matches'} with friends`
              )}
            </h2>
          </div>
          <button
            type="button"
            onClick={handleExportPng}
            className="px-3 py-1.5 rounded-full team-btn text-xs font-extrabold flex items-center gap-1 shrink-0"
          >
            <Download className="w-3.5 h-3.5" />
            PNG
          </button>
        </div>

        {/* Direct Action Row */}
        <div className="flex items-center gap-1.5">
          <button
            type="button"
            onClick={() => setTab('offers')}
            className="flex-1 py-1.5 px-2.5 rounded-xl bg-zinc-100 text-zinc-900 text-[11px] font-extrabold flex items-center justify-center gap-1"
          >
            <Plus className="w-3.5 h-3.5 shrink-0" />
            {strings.trades.newOfferCta}
          </button>
          <button
            type="button"
            onClick={() => (onOpenPokedex ? onOpenPokedex() : setTab('wanted'))}
            className="flex-1 py-1.5 px-2.5 rounded-xl bg-zinc-100 text-zinc-900 text-[11px] font-extrabold flex items-center justify-center gap-1"
          >
            <Search className="w-3.5 h-3.5 shrink-0" />
            {strings.trades.newWantedCta}
          </button>
          {onOpenVivillonFinder && (
            <button
              type="button"
              onClick={onOpenVivillonFinder}
              className="py-1.5 px-2.5 rounded-xl bg-emerald-500/15 text-emerald-400 text-[11px] font-extrabold flex items-center justify-center gap-1 shrink-0"
            >
              <Bug className="w-3.5 h-3.5 shrink-0" />
              Vivillon
            </button>
          )}
        </div>

        {/* Quick Daily Trade Session Bar */}
        <div className="p-2.5 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 space-y-2">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[10.5px] font-extrabold uppercase tracking-wider text-zinc-500">
              {strings.trades.sessionTitle}
            </span>
            <label className="flex items-center gap-1.5 text-[11px] font-bold text-zinc-800 cursor-pointer">
              <input
                type="checkbox"
                checked={activeSession.dailyLimitCompleted}
                onChange={(e) => updateSession({ dailyLimitCompleted: e.target.checked })}
                className="accent-emerald-500 w-3.5 h-3.5"
              />
              {strings.trades.dailyLimitDone}
            </label>
          </div>
          <div className="flex items-center justify-between gap-2 text-[11px]">
            <div className="flex items-center gap-1.5">
              <span className="font-bold text-zinc-700">{strings.trades.specialTradesDone}:</span>
              <div className="flex items-center gap-1">
                {Array.from({ length: specialCap }, (_, idx) => {
                  const checked = idx < activeSession.specialTradesDone;
                  return (
                    <button
                      key={idx}
                      type="button"
                      aria-label={t(`Especial ${idx + 1}`, `Special ${idx + 1}`)}
                      onClick={() =>
                        updateSession({
                          specialTradesDone: checked ? idx : idx + 1,
                        })
                      }
                      className={`w-6 h-6 rounded-lg font-mono text-[10px] font-black transition ${
                        checked ? 'team-btn' : 'bg-white text-zinc-500 border border-zinc-200'
                      }`}
                    >
                      {idx + 1}
                    </button>
                  );
                })}
              </div>
            </div>
            <div className="flex items-center gap-1.5 shrink-0">
              <span className="font-bold text-amber-500">{t('★ Con Suerte:', '★ Lucky:')}</span>
              <button
                type="button"
                aria-label={t('Restar Con Suerte', 'Decrease Lucky count')}
                onClick={() =>
                  updateSession({ luckyCount: Math.max(0, activeSession.luckyCount - 1) })
                }
                className="w-6 h-6 rounded-lg bg-white text-zinc-700 font-black text-xs border border-zinc-200"
              >
                -
              </button>
              <span className="font-mono font-black text-zinc-900 min-w-[16px] text-center">
                {activeSession.luckyCount}
              </span>
              <button
                type="button"
                aria-label={t('Sumar Con Suerte', 'Increase Lucky count')}
                onClick={() => updateSession({ luckyCount: activeSession.luckyCount + 1 })}
                className="w-6 h-6 rounded-lg bg-amber-400/25 text-amber-500 font-black text-xs"
              >
                +
              </button>
            </div>
          </div>
        </div>

        <div className="grid grid-cols-4 gap-1 p-1 rounded-full bg-zinc-100">
          {(
            [
              ['matches', `${t('Matches', 'Matches')} (${totalMatchesCount})`],
              ['wanted', `${t('Busco', 'Wanted')} (${totalWantedCount})`],
              ['offers', `${t('Ofrezco', 'Offers')} (${myOffers.length})`],
              [
                'lucky',
                `${t('Suerte', 'Lucky')} (${luckyTrades.filter((l) => !l.completed).length})`,
              ],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              type="button"
              onClick={() => setTab(id)}
              className={`py-1.5 px-1 rounded-full text-[10px] font-extrabold transition truncate ${
                tab === id ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {/* TAB 1: AUTOMATIC MATCHES */}
      {tab === 'matches' && (
        <div className="space-y-3">
          <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
            {matches.length > 0 && (
              <div className="flex items-center gap-1.5 overflow-x-auto pb-0.5">
                <button
                  type="button"
                  onClick={() => {
                    setSelectedTradeFriendId('all');
                    setManualFriendshipOverride(false);
                  }}
                  className={`px-3 py-1 rounded-full text-[11px] font-bold border shrink-0 transition ${
                    selectedTradeFriendId === 'all'
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-500'
                  }`}
                >
                  {t('Todos', 'All')} ({matches.length})
                </button>
                {matches.map((m) => {
                  const known = knownFriendshipByMemberId[m.friendId];
                  const active = selectedTradeFriendId === m.friendId;
                  return (
                    <button
                      key={m.friendId}
                      type="button"
                      onClick={() => {
                        setSelectedTradeFriendId(m.friendId);
                        setManualFriendshipOverride(false);
                        if (known) setFriendship(known.level);
                      }}
                      className={`px-3 py-1 rounded-full text-[11px] font-bold border shrink-0 transition inline-flex items-center gap-1 ${
                        active
                          ? 'team-pill-active'
                          : 'bg-zinc-100 border-transparent text-zinc-600'
                      }`}
                    >
                      <span>{m.friendName}</span>
                      {known?.entry.isLuckyFriend && <span>✨</span>}
                    </button>
                  );
                })}
              </div>
            )}

            <div className="flex items-center justify-between gap-2">
              <span className="text-xs font-bold text-zinc-700 flex items-center gap-1.5 min-w-0">
                <Coins className="w-4 h-4 text-amber-400 shrink-0" />
                <span className="truncate">
                  {selectedTradeFriendId !== 'all' &&
                  knownFriendshipByMemberId[selectedTradeFriendId] &&
                  !manualFriendshipOverride
                    ? t('Amistad (auto):', 'Friendship (auto):')
                    : t('Amistad:', 'Friendship:')}
                </span>
              </span>
              <select
                aria-label={t('Nivel de amistad', 'Friendship level')}
                value={friendship}
                onChange={(e) => {
                  setFriendship(e.target.value as FriendshipLevel);
                  if (selectedTradeFriendId !== 'all') {
                    setManualFriendshipOverride(true);
                  }
                }}
                className="px-3 py-1.5 rounded-full bg-zinc-100 text-xs font-bold text-zinc-900 max-w-[65%]"
              >
                {(Object.keys(FRIENDSHIP_LABELS) as FriendshipLevel[]).map((lvl) => (
                  <option key={lvl} value={lvl}>
                    {getFriendshipLabel(lvl, lang)}
                  </option>
                ))}
              </select>
            </div>

            {friendship === 'forever' && (
              <div className="px-3 py-1.5 rounded-2xl bg-emerald-500/12 border border-emerald-500/30 text-[11px] font-semibold text-emerald-500 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 shrink-0" />
                {t(
                  'Intercambio remoto desbloqueado (nivel 5 completado) · Mismo polvo que 4★ y suelo IV 5/5/5',
                  'Remote trading unlocked (Level 5 reached) · Same dust cost as 4★ and 5/5/5 IV floor'
                )}
              </div>
            )}

            <div className="flex items-center gap-1.5">
              {(
                [
                  ['all', t('Todos', 'All')],
                  ['hundo', t('Cienes (100%)', 'Hundos (100%)')],
                  ['shiny', '★ Shinies'],
                ] as const
              ).map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  onClick={() => setMatchCategoryFilter(key)}
                  className={`px-3 py-1 rounded-full text-[11px] font-bold border transition ${
                    matchCategoryFilter === key
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-500'
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>
          </div>

          {visibleMatches.length === 0 ? (
            <div className="soft-card rounded-3xl p-6 text-center space-y-1.5">
              <div className="text-sm font-extrabold text-zinc-900">
                {t('Sin amigos añadidos aún', 'No friends added yet')}
              </div>
              <p className="text-xs text-zinc-500">
                {t(
                  'Tu lista de «Busco» ya se sincroniza automáticamente con tus códigos (Cienes 100% y Shinies). Añade tus repetidos en «Ofrezco» para cruzar coincidencias al instante.',
                  'Your "Wanted" list automatically syncs with your search codes (100% Hundos & Shinies). Add your spare Pokémon in "Offers" to cross-match instantly.'
                )}
              </p>
            </div>
          ) : (
            visibleMatches.map((friend) => {
              const giveCount = filterMatchItems(friend.iCanGiveThem).length;
              const getCount = filterMatchItems(friend.theyCanGiveMe).length;
              const directCount = giveCount + getCount;
              const known = knownFriendshipByMemberId[friend.friendId];
              const friendLevelLabel = getFriendshipLabel(friend.effectiveFriendship, lang);
              return (
                <div key={friend.friendId} className="soft-card rounded-3xl p-4 space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <div className="min-w-0">
                      <div className="flex items-center gap-1.5 flex-wrap">
                        <span className="text-sm font-black text-zinc-900 truncate">
                          {friend.friendName}
                        </span>
                        {known?.entry.isLuckyFriend && (
                          <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 border border-amber-500/40 text-[9.5px] font-extrabold">
                            ✨ {t('Suerte', 'Lucky')}
                          </span>
                        )}
                        {known && friend.effectiveFriendship === 'forever' && (
                          <span
                            className={`px-2 py-0.5 rounded-full border text-[9.5px] font-extrabold ${
                              isRemoteTradeAvailable(known.entry)
                                ? 'bg-sky-500/18 text-sky-400 border-sky-500/35'
                                : 'bg-zinc-100 text-zinc-500 border-zinc-200 line-through'
                            }`}
                          >
                            {isRemoteTradeAvailable(known.entry)
                              ? t('Remoto ✓', 'Remote ✓')
                              : t('Remoto usado', 'Remote used')}
                          </span>
                        )}
                      </div>
                      <div className="text-[11px] text-zinc-500">
                        {t(
                          `${directCount} coincidencias directas`,
                          `${directCount} direct ${directCount === 1 ? 'match' : 'matches'}`
                        )}
                        {friend.friendshipAutoDetected && (
                          <span className="text-emerald-500 font-bold">
                            {' '}
                            · {friendLevelLabel}
                          </span>
                        )}
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => void handleCopyFriendWantedSearch(friend.friendId, friend.friendName)}
                      className="px-2.5 py-1.5 rounded-full team-pill-active text-[10.5px] font-extrabold flex items-center gap-1 shrink-0"
                    >
                      <Copy className="w-3 h-3 shrink-0" />
                      {strings.trades.copyGoSearch}
                    </button>
                  </div>

                  {renderSeparatedMatchGroup(
                    `give-${friend.friendId}`,
                    t(
                      `Tú ofreces y ${friend.friendName} busca`,
                      `You offer & ${friend.friendName} wants`
                    ),
                    'text-emerald-500',
                    friend.iCanGiveThem
                  )}

                  {renderSeparatedMatchGroup(
                    `get-${friend.friendId}`,
                    t(
                      `${friend.friendName} ofrece y tú buscas`,
                      `${friend.friendName} offers & you want`
                    ),
                    'team-text',
                    friend.theyCanGiveMe
                  )}

                  {directCount === 0 && (
                    <div className="text-xs text-zinc-500">
                      {t(
                        'Sin coincidencias en esta categoría entre «Ofrezco» y «Busco».',
                        'No matches in this category between "Offers" and "Wanted".'
                      )}
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      )}

      {/* TAB 2: AUTOMATIC WANTED LIST (FROM CODES — CLEARLY SEPARATING CIENES 100% VS SHINIES) */}
      {tab === 'wanted' && (
        <div className="soft-card rounded-3xl p-4 space-y-3">
          <div className="space-y-1">
            <div className="text-xs font-extrabold text-zinc-900">
              {t(
                'Lo que buscas (automático desde tus códigos)',
                'What you want (auto-synced from your codes)'
              )}
            </div>
            <p className="text-[11px] text-zinc-500 leading-snug">
              {lang === 'ja' ? (
                <>
                  <strong>100%</strong>と<strong>色違い</strong>の検索コードで未所持のポケモンが自動反映されます。ここで編集する必要はなく、ポケモン図鑑で更新すると即座に同期されます。
                </>
              ) : isEn ? (
                <>
                  Auto-updated with what is missing in your <strong>Hundos (100%)</strong> and{' '}
                  <strong>Shinies</strong> search codes. No need to manage it here; edit your
                  missing entries in Pokédex and they will appear instantly.
                </>
              ) : (
                <>
                  Se actualiza solo con lo que te falta en tu código de <strong>Cienes (100%)</strong> y de{' '}
                  <strong>Shinies</strong>. No hace falta gestionarlo aquí; edita tus faltantes en Pokédex y
                  se reflejarán al instante.
                </>
              )}
            </p>
          </div>

          <div className="grid grid-cols-2 gap-1.5 p-1 rounded-full bg-zinc-100">
            <button
              type="button"
              onClick={() => setWantedCategoryTab('hundo')}
              className={`py-2 rounded-full text-xs font-extrabold transition ${
                wantedCategoryTab === 'hundo'
                  ? 'bg-indigo-600 text-white shadow-xs'
                  : 'text-zinc-500'
              }`}
            >
              {t('Cienes 100%', 'Hundos 100%')} ({myWantedHundoEntries.length})
            </button>
            <button
              type="button"
              onClick={() => setWantedCategoryTab('shiny')}
              className={`py-2 rounded-full text-xs font-extrabold transition ${
                wantedCategoryTab === 'shiny'
                  ? 'bg-amber-500 text-zinc-950 shadow-xs'
                  : 'text-zinc-500'
              }`}
            >
              ★ {t('Shinies', 'Shinies', '色違い')} ({myWantedShinyEntries.length})
            </button>
          </div>

          <div className="relative">
            <Search className="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={wantedSearch}
              onChange={(e) => setWantedSearch(e.target.value)}
              placeholder={t(
                `Filtrar en ${wantedCategoryTab === 'hundo' ? 'Cienes 100%' : 'Shinies'}...`,
                `Filter ${wantedCategoryTab === 'hundo' ? 'Hundos 100%' : 'Shinies'}...`
              )}
              className="w-full pl-9 pr-8 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
            {wantedSearch && (
              <button
                type="button"
                onClick={() => setWantedSearch('')}
                aria-label={t('Limpiar búsqueda', 'Clear search')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-zinc-400"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
          </div>

          {unregisteredCostumes.length > 0 && (
            <div className="p-2.5 rounded-2xl bg-amber-500/12 border border-amber-500/35 space-y-2">
              <div className="text-[11px] font-extrabold text-amber-400 flex items-center justify-between gap-2">
                <span>
                  {t(
                    `★ Disfraces sin registrar (${unregisteredCostumes.length})`,
                    `★ Unregistered Costumes (${unregisteredCostumes.length})`
                  )}
                </span>
                <span className="text-[10px] font-normal text-zinc-500">
                  {t('Prioridad intercambio', 'Trade priority')}
                </span>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {unregisteredCostumes.slice(0, 18).map((c) => {
                  const icon = getCostumeIconUrl(c, wantedCategoryTab === 'shiny');
                  const displayCostumeName = translateCostumeName(c.costumeName, lang);
                  return (
                    <span
                      key={c.id}
                      className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-white border border-amber-500/35 text-[10px] font-bold text-zinc-900"
                    >
                      {icon && (
                        <img
                          src={icon}
                          alt={displayCostumeName}
                          className="w-4 h-4 object-contain"
                        />
                      )}
                      <span>
                        {getLocalizedSpeciesNameById(c.dexId, lang, c.pokemonName)} · {displayCostumeName}
                      </span>
                    </span>
                  );
                })}
              </div>
            </div>
          )}

          {filteredWantedEntries.length === 0 ? (
            <div className="text-xs text-zinc-500 text-center py-5">
              {wantedSearch
                ? t('Sin resultados con esa búsqueda.', 'No results matching your search.')
                : t(
                    `No tienes Pokémon pendientes en tu código de ${
                      wantedCategoryTab === 'hundo' ? 'Cienes (100%)' : 'Shinies'
                    }.`,
                    `You have no pending Pokémon in your ${
                      wantedCategoryTab === 'hundo' ? 'Hundos (100%)' : 'Shinies'
                    } code.`
                  )}
            </div>
          ) : (
            <div className="grid grid-cols-3 gap-2">
              {filteredWantedEntries.slice(0, 90).map((entry) => {
                const sp = POKEDEX_BY_ID.get(entry.dexId);
                const isShiny = wantedCategoryTab === 'shiny';
                const spriteUrl = getSpeciesSpriteForNotes(entry.dexId, entry.notes, isShiny);
                const fallbackUrl = getPokemonSpriteUrl(entry.dexId, isShiny);
                return (
                  <div
                    key={`${wantedCategoryTab}-${entry.dexId}`}
                    className={`p-2 rounded-2xl border flex flex-col items-center text-center ${
                      isShiny
                        ? 'bg-amber-500/8 border-amber-500/30'
                        : 'bg-indigo-500/8 border-indigo-500/30'
                    }`}
                  >
                    <div className="w-full flex items-center justify-between text-[9px] font-mono font-bold text-zinc-500">
                      <span>#{formatDexNumber(entry.dexId)}</span>
                      <span className={isShiny ? 'text-amber-500' : 'text-indigo-400'}>
                        {isShiny ? '★' : '100%'}
                      </span>
                    </div>
                    <img
                      src={spriteUrl}
                      alt={getLocalizedSpeciesNameById(entry.dexId, lang, sp?.name)}
                      loading="lazy"
                      className="w-14 h-14 object-contain"
                      onError={(e) => {
                        const el = e.currentTarget;
                        if (el.src !== fallbackUrl) el.src = fallbackUrl;
                      }}
                    />
                    <div className="text-[11px] font-bold text-zinc-900 truncate w-full">
                      {getLocalizedSpeciesNameById(entry.dexId, lang, sp?.name)}
                    </div>
                    {entry.notes.length > 0 && (
                      <div className="flex flex-wrap justify-center gap-0.5 mt-0.5">
                        {entry.notes.slice(0, 2).map((n) => (
                          <span
                            key={n}
                            className="px-1.5 rounded-full team-pill-active text-[9px] font-mono font-semibold"
                          >
                            //{n}
                          </span>
                        ))}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          )}

          {filteredWantedEntries.length > 90 && (
            <div className="text-[11px] text-zinc-500 text-center">
              {t(
                `Mostrando 90 de ${filteredWantedEntries.length} (usa el buscador para filtrar)`,
                `Showing 90 of ${filteredWantedEntries.length} (use search to filter)`
              )}
            </div>
          )}
        </div>
      )}

      {/* TAB 3: MY OFFERS (USER-MANAGED, CLEARLY SEPARATED INTO NORMAL/100% VS SHINIES) */}
      {tab === 'offers' && (
        <div className="soft-card rounded-3xl p-4 space-y-3">
          <div className="flex items-center gap-2">
            <div className="relative flex-1">
              <Search className="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={offerSearch}
                onChange={(e) => setOfferSearch(e.target.value)}
                placeholder={t('Añadir Pokémon que ofreces...', 'Add Pokémon you offer...')}
                className="w-full pl-9 pr-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
              />
            </div>
            <button
              type="button"
              onClick={() => setOfferShiny((v) => !v)}
              className={`px-3 py-2 rounded-full text-xs font-extrabold border flex items-center gap-1 ${
                offerShiny
                  ? 'bg-amber-100 text-amber-700 border-amber-400/50'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              <Sparkles className="w-3.5 h-3.5" />
              Shiny
            </button>
          </div>

          {searchResults.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              {searchResults.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => addOffer(p.id)}
                  className="px-3 py-1.5 rounded-full team-pill-active border text-xs font-bold flex items-center gap-1"
                >
                  <Plus className="w-3 h-3" />
                  {offerShiny ? '★ ' : ''}#{formatDexNumber(p.id)} {p.name}
                </button>
              ))}
            </div>
          )}

          {myOffers.length === 0 ? (
            <div className="text-xs text-zinc-500 text-center py-4">
              {t(
                'Aún no has añadido Pokémon en tu lista de «Ofrezco para cambiar».',
                'You have not added any Pokémon to your "Offers for trade" list yet.'
              )}
            </div>
          ) : (
            <div className="space-y-3">
              {normalOffers.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[10px] font-extrabold uppercase tracking-wider text-indigo-400">
                    {t(
                      `Para Cienes / Normales (${normalOffers.length})`,
                      `For Hundos / Regular (${normalOffers.length})`
                    )}
                  </div>
                  <div className="grid grid-cols-3 gap-2">
                    {normalOffers.map((o) => {
                      const sp = POKEDEX_BY_ID.get(o.dexId);
                      return (
                        <div
                          key={`${o.dexId}-n`}
                          className="p-2 rounded-2xl bg-zinc-100 border border-indigo-500/25 flex flex-col items-center relative"
                        >
                          <button
                            type="button"
                            onClick={() => removeOffer(o.dexId, false)}
                            aria-label={t(
                              `Quitar ${sp?.name ?? o.dexId}`,
                              `Remove ${sp?.name ?? o.dexId}`
                            )}
                            className="absolute top-1 right-1 p-1 text-zinc-400 hover:text-rose-500"
                          >
                            <Trash2 className="w-3 h-3" />
                          </button>
                          <CreatureAvatar dexId={o.dexId} name={sp?.name ?? ''} shiny={false} className="w-14 h-14" />
                          <div className="text-[11px] font-bold text-zinc-900 truncate w-full text-center mt-1">
                            {sp?.name ?? `#${o.dexId}`}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              )}

              {shinyOffers.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[10px] font-extrabold uppercase tracking-wider text-amber-400">
                    {t(
                      `★ Shinies que ofreces (${shinyOffers.length})`,
                      `★ Shinies you offer (${shinyOffers.length})`
                    )}
                  </div>
                  <div className="grid grid-cols-3 gap-2">
                    {shinyOffers.map((o) => {
                      const sp = POKEDEX_BY_ID.get(o.dexId);
                      return (
                        <div
                          key={`${o.dexId}-s`}
                          className="p-2 rounded-2xl bg-zinc-100 border border-amber-500/30 flex flex-col items-center relative"
                        >
                          <button
                            type="button"
                            onClick={() => removeOffer(o.dexId, true)}
                            aria-label={t(
                              `Quitar ${sp?.name ?? o.dexId}`,
                              `Remove ${sp?.name ?? o.dexId}`
                            )}
                            className="absolute top-1 right-1 p-1 text-zinc-400 hover:text-rose-500"
                          >
                            <Trash2 className="w-3 h-3" />
                          </button>
                          <CreatureAvatar dexId={o.dexId} name={sp?.name ?? ''} shiny={true} className="w-14 h-14" />
                          <div className="text-[11px] font-bold text-zinc-900 truncate w-full text-center mt-1">
                            ★ {sp?.name ?? `#${o.dexId}`}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* TAB 4: LUCKY TRADES */}
      {tab === 'lucky' && (
        <div className="space-y-3">
          {luckyDetectedFriends.length > 0 && (
            <div className="soft-card rounded-3xl p-3.5 space-y-2">
              <div className="text-[11px] font-extrabold text-amber-400">
                ✨ {t('Amigos conectados con Suerte:', 'Connected Lucky Friends:')}
              </div>
              <div className="flex flex-wrap gap-1.5">
                {luckyDetectedFriends.map((f) => (
                  <button
                    key={f.id}
                    type="button"
                    onClick={() => setLuckyFriend(f.trainerName)}
                    className="px-2.5 py-1 rounded-full bg-amber-500/15 border border-amber-500/35 text-amber-400 text-[11px] font-extrabold"
                  >
                    ✨ {f.trainerName}
                  </button>
                ))}
              </div>
            </div>
          )}

          <form onSubmit={addLuckyTrade} className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="text-xs font-extrabold text-amber-400 flex items-center gap-1.5">
              <Sparkles className="w-4 h-4" />
              {t('Registrar Intercambio con Suerte pactado', 'Log planned Lucky Trade')}
            </div>
            <input
              type="text"
              value={luckyFriend}
              onChange={(e) => setLuckyFriend(e.target.value)}
              placeholder={t('Nombre del amigo con Suerte', 'Lucky Friend name')}
              className="w-full px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
              required
            />
            <div className="grid grid-cols-2 gap-2">
              <input
                type="text"
                value={luckyMine}
                onChange={(e) => setLuckyMine(e.target.value)}
                placeholder={t('Yo doy (ej: Rayquaza ★)', 'I give (e.g. Rayquaza ★)')}
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
                required
              />
              <input
                type="text"
                value={luckyTheirs}
                onChange={(e) => setLuckyTheirs(e.target.value)}
                placeholder={t('Me da (ej: Mewtwo ★)', 'They give (e.g. Mewtwo ★)')}
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
                required
              />
            </div>
            <button type="submit" className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold">
              {t('Añadir intercambio con Suerte', 'Add Lucky Trade')}
            </button>
          </form>

          {luckyTrades.map((lt) => (
            <div
              key={lt.id}
              className={`soft-card rounded-3xl p-3.5 flex items-center justify-between gap-2 ${
                lt.completed ? 'opacity-55' : ''
              }`}
            >
              <div className="min-w-0">
                <div className="text-xs font-black text-amber-400">{lt.friendName}</div>
                <div className="text-xs text-zinc-900 font-bold mt-0.5">
                  {lt.myOffer} ⇄ {lt.theirOffer}
                </div>
              </div>
              <div className="flex items-center gap-1.5 shrink-0">
                <button
                  type="button"
                  onClick={() =>
                    onChangeLuckyTrades(
                      luckyTrades.map((x) =>
                        x.id === lt.id ? { ...x, completed: !x.completed } : x
                      )
                    )
                  }
                  className={`px-2.5 py-1.5 rounded-full text-[11px] font-bold flex items-center gap-1 ${
                    lt.completed ? 'bg-emerald-100 text-emerald-700' : 'bg-zinc-100 text-zinc-700'
                  }`}
                >
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  {lt.completed ? t('Hecho', 'Done') : t('Pendiente', 'Pending')}
                </button>
                <button
                  type="button"
                  aria-label={t('Eliminar intercambio con Suerte', 'Delete Lucky Trade')}
                  onClick={() => onChangeLuckyTrades(luckyTrades.filter((x) => x.id !== lt.id))}
                  className="p-1.5 text-zinc-400 hover:text-rose-500"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
