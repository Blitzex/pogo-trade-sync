import React, { useMemo, useState } from 'react';
import {
  X,
  Users,
  Copy,
  UserPlus,
  Search,
  Trash2,
  Check,
  Wifi,
  Bug,
  Clock,
  Star,
  UserCheck,
  Inbox,
} from 'lucide-react';
import { VIVILLON_PATTERNS } from '../../data/vivillon';
import { TrainerAvatar } from '../../components/TrainerAvatar';
import { copyTextToClipboard } from '../../services/storageService';
import { getFriendPresenceInfo } from '../../sync/presenceHelper';
import type {
  DirectFriendEntry,
  MemberSnapshot,
  TrainerProfile,
} from '../../types/appTypes';
import type { ConnectionState } from '../../sync/syncEngine';
import type {
  IncomingFriendRequest,
  OutgoingFriendRequest,
  ServerFriendRecord,
} from '../../services/friendsSyncService';

interface RoomManagementModalProps {
  open: boolean;
  myFriendCode: string;
  serverFriends?: ServerFriendRecord[];
  incomingRequests?: IncomingFriendRequest[];
  outgoingRequests?: OutgoingFriendRequest[];
  pinnedFriendUsernames?: string[];
  directFriends?: DirectFriendEntry[];
  activeProfile: TrainerProfile;
  remoteMembers: Record<string, MemberSnapshot>;
  connectionState: ConnectionState;
  connectionMessage: string;
  onAddFriendByQuery?: (query: string) => Promise<{ ok: boolean; status?: string; message?: string }>;
  onAcceptFriendRequest?: (requesterNormalizedUsername: string) => Promise<void>;
  onDeclineFriendRequest?: (
    targetNormalizedUsername: string,
    direction: 'incoming' | 'outgoing'
  ) => Promise<void>;
  onTogglePinFriend?: (normalizedUsername: string, displayName: string) => void;
  onRemoveFriend?: (targetNormalizedUsername: string, friendId?: string) => Promise<void>;
  onSelectMemberToView: (memberId: string | 'me') => void;
  onClose: () => void;
  onToast: (msg: string) => void;
}

export const RoomManagementModal: React.FC<RoomManagementModalProps> = ({
  open,
  myFriendCode,
  serverFriends = [],
  incomingRequests = [],
  outgoingRequests = [],
  pinnedFriendUsernames,
  directFriends = [],
  activeProfile,
  remoteMembers,
  connectionState,
  connectionMessage,
  onAddFriendByQuery,
  onAcceptFriendRequest,
  onDeclineFriendRequest,
  onTogglePinFriend,
  onRemoveFriend,
  onSelectMemberToView,
  onClose,
  onToast,
}) => {
  const [tab, setTab] = useState<'friends' | 'requests' | 'add'>('friends');
  const [friendSearch, setFriendSearch] = useState('');
  const [addQueryInput, setAddQueryInput] = useState('');
  const [addingBusy, setAddingBusy] = useState(false);
  const [addError, setAddError] = useState<string | null>(null);
  const [copiedCode, setCopiedCode] = useState(false);
  const [busyReqUser, setBusyReqUser] = useState<string | null>(null);

  const liveRemoteEntries = useMemo(() => Object.entries(remoteMembers), [remoteMembers]);

  // Combine synced server friends + live remote snapshots + pending legacy friends (friends ONLY — your own profile & code live in Mi Perfil)
  const { friendsList, totalFriendsCount } = useMemo(() => {
    const items: Array<{
      key: string;
      liveMemberId?: string;
      normalizedUsername: string;
      directFriendId?: string;
      username: string;
      team?: string;
      avatarId?: string;
      trainerLevel?: number;
      vivillonPatternId?: string;
      tradeSyncFriendCode?: string;
      pogoFriendCode?: string;
      isSynced: boolean;
      isOnline: boolean;
      presenceLabel?: string;
    }> = [];

    const seenNames = new Set<string>([activeProfile.username.trim().toLowerCase()]);

    for (const [memberId, snap] of liveRemoteEntries) {
      const normName = snap.profile.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      const pres = getFriendPresenceInfo(snap);
      const sf = serverFriends.find(
        (x) => x.normalizedUsername === normName || x.profileId === snap.profile.id
      );
      const df = directFriends.find(
        (d) => d.username.trim().toLowerCase() === normName || d.id === snap.profile.id
      );
      items.push({
        key: `live-${memberId}`,
        liveMemberId: memberId,
        normalizedUsername: sf?.normalizedUsername ?? normName,
        directFriendId: df?.id ?? snap.profile.id,
        username: snap.profile.username,
        team: snap.profile.team,
        avatarId: snap.profile.avatarId,
        trainerLevel: snap.profile.trainerLevel,
        vivillonPatternId: snap.profile.vivillonPatternId ?? df?.vivillonPatternId,
        tradeSyncFriendCode: sf?.friendCode,
        pogoFriendCode: snap.profile.friendCodes?.[0]?.code ?? sf?.pogoFriendCode ?? df?.friendCode,
        isSynced: true,
        isOnline: pres.isOnline,
        presenceLabel: pres.label,
      });
    }

    for (const sf of serverFriends) {
      const normName = sf.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      items.push({
        key: `sf-${sf.normalizedUsername}`,
        normalizedUsername: sf.normalizedUsername,
        directFriendId: sf.profileId,
        username: sf.username,
        team: sf.snapshot?.profile?.team,
        avatarId: sf.snapshot?.profile?.avatarId,
        tradeSyncFriendCode: sf.friendCode,
        pogoFriendCode: sf.pogoFriendCode || undefined,
        isSynced: false,
        isOnline: false,
        presenceLabel: 'Pendiente de abrir la app para subir su lista',
      });
    }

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
        isSynced: false,
        isOnline: false,
        presenceLabel: 'Aún no ha actualizado al nuevo servidor',
      });
    }

    const q = friendSearch.trim().toLowerCase();
    const filtered = !q
      ? items
      : items.filter(
          (f) =>
            f.username.toLowerCase().includes(q) ||
            (f.tradeSyncFriendCode || '').includes(q)
        );

    // Sort: pinned friends first, then online friends, then alphabetical
    const pinnedSet = new Set((pinnedFriendUsernames ?? []).map((x) => x.toLowerCase()));
    const sorted = [...filtered].sort((a, b) => {
      const aPin = pinnedSet.has(a.normalizedUsername.toLowerCase()) ? 0 : 1;
      const bPin = pinnedSet.has(b.normalizedUsername.toLowerCase()) ? 0 : 1;
      if (aPin !== bPin) return aPin - bPin;
      if (a.isOnline !== b.isOnline) return a.isOnline ? -1 : 1;
      return a.username.localeCompare(b.username, 'es');
    });
    return { friendsList: sorted, totalFriendsCount: items.length };
  }, [
    activeProfile,
    liveRemoteEntries,
    serverFriends,
    directFriends,
    friendSearch,
    pinnedFriendUsernames,
  ]);

  if (!open) return null;

  const friendsCount = totalFriendsCount;
  const totalRequestsCount = incomingRequests.length + outgoingRequests.length;
  const displayFriendCode = myFriendCode || 'Conectando...';
  const pinnedSet = new Set((pinnedFriendUsernames ?? []).map((x) => x.toLowerCase()));
  const hasExplicitPins = Array.isArray(pinnedFriendUsernames);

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
      setTab(res.status === 'requested' ? 'requests' : 'friends');
      onToast(res.message || 'Solicitud enviada correctamente');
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
      onClick={onClose}
    >
      <div
        className="w-full max-w-md rounded-3xl soft-card overflow-hidden flex flex-col max-h-[90vh]"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="px-5 py-4 border-b border-zinc-200/80 flex items-center justify-between gap-2">
          <div className="min-w-0 flex-1">
            <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
              <Wifi className="w-3 h-3" />
              {connectionState === 'live' ? 'Sincronizado en vivo' : connectionMessage}
            </div>
            <h2 className="text-base font-black text-zinc-900 truncate">Sección de Amigos</h2>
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

        {/* 3 Clean Subtabs: Amigos | Solicitudes | + Añadir (Your own friend code lives in Mi Perfil) */}
        <div className="px-4 pt-3 pb-2">
          <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
            <button
              type="button"
              onClick={() => setTab('friends')}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition ${
                tab === 'friends' ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              Amigos ({friendsCount})
            </button>
            <button
              type="button"
              onClick={() => setTab('requests')}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition flex items-center justify-center gap-1 ${
                tab === 'requests' ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              <span>Solicitudes</span>
              {incomingRequests.length > 0 ? (
                <span className="px-1.5 py-0.2 rounded-full bg-rose-500 text-white text-[9.5px] font-black">
                  {incomingRequests.length}
                </span>
              ) : totalRequestsCount > 0 ? (
                <span className="text-[10px] opacity-75">({totalRequestsCount})</span>
              ) : null}
            </button>
            <button
              type="button"
              onClick={() => setTab('add')}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition ${
                tab === 'add' ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              + Añadir
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="px-4 pb-4 overflow-y-auto space-y-2.5 flex-1">
          {tab === 'friends' && (
            <>
              {friendsCount > 0 && (
                <div className="text-[10.5px] text-zinc-500 px-1 flex items-center gap-1.5">
                  <Star className="w-3 h-3 text-amber-400 shrink-0 fill-amber-400" />
                  <span>
                    Pulsa la estrella para elegir qué amigos destacar en el menú principal y barra rápida.
                  </span>
                </div>
              )}

              {friendsCount > 2 && (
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

              {friendsList.map((f, idx) => {
                const viv = VIVILLON_PATTERNS.find((v) => v.id === f.vivillonPatternId);
                const isPinned = hasExplicitPins
                  ? pinnedSet.has(f.normalizedUsername.toLowerCase())
                  : idx < 3;

                return (
                  <div
                    key={f.key}
                    className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <div className="flex items-center gap-2.5 min-w-0">
                        <div className="relative shrink-0">
                          <TrainerAvatar
                            username={f.username}
                            avatarId={f.avatarId}
                            team={f.team}
                            size="sm"
                          />
                          <span
                            className={`absolute -bottom-0.5 -right-0.5 w-2.5 h-2.5 rounded-full border-2 border-white ${
                              f.isOnline
                                ? 'bg-emerald-500'
                                : f.isSynced
                                  ? 'bg-zinc-400'
                                  : 'bg-amber-400'
                            }`}
                          />
                        </div>
                        <div className="min-w-0">
                          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                            <span className="truncate">{f.username}</span>
                            {f.trainerLevel && (
                              <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                                Nv. {f.trainerLevel}
                              </span>
                            )}
                          </div>
                          <div className="text-[11px] text-zinc-500 flex items-center gap-2 mt-0.5 flex-wrap">
                            {!f.isSynced ? (
                              <span className="inline-flex items-center gap-1 text-amber-500 font-semibold">
                                <Clock className="w-3 h-3" /> {f.presenceLabel}
                              </span>
                            ) : (
                              <span>{f.presenceLabel || 'Listas sincronizadas'}</span>
                            )}
                            {viv && (
                              <span className="inline-flex items-center gap-0.5 text-emerald-500 font-semibold">
                                <Bug className="w-3 h-3" /> {viv.name}
                              </span>
                            )}
                          </div>
                        </div>
                      </div>
                      <div className="flex items-center gap-1 shrink-0">
                        {onTogglePinFriend && (
                          <button
                            type="button"
                            aria-label={
                              isPinned
                                ? `Quitar destacado a ${f.username}`
                                : `Destacar a ${f.username} en Inicio`
                            }
                            title={
                              isPinned
                                ? 'Destacado en Inicio (toca para quitar)'
                                : 'Destacar en Inicio'
                            }
                            onClick={() => onTogglePinFriend(f.normalizedUsername, f.username)}
                            className={`p-1.5 rounded-full transition ${
                              isPinned
                                ? 'bg-amber-500/20 text-amber-400'
                                : 'text-zinc-400 hover:text-amber-400'
                            }`}
                          >
                            <Star className={`w-3.5 h-3.5 ${isPinned ? 'fill-amber-400' : ''}`} />
                          </button>
                        )}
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
                            f.liveMemberId ? 'team-btn' : 'bg-zinc-200 text-zinc-500'
                          }`}
                        >
                          {f.liveMemberId ? 'Ver lista' : 'Pendiente'}
                        </button>
                        {onRemoveFriend && (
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
                    Todavía no tienes amigos añadidos. Comparte tu código desde{' '}
                    <strong>Mi Perfil</strong> o envía una solicitud en <strong>+ Añadir</strong>.
                  </p>
                </div>
              )}
            </>
          )}

          {tab === 'requests' && (
            <div className="space-y-3">
              {/* Incoming Requests */}
              <div className="space-y-2">
                <div className="text-[10.5px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
                  Solicitudes recibidas ({incomingRequests.length})
                </div>
                {incomingRequests.length === 0 ? (
                  <div className="p-3.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 text-center text-xs text-zinc-500 flex flex-col items-center gap-1.5">
                    <Inbox className="w-4 h-4 text-zinc-400" />
                    <span>No tienes solicitudes pendientes por aceptar.</span>
                  </div>
                ) : (
                  incomingRequests.map((req) => {
                    const viv = VIVILLON_PATTERNS.find((v) => v.id === req.vivillonPatternId);
                    const busy = busyReqUser === req.normalizedUsername;
                    return (
                      <div
                        key={`in-${req.normalizedUsername}`}
                        className="p-3 rounded-2xl bg-zinc-100 border border-indigo-500/30 space-y-2.5"
                      >
                        <div className="flex items-center gap-2.5">
                          <TrainerAvatar
                            username={req.username}
                            team={req.team}
                            size="sm"
                          />
                          <div className="min-w-0 flex-1">
                            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                              <span className="truncate">@{req.username}</span>
                              {req.trainerLevel && (
                                <span className="text-[10px] font-mono text-zinc-500">
                                  Nv. {req.trainerLevel}
                                </span>
                              )}
                            </div>
                            <div className="text-[10.5px] text-zinc-500 flex items-center gap-2">
                              {req.friendCode && <span className="font-mono">{req.friendCode}</span>}
                              {viv && <span className="text-emerald-500 font-semibold">{viv.name}</span>}
                            </div>
                          </div>
                        </div>
                        <div className="grid grid-cols-2 gap-2">
                          <button
                            type="button"
                            disabled={busy}
                            onClick={async () => {
                              if (!onAcceptFriendRequest) return;
                              setBusyReqUser(req.normalizedUsername);
                              try {
                                await onAcceptFriendRequest(req.normalizedUsername);
                              } finally {
                                setBusyReqUser(null);
                              }
                            }}
                            className="py-1.5 rounded-xl bg-emerald-600 text-white text-xs font-extrabold flex items-center justify-center gap-1 disabled:opacity-60"
                          >
                            <UserCheck className="w-3.5 h-3.5" />
                            Aceptar
                          </button>
                          <button
                            type="button"
                            disabled={busy}
                            onClick={async () => {
                              if (!onDeclineFriendRequest) return;
                              setBusyReqUser(req.normalizedUsername);
                              try {
                                await onDeclineFriendRequest(req.normalizedUsername, 'incoming');
                              } finally {
                                setBusyReqUser(null);
                              }
                            }}
                            className="py-1.5 rounded-xl bg-rose-500/18 text-rose-400 border border-rose-500/35 text-xs font-extrabold disabled:opacity-60"
                          >
                            Rechazar
                          </button>
                        </div>
                      </div>
                    );
                  })
                )}
              </div>

              {/* Outgoing Requests */}
              {outgoingRequests.length > 0 && (
                <div className="space-y-2">
                  <div className="text-[10.5px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
                    Enviadas pendientes ({outgoingRequests.length})
                  </div>
                  {outgoingRequests.map((req) => {
                    const busy = busyReqUser === req.normalizedUsername;
                    return (
                      <div
                        key={`out-${req.normalizedUsername}`}
                        className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center justify-between gap-2"
                      >
                        <div className="flex items-center gap-2 min-w-0">
                          <TrainerAvatar username={req.username} size="xs" />
                          <div className="min-w-0">
                            <div className="text-xs font-extrabold text-zinc-900 truncate">
                              @{req.username}
                            </div>
                            <div className="text-[10px] text-amber-500 font-semibold">
                              Esperando confirmación
                            </div>
                          </div>
                        </div>
                        <button
                          type="button"
                          disabled={busy}
                          onClick={async () => {
                            if (!onDeclineFriendRequest) return;
                            setBusyReqUser(req.normalizedUsername);
                            try {
                              await onDeclineFriendRequest(req.normalizedUsername, 'outgoing');
                            } finally {
                              setBusyReqUser(null);
                            }
                          }}
                          className="px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-700 text-[10.5px] font-bold shrink-0"
                        >
                          Cancelar
                        </button>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          )}

          {tab === 'add' && (
            <form
              onSubmit={(e) => void handleAddFriendSubmit(e)}
              className="p-4 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-3"
            >
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <UserPlus className="w-4 h-4 team-text" />
                Enviar solicitud de amistad
              </div>
              <p className="text-[11px] text-zinc-500 leading-relaxed">
                Introduce su <strong>Código de Amigo de la app</strong> (8 dígitos, ej.{' '}
                <code>4829-7163</code>), su <strong>@usuario</strong> o su{' '}
                <strong>código de Pokémon GO</strong>.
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
                {addingBusy ? 'Enviando solicitud...' : 'Enviar solicitud de amistad'}
              </button>
              <p className="text-[10.5px] text-zinc-500 text-center">
                Por privacidad, vuestras listas y códigos de Pokémon GO solo se comparten cuando la solicitud es aceptada.
              </p>
              <div className="pt-2 border-t border-zinc-200/80 flex items-center justify-between gap-2 text-[11px]">
                <span className="text-zinc-500">
                  Tu código (en Perfil):{' '}
                  <strong className="font-mono text-zinc-800">{displayFriendCode}</strong>
                </span>
                <button
                  type="button"
                  onClick={() => void handleCopyMyCode()}
                  className="px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-800 font-bold inline-flex items-center gap-1 shrink-0"
                >
                  {copiedCode ? (
                    <Check className="w-3 h-3 text-emerald-500" />
                  ) : (
                    <Copy className="w-3 h-3" />
                  )}
                  {copiedCode ? 'Copiado' : 'Copiar'}
                </button>
              </div>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
