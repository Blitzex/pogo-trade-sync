import React, { useMemo, useState } from 'react';
import {
  X,
  Users,
  Copy,
  Share2,
  UserPlus,
  Search,
  Trash2,
  Check,
  Wifi,
  Bug,
  Clock,
} from 'lucide-react';
import { VIVILLON_PATTERNS } from '../../data/vivillon';
import { copyTextToClipboard, shareTextNative } from '../../services/storageService';
import { getFriendPresenceInfo } from '../../sync/presenceHelper';
import type {
  DirectFriendEntry,
  MemberSnapshot,
  SavedRoomEntry,
  SyncRoomConfig,
  TrainerProfile,
} from '../../types/appTypes';
import type { ConnectionState } from '../../sync/syncEngine';
import type { ServerFriendRecord } from '../../services/friendsSyncService';

interface RoomManagementModalProps {
  open: boolean;
  roomConfig: SyncRoomConfig;
  savedRooms: SavedRoomEntry[];
  myFriendCode: string;
  serverFriends?: ServerFriendRecord[];
  directFriends?: DirectFriendEntry[];
  activeProfile: TrainerProfile;
  remoteMembers: Record<string, MemberSnapshot>;
  connectionState: ConnectionState;
  connectionMessage: string;
  onSelectRoom: (cfg: SyncRoomConfig, label?: string) => void;
  onRenameRoom?: (code: string, newLabel: string) => void;
  onDeleteRoom: (code: string) => void;
  onAddFriendByQuery?: (query: string) => Promise<{ ok: boolean; message?: string }>;
  onRemoveFriend?: (targetNormalizedUsername: string, friendId?: string) => Promise<void>;
  onSelectMemberToView: (memberId: string | 'me') => void;
  onClose: () => void;
  onToast: (msg: string) => void;
}

export const RoomManagementModal: React.FC<RoomManagementModalProps> = ({
  open,
  myFriendCode,
  serverFriends = [],
  directFriends = [],
  activeProfile,
  remoteMembers,
  connectionState,
  connectionMessage,
  onAddFriendByQuery,
  onRemoveFriend,
  onSelectMemberToView,
  onClose,
  onToast,
}) => {
  const [tab, setTab] = useState<'friends' | 'add'>('friends');
  const [friendSearch, setFriendSearch] = useState('');
  const [addQueryInput, setAddQueryInput] = useState('');
  const [addingBusy, setAddingBusy] = useState(false);
  const [addError, setAddError] = useState<string | null>(null);
  const [copiedCode, setCopiedCode] = useState(false);

  const liveRemoteEntries = useMemo(() => Object.entries(remoteMembers), [remoteMembers]);

  // Combine yourself + synced server friends + live remote snapshots + any pending legacy friends
  const combinedFriends = useMemo(() => {
    const items: Array<{
      key: string;
      liveMemberId?: string;
      normalizedUsername: string;
      directFriendId?: string;
      username: string;
      trainerLevel?: number;
      city?: string;
      vivillonPatternId?: string;
      tradeSyncFriendCode?: string;
      pogoFriendCode?: string;
      isMe: boolean;
      isSynced: boolean;
      isOnline: boolean;
      presenceLabel?: string;
    }> = [
      {
        key: 'me',
        liveMemberId: 'me',
        normalizedUsername: activeProfile.username.trim().toLowerCase(),
        username: activeProfile.username,
        trainerLevel: activeProfile.trainerLevel,
        city: activeProfile.city,
        vivillonPatternId: activeProfile.vivillonPatternId,
        tradeSyncFriendCode: myFriendCode || undefined,
        pogoFriendCode: activeProfile.friendCodes?.[0]?.code,
        isMe: true,
        isSynced: true,
        isOnline: true,
      },
    ];

    const seenNames = new Set<string>([activeProfile.username.trim().toLowerCase()]);

    // 1. Live remote snapshots (already synced on server)
    for (const [memberId, snap] of liveRemoteEntries) {
      const normName = snap.profile.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      const pres = getFriendPresenceInfo(snap);
      const sf = serverFriends.find((x) => x.normalizedUsername === normName || x.profileId === snap.profile.id);
      const df = directFriends.find((d) => d.username.trim().toLowerCase() === normName || d.id === snap.profile.id);
      items.push({
        key: `live-${memberId}`,
        liveMemberId: memberId,
        normalizedUsername: sf?.normalizedUsername ?? normName,
        directFriendId: df?.id ?? snap.profile.id,
        username: snap.profile.username,
        trainerLevel: snap.profile.trainerLevel,
        city: snap.profile.city,
        vivillonPatternId: snap.profile.vivillonPatternId ?? df?.vivillonPatternId,
        tradeSyncFriendCode: sf?.friendCode,
        pogoFriendCode: snap.profile.friendCodes?.[0]?.code ?? sf?.pogoFriendCode ?? df?.friendCode,
        isMe: false,
        isSynced: true,
        isOnline: pres.isOnline,
        presenceLabel: pres.label,
      });
    }

    // 2. Server friends whose snapshot hasn't arrived yet
    for (const sf of serverFriends) {
      const normName = sf.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      items.push({
        key: `sf-${sf.normalizedUsername}`,
        normalizedUsername: sf.normalizedUsername,
        directFriendId: sf.profileId,
        username: sf.username,
        tradeSyncFriendCode: sf.friendCode,
        pogoFriendCode: sf.pogoFriendCode || undefined,
        isMe: false,
        isSynced: false,
        isOnline: false,
        presenceLabel: 'Pendiente de abrir la app para subir su lista',
      });
    }

    // 3. Pending local direct friends (e.g. from legacy pre-server version who haven't updated yet)
    for (const df of directFriends) {
      const normName = df.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      items.push({
        key: `df-${df.id}`,
        normalizedUsername: normName,
        directFriendId: df.id,
        username: df.username,
        vivillonPatternId: df.vivillonPatternId,
        pogoFriendCode: df.friendCode,
        isMe: false,
        isSynced: false,
        isOnline: false,
        presenceLabel: 'Aún no ha actualizado al nuevo servidor',
      });
    }

    const q = friendSearch.trim().toLowerCase();
    if (!q) return items;
    return items.filter(
      (f) =>
        f.username.toLowerCase().includes(q) ||
        (f.city || '').toLowerCase().includes(q) ||
        (f.tradeSyncFriendCode || '').includes(q)
    );
  }, [activeProfile, myFriendCode, liveRemoteEntries, serverFriends, directFriends, friendSearch]);

  if (!open) return null;

  const friendsCount = Math.max(0, combinedFriends.length - 1);
  const displayFriendCode = myFriendCode || 'Conectando...';

  const handleCopyMyCode = async () => {
    if (!myFriendCode) {
      onToast('Esperando conexión con el servidor para generar tu código...');
      return;
    }
    await copyTextToClipboard(myFriendCode);
    setCopiedCode(true);
    onToast(`Tu código de amigo ${myFriendCode} copiado`);
    setTimeout(() => setCopiedCode(false), 1500);
  };

  const handleShareMyCode = async () => {
    if (!myFriendCode) {
      onToast('Esperando conexión con el servidor...');
      return;
    }
    const msg = `Agrégame como amigo en TradeSync PG con mi código: ${myFriendCode} (o buscando @${activeProfile.username})`;
    await shareTextNative('Mi código de amigo en TradeSync PG', msg);
    onToast('Código listo para compartir');
  };

  const handleAddFriendSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const clean = addQueryInput.trim();
    if (clean.length < 2) {
      setAddError('Introduce un código de amigo (XXXX-XXXX), @usuario o código de Pokémon GO.');
      return;
    }
    setAddError(null);
    setAddingBusy(true);
    try {
      const res = onAddFriendByQuery
        ? await onAddFriendByQuery(clean)
        : { ok: false, message: 'No disponible sin conexión.' };
      if (!res.ok) {
        setAddError(res.message || 'No se encontró ese entrenador.');
        return;
      }
      setAddQueryInput('');
      setTab('friends');
      onToast(res.message || 'Amigo añadido correctamente');
    } finally {
      setAddingBusy(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label="Mis Amigos"
    >
      <div className="w-full max-w-md rounded-3xl soft-card overflow-hidden flex flex-col max-h-[90vh]">
        {/* Header */}
        <div className="px-5 py-4 border-b border-zinc-200/80 flex items-center justify-between gap-2">
          <div className="min-w-0 flex-1">
            <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
              <Wifi className="w-3 h-3" />
              {connectionState === 'live' ? 'Sincronizado en vivo' : connectionMessage}
            </div>
            <h2 className="text-base font-black text-zinc-900 truncate">Mis Amigos</h2>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Cerrar amigos"
            className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* My Clean 8-digit Friend Code Card (never truncated!) */}
        <div className="px-4 pt-3 pb-2 space-y-2.5">
          <div className="p-3.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <div>
                <div className="text-[10px] text-zinc-500 font-bold uppercase tracking-wider">
                  Tu código de amigo
                </div>
                <div className="text-xl font-mono font-black team-text tracking-widest mt-0.5 select-all">
                  {displayFriendCode}
                </div>
              </div>
              <div className="text-right">
                <div className="text-[10px] text-zinc-500 font-semibold">O por nick</div>
                <div className="text-xs font-extrabold text-zinc-800">@{activeProfile.username}</div>
              </div>
            </div>
            <div className="grid grid-cols-2 gap-2">
              <button
                type="button"
                onClick={() => void handleCopyMyCode()}
                className="py-2 rounded-xl bg-zinc-200 text-zinc-900 text-xs font-bold flex items-center justify-center gap-1.5"
              >
                {copiedCode ? <Check className="w-3.5 h-3.5 text-emerald-500" /> : <Copy className="w-3.5 h-3.5" />}
                {copiedCode ? 'Copiado' : 'Copiar código'}
              </button>
              <button
                type="button"
                onClick={() => void handleShareMyCode()}
                className="py-2 rounded-xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
              >
                <Share2 className="w-3.5 h-3.5" />
                Compartir
              </button>
            </div>
          </div>

          {/* Subtabs */}
          <div className="grid grid-cols-2 gap-1 p-1 rounded-full bg-zinc-100">
            <button
              type="button"
              onClick={() => setTab('friends')}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition ${
                tab === 'friends' ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              Mis Amigos ({friendsCount})
            </button>
            <button
              type="button"
              onClick={() => setTab('add')}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition ${
                tab === 'add' ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              + Añadir amigo
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="px-4 pb-4 overflow-y-auto space-y-2.5 flex-1">
          {tab === 'friends' && (
            <>
              {friendsCount > 3 && (
                <div className="relative">
                  <Search className="w-3.5 h-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
                  <input
                    type="text"
                    value={friendSearch}
                    onChange={(e) => setFriendSearch(e.target.value)}
                    placeholder="Buscar amigo por nombre o código..."
                    className="w-full pl-8 pr-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
                  />
                </div>
              )}

              {combinedFriends.map((f) => {
                const viv = VIVILLON_PATTERNS.find((v) => v.id === f.vivillonPatternId);
                return (
                  <div
                    key={f.key}
                    className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <div className="min-w-0">
                        <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                          {!f.isMe && (
                            <span
                              className={`w-2 h-2 rounded-full shrink-0 ${
                                f.isOnline
                                  ? 'bg-emerald-500'
                                  : f.isSynced
                                    ? 'bg-zinc-400'
                                    : 'bg-amber-400'
                              }`}
                            />
                          )}
                          <span className="truncate">{f.username}</span>
                          {f.isMe && (
                            <span className="text-[9px] px-1.5 py-0.5 rounded-full team-pill-active border shrink-0">
                              Tú
                            </span>
                          )}
                          {f.trainerLevel && (
                            <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                              Nv. {f.trainerLevel}
                            </span>
                          )}
                        </div>
                        <div className="text-[11px] text-zinc-500 flex items-center gap-2 mt-0.5 flex-wrap">
                          {!f.isSynced && !f.isMe ? (
                            <span className="inline-flex items-center gap-1 text-amber-500 font-semibold">
                              <Clock className="w-3 h-3" /> {f.presenceLabel}
                            </span>
                          ) : (
                            <span>{f.presenceLabel || f.city || 'Listas sincronizadas'}</span>
                          )}
                          {viv && (
                            <span className="inline-flex items-center gap-0.5 text-emerald-500 font-semibold">
                              <Bug className="w-3 h-3" /> {viv.name}
                            </span>
                          )}
                        </div>
                      </div>
                      <div className="flex items-center gap-1 shrink-0">
                        <button
                          type="button"
                          onClick={() => {
                            if (f.liveMemberId) {
                              onSelectMemberToView(f.liveMemberId);
                              onClose();
                            } else {
                              onToast(
                                `${f.username} aún no ha actualizado la app al servidor nuevo. Su lista aparecerá automáticamente cuando la abra.`
                              );
                            }
                          }}
                          className={`px-3 py-1.5 rounded-full text-[11px] font-bold ${
                            f.liveMemberId
                              ? 'team-btn'
                              : 'bg-zinc-200 text-zinc-500'
                          }`}
                        >
                          {f.liveMemberId ? 'Ver lista' : 'Pendiente'}
                        </button>
                        {!f.isMe && onRemoveFriend && (
                          <button
                            type="button"
                            aria-label={`Quitar amigo ${f.username}`}
                            onClick={() => {
                              void onRemoveFriend(f.normalizedUsername, f.directFriendId);
                            }}
                            className="p-1.5 text-zinc-400 hover:text-rose-500"
                          >
                            <Trash2 className="w-3.5 h-3.5" />
                          </button>
                        )}
                      </div>
                    </div>

                    {f.pogoFriendCode && (
                      <button
                        type="button"
                        onClick={async () => {
                          await copyTextToClipboard(f.pogoFriendCode!.replace(/\D/g, ''));
                          onToast(`Código Pokémon GO de ${f.username} copiado`);
                        }}
                        className="w-full px-2.5 py-1.5 rounded-xl bg-white text-[11px] font-mono font-bold text-zinc-800 flex items-center justify-between"
                      >
                        <span>Código GO: {f.pogoFriendCode}</span>
                        <Copy className="w-3 h-3 text-zinc-500" />
                      </button>
                    )}
                  </div>
                );
              })}

              {friendsCount === 0 && (
                <div className="p-4 rounded-2xl bg-zinc-100 border border-zinc-200/70 text-center space-y-2">
                  <Users className="w-5 h-5 mx-auto text-zinc-400" />
                  <p className="text-xs text-zinc-500">
                    Todavía no tienes amigos añadidos. Comparte tu código <strong>{displayFriendCode}</strong> o añade a otro entrenador en <strong>+ Añadir amigo</strong>.
                  </p>
                </div>
              )}
            </>
          )}

          {tab === 'add' && (
            <form
              onSubmit={(e) => void handleAddFriendSubmit(e)}
              className="p-4 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-3"
            >
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <UserPlus className="w-4 h-4 team-text" />
                Agregar amigo en TradeSync PG
              </div>
              <p className="text-[11px] text-zinc-500 leading-relaxed">
                Puedes añadir a cualquier entrenador introduciendo su <strong>Código de Amigo</strong> (8 dígitos, ej. <code>4829-7163</code>), su <strong>@usuario</strong> o su <strong>código de Pokémon GO</strong>.
              </p>
              <input
                type="text"
                value={addQueryInput}
                onChange={(e) => {
                  setAddQueryInput(e.target.value);
                  setAddError(null);
                }}
                placeholder="Ej. 4829-7163 o @NombreEntrenador"
                className="w-full px-3 py-2.5 rounded-xl bg-white text-xs font-mono font-bold text-zinc-900"
              />
              {addError && (
                <div className="p-2.5 rounded-xl bg-rose-500/12 border border-rose-500/35 text-[11px] text-rose-500 font-semibold">
                  {addError}
                </div>
              )}
              <button
                type="submit"
                disabled={addingBusy}
                className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold disabled:opacity-60"
              >
                {addingBusy ? 'Buscando entrenador...' : 'Agregar amigo'}
              </button>
              <p className="text-[10.5px] text-zinc-500 text-center">
                Las listas de todos tus amigos se sincronizan a la vez automáticamente.
              </p>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
