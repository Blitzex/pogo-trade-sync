import React, { useEffect, useMemo, useState } from 'react';
import QRCode from 'qrcode';
import {
  X,
  Users,
  Copy,
  UserPlus,
  Search,
  Trash2,
  Wifi,
  Bug,
  Clock,
  Star,
  UserCheck,
  Inbox,
  User,
  ChevronLeft,
  QrCode,
  ShieldCheck,
  ListChecks,
} from 'lucide-react';
import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  getVivillonSpriteUrl,
} from '../../data/vivillon';
import { TrainerAvatar } from '../../components/TrainerAvatar';
import { copyTextToClipboard, formatFriendCode } from '../../services/storageService';
import { getFriendPresenceInfo } from '../../sync/presenceHelper';
import { getTeamLabel } from '../../theme/teamTheme';
import { useI18n } from '../../i18n/useI18n';
import type {
  DirectFriendEntry,
  FriendCodeEntry,
  MemberSnapshot,
  TrainerProfile,
  TrainerTeam,
} from '../../types/appTypes';
import type { ConnectionState } from '../../types/appTypes';
import type {
  IncomingFriendRequest,
  OutgoingFriendRequest,
  ServerFriendRecord,
} from '../../services/friendsSyncService';

interface RoomManagementModalProps {
  open: boolean;
  serverFriends?: ServerFriendRecord[];
  incomingRequests?: IncomingFriendRequest[];
  outgoingRequests?: OutgoingFriendRequest[];
  pinnedFriendUsernames?: string[];
  directFriends?: DirectFriendEntry[];
  /** Optional normalized username to immediately open that friend's Profile Info view */
  initialProfileUsername?: string | null;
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

interface FriendListItem {
  key: string;
  liveMemberId?: string;
  normalizedUsername: string;
  directFriendId?: string;
  username: string;
  team?: TrainerTeam;
  avatarId?: string;
  trainerLevel?: number;
  vivillonPatternId?: string;
  tradeSyncFriendCode?: string;
  pogoFriendCode?: string;
  pogoFriendCodes: FriendCodeEntry[];
  snapshot?: MemberSnapshot | null;
  isSynced: boolean;
  isOnline: boolean;
  presenceLabel?: string;
}

export const RoomManagementModal: React.FC<RoomManagementModalProps> = ({
  open,
  serverFriends = [],
  incomingRequests = [],
  outgoingRequests = [],
  pinnedFriendUsernames,
  initialProfileUsername = null,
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
  const { lang, isEn, t } = useI18n();
  const [tab, setTab] = useState<'friends' | 'requests' | 'add'>('friends');
  const [friendSearch, setFriendSearch] = useState('');
  const [addQueryInput, setAddQueryInput] = useState('');
  const [addingBusy, setAddingBusy] = useState(false);
  const [addError, setAddError] = useState<string | null>(null);
  const [busyReqUser, setBusyReqUser] = useState<string | null>(null);
  const [viewingFriendNorm, setViewingFriendNorm] = useState<string | null>(null);
  const [activeQrCode, setActiveQrCode] = useState<string | null>(null);
  const [qrDataUrl, setQrDataUrl] = useState<string | null>(null);
  const [confirmRemoveNorm, setConfirmRemoveNorm] = useState<string | null>(null);

  useEffect(() => {
    if (!open) {
      setViewingFriendNorm(null);
      setActiveQrCode(null);
      setQrDataUrl(null);
      setConfirmRemoveNorm(null);
      return;
    }
    if (initialProfileUsername) {
      setViewingFriendNorm(initialProfileUsername.trim().toLowerCase());
      setTab('friends');
    }
  }, [open, initialProfileUsername]);

  useEffect(() => {
    if (!activeQrCode) {
      setQrDataUrl(null);
      return;
    }
    const digits = activeQrCode.replace(/\D/g, '');
    if (digits.length < 4) {
      setQrDataUrl(null);
      return;
    }
    let cancelled = false;
    void QRCode.toDataURL(digits, {
      width: 220,
      margin: 2,
      color: { dark: '#111827', light: '#ffffff' },
    })
      .then((url) => {
        if (!cancelled) setQrDataUrl(url);
      })
      .catch(() => {
        if (!cancelled) setQrDataUrl(null);
      });
    return () => {
      cancelled = true;
    };
  }, [activeQrCode]);

  const liveRemoteEntries = useMemo(() => Object.entries(remoteMembers), [remoteMembers]);

  // Combine ONLY real mutual friends (live remote snapshots + accepted server friends without first snapshot yet).
  // Legacy local-only `directFriends` are intentionally excluded so unaccepted trainers NEVER appear as friends.
  const { friendsList, allFriendsByNorm, totalFriendsCount } = useMemo(() => {
    const items: FriendListItem[] = [];
    const seenNames = new Set<string>([activeProfile.username.trim().toLowerCase()]);

    for (const [memberId, snap] of liveRemoteEntries) {
      const normName = snap.profile.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      const pres = getFriendPresenceInfo(snap, undefined, lang);
      const sf = serverFriends.find(
        (x) => x.normalizedUsername === normName || x.profileId === snap.profile.id
      );
      const profileCodes = (snap.profile.friendCodes ?? []).filter((fc) =>
        Boolean(fc.code?.replace(/\D/g, ''))
      );
      const fallbackCode = sf?.pogoFriendCode ? formatFriendCode(sf.pogoFriendCode) : undefined;
      const pogoCodes: FriendCodeEntry[] =
        profileCodes.length > 0
          ? profileCodes.map((fc) => ({ ...fc, code: formatFriendCode(fc.code) }))
          : fallbackCode
            ? [{ id: 'primary', code: fallbackCode }]
            : [];
      items.push({
        key: `live-${memberId}`,
        liveMemberId: memberId,
        normalizedUsername: sf?.normalizedUsername ?? normName,
        directFriendId: snap.profile.id,
        username: snap.profile.username,
        team: snap.profile.team,
        avatarId: snap.profile.avatarId,
        trainerLevel: snap.profile.trainerLevel,
        vivillonPatternId: snap.profile.vivillonPatternId,
        tradeSyncFriendCode: sf?.friendCode,
        pogoFriendCode: pogoCodes[0]?.code,
        pogoFriendCodes: pogoCodes,
        snapshot: snap,
        isSynced: true,
        isOnline: pres.isOnline,
        presenceLabel: pres.label,
      });
    }

    for (const sf of serverFriends) {
      const normName = sf.username.trim().toLowerCase();
      if (seenNames.has(normName)) continue;
      seenNames.add(normName);
      const fallbackCode = sf.pogoFriendCode ? formatFriendCode(sf.pogoFriendCode) : undefined;
      items.push({
        key: `sf-${sf.normalizedUsername}`,
        normalizedUsername: sf.normalizedUsername,
        directFriendId: sf.profileId,
        username: sf.username,
        team: sf.snapshot?.profile?.team,
        avatarId: sf.snapshot?.profile?.avatarId,
        trainerLevel: sf.snapshot?.profile?.trainerLevel,
        vivillonPatternId: sf.snapshot?.profile?.vivillonPatternId,
        tradeSyncFriendCode: sf.friendCode,
        pogoFriendCode: fallbackCode,
        pogoFriendCodes: fallbackCode ? [{ id: 'primary', code: fallbackCode }] : [],
        snapshot: sf.snapshot,
        isSynced: false,
        isOnline: false,
        presenceLabel:
          lang === 'ja'
            ? '初回のリスト同期待ち'
            : isEn
              ? 'Waiting for their first list sync'
              : 'Pendiente de subir su primera lista',
      });
    }

    const byNorm = new Map<string, FriendListItem>();
    for (const item of items) {
      byNorm.set(item.normalizedUsername.toLowerCase(), item);
      byNorm.set(item.username.trim().toLowerCase(), item);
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
      return a.username.localeCompare(b.username, lang === 'ja' ? 'ja' : isEn ? 'en' : 'es');
    });
    return { friendsList: sorted, allFriendsByNorm: byNorm, totalFriendsCount: items.length };
  }, [
    activeProfile,
    liveRemoteEntries,
    serverFriends,
    friendSearch,
    pinnedFriendUsernames,
    lang,
    isEn,
  ]);

  if (!open) return null;

  const friendsCount = totalFriendsCount;
  const totalRequestsCount = incomingRequests.length + outgoingRequests.length;
  const pinnedSet = new Set((pinnedFriendUsernames ?? []).map((x) => x.toLowerCase()));
  const hasExplicitPins = Array.isArray(pinnedFriendUsernames);

  const handleAddFriendSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const clean = addQueryInput.trim();
    if (clean.length < 2) {
      setAddError(
        t(
          'Introduce un código de amigo (XXXX-XXXX), @usuario o código de Pokémon GO.',
          'Enter a friend code (XXXX-XXXX), @username, or Pokémon GO friend code.'
        )
      );
      return;
    }
    setAddError(null);
    setAddingBusy(true);
    try {
      const res = onAddFriendByQuery
        ? await onAddFriendByQuery(clean)
        : { ok: false, message: t('No disponible sin conexión.', 'Unavailable offline.') };
      if (!res.ok) {
        setAddError(res.message || t('No se encontró ese entrenador.', 'Trainer not found.'));
        return;
      }
      setAddQueryInput('');
      setTab(res.status === 'requested' ? 'requests' : 'friends');
      onToast(res.message || t('Solicitud enviada correctamente', 'Friend request sent'));
    } finally {
      setAddingBusy(false);
    }
  };

  const selectedFriendProfile = viewingFriendNorm
    ? allFriendsByNorm.get(viewingFriendNorm) ?? null
    : null;

  const getTeamPillClass = (team?: TrainerTeam) => {
    if (team === 'valor') return 'bg-[#F23F43]/15 text-[#F23F43] border-[#F23F43]/35';
    if (team === 'instinct') return 'bg-[#F0B232]/18 text-[#F0B232] border-[#F0B232]/40';
    return 'bg-[#5865F2]/18 text-[#8EA1E1] border-[#5865F2]/40';
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label={t('Mis Amigos', 'My Friends')}
      onClick={onClose}
    >
      <div
        className="w-full max-w-md rounded-3xl soft-card overflow-hidden flex flex-col max-h-[90vh]"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="px-5 py-4 border-b border-zinc-200/80 flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 min-w-0 flex-1">
            {selectedFriendProfile && (
              <button
                type="button"
                onClick={() => {
                  setViewingFriendNorm(null);
                  setActiveQrCode(null);
                  setConfirmRemoveNorm(null);
                }}
                aria-label={t('Volver a Amigos', 'Back to Friends')}
                className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center shrink-0"
              >
                <ChevronLeft className="w-4 h-4" />
              </button>
            )}
            <div className="min-w-0 flex-1">
              <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
                <Wifi className="w-3 h-3" />
                {selectedFriendProfile
                  ? t('Perfil de entrenador', 'Trainer profile')
                  : connectionState === 'live'
                    ? t('Sincronizado en vivo', 'Synced live')
                    : connectionMessage}
              </div>
              <h2 className="text-base font-black text-zinc-900 truncate">
                {selectedFriendProfile
                  ? `@${selectedFriendProfile.username}`
                  : t('Sección de Amigos', 'Friends')}
              </h2>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label={t('Cerrar amigos', 'Close friends')}
            className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Friend Profile Info View (Trainer details, Pokémon GO codes & QR, collection stats — NOT search code) */}
        {selectedFriendProfile ? (() => {
          const fp = selectedFriendProfile;
          const viv = VIVILLON_PATTERNS.find((v) => v.id === fp.vivillonPatternId);
          const isPinned = hasExplicitPins
            ? pinnedSet.has(fp.normalizedUsername.toLowerCase())
            : friendsList.findIndex((x) => x.normalizedUsername === fp.normalizedUsername) < 3;
          const snap = fp.snapshot;
          const hundoMissing = snap?.hundo?.filter?.dexEntries?.length ?? null;
          const shinyMissing = snap?.shiny?.filter?.dexEntries?.length ?? null;
          const shundosCount = snap?.shundos?.length ?? 0;
          const nundosCount = snap?.nundos?.length ?? 0;
          const offersCount = snap?.offers?.length ?? 0;
          const unownCaught = snap?.hundo?.unownObtained
            ? Object.values(snap.hundo.unownObtained).filter(Boolean).length
            : null;
          const vivillonCaught = snap?.hundo?.filter?.excludedVivillon
            ? Object.keys(snap.hundo.filter.excludedVivillon).length
            : null;

          return (
            <div className="px-4 py-4 overflow-y-auto space-y-3 flex-1">
              {/* Hero Identity Card */}
              <div className="p-4 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center gap-3.5">
                <div className="relative shrink-0">
                  <TrainerAvatar
                    username={fp.username}
                    avatarId={fp.avatarId}
                    team={fp.team}
                    size="xl"
                  />
                  <span
                    className={`absolute bottom-0.5 right-0.5 w-3.5 h-3.5 rounded-full border-2 border-white ${
                      fp.isOnline
                        ? 'bg-emerald-500'
                        : fp.isSynced
                          ? 'bg-zinc-400'
                          : 'bg-amber-400'
                    }`}
                  />
                </div>
                <div className="min-w-0 flex-1 space-y-1">
                  <div className="text-base font-black text-zinc-900 truncate">
                    {fp.username}
                  </div>
                  <div className="flex flex-wrap items-center gap-1.5">
                    {fp.team && (
                      <span
                        className={`px-2 py-0.5 rounded-full text-[10.5px] font-extrabold border ${getTeamPillClass(
                          fp.team
                        )}`}
                      >
                        {getTeamLabel(fp.team, lang)}
                      </span>
                    )}
                    {fp.trainerLevel && (
                      <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-700 text-[10.5px] font-mono font-extrabold">
                        {t('Nv.', 'Lv.')} {fp.trainerLevel}
                      </span>
                    )}
                  </div>
                  <div className="text-[11px] text-zinc-500 flex items-center gap-1">
                    {!fp.isSynced && <Clock className="w-3 h-3 text-amber-500 shrink-0" />}
                    <span className={!fp.isSynced ? 'text-amber-500 font-semibold' : ''}>
                      {fp.presenceLabel || t('Listas sincronizadas', 'Lists synced')}
                    </span>
                  </div>
                </div>
              </div>

              {/* Vivillon Postcard Pattern */}
              {viv && (
                <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center gap-3">
                  <img
                    src={getVivillonSpriteUrl(viv, false)}
                    alt={getVivillonLocalizedName(viv, lang)}
                    className="w-10 h-10 object-contain shrink-0 rounded-xl bg-white p-1"
                  />
                  <div className="min-w-0 flex-1">
                    <div className="text-[10px] font-extrabold uppercase tracking-wider text-zinc-500">
                      {t('Motivo de Vivillon (Postales)', 'Vivillon Pattern (Postcards)')}
                    </div>
                    <div className="text-xs font-black text-emerald-500">
                      {getVivillonLocalizedName(viv, lang)}
                    </div>
                  </div>
                </div>
              )}

              {/* App Friend Code */}
              {fp.tradeSyncFriendCode && (
                <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center justify-between gap-2">
                  <div>
                    <div className="text-[10px] font-extrabold uppercase tracking-wider text-zinc-500">
                      {t('Código de Amigo (TradeSync PG)', 'App Friend Code (TradeSync PG)')}
                    </div>
                    <div className="text-sm font-mono font-black text-zinc-900 mt-0.5">
                      {fp.tradeSyncFriendCode}
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={async () => {
                      await copyTextToClipboard(fp.tradeSyncFriendCode!);
                      onToast(
                        t(
                          `Código de app de ${fp.username} copiado`,
                          `${fp.username}'s app code copied`
                        )
                      );
                    }}
                    className="px-3 py-1.5 rounded-full bg-zinc-200 text-zinc-800 text-[11px] font-bold inline-flex items-center gap-1"
                  >
                    <Copy className="w-3 h-3" />
                    {t('Copiar', 'Copy')}
                  </button>
                </div>
              )}

              {/* Pokémon GO Friend Codes + QR */}
              <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2">
                <div className="text-[10px] font-extrabold uppercase tracking-wider text-zinc-500">
                  {t('Código de Pokémon GO', 'Pokémon GO Friend Code')}
                </div>
                {fp.pogoFriendCodes.length > 0 ? (
                  <div className="space-y-2">
                    {fp.pogoFriendCodes.map((fc, idx) => {
                      const isQrOpen = activeQrCode === fc.code;
                      return (
                        <div key={`${fc.id}-${idx}`} className="space-y-2">
                          <div className="flex items-center justify-between gap-2 px-3 py-2 rounded-xl bg-white">
                            <div className="min-w-0">
                              {fc.label && (
                                <div className="text-[10px] font-bold text-zinc-500">
                                  {fc.label}
                                </div>
                              )}
                              <div className="text-xs font-mono font-black text-zinc-900">
                                {fc.code}
                              </div>
                            </div>
                            <div className="flex items-center gap-1.5 shrink-0">
                              <button
                                type="button"
                                onClick={async () => {
                                  await copyTextToClipboard(fc.code.replace(/\D/g, ''));
                                  onToast(
                                    t(
                                      `Código Pokémon GO de ${fp.username} copiado`,
                                      `${fp.username}'s Pokémon GO code copied`
                                    )
                                  );
                                }}
                                className="px-2.5 py-1.5 rounded-xl bg-zinc-100 text-zinc-800 text-[11px] font-bold inline-flex items-center gap-1"
                              >
                                <Copy className="w-3 h-3" />
                                {t('Copiar', 'Copy')}
                              </button>
                              <button
                                type="button"
                                onClick={() => setActiveQrCode(isQrOpen ? null : fc.code)}
                                aria-label={t('Mostrar QR', 'Show QR')}
                                className={`p-1.5 rounded-xl transition ${
                                  isQrOpen ? 'team-btn' : 'bg-zinc-100 text-zinc-800'
                                }`}
                              >
                                <QrCode className="w-3.5 h-3.5" />
                              </button>
                            </div>
                          </div>
                          {isQrOpen && qrDataUrl && (
                            <div className="p-3 rounded-2xl bg-white flex flex-col items-center gap-1.5">
                              <img
                                src={qrDataUrl}
                                alt={t('QR Código Pokémon GO', 'Pokémon GO Code QR')}
                                className="w-40 h-40"
                              />
                              <span className="text-[11px] font-mono font-bold text-zinc-800">
                                {fc.code}
                              </span>
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                ) : (
                  <p className="text-[11px] text-zinc-500">
                    {t(
                      'Todavía no ha añadido su código de Pokémon GO en su perfil.',
                      'Has not added their Pokémon GO friend code to their profile yet.'
                    )}
                  </p>
                )}
              </div>

              {/* Collection Summary (Info only — NOT search code) */}
              {snap && (
                <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2">
                  <div className="text-[10px] font-extrabold uppercase tracking-wider text-zinc-500">
                    {t('Resumen de colección', 'Collection overview')}
                  </div>
                  <div className="grid grid-cols-3 gap-2">
                    <div className="p-2.5 rounded-xl bg-white text-center">
                      <div className="text-sm font-black text-indigo-500">
                        {hundoMissing ?? '—'}
                      </div>
                      <div className="text-[10px] font-bold text-zinc-500">
                        {t('Faltan 100%', '100% left')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-white text-center">
                      <div className="text-sm font-black text-amber-500">
                        {shinyMissing ?? '—'}
                      </div>
                      <div className="text-[10px] font-bold text-zinc-500">
                        {t('Faltan Shiny', 'Shiny left')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-white text-center">
                      <div className="text-sm font-black text-emerald-500">{offersCount}</div>
                      <div className="text-[10px] font-bold text-zinc-500">
                        {t('Ofrece', 'Offers')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-white text-center">
                      <div className="text-sm font-black text-purple-500">{shundosCount}</div>
                      <div className="text-[10px] font-bold text-zinc-500">Shundos ★</div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-white text-center">
                      <div className="text-sm font-black text-rose-500">{nundosCount}</div>
                      <div className="text-[10px] font-bold text-zinc-500">Nundos 0%</div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-white text-center">
                      <div className="text-sm font-black text-sky-500">
                        {unownCaught !== null ? `${unownCaught}/28` : '—'}
                      </div>
                      <div className="text-[10px] font-bold text-zinc-500">Unown</div>
                    </div>
                  </div>
                  {vivillonCaught !== null && (
                    <div className="text-[10.5px] text-zinc-500 flex items-center justify-between px-1 pt-0.5">
                      <span>{t('Motivos Vivillon completados', 'Vivillon patterns completed')}</span>
                      <span className="font-mono font-bold text-zinc-800">{vivillonCaught}/18</span>
                    </div>
                  )}
                </div>
              )}

              {/* Privacy note */}
              <div className="px-3 py-2 rounded-xl bg-zinc-100/70 text-[10.5px] text-zinc-500 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-500 shrink-0" />
                <span>
                  {t(
                    'La ubicación privada del jugador nunca se comparte con otros usuarios.',
                    "The player's private location is never shared with other users."
                  )}
                </span>
              </div>

              {/* Action Buttons */}
              <div className="space-y-2 pt-1">
                {fp.liveMemberId && (
                  <button
                    type="button"
                    onClick={() => {
                      onSelectMemberToView(fp.liveMemberId!);
                      onClose();
                    }}
                    className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
                  >
                    <ListChecks className="w-4 h-4" />
                    {t('Ver sus listas y código', 'View their lists & code')}
                  </button>
                )}
                <div className="grid grid-cols-2 gap-2">
                  {onTogglePinFriend && (
                    <button
                      type="button"
                      onClick={() => onTogglePinFriend(fp.normalizedUsername, fp.username)}
                      className={`py-2 rounded-2xl text-xs font-bold flex items-center justify-center gap-1.5 border ${
                        isPinned
                          ? 'bg-amber-500/15 border-amber-500/40 text-amber-400'
                          : 'bg-zinc-100 border-zinc-200 text-zinc-700'
                      }`}
                    >
                      <Star className={`w-3.5 h-3.5 ${isPinned ? 'fill-amber-400' : ''}`} />
                      {isPinned ? t('Destacado', 'Pinned') : t('Destacar', 'Pin')}
                    </button>
                  )}
                  {onRemoveFriend && (
                    <button
                      type="button"
                      onClick={async () => {
                        if (confirmRemoveNorm !== fp.normalizedUsername) {
                          setConfirmRemoveNorm(fp.normalizedUsername);
                          return;
                        }
                        await onRemoveFriend(fp.normalizedUsername, fp.directFriendId);
                        setViewingFriendNorm(null);
                        setConfirmRemoveNorm(null);
                      }}
                      className={`py-2 rounded-2xl text-xs font-bold flex items-center justify-center gap-1.5 border ${
                        confirmRemoveNorm === fp.normalizedUsername
                          ? 'bg-rose-600 border-rose-500 text-white'
                          : 'bg-rose-500/10 border-rose-500/30 text-rose-500'
                      }`}
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                      {confirmRemoveNorm === fp.normalizedUsername
                        ? t('¿Confirmar?', 'Confirm?')
                        : t('Quitar amigo', 'Remove friend')}
                    </button>
                  )}
                </div>
              </div>
            </div>
          );
        })() : (
          <>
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
              {t('Amigos', 'Friends')} ({friendsCount})
            </button>
            <button
              type="button"
              onClick={() => setTab('requests')}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition flex items-center justify-center gap-1 ${
                tab === 'requests' ? 'segmented-active' : 'text-zinc-500'
              }`}
            >
              <span>{t('Solicitudes', 'Requests')}</span>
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
              {t('+ Añadir', '+ Add')}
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
                    {t(
                      'Pulsa la estrella para poner primero a tus amigos favoritos en Inicio y la barra rápida.',
                      'Tap the star to place your favorite friends first on Home and the quick bar.'
                    )}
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
                    placeholder={t('Buscar amigo por nombre o código...', 'Search friend by name or code...')}
                    className="w-full pl-8 pr-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
                  />
                </div>
              )}

              {friendsList.map((f) => {
                const viv = VIVILLON_PATTERNS.find((v) => v.id === f.vivillonPatternId);
                const isPinned = pinnedSet.has(f.normalizedUsername.toLowerCase());

                return (
                  <div
                    key={f.key}
                    className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <button
                        type="button"
                        onClick={() => setViewingFriendNorm(f.normalizedUsername.toLowerCase())}
                        className="flex items-center gap-2.5 min-w-0 flex-1 text-left active:opacity-80 transition"
                        title={t(`Ver perfil de ${f.username}`, `View ${f.username}'s profile`)}
                      >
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
                        <div className="min-w-0 flex-1">
                          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                            <span className="truncate">{f.username}</span>
                            {f.trainerLevel && (
                              <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                                {t('Nv.', 'Lv.')} {f.trainerLevel}
                              </span>
                            )}
                          </div>
                          <div className="text-[11px] text-zinc-500 flex items-center gap-2 mt-0.5 flex-wrap">
                            {!f.isSynced ? (
                              <span className="inline-flex items-center gap-1 text-amber-500 font-semibold">
                                <Clock className="w-3 h-3" /> {f.presenceLabel}
                              </span>
                            ) : (
                              <span>{f.presenceLabel || t('Listas sincronizadas', 'Lists synced')}</span>
                            )}
                            {viv && (
                              <span className="inline-flex items-center gap-0.5 text-emerald-500 font-semibold">
                                <Bug className="w-3 h-3" /> {getVivillonLocalizedName(viv, lang)}
                              </span>
                            )}
                          </div>
                        </div>
                      </button>
                      <div className="flex items-center gap-1 shrink-0">
                        {onTogglePinFriend && (
                          <button
                            type="button"
                            aria-label={
                              isPinned
                                ? t(`Quitar favorito a ${f.username}`, `Remove ${f.username} from favorites`)
                                : t(`Marcar a ${f.username} como favorito`, `Mark ${f.username} as favorite`)
                            }
                            title={
                              isPinned
                                ? t('Favorito (sale primero en Inicio)', 'Favorite (shown first on Home)')
                                : t('Marcar como favorito', 'Mark as favorite')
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
                        {onRemoveFriend && (
                          <button
                            type="button"
                            aria-label={t(`Quitar amigo ${f.username}`, `Remove friend ${f.username}`)}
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

                    <div className="grid grid-cols-2 gap-1.5">
                      <button
                        type="button"
                        onClick={() => setViewingFriendNorm(f.normalizedUsername.toLowerCase())}
                        className="py-1.5 px-3 rounded-xl bg-zinc-200/80 text-zinc-800 text-[11px] font-bold flex items-center justify-center gap-1.5"
                      >
                        <User className="w-3.5 h-3.5" />
                        {t('Ver perfil', 'View profile')}
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          if (f.liveMemberId) {
                            onSelectMemberToView(f.liveMemberId);
                            onClose();
                          } else {
                            onToast(
                              t(
                                `${f.username} todavía no ha subido su lista de Pokémon. Aparecerá aquí automáticamente en cuanto abra la app.`,
                                `${f.username} hasn't uploaded their Pokémon list yet. It will appear here automatically once they open the app.`
                              )
                            );
                          }
                        }}
                        className={`py-1.5 px-3 rounded-xl text-[11px] font-extrabold flex items-center justify-center gap-1.5 ${
                          f.liveMemberId ? 'team-btn' : 'bg-zinc-200 text-zinc-500'
                        }`}
                      >
                        <ListChecks className="w-3.5 h-3.5" />
                        {f.liveMemberId ? t('Ver lista', 'View list') : t('Sin lista', 'No list')}
                      </button>
                    </div>

                    {f.pogoFriendCode && (
                      <button
                        type="button"
                        onClick={async () => {
                          await copyTextToClipboard(f.pogoFriendCode!.replace(/\D/g, ''));
                          onToast(
                            t(
                              `Código Pokémon GO de ${f.username} copiado`,
                              `${f.username}'s Pokémon GO code copied`
                            )
                          );
                        }}
                        className="w-full px-2.5 py-1.5 rounded-xl bg-white text-[11px] font-mono font-bold text-zinc-800 flex items-center justify-between"
                      >
                        <span>{t('Código GO:', 'GO Code:')} {f.pogoFriendCode}</span>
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
                    {lang === 'ja' ? (
                      <>
                        まだフレンドが登録されていません。<strong>マイプロフィール</strong>から自分のコードを共有するか、
                        <strong>+ 追加</strong>から申請を送ってください。
                      </>
                    ) : isEn ? (
                      <>
                        You haven&apos;t added any friends yet. Share your code from{' '}
                        <strong>My Profile</strong> or send a request in <strong>+ Add</strong>.
                      </>
                    ) : (
                      <>
                        Todavía no tienes amigos añadidos. Comparte tu código desde{' '}
                        <strong>Mi Perfil</strong> o envía una solicitud en <strong>+ Añadir</strong>.
                      </>
                    )}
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
                  {t('Solicitudes recibidas', 'Received requests')} ({incomingRequests.length})
                </div>
                {incomingRequests.length === 0 ? (
                  <div className="p-3.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 text-center text-xs text-zinc-500 flex flex-col items-center gap-1.5">
                    <Inbox className="w-4 h-4 text-zinc-400" />
                    <span>
                      {t(
                        'No tienes solicitudes pendientes por aceptar.',
                        'You have no pending friend requests.'
                      )}
                    </span>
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
                                  {t('Nv.', 'Lv.')} {req.trainerLevel}
                                </span>
                              )}
                            </div>
                            <div className="text-[10.5px] text-zinc-500 flex items-center gap-2">
                              {req.friendCode && <span className="font-mono">{req.friendCode}</span>}
                              {viv && (
                                <span className="text-emerald-500 font-semibold">
                                  {getVivillonLocalizedName(viv, lang)}
                                </span>
                              )}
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
                            {t('Aceptar', 'Accept')}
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
                            {t('Rechazar', 'Decline')}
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
                    {t('Enviadas pendientes', 'Sent requests')} ({outgoingRequests.length})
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
                              {t('Esperando confirmación', 'Waiting for confirmation')}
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
                          {t('Cancelar', 'Cancel')}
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
                {t('Enviar solicitud de amistad', 'Send friend request')}
              </div>
              <p className="text-[11px] text-zinc-500 leading-relaxed">
                {lang === 'ja' ? (
                  <>
                    相手の<strong>アプリのフレンドコード</strong>（8桁 例：<code>4829-7163</code>）、
                    <strong>@ユーザー名</strong>、または<strong>Pokémon GOフレンドコード</strong>を入力してください。
                  </>
                ) : isEn ? (
                  <>
                    Enter their <strong>app Friend Code</strong> (8 digits, e.g.{' '}
                    <code>4829-7163</code>), their <strong>@username</strong>, or their{' '}
                    <strong>Pokémon GO friend code</strong>.
                  </>
                ) : (
                  <>
                    Introduce su <strong>Código de Amigo de la app</strong> (8 dígitos, ej.{' '}
                    <code>4829-7163</code>), su <strong>@usuario</strong> o su{' '}
                    <strong>código de Pokémon GO</strong>.
                  </>
                )}
              </p>
              <input
                type="text"
                value={addQueryInput}
                onChange={(e) => {
                  setAddQueryInput(e.target.value);
                  setAddError(null);
                }}
                placeholder={t('Ej. 4829-7163 o @NombreEntrenador', 'e.g. 4829-7163 or @TrainerName')}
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
                {addingBusy
                  ? t('Enviando solicitud...', 'Sending request...')
                  : t('Enviar solicitud de amistad', 'Send friend request')}
              </button>
              <p className="text-[10.5px] text-zinc-500 text-center">
                {lang === 'ja' ? (
                  <>
                    プライバシー保護のため、リストやPokémon GOコードは申請が承認された後にのみ共有されます。自分のフレンドコードは<strong>マイプロフィール</strong>で確認できます。
                  </>
                ) : isEn ? (
                  <>
                    For privacy, your lists and Pokémon GO codes are only shared once the request is accepted. Your own friend code is in <strong>My Profile</strong>.
                  </>
                ) : (
                  <>
                    Por privacidad, vuestras listas y códigos de Pokémon GO solo se comparten cuando la solicitud es aceptada. Tu propio código de amigo está en <strong>Mi Perfil</strong>.
                  </>
                )}
              </p>
            </form>
          )}
        </div>
          </>
        )}
      </div>
    </div>
  );
};
