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
} from 'lucide-react';
import { VIVILLON_PATTERNS } from '../../data/vivillon';
import { copyTextToClipboard, shareTextNative } from '../../services/storageService';
import { normalizeRoomCode } from '../../sync/roomCrypto';
import { getFriendPresenceInfo } from '../../sync/presenceHelper';
import type {
  DirectFriendEntry,
  MemberSnapshot,
  SavedRoomEntry,
  SyncRoomConfig,
  TrainerProfile,
} from '../../types/appTypes';
import type { ConnectionState } from '../../sync/syncEngine';

interface RoomManagementModalProps {
  open: boolean;
  roomConfig: SyncRoomConfig;
  savedRooms: SavedRoomEntry[];
  directFriends?: DirectFriendEntry[];
  activeProfile: TrainerProfile;
  remoteMembers: Record<string, MemberSnapshot>;
  connectionState: ConnectionState;
  connectionMessage: string;
  onSelectRoom: (cfg: SyncRoomConfig, label?: string) => void;
  onRenameRoom?: (code: string, newLabel: string) => void;
  onDeleteRoom: (code: string) => void;
  onAddDirectFriend?: (friend: DirectFriendEntry) => void;
  onRemoveDirectFriend?: (friendId: string) => void;
  onSelectMemberToView: (memberId: string | 'me') => void;
  onClose: () => void;
  onToast: (msg: string) => void;
}

export const RoomManagementModal: React.FC<RoomManagementModalProps> = ({
  open,
  roomConfig,
  directFriends = [],
  activeProfile,
  remoteMembers,
  connectionState,
  connectionMessage,
  onSelectRoom,
  onAddDirectFriend,
  onRemoveDirectFriend,
  onSelectMemberToView,
  onClose,
  onToast,
}) => {
  const [tab, setTab] = useState<'friends' | 'add'>('friends');
  const [friendSearch, setFriendSearch] = useState('');
  const [friendCodeInput, setFriendCodeInput] = useState('');
  const [friendAliasInput, setFriendAliasInput] = useState('');
  const [copiedCode, setCopiedCode] = useState(false);

  const liveRemoteEntries = useMemo(() => Object.entries(remoteMembers), [remoteMembers]);

  // Merge live synced friends with saved direct friends (zero duplicates)
  const combinedFriends = useMemo(() => {
    const items: Array<{
      key: string;
      liveMemberId?: string;
      directFriendId?: string;
      username: string;
      trainerLevel?: number;
      city?: string;
      vivillonPatternId?: string;
      pogoFriendCode?: string;
      channelCode: string;
      isMe: boolean;
      isOnline: boolean;
      presenceLabel?: string;
    }> = [
      {
        key: 'me',
        liveMemberId: 'me',
        username: activeProfile.username,
        trainerLevel: activeProfile.trainerLevel,
        city: activeProfile.city,
        vivillonPatternId: activeProfile.vivillonPatternId,
        pogoFriendCode: activeProfile.friendCodes?.[0]?.code,
        channelCode: roomConfig.roomCode,
        isMe: true,
        isOnline: true,
      },
    ];

    const seenNames = new Set<string>([activeProfile.username.trim().toLowerCase()]);
    const seenIds = new Set<string>([activeProfile.id]);

    for (const [memberId, snap] of liveRemoteEntries) {
      const pres = getFriendPresenceInfo(snap);
      const matchingDf = directFriends.find(
        (d) =>
          d.id === snap.profile.id ||
          d.username.trim().toLowerCase() === snap.profile.username.trim().toLowerCase()
      );
      seenIds.add(snap.profile.id);
      seenNames.add(snap.profile.username.trim().toLowerCase());
      items.push({
        key: `live-${memberId}`,
        liveMemberId: memberId,
        directFriendId: matchingDf?.id ?? snap.profile.id,
        username: snap.profile.username,
        trainerLevel: snap.profile.trainerLevel,
        city: snap.profile.city,
        vivillonPatternId: snap.profile.vivillonPatternId ?? matchingDf?.vivillonPatternId,
        pogoFriendCode: snap.profile.friendCodes?.[0]?.code ?? matchingDf?.friendCode,
        channelCode: matchingDf?.roomCode ?? roomConfig.roomCode,
        isMe: false,
        isOnline: pres.isOnline,
        presenceLabel: pres.label,
      });
    }

    for (const df of directFriends) {
      if (seenIds.has(df.id) || seenNames.has(df.username.trim().toLowerCase())) continue;
      seenIds.add(df.id);
      seenNames.add(df.username.trim().toLowerCase());
      items.push({
        key: `df-${df.id}`,
        directFriendId: df.id,
        username: df.username,
        vivillonPatternId: df.vivillonPatternId,
        pogoFriendCode: df.friendCode,
        channelCode: df.roomCode,
        isMe: false,
        isOnline: false,
        presenceLabel: 'Toca «Ver lista» para sincronizar',
      });
    }

    const q = friendSearch.trim().toLowerCase();
    if (!q) return items;
    return items.filter(
      (f) =>
        f.username.toLowerCase().includes(q) ||
        (f.city || '').toLowerCase().includes(q)
    );
  }, [activeProfile, liveRemoteEntries, directFriends, roomConfig.roomCode, friendSearch]);

  if (!open) return null;

  const friendsCount = Math.max(0, combinedFriends.length - 1);

  const handleCopyMyCode = async () => {
    await copyTextToClipboard(roomConfig.roomCode);
    setCopiedCode(true);
    onToast(`Tu código de amigo ${roomConfig.roomCode} copiado`);
    setTimeout(() => setCopiedCode(false), 1500);
  };

  const handleShareMyCode = async () => {
    const msg = `Agrégamo como amigo en TradeSync PG para ver nuestras listas en directo con mi código: ${roomConfig.roomCode}`;
    await shareTextNative('Mi código de amigo en TradeSync PG', msg);
    onToast('Código listo para compartir');
  };

  const handleAddFriendSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const cleanCode = normalizeRoomCode(friendCodeInput);
    if (cleanCode.length < 4) {
      onToast('Introduce un código de amigo válido (mín. 4 caracteres).');
      return;
    }
    const label = friendAliasInput.trim() || `Amigo ${cleanCode.slice(0, 6)}`;
    onAddDirectFriend?.({
      id: `friend-${cleanCode.toLowerCase()}`,
      username: label,
      roomCode: cleanCode,
      addedAt: Date.now(),
    });
    onSelectRoom(
      {
        mode: 'instant',
        endpointUrl: '',
        roomCode: cleanCode,
        roomName: label,
        maxMembers: 0,
        authSecret: '',
        pollIntervalMs: 8000,
      },
      label
    );
    setFriendCodeInput('');
    setFriendAliasInput('');
    setTab('friends');
    onToast(`Amigo añadido · conectando con ${label}...`);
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

        {/* My Friend Code Card */}
        <div className="px-4 pt-3 pb-2 space-y-2">
          <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center justify-between gap-2">
            <div className="min-w-0">
              <div className="text-[10px] text-zinc-500 font-bold">TU CÓDIGO DE AMIGO</div>
              <div className="text-base font-mono font-black team-text tracking-wider truncate">
                {roomConfig.roomCode}
              </div>
              <div className="text-[10px] text-zinc-500">
                Pásalo para compartir vuestras listas en directo
              </div>
            </div>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                onClick={() => void handleCopyMyCode()}
                className="px-3 py-2 rounded-xl bg-zinc-200 text-zinc-900 text-xs font-bold flex items-center gap-1"
              >
                {copiedCode ? <Check className="w-3.5 h-3.5 text-emerald-500" /> : <Copy className="w-3.5 h-3.5" />}
                Copiar
              </button>
              <button
                type="button"
                onClick={() => void handleShareMyCode()}
                className="px-3 py-2 rounded-xl team-btn text-xs font-extrabold flex items-center gap-1"
              >
                <Share2 className="w-3.5 h-3.5" />
                Enviar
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
                    placeholder="Buscar amigo por nombre..."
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
                                f.isOnline ? 'bg-emerald-500' : 'bg-zinc-400'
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
                          <span>{f.presenceLabel || f.city || 'Entrenador'}</span>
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
                              onSelectRoom(
                                {
                                  mode: 'instant',
                                  endpointUrl: '',
                                  roomCode: f.channelCode,
                                  roomName: f.username,
                                  maxMembers: 0,
                                  authSecret: '',
                                  pollIntervalMs: 8000,
                                },
                                f.username
                              );
                              onClose();
                            }
                          }}
                          className="px-3 py-1.5 rounded-full team-btn text-[11px] font-bold"
                        >
                          Ver lista
                        </button>
                        {!f.isMe && f.directFriendId && onRemoveDirectFriend && (
                          <button
                            type="button"
                            aria-label={`Quitar amigo ${f.username}`}
                            onClick={() => {
                              onRemoveDirectFriend(f.directFriendId!);
                              onToast(`${f.username} eliminado de tus amigos`);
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
                    Todavía no tienes amigos añadidos. Comparte tu código de amigo arriba o añade el de otra persona en la pestaña <strong>+ Añadir amigo</strong>.
                  </p>
                </div>
              )}
            </>
          )}

          {tab === 'add' && (
            <form
              onSubmit={handleAddFriendSubmit}
              className="p-4 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-3"
            >
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <UserPlus className="w-4 h-4 team-text" />
                Agregar amigo por código de TradeSync
              </div>
              <p className="text-[11px] text-zinc-500 leading-relaxed">
                Pide a tu amigo su <strong>Código de Amigo</strong> en TradeSync PG para ver sus listas de 100%, Shinies, Shundos e intercambios en tiempo real.
              </p>
              <input
                type="text"
                value={friendCodeInput}
                onChange={(e) => setFriendCodeInput(e.target.value.toUpperCase())}
                placeholder="Código de amigo (ej. PIKA-7K4M)"
                className="w-full px-3 py-2.5 rounded-xl bg-white text-xs font-mono font-bold uppercase text-zinc-900"
              />
              <input
                type="text"
                value={friendAliasInput}
                onChange={(e) => setFriendAliasInput(e.target.value)}
                placeholder="Nombre o apodo (opcional)"
                className="w-full px-3 py-2.5 rounded-xl bg-white text-xs text-zinc-900"
              />
              <button
                type="submit"
                className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold"
              >
                Agregar amigo y sincronizar listas
              </button>
              <p className="text-[10.5px] text-zinc-500 text-center">
                Las salas de grupo quedan reservadas únicamente para Eventos → Competición 8h.
              </p>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
