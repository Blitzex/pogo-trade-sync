import React, { useMemo, useState } from 'react';
import {
  X,
  Users,
  Copy,
  Share2,
  Plus,
  RefreshCw,
  Search,
  Lock,
  Trash2,
  Check,
  Wifi,
  Bug,
  Pencil,
} from 'lucide-react';
import { ES_STRINGS } from '../../i18n/es';
import { VIVILLON_PATTERNS } from '../../data/vivillon';
import { copyTextToClipboard, shareTextNative } from '../../services/storageService';
import { generateFriendlyRoomCode, normalizeRoomCode } from '../../sync/roomCrypto';
import type {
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
  activeProfile: TrainerProfile;
  remoteMembers: Record<string, MemberSnapshot>;
  connectionState: ConnectionState;
  connectionMessage: string;
  onSelectRoom: (cfg: SyncRoomConfig, label?: string) => void;
  onRenameRoom?: (code: string, newLabel: string) => void;
  onDeleteRoom: (code: string) => void;
  onSelectMemberToView: (memberId: string | 'me') => void;
  onClose: () => void;
  onToast: (msg: string) => void;
}

const MAX_MEMBER_PRESETS = [
  { val: 0, label: 'Sin límite' },
  { val: 2, label: '2' },
  { val: 4, label: '4' },
  { val: 8, label: '8' },
  { val: 16, label: '16' },
];

export const RoomManagementModal: React.FC<RoomManagementModalProps> = ({
  open,
  roomConfig,
  savedRooms,
  activeProfile,
  remoteMembers,
  connectionState,
  connectionMessage,
  onSelectRoom,
  onRenameRoom,
  onDeleteRoom,
  onSelectMemberToView,
  onClose,
  onToast,
}) => {
  const [tab, setTab] = useState<'members' | 'create' | 'saved'>('members');
  const [memberSearch, setMemberSearch] = useState('');
  const [roomName, setRoomName] = useState('');
  const [roomCode, setRoomCode] = useState(() => generateFriendlyRoomCode());
  const [maxMembers, setMaxMembers] = useState<number>(0);
  const [customLimit, setCustomLimit] = useState('');
  const [password, setPassword] = useState('');
  const [joinInput, setJoinInput] = useState('');
  const [copiedCode, setCopiedCode] = useState(false);
  const [renamingCode, setRenamingCode] = useState<string | null>(null);
  const [renameDraft, setRenameDraft] = useState('');

  const memberList = useMemo(() => {
    const all: {
      id: string;
      profile: TrainerProfile;
      updatedAt: number;
      isMe: boolean;
    }[] = [
      { id: 'me', profile: activeProfile, updatedAt: Date.now(), isMe: true },
      ...Object.entries(remoteMembers).map(([id, snap]) => ({
        id,
        profile: snap.profile,
        updatedAt: snap.updatedAt,
        isMe: false,
      })),
    ];

    const q = memberSearch.trim().toLowerCase();
    if (!q) return all;
    return all.filter(
      (m) =>
        m.profile.username.toLowerCase().includes(q) ||
        (m.profile.city || '').toLowerCase().includes(q)
    );
  }, [activeProfile, remoteMembers, memberSearch]);

  if (!open) return null;

  const effectiveMax = roomConfig.maxMembers ?? 0;
  const totalCount = Object.keys(remoteMembers).length + 1;
  const roomFullWarning = effectiveMax > 0 && totalCount > effectiveMax;

  const handleCopyRoomCode = async () => {
    await copyTextToClipboard(roomConfig.roomCode);
    setCopiedCode(true);
    onToast(`Código ${roomConfig.roomCode} copiado`);
    setTimeout(() => setCopiedCode(false), 1500);
  };

  const handleShareRoom = async () => {
    const msg = `Únete a mi sala "${roomConfig.roomName || roomConfig.roomCode}" en TradeSync PG con el código: ${roomConfig.roomCode}`;
    await shareTextNative('Invitación a TradeSync PG', msg);
    onToast('Invitación lista para compartir');
  };

  const handleCreateRoom = (e: React.FormEvent) => {
    e.preventDefault();
    const cleanCode = normalizeRoomCode(roomCode);
    if (cleanCode.length < 4) {
      onToast('El código de sala debe tener al menos 4 caracteres.');
      return;
    }
    const parsedCustom = parseInt(customLimit, 10);
    const finalMax = !Number.isNaN(parsedCustom) && parsedCustom >= 2 ? parsedCustom : maxMembers;
    onSelectRoom(
      {
        mode: 'instant',
        endpointUrl: '',
        roomCode: cleanCode,
        roomName: roomName.trim() || cleanCode,
        maxMembers: finalMax,
        roomPassword: password.trim() || undefined,
        authSecret: password.trim() || '',
        pollIntervalMs: finalMax > 8 ? 16000 : 8000,
      },
      roomName.trim() || cleanCode
    );
    onToast(`Sala "${roomName.trim() || cleanCode}" activada`);
    setTab('members');
  };

  const handleQuickJoin = (e: React.FormEvent) => {
    e.preventDefault();
    const clean = normalizeRoomCode(joinInput);
    if (clean.length < 4) {
      onToast('Introduce un código válido (mín. 4 caracteres).');
      return;
    }
    onSelectRoom(
      {
        mode: 'instant',
        endpointUrl: '',
        roomCode: clean,
        roomName: clean,
        maxMembers: 0,
        authSecret: '',
        pollIntervalMs: 8000,
      },
      clean
    );
    setJoinInput('');
    setTab('members');
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label="Gestión de salas"
    >
      <div className="w-full max-w-md rounded-3xl soft-card overflow-hidden flex flex-col max-h-[90vh]">
        {/* Header */}
        <div className="px-5 py-4 border-b border-zinc-200/80 flex items-center justify-between gap-2">
          <div className="min-w-0 flex-1">
            <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
              <Wifi className="w-3 h-3" />
              {connectionState === 'live' ? 'Conectado en vivo' : connectionMessage}
            </div>
            {renamingCode === roomConfig.roomCode ? (
              <form
                onSubmit={(e) => {
                  e.preventDefault();
                  const clean = renameDraft.trim();
                  if (clean && onRenameRoom) {
                    onRenameRoom(roomConfig.roomCode, clean);
                    onToast(`Sala renombrada a "${clean}"`);
                  }
                  setRenamingCode(null);
                }}
                className="flex items-center gap-1.5 mt-1"
              >
                <input
                  type="text"
                  value={renameDraft}
                  onChange={(e) => setRenameDraft(e.target.value)}
                  placeholder={ES_STRINGS.navigation.renameRoomPlaceholder}
                  autoFocus
                  className="flex-1 min-w-0 px-2.5 py-1 rounded-xl bg-zinc-100 text-xs font-bold text-zinc-900"
                />
                <button
                  type="submit"
                  className="px-2.5 py-1 rounded-xl team-btn text-[11px] font-bold shrink-0"
                >
                  {ES_STRINGS.navigation.saveRoomName}
                </button>
              </form>
            ) : (
              <div className="flex items-center gap-1.5 min-w-0">
                <h2 className="text-base font-black text-zinc-900 truncate">
                  {roomConfig.roomName || roomConfig.roomCode}
                </h2>
                {onRenameRoom && (
                  <button
                    type="button"
                    aria-label={ES_STRINGS.navigation.renameRoom}
                    onClick={() => {
                      setRenamingCode(roomConfig.roomCode);
                      setRenameDraft(roomConfig.roomName || roomConfig.roomCode);
                    }}
                    className="p-1 rounded-lg text-zinc-400 hover:text-zinc-900 shrink-0"
                    title={ES_STRINGS.navigation.renameRoom}
                  >
                    <Pencil className="w-3.5 h-3.5" />
                  </button>
                )}
              </div>
            )}
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Cerrar gestión de salas"
            className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Active Room Quick Card */}
        <div className="px-4 pt-3 pb-2 space-y-2">
          <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center justify-between gap-2">
            <div>
              <div className="text-[10px] text-zinc-500 font-bold">CÓDIGO DE SALA</div>
              <div className="text-base font-mono font-black team-text tracking-wider">
                {roomConfig.roomCode}
              </div>
              <div className="text-[10px] text-zinc-500">
                {totalCount} {effectiveMax > 0 ? `/ ${effectiveMax}` : ''} miembros
                {roomConfig.roomPassword ? ' · 🔒 Con contraseña' : ''}
              </div>
            </div>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => void handleCopyRoomCode()}
                className="px-3 py-2 rounded-xl bg-zinc-200 text-zinc-900 text-xs font-bold flex items-center gap-1"
              >
                {copiedCode ? <Check className="w-3.5 h-3.5 text-emerald-500" /> : <Copy className="w-3.5 h-3.5" />}
                Copiar
              </button>
              <button
                type="button"
                onClick={() => void handleShareRoom()}
                className="px-3 py-2 rounded-xl team-btn text-xs font-extrabold flex items-center gap-1"
              >
                <Share2 className="w-3.5 h-3.5" />
                Invitar
              </button>
            </div>
          </div>

          {roomFullWarning && (
            <div className="p-2.5 rounded-2xl bg-rose-100 border border-rose-500/40 text-xs text-rose-700 font-bold">
              Aviso: esta sala superó su límite configurado ({effectiveMax} miembros).
            </div>
          )}

          {/* Subtabs */}
          <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
            {(
              [
                ['members', `Miembros (${totalCount})`],
                ['create', 'Crear / Unirse'],
                ['saved', `Salas (${savedRooms.length})`],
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

        {/* Body */}
        <div className="px-4 pb-4 overflow-y-auto space-y-2.5 flex-1">
          {tab === 'members' && (
            <>
              {totalCount > 3 && (
                <div className="relative">
                  <Search className="w-3.5 h-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
                  <input
                    type="text"
                    value={memberSearch}
                    onChange={(e) => setMemberSearch(e.target.value)}
                    placeholder="Buscar miembro por nombre o ciudad..."
                    className="w-full pl-8 pr-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
                  />
                </div>
              )}

              {memberList.map((m) => {
                const viv = VIVILLON_PATTERNS.find((v) => v.id === m.profile.vivillonPatternId);
                const primaryCode = m.profile.friendCodes?.[0]?.code;
                return (
                  <div
                    key={m.id}
                    className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <div className="min-w-0">
                        <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                          {m.profile.username}
                          {m.isMe && (
                            <span className="text-[9px] px-1.5 py-0.5 rounded-full team-pill-active border">
                              Tú
                            </span>
                          )}
                          <span className="text-[10px] font-mono text-zinc-500">
                            Nv. {m.profile.trainerLevel ?? 40}
                          </span>
                        </div>
                        <div className="text-[11px] text-zinc-500 flex items-center gap-2 mt-0.5">
                          <span>{m.profile.city || 'Entrenador'}</span>
                          {viv && (
                            <span className="inline-flex items-center gap-0.5 text-emerald-500 font-semibold">
                              <Bug className="w-3 h-3" /> {viv.name}
                            </span>
                          )}
                        </div>
                      </div>
                      <button
                        type="button"
                        onClick={() => {
                          onSelectMemberToView(m.id);
                          onClose();
                        }}
                        className="px-3 py-1.5 rounded-full team-btn text-[11px] font-bold shrink-0"
                      >
                        Ver lista
                      </button>
                    </div>

                    {primaryCode && (
                      <button
                        type="button"
                        onClick={async () => {
                          await copyTextToClipboard(primaryCode.replace(/\D/g, ''));
                          onToast(`Código de ${m.profile.username} copiado`);
                        }}
                        className="w-full px-2.5 py-1.5 rounded-xl bg-white text-[11px] font-mono font-bold text-zinc-800 flex items-center justify-between"
                      >
                        <span>Código amigo: {primaryCode}</span>
                        <Copy className="w-3 h-3 text-zinc-500" />
                      </button>
                    )}
                  </div>
                );
              })}
            </>
          )}

          {tab === 'create' && (
            <div className="space-y-3">
              <form
                onSubmit={handleQuickJoin}
                className="p-3.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2"
              >
                <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                  <Users className="w-3.5 h-3.5 team-text" />
                  Unirme a una sala existente
                </div>
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={joinInput}
                    onChange={(e) => setJoinInput(e.target.value.toUpperCase())}
                    placeholder="Código ej: PIKA-7K4M"
                    className="flex-1 px-3 py-2 rounded-xl bg-white text-xs font-mono font-bold uppercase text-zinc-900"
                  />
                  <button
                    type="submit"
                    className="px-4 py-2 rounded-xl team-btn text-xs font-extrabold"
                  >
                    Entrar
                  </button>
                </div>
              </form>

              <form
                onSubmit={handleCreateRoom}
                className="p-3.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2.5"
              >
                <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                  <Plus className="w-3.5 h-3.5 team-text" />
                  Crear sala nueva (configuración guiada)
                </div>

                <input
                  type="text"
                  value={roomName}
                  onChange={(e) => setRoomName(e.target.value)}
                  placeholder="Nombre (ej: Raid & Intercambios)"
                  className="w-full px-3 py-2 rounded-xl bg-white text-xs text-zinc-900"
                />

                <div className="flex gap-2">
                  <input
                    type="text"
                    value={roomCode}
                    onChange={(e) => setRoomCode(e.target.value.toUpperCase())}
                    placeholder="Código corto"
                    className="flex-1 px-3 py-2 rounded-xl bg-white text-xs font-mono font-bold uppercase text-zinc-900"
                  />
                  <button
                    type="button"
                    onClick={() => setRoomCode(generateFriendlyRoomCode())}
                    className="px-3 py-2 rounded-xl bg-zinc-200 text-zinc-800 text-xs font-bold flex items-center gap-1"
                  >
                    <RefreshCw className="w-3.5 h-3.5" />
                  </button>
                </div>

                <div className="space-y-1">
                  <span className="text-[11px] font-bold text-zinc-500">Límite de miembros:</span>
                  <div className="flex flex-wrap gap-1.5">
                    {MAX_MEMBER_PRESETS.map((p) => (
                      <button
                        key={p.val}
                        type="button"
                        onClick={() => {
                          setMaxMembers(p.val);
                          setCustomLimit('');
                        }}
                        className={`px-2.5 py-1 rounded-full text-[11px] font-bold border ${
                          maxMembers === p.val && !customLimit
                            ? 'team-pill-active'
                            : 'bg-white border-zinc-200 text-zinc-600'
                        }`}
                      >
                        {p.label}
                      </button>
                    ))}
                    <input
                      type="number"
                      min={2}
                      max={200}
                      value={customLimit}
                      onChange={(e) => setCustomLimit(e.target.value)}
                      placeholder="Otro"
                      className="w-16 px-2 py-1 rounded-full bg-white text-[11px] font-mono text-center text-zinc-900"
                    />
                  </div>
                </div>

                <div className="relative">
                  <Lock className="w-3.5 h-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
                  <input
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="Contraseña opcional (cifrado extra)"
                    className="w-full pl-8 pr-3 py-2 rounded-xl bg-white text-xs text-zinc-900"
                  />
                </div>

                <button
                  type="submit"
                  className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold"
                >
                  Crear y cambiar a esta sala
                </button>
              </form>
            </div>
          )}

          {tab === 'saved' && (
            <div className="space-y-2">
              {savedRooms.map((r) => {
                const isActive =
                  normalizeRoomCode(r.code) === normalizeRoomCode(roomConfig.roomCode);
                const isRenamingThis = renamingCode === r.code;
                return (
                  <div
                    key={r.code}
                    className={`p-3 rounded-2xl border flex items-center justify-between gap-2 ${
                      isActive ? 'team-pill-active' : 'bg-zinc-100 border-zinc-200/70'
                    }`}
                  >
                    {isRenamingThis ? (
                      <form
                        onSubmit={(e) => {
                          e.preventDefault();
                          const clean = renameDraft.trim();
                          if (clean && onRenameRoom) {
                            onRenameRoom(r.code, clean);
                            onToast(`Sala renombrada a "${clean}"`);
                          }
                          setRenamingCode(null);
                        }}
                        className="flex items-center gap-1.5 flex-1 min-w-0"
                      >
                        <input
                          type="text"
                          value={renameDraft}
                          onChange={(e) => setRenameDraft(e.target.value)}
                          placeholder={ES_STRINGS.navigation.renameRoomPlaceholder}
                          autoFocus
                          className="flex-1 min-w-0 px-2.5 py-1.5 rounded-xl bg-white text-xs font-bold text-zinc-900"
                        />
                        <button
                          type="submit"
                          className="px-2.5 py-1.5 rounded-xl team-btn text-[11px] font-bold shrink-0"
                        >
                          {ES_STRINGS.navigation.saveRoomName}
                        </button>
                      </form>
                    ) : (
                      <>
                        <button
                          type="button"
                          onClick={() => {
                            onSelectRoom(
                              {
                                mode: 'instant',
                                endpointUrl: '',
                                roomCode: r.code,
                                roomName: r.label,
                                maxMembers: r.maxMembers ?? 0,
                                authSecret: '',
                                pollIntervalMs: 8000,
                              },
                              r.label
                            );
                            onClose();
                          }}
                          className="text-left flex-1 min-w-0"
                        >
                          <div className="text-xs font-extrabold text-zinc-900 truncate">{r.label}</div>
                          <div className="text-[11px] font-mono text-zinc-500">
                            {r.code}
                            {r.maxMembers ? ` · máx. ${r.maxMembers}` : ''}
                          </div>
                        </button>
                        <div className="flex items-center gap-1 shrink-0">
                          {onRenameRoom && (
                            <button
                              type="button"
                              onClick={() => {
                                setRenamingCode(r.code);
                                setRenameDraft(r.label || r.code);
                              }}
                              aria-label={`Renombrar sala ${r.code}`}
                              className="p-2 text-zinc-400 hover:text-zinc-900"
                              title={ES_STRINGS.navigation.renameRoom}
                            >
                              <Pencil className="w-3.5 h-3.5" />
                            </button>
                          )}
                          {!isActive && (
                            <button
                              type="button"
                              onClick={() => onDeleteRoom(r.code)}
                              aria-label={`Eliminar sala ${r.code}`}
                              className="p-2 text-zinc-400 hover:text-rose-500"
                            >
                              <Trash2 className="w-4 h-4" />
                            </button>
                          )}
                        </div>
                      </>
                    )}
                  </div>
                );
              })}
              <p className="text-[11px] text-zinc-500 px-1">
                Cambiar o salir de una sala nunca borra tus listas locales de Pokémon.
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
