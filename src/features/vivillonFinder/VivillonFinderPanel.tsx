import React, { useEffect, useMemo, useState } from 'react';
import {
  Bug,
  Copy,
  Check,
  UserPlus,
  EyeOff,
  RefreshCw,
  AlertCircle,
  ShieldCheck,
  RotateCcw,
  ChevronDown,
  ChevronUp,
} from 'lucide-react';
import { VIVILLON_PATTERNS, getVivillonSpriteUrl } from '../../data/vivillon';
import { ES_STRINGS } from '../../i18n/es';
import { getBackendProvider } from '../../services/backend/BackendRegistry';
import type { VivillonDirectoryEntry } from '../../services/backend/BackendTypes';
import { copyTextToClipboard, formatFriendCode } from '../../services/storageService';
import type {
  BackendMode,
  CategoryState,
  DirectFriendEntry,
  TradeOfferEntry,
  TrainerProfile,
} from '../../types/appTypes';
import { buildVivillonDirectoryView } from './vivillonFinderEngine';

interface VivillonFinderPanelProps {
  profile: TrainerProfile;
  myHundo: CategoryState;
  myShiny: CategoryState;
  myOffers: TradeOfferEntry[];
  directFriends: DirectFriendEntry[];
  hiddenUserIds: string[];
  activeRoomCode: string;
  backendMode?: BackendMode;
  customBackendUrl?: string;
  onAddDirectFriend: (friend: DirectFriendEntry) => void;
  onHideUser: (profileId: string) => void;
  onRestoreHidden: () => void;
  onOpenProfile: () => void;
  onToast: (msg: string) => void;
}

const COLLECTIBLE_PATTERNS = VIVILLON_PATTERNS.slice(0, 18);

export const VivillonFinderPanel: React.FC<VivillonFinderPanelProps> = ({
  profile,
  myHundo,
  myShiny,
  myOffers,
  directFriends,
  hiddenUserIds,
  activeRoomCode,
  backendMode,
  customBackendUrl,
  onAddDirectFriend,
  onHideUser,
  onRestoreHidden,
  onOpenProfile,
  onToast,
}) => {
  const [selectedPatterns, setSelectedPatterns] = useState<string[]>([]);
  const [showPatternGrid, setShowPatternGrid] = useState(false);
  const [entries, setEntries] = useState<VivillonDirectoryEntry[]>([]);
  const [loading, setLoading] = useState(false);
  const [copiedId, setCopiedId] = useState<string | null>(null);

  const togglePattern = (patternId: string) => {
    setSelectedPatterns((prev) =>
      prev.includes(patternId) ? prev.filter((id) => id !== patternId) : [...prev, patternId]
    );
  };

  const selectMissingPatterns = () => {
    const missing = COLLECTIBLE_PATTERNS.filter(
      (p) => !myHundo.filter.excludedVivillon?.[p.id]
    ).map((p) => p.id);
    setSelectedPatterns(missing);
    onToast(
      missing.length > 0
        ? `Seleccionados ${missing.length} motivos de Vivillon que te faltan`
        : '¡Ya tienes los 18 motivos coleccionables!'
    );
  };

  const provider = useMemo(
    () => getBackendProvider(backendMode, customBackendUrl),
    [backendMode, customBackendUrl]
  );

  const loadDirectory = async () => {
    setLoading(true);
    try {
      const list = await provider.vivillonDirectory.fetchDirectory();
      setEntries(list);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadDirectory();
  }, [provider]);

  const handlePublishMine = async () => {
    if (!profile.vivillonPatternId) {
      onToast('Configura primero tu motivo de Vivillon en tu Perfil.');
      onOpenProfile();
      return;
    }
    const primaryCode = profile.friendCodes?.[0]?.code ?? '';
    const ok = await provider.vivillonDirectory.publishEntry(
      {
        profileId: profile.id,
        username: profile.username,
        vivillonPatternId: profile.vivillonPatternId,
        friendCode: primaryCode,
        wantedHundoDexIds: myHundo.filter.dexEntries.map((e) => e.dexId).slice(0, 120),
        wantedShinyDexIds: myShiny.filter.dexEntries.map((e) => e.dexId).slice(0, 120),
        offerDexIds: myOffers.map((o) => o.dexId).slice(0, 120),
        directRoomCode: activeRoomCode,
        lastActiveAt: Date.now(),
      },
      true
    );
    onToast(ok ? 'Tu ficha en el Buscador de Vivillon se ha actualizado.' : 'Guardada en caché local.');
    void loadDirectory();
  };

  const friendIdSet = useMemo(() => new Set(directFriends.map((f) => f.id)), [directFriends]);

  const visibleTrainers = useMemo(
    () =>
      buildVivillonDirectoryView({
        entries,
        myProfileId: profile.id,
        myHundo,
        myShiny,
        myOffers,
        patternFilter: selectedPatterns,
        hiddenUserIds,
      }),
    [entries, profile.id, myHundo, myShiny, myOffers, selectedPatterns, hiddenUserIds]
  );

  const patternById = useMemo(
    () => new Map(COLLECTIBLE_PATTERNS.map((p) => [p.id, p])),
    []
  );

  const handleCopyCode = async (profileId: string, rawCode: string) => {
    const digits = rawCode.replace(/\D/g, '');
    if (!digits) {
      onToast('Este entrenador no ha añadido código de amigo todavía.');
      return;
    }
    await copyTextToClipboard(digits);
    setCopiedId(profileId);
    onToast(`Código copiado: ${formatFriendCode(digits)}`);
    setTimeout(() => setCopiedId(null), 1500);
  };

  return (
    <div className="space-y-3">
      {/* Header Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-9 h-9 rounded-2xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center shrink-0">
              <Bug className="w-5 h-5" />
            </div>
            <div className="min-w-0">
              <h2 className="text-sm font-black text-zinc-900">{ES_STRINGS.vivillonFinder.title}</h2>
              <p className="text-[11px] text-zinc-500 leading-snug">
                {ES_STRINGS.vivillonFinder.subtitle}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={() => void loadDirectory()}
            aria-label="Actualizar directorio"
            className="p-2 rounded-full bg-zinc-100 text-zinc-700 shrink-0"
          >
            <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
          </button>
        </div>

        {/* Privacy notice + Opt-in quick action */}
        <div className="flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-2xl bg-zinc-100 text-[11px] border border-zinc-200/70">
          <div className="flex items-center gap-1.5 text-zinc-700 min-w-0 flex-1">
            <ShieldCheck className="w-4 h-4 text-emerald-500 shrink-0" />
            <span className="leading-snug">
              {profile.vivillonDirectoryOptIn
                ? 'Tu ficha es visible por motivo de Vivillon (sin ubicación)'
                : 'Tu perfil está oculto en el buscador'}
            </span>
          </div>
          {profile.vivillonDirectoryOptIn ? (
            <button
              type="button"
              onClick={() => void handlePublishMine()}
              className="px-3 py-1.5 rounded-full team-btn text-[10.5px] font-extrabold shrink-0"
            >
              {ES_STRINGS.vivillonFinder.publishNow}
            </button>
          ) : (
            <button
              type="button"
              onClick={onOpenProfile}
              className="px-3 py-1.5 rounded-full bg-zinc-200 text-zinc-900 text-[10.5px] font-extrabold shrink-0"
            >
              Activar en Perfil
            </button>
          )}
        </div>

        {/* High-Visibility Multi-Select Vivillon Pattern Selector (ZERO country/location) */}
        <div className="space-y-2">
          <div className="flex flex-wrap items-center justify-between gap-1.5">
            <div className="flex items-center gap-1.5 flex-wrap">
              <button
                type="button"
                onClick={() => setSelectedPatterns([])}
                className={`px-3 py-1 rounded-full text-[11px] font-bold border transition ${
                  selectedPatterns.length === 0
                    ? 'segmented-active border-transparent'
                    : 'bg-zinc-200 border-zinc-300 text-zinc-900'
                }`}
              >
                Todos ({COLLECTIBLE_PATTERNS.length})
              </button>
              <button
                type="button"
                onClick={selectMissingPatterns}
                className="px-3 py-1 rounded-full text-[11px] font-bold bg-emerald-500/15 border border-emerald-500/35 text-emerald-400 transition"
              >
                Los que me faltan
              </button>
              {selectedPatterns.length > 0 && (
                <span className="text-[10.5px] font-bold team-text">
                  {selectedPatterns.length} seleccionado{selectedPatterns.length === 1 ? '' : 's'}
                </span>
              )}
            </div>
            <button
              type="button"
              onClick={() => setShowPatternGrid((v) => !v)}
              className="px-2.5 py-1 rounded-full bg-zinc-200/80 text-zinc-800 text-[10.5px] font-bold inline-flex items-center gap-1"
            >
              <span>{showPatternGrid ? 'Ocultar motivos' : 'Elegir motivos'}</span>
              {showPatternGrid ? (
                <ChevronUp className="w-3.5 h-3.5" />
              ) : (
                <ChevronDown className="w-3.5 h-3.5" />
              )}
            </button>
          </div>

          {showPatternGrid && (
            <div className="grid grid-cols-3 sm:grid-cols-4 gap-1.5">
              {COLLECTIBLE_PATTERNS.map((pat) => {
                const selected = selectedPatterns.includes(pat.id);
                return (
                  <button
                    key={pat.id}
                    type="button"
                    onClick={() => togglePattern(pat.id)}
                    className={`px-2 py-1.5 rounded-xl text-[11px] font-bold border flex items-center gap-1.5 transition text-left active:scale-95 ${
                      selected
                        ? 'team-pill-active shadow-xs'
                        : 'bg-zinc-100 border-zinc-200/80 text-zinc-800 hover:border-zinc-300'
                    }`}
                  >
                    <img
                      src={getVivillonSpriteUrl(pat, false)}
                      alt={pat.name}
                      loading="lazy"
                      className="w-6 h-6 object-contain shrink-0"
                    />
                    <span className="truncate leading-tight">{pat.name}</span>
                  </button>
                );
              })}
            </div>
          )}
        </div>
      </div>

      {/* Trainer Cards (Compact single-view cards) */}
      {visibleTrainers.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center space-y-2">
          <div className="text-xs font-bold text-zinc-700">{ES_STRINGS.vivillonFinder.emptyList}</div>
          <p className="text-[11px] text-zinc-500">
            Los perfiles con más de 30 días de inactividad se retiran automáticamente y se republicarán al volver a abrir la app.
          </p>
        </div>
      ) : (
        <div className="space-y-2">
          {visibleTrainers.map((item) => {
            const { entry, isInactive, offersMatchingMyWants, wantsMatchingMyOffers } = item;
            const pat = patternById.get(entry.vivillonPatternId);
            const alreadyFriend = friendIdSet.has(entry.profileId);
            const hasCompat = offersMatchingMyWants > 0 || wantsMatchingMyOffers > 0;

            return (
              <div
                key={entry.profileId}
                className={`soft-card rounded-2xl p-3.5 space-y-2.5 border ${
                  isInactive ? 'opacity-75 border-amber-500/30' : 'border-zinc-200/70'
                }`}
              >
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2.5 min-w-0">
                    {pat ? (
                      <img
                        src={getVivillonSpriteUrl(pat, false)}
                        alt={pat.name}
                        loading="lazy"
                        className="w-9 h-9 object-contain shrink-0 rounded-xl bg-zinc-100 p-1"
                      />
                    ) : (
                      <div className="w-9 h-9 rounded-xl bg-zinc-100 flex items-center justify-center shrink-0">
                        <Bug className="w-4 h-4 text-emerald-500" />
                      </div>
                    )}
                    <div className="min-w-0">
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span className="text-xs font-black text-zinc-900 truncate">
                          {entry.username}
                        </span>
                        <span className="px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 text-[10px] font-bold shrink-0">
                          {pat?.name ?? entry.vivillonPatternId}
                        </span>
                      </div>
                      <div className="text-[11px] font-mono text-zinc-500 mt-0.5">
                        {entry.friendCode ? formatFriendCode(entry.friendCode) : 'Sin código de amigo'}
                      </div>
                    </div>
                  </div>

                  <button
                    type="button"
                    onClick={() => onHideUser(entry.profileId)}
                    aria-label={ES_STRINGS.vivillonFinder.hideUser}
                    title={ES_STRINGS.vivillonFinder.hideUser}
                    className="p-1.5 rounded-full text-zinc-400 hover:text-rose-500 shrink-0"
                  >
                    <EyeOff className="w-3.5 h-3.5" />
                  </button>
                </div>

                {/* Compatibility & Activity Row */}
                <div className="flex flex-wrap items-center gap-1.5 text-[10.5px]">
                  {isInactive && (
                    <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 font-bold flex items-center gap-1">
                      <AlertCircle className="w-3 h-3" />
                      {ES_STRINGS.vivillonFinder.inactiveBadge}
                    </span>
                  )}
                  {hasCompat ? (
                    <>
                      {offersMatchingMyWants > 0 && (
                        <span className="px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 font-bold">
                          {ES_STRINGS.vivillonFinder.compatOffers(offersMatchingMyWants)}
                        </span>
                      )}
                      {wantsMatchingMyOffers > 0 && (
                        <span className="px-2 py-0.5 rounded-full team-pill-active font-bold">
                          {ES_STRINGS.vivillonFinder.compatWants(wantsMatchingMyOffers)}
                        </span>
                      )}
                    </>
                  ) : (
                    <span className="text-zinc-500">{ES_STRINGS.vivillonFinder.noCompat}</span>
                  )}
                </div>

                {/* 1-Tap Actions */}
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={() => void handleCopyCode(entry.profileId, entry.friendCode)}
                    className="flex-1 py-2 px-3 rounded-xl bg-zinc-100 text-zinc-900 text-xs font-bold flex items-center justify-center gap-1.5"
                  >
                    {copiedId === entry.profileId ? (
                      <Check className="w-3.5 h-3.5 text-emerald-500" />
                    ) : (
                      <Copy className="w-3.5 h-3.5" />
                    )}
                    {ES_STRINGS.vivillonFinder.copyFriendCode}
                  </button>
                  <button
                    type="button"
                    disabled={alreadyFriend}
                    onClick={() => {
                      const pairRoom =
                        entry.directRoomCode ||
                        `AMIGO-${[profile.id, entry.profileId].sort().join('-').slice(0, 12).toUpperCase()}`;
                      onAddDirectFriend({
                        id: entry.profileId,
                        username: entry.username,
                        roomCode: pairRoom,
                        vivillonPatternId: entry.vivillonPatternId,
                        friendCode: entry.friendCode,
                        addedAt: Date.now(),
                      });
                      onToast(`${entry.username} añadido a tus Amigos`);
                    }}
                    className={`flex-1 py-2 px-3 rounded-xl text-xs font-extrabold flex items-center justify-center gap-1.5 ${
                      alreadyFriend
                        ? 'bg-emerald-500/15 text-emerald-400'
                        : 'team-btn'
                    }`}
                  >
                    <UserPlus className="w-3.5 h-3.5" />
                    {alreadyFriend
                      ? ES_STRINGS.vivillonFinder.alreadyFriend
                      : ES_STRINGS.vivillonFinder.addToFriends}
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {hiddenUserIds.length > 0 && (
        <div className="flex items-center justify-between px-3 py-2 rounded-2xl bg-zinc-100 text-[11px] text-zinc-500">
          <span>{ES_STRINGS.vivillonFinder.hiddenCount(hiddenUserIds.length)}</span>
          <button
            type="button"
            onClick={onRestoreHidden}
            className="font-bold text-zinc-800 flex items-center gap-1"
          >
            <RotateCcw className="w-3 h-3" />
            {ES_STRINGS.vivillonFinder.restoreHidden}
          </button>
        </div>
      )}
    </div>
  );
};
