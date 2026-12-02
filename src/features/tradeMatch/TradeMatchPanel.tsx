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
} from 'lucide-react';
import { POKEDEX, POKEDEX_BY_ID, formatDexNumber } from '../../data/pokedex';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import {
  FRIENDSHIP_LABELS,
  computeRoomTradeMatches,
} from './TradeMatchEngine';
import { downloadTradeCardPng } from './TradeCardExporter';
import type {
  CategoryState,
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
  remoteMembers: Record<string, MemberSnapshot>;
  onChangeOffers: (next: TradeOfferEntry[]) => void;
  onChangeLuckyTrades: (next: LuckyTradeEntry[]) => void;
  onToast: (msg: string) => void;
}

export const TradeMatchPanel: React.FC<TradeMatchPanelProps> = ({
  profile,
  myHundo,
  myShiny,
  myOffers,
  luckyTrades,
  remoteMembers,
  onChangeOffers,
  onChangeLuckyTrades,
  onToast,
}) => {
  const [tab, setTab] = useState<'matches' | 'offers' | 'lucky'>('matches');
  const [friendship, setFriendship] = useState<FriendshipLevel>('best');
  const [offerSearch, setOfferSearch] = useState('');
  const [offerShiny, setOfferShiny] = useState(false);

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
      wantedDexIds: myHundo.filter.dexEntries.map((e) => e.dexId),
      wantedCategoryLabel: 'Cienes 100%',
      offers: myOffers,
      teamAccentHex: theme.accentHex,
    });
    onToast('Infografía PNG de Busco / Ofrezco exportada');
  };

  const totalMatchesCount = matches.reduce((acc, m) => acc + m.totalMatches, 0);

  return (
    <div className="space-y-3.5">
      {/* Header card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-center justify-between gap-2">
          <div>
            <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
              <ArrowLeftRight className="w-3.5 h-3.5" />
              Intercambios y Match Automático
            </div>
            <h2 className="text-base font-black text-zinc-900">
              {totalMatchesCount} coincidencias en sala
            </h2>
          </div>
          <button
            type="button"
            onClick={handleExportPng}
            className="px-3.5 py-2 rounded-full team-btn text-xs font-extrabold flex items-center gap-1.5 shrink-0"
          >
            <Download className="w-3.5 h-3.5" />
            Tarjeta PNG
          </button>
        </div>

        <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
          {(
            [
              ['matches', `Matches (${totalMatchesCount})`],
              ['offers', `Ofrezco (${myOffers.length})`],
              ['lucky', `Suerte (${luckyTrades.filter((l) => !l.completed).length})`],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              type="button"
              onClick={() => setTab(id)}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition ${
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
          <div className="soft-card rounded-3xl p-3.5 flex items-center justify-between gap-2">
            <span className="text-xs font-bold text-zinc-700 flex items-center gap-1.5">
              <Coins className="w-4 h-4 text-amber-400" />
              Nivel de amistad:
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

          {matches.length === 0 ? (
            <div className="soft-card rounded-3xl p-6 text-center space-y-1.5">
              <div className="text-sm font-extrabold text-zinc-900">Sin amigos en sala aún</div>
              <p className="text-xs text-zinc-500">
                Invita a tus amigos a la sala y añade tus repetidos en la pestaña «Ofrezco» para cruzar coincidencias automáticamente.
              </p>
            </div>
          ) : (
            matches.map((friend) => (
              <div key={friend.friendId} className="soft-card rounded-3xl p-4 space-y-3">
                <div className="flex items-center justify-between">
                  <div>
                    <div className="text-sm font-black text-zinc-900">{friend.friendName}</div>
                    <div className="text-[11px] text-zinc-500">
                      {friend.totalMatches} coincidencias directas
                    </div>
                  </div>
                </div>

                {friend.iCanGiveThem.length > 0 && (
                  <div className="space-y-1.5">
                    <div className="text-[10px] font-extrabold uppercase tracking-wider text-emerald-500">
                      Tú ofreces y {friend.friendName} busca ({friend.iCanGiveThem.length})
                    </div>
                    {friend.iCanGiveThem.map((m) => (
                      <div
                        key={`give-${m.dexId}-${m.shiny}`}
                        className="p-2.5 rounded-2xl bg-zinc-100 flex items-center justify-between gap-2 text-xs"
                      >
                        <div className="flex items-center gap-2 min-w-0">
                          <CreatureAvatar dexId={m.dexId} name={m.pokemonName} shiny={m.shiny} className="w-8 h-8" />
                          <span className="font-bold text-zinc-900 truncate">
                            {m.shiny ? '★ ' : ''}
                            {m.pokemonName}
                          </span>
                        </div>
                        <span className="text-[10px] font-mono font-bold text-amber-400 shrink-0">
                          {m.stardustRegistered.toLocaleString('es-ES')} / {m.stardustUnregistered.toLocaleString('es-ES')} polvo
                        </span>
                      </div>
                    ))}
                  </div>
                )}

                {friend.theyCanGiveMe.length > 0 && (
                  <div className="space-y-1.5">
                    <div className="text-[10px] font-extrabold uppercase tracking-wider team-text">
                      {friend.friendName} ofrece y tú buscas ({friend.theyCanGiveMe.length})
                    </div>
                    {friend.theyCanGiveMe.map((m) => (
                      <div
                        key={`get-${m.dexId}-${m.shiny}`}
                        className="p-2.5 rounded-2xl bg-zinc-100 flex items-center justify-between gap-2 text-xs"
                      >
                        <div className="flex items-center gap-2 min-w-0">
                          <CreatureAvatar dexId={m.dexId} name={m.pokemonName} shiny={m.shiny} className="w-8 h-8" />
                          <span className="font-bold text-zinc-900 truncate">
                            {m.shiny ? '★ ' : ''}
                            {m.pokemonName}
                          </span>
                        </div>
                        <span className="text-[10px] font-mono font-bold text-amber-400 shrink-0">
                          {m.stardustRegistered.toLocaleString('es-ES')} / {m.stardustUnregistered.toLocaleString('es-ES')} polvo
                        </span>
                      </div>
                    ))}
                  </div>
                )}

                {friend.totalMatches === 0 && (
                  <div className="text-xs text-zinc-500">
                    Sin coincidencias todavía entre vuestras listas de «Ofrezco» y «Busco».
                  </div>
                )}
              </div>
            ))
          )}
        </div>
      )}

      {/* TAB 2: MY OFFERS */}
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
                offerShiny ? 'bg-amber-100 text-amber-700 border-amber-400/50' : 'bg-zinc-100 border-transparent text-zinc-500'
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
                  #{formatDexNumber(p.id)} {p.name}
                </button>
              ))}
            </div>
          )}

          {myOffers.length === 0 ? (
            <div className="text-xs text-zinc-500 text-center py-4">
              Aún no has añadido Pokémon en tu lista de «Ofrezco para cambiar».
            </div>
          ) : (
            <div className="grid grid-cols-3 gap-2">
              {myOffers.map((o) => {
                const sp = POKEDEX_BY_ID.get(o.dexId);
                return (
                  <div
                    key={`${o.dexId}-${o.shiny ? 's' : 'n'}`}
                    className="p-2 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex flex-col items-center relative"
                  >
                    <button
                      type="button"
                      onClick={() => removeOffer(o.dexId, Boolean(o.shiny))}
                      aria-label={`Quitar ${sp?.name ?? o.dexId}`}
                      className="absolute top-1 right-1 p-1 text-zinc-400 hover:text-rose-500"
                    >
                      <Trash2 className="w-3 h-3" />
                    </button>
                    <CreatureAvatar dexId={o.dexId} name={sp?.name ?? ''} shiny={Boolean(o.shiny)} className="w-14 h-14" />
                    <div className="text-[11px] font-bold text-zinc-900 truncate w-full text-center mt-1">
                      {o.shiny ? '★ ' : ''}
                      {sp?.name ?? `#${o.dexId}`}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* TAB 3: LUCKY TRADES */}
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
