import React, { useMemo, useState } from 'react';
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
import { POKEDEX, POKEDEX_BY_ID, formatDexNumber, getPokemonSpriteUrl } from '../../data/pokedex';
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
import { ES_STRINGS, getAppLanguage, getStrings } from '../../i18n/es';
import { copyTextToClipboard } from '../../services/storageService';
import {
  FRIENDSHIP_LABELS,
  computeRoomTradeMatches,
  type TradeMatchItem,
} from './TradeMatchEngine';
import { downloadTradeCardPng } from './TradeCardExporter';
import type {
  CategoryState,
  DailyTradeSessionState,
  FriendshipLevel,
  LuckyTradeEntry,
  MemberSnapshot,
  TradeOfferEntry,
  TrainerProfile,
} from '../../types/appTypes';
import { getTeamTheme } from '../../theme/teamTheme';

interface TradeMatchPanelProps {
  profile: TrainerProfile;
  myHundo: CategoryState;
  myShiny: CategoryState;
  myOffers: TradeOfferEntry[];
  luckyTrades: LuckyTradeEntry[];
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
  dailySession,
  remoteMembers,
  onChangeOffers,
  onChangeLuckyTrades,
  onChangeDailySession,
  onOpenVivillonFinder,
  onOpenPokedex,
  onToast,
}) => {
  const [tab, setTab] = useState<'matches' | 'wanted' | 'offers' | 'lucky'>('matches');
  const [matchCategoryFilter, setMatchCategoryFilter] = useState<'all' | 'hundo' | 'shiny'>('all');
  const [wantedCategoryTab, setWantedCategoryTab] = useState<'hundo' | 'shiny'>(() =>
    myHundo.filter.dexEntries.length === 0 && myShiny.filter.dexEntries.length > 0
      ? 'shiny'
      : 'hundo'
  );
  const [wantedSearch, setWantedSearch] = useState('');
  const [friendship, setFriendship] = useState<FriendshipLevel>('best');
  const [offerSearch, setOfferSearch] = useState('');
  const [offerShiny, setOfferShiny] = useState(false);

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
      }),
    [myHundo, myShiny, myOffers, remoteMembers, friendship]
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
      if (sp && normalizeToken(sp.name).includes(q)) return true;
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
        String(p.id) === q ||
        formatDexNumber(p.id).includes(q)
    ).slice(0, 6);
  }, [offerSearch]);

  const addOffer = (dexId: number) => {
    const exists = myOffers.some((o) => o.dexId === dexId && Boolean(o.shiny) === offerShiny);
    if (exists) {
      onToast('Ya está en tu lista de Ofrezco');
      return;
    }
    onChangeOffers([{ dexId, shiny: offerShiny, quantity: 1 }, ...myOffers]);
    setOfferSearch('');
    const sp = POKEDEX_BY_ID.get(dexId);
    onToast(`Añadido a Ofrezco: ${offerShiny ? '★ ' : ''}${sp?.name ?? `#${dexId}`}`);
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
    onToast(`Intercambio con Suerte guardado con ${item.friendName}`);
  };

  const handleExportPng = () => {
    const theme = getTeamTheme(profile.team);
    downloadTradeCardPng({
      profile,
      wantedDexIds: myWantedHundoEntries.map((e) => e.dexId),
      wantedShinyDexIds: myWantedShinyEntries.map((e) => e.dexId),
      wantedCategoryLabel: 'Cienes 100%',
      offers: myOffers,
      teamAccentHex: theme.accentHex,
    });
    onToast('Infografía PNG de Busco (100% / Shinies) y Ofrezco exportada');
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
      onToast(`${friendName} no tiene Pokémon pendientes en esta categoría.`);
      return;
    }
    const isEn = getAppLanguage() === 'en';
    const prefix = matchCategoryFilter === 'shiny' ? (isEn ? 'shiny&' : 'variocolor&') : '';
    const myPersonalTags = Array.from(
      new Set(
        (matchCategoryFilter === 'hundo'
          ? myHundo.filter.customTags
          : matchCategoryFilter === 'shiny'
            ? myShiny.filter.customTags
            : [...myHundo.filter.customTags, ...myShiny.filter.customTags]
        )
          .filter((t) => !t.startsWith('='))
          .map((t) => t.replace(/^!+/, '').trim())
          .filter(Boolean)
      )
    );
    const extraExclusions = myPersonalTags.map((t) => `&!${t}`).join('');
    const favExclude = isEn ? '!favorite' : '!favorito';
    const query = `${prefix}${ids.join(',')}&!4*&${favExclude}${extraExclusions}`;
    await copyTextToClipboard(query);
    onToast(getStrings().trades.copiedGoSearch(friendName));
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
              alt={m.pokemonName}
              loading="lazy"
              className="w-8 h-8 object-contain shrink-0"
              onError={(e) => {
                const el = e.currentTarget;
                if (el.src !== fallbackUrl) el.src = fallbackUrl;
              }}
            />
          ) : (
            <CreatureAvatar dexId={m.dexId} name={m.pokemonName} shiny={m.shiny} className="w-8 h-8" />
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
              <span className="font-bold text-zinc-900 truncate">{m.pokemonName}</span>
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
          {m.stardustRegistered.toLocaleString('es-ES')} / {m.stardustUnregistered.toLocaleString('es-ES')} polvo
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
              Cienes (100%) · {hundoItems.length}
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
              Intercambios y Match Automático
            </div>
            <h2 className="text-base font-black text-zinc-900">
              {totalMatchesCount} coincidencias con amigos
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
            {ES_STRINGS.trades.newOfferCta}
          </button>
          <button
            type="button"
            onClick={() => (onOpenPokedex ? onOpenPokedex() : setTab('wanted'))}
            className="flex-1 py-1.5 px-2.5 rounded-xl bg-zinc-100 text-zinc-900 text-[11px] font-extrabold flex items-center justify-center gap-1"
          >
            <Search className="w-3.5 h-3.5 shrink-0" />
            {ES_STRINGS.trades.newWantedCta}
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
              {ES_STRINGS.trades.sessionTitle}
            </span>
            <label className="flex items-center gap-1.5 text-[11px] font-bold text-zinc-800 cursor-pointer">
              <input
                type="checkbox"
                checked={activeSession.dailyLimitCompleted}
                onChange={(e) => updateSession({ dailyLimitCompleted: e.target.checked })}
                className="accent-emerald-500 w-3.5 h-3.5"
              />
              {ES_STRINGS.trades.dailyLimitDone}
            </label>
          </div>
          <div className="flex items-center justify-between gap-2 text-[11px]">
            <div className="flex items-center gap-1.5">
              <span className="font-bold text-zinc-700">{ES_STRINGS.trades.specialTradesDone}:</span>
              <div className="flex items-center gap-1">
                {Array.from({ length: specialCap }, (_, idx) => {
                  const checked = idx < activeSession.specialTradesDone;
                  return (
                    <button
                      key={idx}
                      type="button"
                      aria-label={`Especial ${idx + 1}`}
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
              <span className="font-bold text-amber-500">★ Con Suerte:</span>
              <button
                type="button"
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
              ['matches', `Matches (${totalMatchesCount})`],
              ['wanted', `Busco (${totalWantedCount})`],
              ['offers', `Ofrezco (${myOffers.length})`],
              ['lucky', `Suerte (${luckyTrades.filter((l) => !l.completed).length})`],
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
            <div className="flex items-center justify-between gap-2">
              <span className="text-xs font-bold text-zinc-700 flex items-center gap-1.5">
                <Coins className="w-4 h-4 text-amber-400" />
                Amistad (5 niveles):
              </span>
              <select
                aria-label="Nivel de amistad"
                value={friendship}
                onChange={(e) => setFriendship(e.target.value as FriendshipLevel)}
                className="px-3 py-1.5 rounded-full bg-zinc-100 text-xs font-bold text-zinc-900"
              >
                {(Object.keys(FRIENDSHIP_LABELS) as FriendshipLevel[]).map((lvl) => (
                  <option key={lvl} value={lvl}>
                    {FRIENDSHIP_LABELS[lvl]}
                  </option>
                ))}
              </select>
            </div>

            {friendship === 'forever' && (
              <div className="px-3 py-1.5 rounded-2xl bg-emerald-500/12 border border-emerald-500/30 text-[11px] font-semibold text-emerald-500 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 shrink-0" />
                Intercambio remoto desbloqueado · Mismo polvo que 4★ y suelo IV 5/5/5
              </div>
            )}

            <div className="flex items-center gap-1.5">
              {(
                [
                  ['all', 'Todos'],
                  ['hundo', 'Cienes (100%)'],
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

          {matches.length === 0 ? (
            <div className="soft-card rounded-3xl p-6 text-center space-y-1.5">
              <div className="text-sm font-extrabold text-zinc-900">Sin amigos añadidos aún</div>
              <p className="text-xs text-zinc-500">
                Tu lista de «Busco» ya se sincroniza automáticamente con tus códigos (Cienes 100% y Shinies). Añade tus repetidos en «Ofrezco» para cruzar coincidencias al instante.
              </p>
            </div>
          ) : (
            matches.map((friend) => {
              const giveCount = filterMatchItems(friend.iCanGiveThem).length;
              const getCount = filterMatchItems(friend.theyCanGiveMe).length;
              return (
                <div key={friend.friendId} className="soft-card rounded-3xl p-4 space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <div className="min-w-0">
                      <div className="text-sm font-black text-zinc-900 truncate">{friend.friendName}</div>
                      <div className="text-[11px] text-zinc-500">
                        {giveCount + getCount} coincidencias directas
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => void handleCopyFriendWantedSearch(friend.friendId, friend.friendName)}
                      className="px-2.5 py-1.5 rounded-full team-pill-active text-[10.5px] font-extrabold flex items-center gap-1 shrink-0"
                    >
                      <Copy className="w-3 h-3 shrink-0" />
                      {ES_STRINGS.trades.copyGoSearch}
                    </button>
                  </div>

                  {renderSeparatedMatchGroup(
                    `give-${friend.friendId}`,
                    `Tú ofreces y ${friend.friendName} busca`,
                    'text-emerald-500',
                    friend.iCanGiveThem
                  )}

                  {renderSeparatedMatchGroup(
                    `get-${friend.friendId}`,
                    `${friend.friendName} ofrece y tú buscas`,
                    'team-text',
                    friend.theyCanGiveMe
                  )}

                  {giveCount + getCount === 0 && (
                    <div className="text-xs text-zinc-500">
                      Sin coincidencias en esta categoría entre «Ofrezco» y «Busco».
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
              Lo que buscas (automático desde tus códigos)
            </div>
            <p className="text-[11px] text-zinc-500 leading-snug">
              Se actualiza solo con lo que te falta en tu código de <strong>Cienes (100%)</strong> y de <strong>Shinies</strong>. No hace falta gestionarlo aquí; edita tus faltantes en Pokédex y se reflejarán al instante.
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
              Cienes 100% ({myWantedHundoEntries.length})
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
              ★ Shinies ({myWantedShinyEntries.length})
            </button>
          </div>

          <div className="relative">
            <Search className="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={wantedSearch}
              onChange={(e) => setWantedSearch(e.target.value)}
              placeholder={`Filtrar en ${wantedCategoryTab === 'hundo' ? 'Cienes 100%' : 'Shinies'}...`}
              className="w-full pl-9 pr-8 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
            {wantedSearch && (
              <button
                type="button"
                onClick={() => setWantedSearch('')}
                aria-label="Limpiar búsqueda"
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-zinc-400"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
          </div>

          {unregisteredCostumes.length > 0 && (
            <div className="p-2.5 rounded-2xl bg-amber-500/12 border border-amber-500/35 space-y-2">
              <div className="text-[11px] font-extrabold text-amber-400 flex items-center justify-between gap-2">
                <span>★ Disfraces sin registrar ({unregisteredCostumes.length})</span>
                <span className="text-[10px] font-normal text-zinc-500">Prioridad intercambio</span>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {unregisteredCostumes.slice(0, 18).map((c) => {
                  const icon = getCostumeIconUrl(c, wantedCategoryTab === 'shiny');
                  return (
                    <span
                      key={c.id}
                      className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-white border border-amber-500/35 text-[10px] font-bold text-zinc-900"
                    >
                      {icon && (
                        <img src={icon} alt={c.costumeName} className="w-4 h-4 object-contain" />
                      )}
                      <span>
                        {c.pokemonName} · {c.costumeName}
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
                ? 'Sin resultados con esa búsqueda.'
                : `No tienes Pokémon pendientes en tu código de ${
                    wantedCategoryTab === 'hundo' ? 'Cienes (100%)' : 'Shinies'
                  }.`}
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
                      alt={sp?.name ?? `#${entry.dexId}`}
                      loading="lazy"
                      className="w-14 h-14 object-contain"
                      onError={(e) => {
                        const el = e.currentTarget;
                        if (el.src !== fallbackUrl) el.src = fallbackUrl;
                      }}
                    />
                    <div className="text-[11px] font-bold text-zinc-900 truncate w-full">
                      {sp?.name ?? `#${entry.dexId}`}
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
              Mostrando 90 de {filteredWantedEntries.length} (usa el buscador para filtrar)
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
                placeholder="Añadir Pokémon que ofreces..."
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
              Aún no has añadido Pokémon en tu lista de «Ofrezco para cambiar».
            </div>
          ) : (
            <div className="space-y-3">
              {normalOffers.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[10px] font-extrabold uppercase tracking-wider text-indigo-400">
                    Para Cienes / Normales ({normalOffers.length})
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
                            aria-label={`Quitar ${sp?.name ?? o.dexId}`}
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
                    ★ Shinies que ofreces ({shinyOffers.length})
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
                            aria-label={`Quitar ${sp?.name ?? o.dexId}`}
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
          <form onSubmit={addLuckyTrade} className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="text-xs font-extrabold text-amber-400 flex items-center gap-1.5">
              <Sparkles className="w-4 h-4" />
              Registrar Intercambio con Suerte pactado
            </div>
            <input
              type="text"
              value={luckyFriend}
              onChange={(e) => setLuckyFriend(e.target.value)}
              placeholder="Nombre del amigo con Suerte"
              className="w-full px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
              required
            />
            <div className="grid grid-cols-2 gap-2">
              <input
                type="text"
                value={luckyMine}
                onChange={(e) => setLuckyMine(e.target.value)}
                placeholder="Yo doy (ej: Rayquaza ★)"
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
                required
              />
              <input
                type="text"
                value={luckyTheirs}
                onChange={(e) => setLuckyTheirs(e.target.value)}
                placeholder="Me da (ej: Mewtwo ★)"
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
                required
              />
            </div>
            <button type="submit" className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold">
              Añadir intercambio con Suerte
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
                  {lt.completed ? 'Hecho' : 'Pendiente'}
                </button>
                <button
                  type="button"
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
