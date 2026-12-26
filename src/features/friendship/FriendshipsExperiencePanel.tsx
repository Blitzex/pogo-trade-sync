import React, { useEffect, useMemo, useState } from 'react';
import {
  Sparkles,
  ImageUp,
  Layers,
  Power,
  Clock,
  Check,
  Minus,
  Trash2,
  Plus,
  Users,
  Bug,
  Compass,
  MapPin,
  RefreshCw,
  UserPlus,
  ClipboardPaste,
  ChevronDown,
  ChevronUp,
  Link2,
} from 'lucide-react';
import { Capacitor } from '@capacitor/core';
import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  getVivillonSpriteUrl,
} from '../../data/vivillon';
import { TrainerAvatar } from '../../components/TrainerAvatar';
import { DEFAULT_IV_RENAME_RULES, type IvRenameRules } from '../../engine/ivRenameEngine';
import { useI18n } from '../../i18n/useI18n';
import { VivillonFinderPanel } from '../vivillonFinder/VivillonFinderPanel';
import {
  consumePendingFriendshipScansNative,
  getOverlayStatus,
  recognizeFriendshipImageNative,
  recognizePostcardImageNative,
  toggleFloatingOverlayUnified,
  type OverlayStatus,
} from '../../services/floatingOverlayService';
import {
  fetchDiscoverTrainers,
  fetchRemotePostcardOverrides,
  pushSharedFriendshipXp,
  saveRemotePostcardOverride,
  type DiscoverTrainerItem,
  type IncomingFriendRequest,
  type OutgoingFriendRequest,
  type ServerFriendRecord,
} from '../../services/friendsSyncService';
import type { AccountSession } from '../../services/accountAuthService';
import type {
  BackendMode,
  CategoryState,
  FriendshipTargetTier,
  FriendshipTrackerEntry,
  TradeOfferEntry,
  TrainerProfile,
} from '../../types/appTypes';
import {
  FRIENDSHIP_TIERS,
  FRIENDSHIP_TIER_ORDER,
  advanceEntryAfterLevelUp,
  attachPostcardVivillonToFriend,
  computeLuckyEggSummary,
  formatLastUpdatedFreshness,
  getTierXp,
  normalizeFriendHandle,
  parseFriendshipOcrText,
  resolveEffectiveFriendshipVivillon,
  upsertFriendshipEntry,
} from './friendshipXpEngine';
import {
  formatPostcardVivillonVerdict,
  mergeRemotePostcardOverrides,
  normalizePostcardLocationKey,
  resolveVivillonFromPostcardText,
  saveLearnedPostcardOverride,
  type PostcardVivillonMatch,
} from './postcardVivillonEngine';

interface FriendshipsExperiencePanelProps {
  profile: TrainerProfile;
  session: AccountSession | null;
  rules?: IvRenameRules;
  myHundo: CategoryState;
  myShiny: CategoryState;
  myOffers: TradeOfferEntry[];
  friendshipEntries: FriendshipTrackerEntry[];
  serverFriends: ServerFriendRecord[];
  incomingRequests: IncomingFriendRequest[];
  outgoingRequests: OutgoingFriendRequest[];
  hiddenUserIds: string[];
  activeRoomCode: string;
  backendMode?: BackendMode;
  customBackendUrl?: string;
  onChangeFriendshipEntries: (next: FriendshipTrackerEntry[]) => void;
  onSendFriendRequest: (
    query: string
  ) => Promise<{
    ok: boolean;
    status?: 'requested' | 'accepted' | 'already_friends' | 'pending';
    message?: string;
  }>;
  onAcceptFriendRequest: (requesterNormalizedUsername: string) => Promise<void>;
  onHideUser: (profileId: string) => void;
  onRestoreHidden: () => void;
  onOpenProfile: () => void;
  onToast: (msg: string) => void;
}

function readFileAsDataUrl(file: File): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result || ''));
    reader.onerror = () => reject(new Error('read_error'));
    reader.readAsDataURL(file);
  });
}

function formatXp(n: number, isEn: boolean): string {
  return n.toLocaleString(isEn ? 'en-US' : 'es-ES');
}

function formatRelativeOnline(ts: number, isEn: boolean): string {
  if (!ts) return isEn ? 'Recently' : 'Reciente';
  const diffMin = Math.max(1, Math.floor((Date.now() - ts) / 60_000));
  if (diffMin < 15) return isEn ? 'Active now' : 'Activo ahora';
  if (diffMin < 60) return isEn ? `${diffMin}m ago` : `Hace ${diffMin} min`;
  const diffH = Math.floor(diffMin / 60);
  if (diffH < 24) return isEn ? `${diffH}h ago` : `Hace ${diffH} h`;
  const diffD = Math.floor(diffH / 24);
  return isEn ? `${diffD}d ago` : `Hace ${diffD} d`;
}

export const FriendshipsExperiencePanel: React.FC<FriendshipsExperiencePanelProps> = ({
  profile,
  session,
  rules = DEFAULT_IV_RENAME_RULES,
  myHundo,
  myShiny,
  myOffers,
  friendshipEntries,
  serverFriends,
  incomingRequests,
  outgoingRequests,
  hiddenUserIds,
  activeRoomCode,
  backendMode,
  customBackendUrl,
  onChangeFriendshipEntries,
  onSendFriendRequest,
  onAcceptFriendRequest,
  onHideUser,
  onRestoreHidden,
  onOpenProfile,
  onToast,
}) => {
  const { isEn, lang, t } = useI18n();
  const isNativeAndroid = Capacitor.isNativePlatform() && Capacitor.getPlatform() === 'android';

  const [activeTab, setActiveTab] = useState<'xp' | 'vivillon' | 'discover'>('xp');
  const [overlayStatus, setOverlayStatus] = useState<OverlayStatus>({
    running: false,
    hasOverlayPermission: false,
    hasScreenScanPermission: false,
  });

  // Tab 1 (XP & Lucky Egg) state
  const [scanningFriendShots, setScanningFriendShots] = useState(false);
  const [showTextPasteBox, setShowTextPasteBox] = useState(false);
  const [pastedOcrText, setPastedOcrText] = useState('');
  const [showManualForm, setShowManualForm] = useState(false);
  const [manualName, setManualName] = useState('');
  const [manualTier, setManualTier] = useState<FriendshipTargetTier>('ultra');
  const [manualPoints, setManualPoints] = useState<number>(1);
  const [manualLucky, setManualLucky] = useState(false);

  // Tab 2 (Postcard Vivillon OCR Scanner) state
  const [scanningPostcard, setScanningPostcard] = useState(false);
  const [postcardInput, setPostcardInput] = useState('');
  const [postcardMatch, setPostcardMatch] = useState<PostcardVivillonMatch | null>(null);
  const [postcardRawLocation, setPostcardRawLocation] = useState('');
  const [postcardOverridePicker, setPostcardOverridePicker] = useState('');
  const [overrideTick, setOverrideTick] = useState(0);

  // Tab 3 (Discover Trainers) state
  const [discoverLoading, setDiscoverLoading] = useState(false);
  const [friendsOfFriends, setFriendsOfFriends] = useState<DiscoverTrainerItem[]>([]);
  const [mostActive, setMostActive] = useState<DiscoverTrainerItem[]>([]);
  const [discoverLoadedOnce, setDiscoverLoadedOnce] = useState(false);
  const [sendingTo, setSendingTo] = useState<string>('');

  const serverFriendsByNorm = useMemo(() => {
    const map = new Map<string, ServerFriendRecord>();
    for (const f of serverFriends) {
      map.set(f.normalizedUsername.toLowerCase(), f);
    }
    return map;
  }, [serverFriends]);

  const findLinkedServerFriend = (entry: FriendshipTrackerEntry): ServerFriendRecord | null => {
    if (entry.linkedAccountUsername) {
      return serverFriendsByNorm.get(entry.linkedAccountUsername.toLowerCase()) ?? null;
    }
    return serverFriendsByNorm.get(normalizeFriendHandle(entry.trainerName)) ?? null;
  };

  const syncLinkedEntryToServer = (entry: FriendshipTrackerEntry) => {
    const linked = findLinkedServerFriend(entry);
    if (!linked) return;
    void pushSharedFriendshipXp({
      session,
      username: profile.username,
      profileId: profile.id,
      friendNormalizedUsername: linked.normalizedUsername,
      targetTier: entry.targetTier,
      pointsRemaining: entry.pointsRemaining,
      isLuckyFriend: entry.isLuckyFriend,
      updatedAt: entry.updatedAt,
      serverUrl: customBackendUrl,
    });
  };

  const summary = useMemo(
    () => computeLuckyEggSummary(friendshipEntries),
    [friendshipEntries]
  );

  // Sync overlay status + pull pending overlay friendship scans + pull learned postcard overrides
  useEffect(() => {
    void getOverlayStatus().then(setOverlayStatus);
    void fetchRemotePostcardOverrides(customBackendUrl).then((remote) => {
      if (remote && mergeRemotePostcardOverrides(remote) > 0) {
        setOverrideTick((n) => n + 1);
      }
    });
    if (isNativeAndroid) {
      void consumePendingFriendshipScansNative().then((queued) => {
        if (queued.length === 0) return;
        let next = [...friendshipEntries];
        let count = 0;
        for (const item of queued) {
          if (!item.trainerName) continue;
          const validTier = FRIENDSHIP_TIER_ORDER.includes(item.targetTier as FriendshipTargetTier)
            ? (item.targetTier as FriendshipTargetTier)
            : 'good';
          next = upsertFriendshipEntry(next, {
            trainerName: item.trainerName,
            targetTier: validTier,
            pointsRemaining: item.pointsRemaining,
            isLuckyFriend: item.isLuckyFriend,
            updatedAt: item.updatedAt || Date.now(),
            source: 'ocr_overlay',
          });
          count++;
        }
        if (count > 0) {
          onChangeFriendshipEntries(next);
          onToast(
            t(
              `Importadas ${count} amistades del escáner flotante`,
              `Imported ${count} friendships from floating scanner`
            )
          );
        }
      });
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const loadDiscover = async () => {
    setDiscoverLoading(true);
    try {
      const data = await fetchDiscoverTrainers({
        session,
        username: profile.username,
        profileId: profile.id,
        serverUrl: customBackendUrl,
      });
      if (data) {
        setFriendsOfFriends(data.friendsOfFriends);
        setMostActive(data.mostActive);
      }
      setDiscoverLoadedOnce(true);
    } finally {
      setDiscoverLoading(false);
    }
  };

  useEffect(() => {
    if (activeTab === 'discover' && !discoverLoadedOnce) {
      void loadDiscover();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeTab, discoverLoadedOnce]);

  // Re-evaluate postcard input whenever overrideTick changes
  useEffect(() => {
    if (!postcardInput.trim()) {
      setPostcardMatch(null);
      return;
    }
    setPostcardMatch(resolveVivillonFromPostcardText(postcardInput));
  }, [postcardInput, overrideTick]);

  const handleToggleFriendshipOverlay = async () => {
    const { status, message } = await toggleFloatingOverlayUnified(
      overlayStatus.running,
      rules,
      '',
      profile.team,
      { initialTab: 'friendship' }
    );
    onToast(message);
    setOverlayStatus(status);
  };

  const handleBatchFriendshipScreenshots = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files ?? []);
    e.target.value = '';
    if (files.length === 0) return;

    if (!isNativeAndroid) {
      setShowTextPasteBox(true);
      onToast(
        t(
          'En iPhone/Web copia el texto de la captura (Texto en Vivo) y pégalo abajo.',
          'On iPhone/Web copy text from the screenshot (Live Text) and paste it below.'
        )
      );
      return;
    }

    setScanningFriendShots(true);
    try {
      let next = [...friendshipEntries];
      let successCount = 0;
      let failedCount = 0;

      for (const file of files) {
        try {
          const dataUrl = await readFileAsDataUrl(file);
          const nativeRes = await recognizeFriendshipImageNative(dataUrl);
          const parsed =
            nativeRes?.found && nativeRes.targetTier && nativeRes.pointsRemaining
              ? {
                  trainerName: nativeRes.trainerName || '',
                  targetTier: nativeRes.targetTier as FriendshipTargetTier,
                  pointsRemaining: nativeRes.pointsRemaining,
                  isLuckyFriend: Boolean(nativeRes.isLuckyFriend),
                }
              : nativeRes?.rawText
                ? parseFriendshipOcrText(nativeRes.rawText)
                : null;

          if (parsed && parsed.trainerName) {
            next = upsertFriendshipEntry(next, {
              trainerName: parsed.trainerName,
              targetTier: parsed.targetTier,
              pointsRemaining: parsed.pointsRemaining,
              isLuckyFriend: parsed.isLuckyFriend,
              updatedAt: Date.now(),
              source: 'ocr_screenshot',
            });
            const updatedItem = next[0];
            if (updatedItem) syncLinkedEntryToServer(updatedItem);
            successCount++;
          } else {
            failedCount++;
          }
        } catch {
          failedCount++;
        }
      }

      if (successCount > 0) {
        onChangeFriendshipEntries(next);
        onToast(
          failedCount > 0
            ? t(
                `OCR completado: ${successCount} amistades actualizadas (${failedCount} sin detectar)`,
                `OCR done: ${successCount} friendships updated (${failedCount} unreadable)`
              )
            : t(
                `OCR completado: ${successCount} amistad${successCount === 1 ? '' : 'es'} actualizada${successCount === 1 ? '' : 's'}`,
                `OCR done: ${successCount} friendship${successCount === 1 ? '' : 's'} updated`
              )
        );
      } else {
        onToast(
          t(
            'No se pudo leer la pantalla de amistad. Abre los corazones del amigo antes de hacer captura.',
            'Could not read the friendship screen. Open the friend hearts popup before capturing.'
          )
        );
      }
    } finally {
      setScanningFriendShots(false);
    }
  };

  const handleParsePastedFriendship = () => {
    const parsed = parseFriendshipOcrText(pastedOcrText);
    if (!parsed) {
      onToast(
        t(
          'No se reconocieron los puntos de amistad en el texto pegado.',
          'Could not detect friendship points in the pasted text.'
        )
      );
      return;
    }
    const name = parsed.trainerName || manualName.trim();
    if (!name) {
      setManualTier(parsed.targetTier);
      setManualPoints(parsed.pointsRemaining);
      setManualLucky(parsed.isLuckyFriend);
      setShowManualForm(true);
      onToast(
        t(
          'Puntos leídos; escribe el nick del amigo para guardarlo.',
          'Points detected; type the friend nickname to save.'
        )
      );
      return;
    }
    const next = upsertFriendshipEntry(friendshipEntries, {
      trainerName: name,
      targetTier: parsed.targetTier,
      pointsRemaining: parsed.pointsRemaining,
      isLuckyFriend: parsed.isLuckyFriend,
      updatedAt: Date.now(),
      source: 'ocr_screenshot',
    });
    onChangeFriendshipEntries(next);
    setPastedOcrText('');
    setShowTextPasteBox(false);
    onToast(
      t(
        `Guardado: ${name} (${parsed.pointsRemaining} pt${parsed.pointsRemaining === 1 ? '' : 's'})`,
        `Saved: ${name} (${parsed.pointsRemaining} pt${parsed.pointsRemaining === 1 ? '' : 's'})`
      )
    );
  };

  const handleAddManualFriendship = (e: React.FormEvent) => {
    e.preventDefault();
    if (!manualName.trim()) {
      onToast(t('Escribe el nick del amigo', 'Enter the friend nickname'));
      return;
    }
    const next = upsertFriendshipEntry(friendshipEntries, {
      trainerName: manualName.trim(),
      targetTier: manualTier,
      pointsRemaining: manualPoints,
      isLuckyFriend: manualLucky,
      updatedAt: Date.now(),
      source: 'manual',
    });
    onChangeFriendshipEntries(next);
    setManualName('');
    setManualPoints(1);
    setManualLucky(false);
    setShowManualForm(false);
    onToast(t('Amistad guardada en tu registro de XP', 'Friendship saved to XP tracker'));
  };

  const handleScanPostcardScreenshot = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    e.target.value = '';
    if (!file) return;
    if (!isNativeAndroid) {
      onToast(
        t(
          'En iPhone/Web pega la ciudad/país de la postal en el cuadro de abajo.',
          'On iPhone/Web paste the postcard city/country in the box below.'
        )
      );
      return;
    }
    setScanningPostcard(true);
    try {
      const dataUrl = await readFileAsDataUrl(file);
      const res = await recognizePostcardImageNative(dataUrl);
      const raw = res?.rawText || res?.locationText || '';
      if (!raw.trim()) {
        onToast(
          t(
            'No se pudo leer la ubicación en la postal. Asegúrate de que se vea «Saludos desde...».',
            'Could not read the postcard location. Make sure "Greetings from..." is visible.'
          )
        );
        return;
      }
      const match = resolveVivillonFromPostcardText(raw);
      setPostcardRawLocation(res?.locationText || match?.locationText || raw.slice(0, 80));
      setPostcardInput(res?.locationText || raw);
      setPostcardMatch(match);
      if (match) {
        const sender = match.senderName || res?.senderName || '';
        if (sender && match.confidence === 'exact') {
          onChangeFriendshipEntries(
            attachPostcardVivillonToFriend(friendshipEntries, sender, match.primary.id)
          );
        }
        onToast(
          `🦋 ${formatPostcardVivillonVerdict(match, lang)} · ${match.locationText}`
        );
      } else {
        onToast(
          t(
            'Ubicación leída, pero no reconocida automáticamente. Puedes elegir su motivo abajo para que la app lo aprenda.',
            'Location read, not auto-matched. Pick its pattern below so the app learns it.'
          )
        );
      }
    } finally {
      setScanningPostcard(false);
    }
  };

  const handleLearnPostcardPattern = async (
    locationText: string,
    patternId: string,
    senderName?: string
  ) => {
    if (!locationText.trim() || !patternId) return;
    saveLearnedPostcardOverride(locationText, patternId);
    setOverrideTick((n) => n + 1);
    if (senderName && senderName.trim()) {
      onChangeFriendshipEntries(
        attachPostcardVivillonToFriend(friendshipEntries, senderName.trim(), patternId)
      );
    }
    const pat = VIVILLON_PATTERNS.find((p) => p.id === patternId);
    const patName = pat ? getVivillonLocalizedName(pat, lang) : patternId;
    onToast(
      senderName?.trim()
        ? t(
            `¡Aprendido! «${locationText}» → ${patName} (guardado en @${senderName.trim()})`,
            `Learned! "${locationText}" → ${patName} (saved to @${senderName.trim()})`
          )
        : t(
            `¡Aprendido! «${locationText}» → ${patName}`,
            `Learned! "${locationText}" → ${patName}`
          )
    );
    void saveRemotePostcardOverride({
      session,
      username: profile.username,
      profileId: profile.id,
      locationKey: normalizePostcardLocationKey(locationText),
      patternId,
      serverUrl: customBackendUrl,
    });
  };

  const isVivillonPatternStillWanted = (patternId: string): boolean => {
    const hundoMap = myHundo.formsObtained ?? {};
    const shinyMap = myShiny.formsObtained ?? {};
    const key = `vivillon:${patternId}`;
    return !hundoMap[key] || !shinyMap[key];
  };

  const renderFriendshipCard = (entry: FriendshipTrackerEntry) => {
    const tierInfo = FRIENDSHIP_TIERS[entry.targetTier] ?? FRIENDSHIP_TIERS.good;
    const xp = getTierXp(entry.targetTier);
    const freshness = formatLastUpdatedFreshness(entry.updatedAt, Date.now(), isEn);
    const isReady = entry.pointsRemaining <= 1;
    const linkedFriend = findLinkedServerFriend(entry);
    const effViv = resolveEffectiveFriendshipVivillon(
      entry,
      linkedFriend?.snapshot?.profile.vivillonPatternId
    );
    const vivPat = effViv.patternId
      ? VIVILLON_PATTERNS.find((p) => p.id === effViv.patternId)
      : null;

    return (
      <div
        key={entry.id}
        className={`soft-card rounded-3xl p-3.5 space-y-2.5 ${
          isReady ? 'border-emerald-500/45' : ''
        }`}
      >
        <div className="flex items-start justify-between gap-2">
          <div className="min-w-0 flex-1 space-y-0.5">
            <div className="flex items-center gap-1.5 flex-wrap">
              <span className="text-sm font-black text-zinc-900 truncate">
                {entry.trainerName}
              </span>
              {entry.isLuckyFriend && (
                <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 border border-amber-500/40 text-[9.5px] font-extrabold">
                  ✨ {t('Suerte', 'Lucky')}
                </span>
              )}
              {vivPat && (
                <span
                  className="px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 text-[9.5px] font-extrabold"
                  title={
                    effViv.fromAccountProfile
                      ? t('Motivo de su perfil en la app', 'From their app profile')
                      : t('Detectado por sus postales', 'Detected from their postcards')
                  }
                >
                  🦋 {getVivillonLocalizedName(vivPat, lang)}
                </span>
              )}
              {tierInfo.unlocksRemoteTrade && (
                <span className="px-2 py-0.5 rounded-full bg-sky-500/18 text-sky-400 border border-sky-500/35 text-[9.5px] font-extrabold">
                  {t('Remoto', 'Remote')}
                </span>
              )}
            </div>
            <div className="text-[11px] font-bold text-zinc-600">
              {isEn ? tierInfo.labelEn : tierInfo.labelEs} ·{' '}
              <span className="font-mono text-zinc-900">
                {formatXp(xp.base, isEn)} XP
              </span>{' '}
              <span className="font-mono text-emerald-500">
                ({formatXp(xp.luckyEgg, isEn)} 🥚)
              </span>
            </div>
            <div className="flex items-center gap-2 flex-wrap">
              <span
                className={`text-[10px] font-bold inline-flex items-center gap-1 ${
                  freshness.staleLevel === 'stale'
                    ? 'text-rose-400'
                    : freshness.staleLevel === 'aging'
                      ? 'text-amber-400'
                      : 'text-zinc-500'
                }`}
              >
                <Clock className="w-3 h-3 shrink-0" />
                {freshness.label}
              </span>
              {linkedFriend && (
                <span className="text-[10px] font-bold text-indigo-400 inline-flex items-center gap-1">
                  <Link2 className="w-3 h-3 shrink-0" />
                  {t(`Sincronizado con @${linkedFriend.username}`, `Synced with @${linkedFriend.username}`)}
                </span>
              )}
            </div>
          </div>

          <span
            className={`px-2.5 py-1 rounded-full text-xs font-mono font-black border shrink-0 ${
              isReady
                ? 'bg-emerald-500/20 text-emerald-400 border-emerald-500/45'
                : entry.pointsRemaining <= 5
                  ? 'bg-amber-500/18 text-amber-400 border-amber-500/35'
                  : 'bg-zinc-100 text-zinc-700 border-zinc-200'
            }`}
          >
            {entry.pointsRemaining} {entry.pointsRemaining === 1 ? 'pt' : 'pts'}
          </span>
        </div>

        {/* Optional link to a TradeSync PG friend account for mutual days sync */}
        {serverFriends.length > 0 && (
          <div className="flex items-center gap-2 text-[10.5px]">
            <Link2 className="w-3.5 h-3.5 text-zinc-400 shrink-0" />
            <select
              aria-label={t('Vincular cuenta de la app', 'Link app account')}
              value={entry.linkedAccountUsername ?? (linkedFriend?.normalizedUsername ?? '')}
              onChange={(e) => {
                const targetNorm = e.target.value;
                const updatedEntry: FriendshipTrackerEntry = {
                  ...entry,
                  linkedAccountUsername: targetNorm || undefined,
                };
                onChangeFriendshipEntries(
                  friendshipEntries.map((item) =>
                    item.id === entry.id ? updatedEntry : item
                  )
                );
                if (targetNorm) {
                  syncLinkedEntryToServer(updatedEntry);
                  const friendName = serverFriendsByNorm.get(targetNorm)?.username ?? targetNorm;
                  onToast(
                    t(
                      `Vinculado con @${friendName}: ahora compartís los puntos de amistad`,
                      `Linked with @${friendName}: friendship points now sync mutually`
                    )
                  );
                }
              }}
              className="flex-1 min-w-0 px-2.5 py-1 rounded-xl bg-zinc-100 text-[10.5px] font-bold text-zinc-700"
            >
              <option value="">
                {t('Sin cuenta vinculada en TradeSync PG', 'Not linked to a TradeSync PG account')}
              </option>
              {serverFriends.map((sf) => (
                <option key={sf.normalizedUsername} value={sf.normalizedUsername}>
                  @{sf.username}
                </option>
              ))}
            </select>
          </div>
        )}

        <div className="flex items-center gap-1.5">
          {entry.pointsRemaining > 1 && (
            <button
              type="button"
              onClick={() => {
                const updatedItem: FriendshipTrackerEntry = {
                  ...entry,
                  pointsRemaining: Math.max(1, entry.pointsRemaining - 1),
                  updatedAt: Date.now(),
                };
                const updated = friendshipEntries.map((item) =>
                  item.id === entry.id ? updatedItem : item
                );
                onChangeFriendshipEntries(updated);
                syncLinkedEntryToServer(updatedItem);
              }}
              className="flex-1 py-1.5 px-2.5 rounded-xl bg-zinc-100 text-zinc-800 text-[11px] font-extrabold inline-flex items-center justify-center gap-1"
            >
              <Minus className="w-3 h-3" />
              {t('-1 punto', '-1 point')}
            </button>
          )}
          <button
            type="button"
            onClick={() => {
              const advanced = advanceEntryAfterLevelUp(entry);
              const updated = friendshipEntries.map((item) =>
                item.id === entry.id ? advanced : item
              );
              onChangeFriendshipEntries(updated);
              syncLinkedEntryToServer(advanced);
              onToast(
                t(
                  `¡${entry.trainerName} subido! +${formatXp(xp.base, false)} XP (${formatXp(xp.luckyEgg, false)} con Huevo)`,
                  `${entry.trainerName} leveled up! +${formatXp(xp.base, true)} XP`
                )
              );
            }}
            className="flex-1 py-1.5 px-2.5 rounded-xl bg-emerald-500/18 border border-emerald-500/35 text-emerald-400 text-[11px] font-extrabold inline-flex items-center justify-center gap-1"
          >
            <Check className="w-3.5 h-3.5" />
            {t('Subido ✓', 'Leveled up ✓')}
          </button>
          <button
            type="button"
            onClick={() =>
              onChangeFriendshipEntries(friendshipEntries.filter((i) => i.id !== entry.id))
            }
            aria-label={t('Eliminar seguimiento', 'Remove tracker entry')}
            className="p-1.5 rounded-xl bg-rose-500/15 text-rose-400 shrink-0"
          >
            <Trash2 className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>
    );
  };

  const renderDiscoverCard = (item: DiscoverTrainerItem) => {
    const vivPat = item.vivillonPatternId
      ? VIVILLON_PATTERNS.find((p) => p.id === item.vivillonPatternId)
      : null;
    const isBusy = sendingTo === item.normalizedUsername;
    return (
      <div key={item.normalizedUsername} className="soft-card rounded-3xl p-3.5 space-y-2.5">
        <div className="flex items-center justify-between gap-2.5">
          <div className="flex items-center gap-2.5 min-w-0">
            <TrainerAvatar
              username={item.username}
              avatarId={item.avatarId}
              size="md"
              team={
                item.team === 'valor' || item.team === 'mystic' || item.team === 'instinct'
                  ? item.team
                  : undefined
              }
            />
            <div className="min-w-0">
              <div className="flex items-center gap-1.5 flex-wrap">
                <span className="text-sm font-black text-zinc-900 truncate">
                  {item.username}
                </span>
                {item.trainerLevel && item.trainerLevel > 0 && (
                  <span className="text-[10.5px] font-mono font-bold text-zinc-500">
                    {t('Nv.', 'Lv.')} {item.trainerLevel}
                  </span>
                )}
              </div>
              <div className="text-[10.5px] text-zinc-500 flex items-center gap-1.5 flex-wrap">
                <span>{formatRelativeOnline(item.lastOnlineAt, isEn)}</span>
                {vivPat && (
                  <>
                    <span>·</span>
                    <span className="font-bold text-emerald-500">
                      🦋 {getVivillonLocalizedName(vivPat, lang)}
                    </span>
                  </>
                )}
              </div>
              {item.mutualFriendsCount > 0 && (
                <div className="text-[10.5px] font-bold text-indigo-400 mt-0.5">
                  {t(
                    `${item.mutualFriendsCount} amigo${item.mutualFriendsCount === 1 ? '' : 's'} en común (${item.mutualFriendNames.join(', ')})`,
                    `${item.mutualFriendsCount} mutual friend${item.mutualFriendsCount === 1 ? '' : 's'} (${item.mutualFriendNames.join(', ')})`
                  )}
                </div>
              )}
            </div>
          </div>

          <button
            type="button"
            disabled={item.requestPending || isBusy}
            onClick={async () => {
              setSendingTo(item.normalizedUsername);
              try {
                const res = await onSendFriendRequest(item.friendCode || item.username);
                onToast(
                  res.message ||
                    (res.ok
                      ? t('Solicitud enviada', 'Request sent')
                      : t('No se pudo enviar la solicitud', 'Could not send request'))
                );
                if (res.ok) {
                  await loadDiscover();
                }
              } finally {
                setSendingTo('');
              }
            }}
            className={`px-3 py-1.5 rounded-full text-[11px] font-extrabold inline-flex items-center gap-1 shrink-0 ${
              item.requestPending
                ? 'bg-zinc-200 text-zinc-500'
                : 'team-btn'
            }`}
          >
            <UserPlus className="w-3.5 h-3.5" />
            {item.requestPending
              ? t('Enviada', 'Pending')
              : isBusy
                ? '...'
                : t('Añadir', 'Add')}
          </button>
        </div>
      </div>
    );
  };

  return (
    <div className="space-y-3.5">
      {/* 3-Tab Segmented Switcher */}
      <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
        <button
          type="button"
          onClick={() => setActiveTab('xp')}
          data-testid="friendships-tab-xp"
          className={`py-2 px-2 rounded-full text-[11px] font-extrabold transition inline-flex items-center justify-center gap-1 truncate ${
            activeTab === 'xp' ? 'segmented-active shadow-xs' : 'text-zinc-500'
          }`}
        >
          <Sparkles className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">{t('XP y Huevo', 'XP & Egg')}</span>
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('vivillon')}
          data-testid="friendships-tab-vivillon"
          className={`py-2 px-2 rounded-full text-[11px] font-extrabold transition inline-flex items-center justify-center gap-1 truncate ${
            activeTab === 'vivillon' ? 'segmented-active shadow-xs' : 'text-zinc-500'
          }`}
        >
          <Bug className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">Vivillon</span>
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('discover')}
          data-testid="friendships-tab-discover"
          className={`py-2 px-2 rounded-full text-[11px] font-extrabold transition inline-flex items-center justify-center gap-1 truncate ${
            activeTab === 'discover' ? 'segmented-active shadow-xs' : 'text-zinc-500'
          }`}
        >
          <Compass className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">{t('Descubrir', 'Discover')}</span>
        </button>
      </div>

      {/* TAB 1: XP & LUCKY EGG (OCR-FIRST) */}
      {activeTab === 'xp' && (
        <div className="space-y-3.5">
          {/* Primary Hero Card: OCR Friendship Scanner */}
          <div className="soft-card rounded-3xl p-4 space-y-3">
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-2.5 min-w-0">
                <div className="w-10 h-10 rounded-2xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center shrink-0">
                  <Layers className="w-5 h-5" />
                </div>
                <div className="min-w-0">
                  <div className="text-sm font-black text-zinc-900">
                    {t('Escáner OCR de Amistades y XP', 'Friendship & XP OCR Scanner')}
                  </div>
                  <div className="text-[11px] text-zinc-500 leading-snug">
                    {t(
                      'Lee automáticamente nick, nivel (hasta Inquebrantable +150k XP), puntos restantes y Suerte',
                      'Reads nickname, tier (up to Forever +150k XP), points left & Lucky Friend'
                    )}
                  </div>
                </div>
              </div>
            </div>

            {isNativeAndroid && (
              <div className="flex items-center justify-between gap-2 p-2.5 rounded-2xl bg-zinc-100/80 border border-zinc-200/80">
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                    {t('Escáner flotante en vivo', 'Live floating scanner')}
                    <span
                      className={`w-2 h-2 rounded-full ${
                        overlayStatus.running ? 'bg-emerald-500' : 'bg-zinc-300'
                      }`}
                    />
                  </div>
                  <div className="text-[10.5px] text-zinc-500 truncate">
                    {t(
                      'Lee corazones de amistad y postales Vivillon sobre Pokémon GO',
                      'Reads friendship hearts & Vivillon postcards over Pokémon GO'
                    )}
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => void handleToggleFriendshipOverlay()}
                  className={`px-3.5 py-1.5 rounded-full text-xs font-extrabold inline-flex items-center gap-1 shrink-0 ${
                    overlayStatus.running ? 'bg-rose-100 text-rose-700' : 'team-btn'
                  }`}
                >
                  <Power className="w-3.5 h-3.5" />
                  {overlayStatus.running ? t('Quitar', 'Stop') : t('Activar', 'Enable')}
                </button>
              </div>
            )}

            {/* Batch Screenshot Import (Primary OCR Action) */}
            <label className="w-full py-2.5 px-4 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-2 cursor-pointer">
              <ImageUp className="w-4 h-4 shrink-0" />
              <span>
                {scanningFriendShots
                  ? t('Analizando capturas con OCR...', 'Scanning screenshots with OCR...')
                  : isNativeAndroid
                    ? t('Escanear capturas de amistad (1 o varias)', 'Scan friendship screenshots (batch)')
                    : t('Importar captura / Pegar texto de amistad', 'Import screenshot / Paste friendship text')}
              </span>
              <input
                type="file"
                accept="image/*"
                multiple
                onChange={(e) => void handleBatchFriendshipScreenshots(e)}
                className="hidden"
                disabled={scanningFriendShots}
              />
            </label>

            {/* Secondary actions: Paste OCR text & collapsible manual entry */}
            <div className="flex items-center justify-between gap-2 flex-wrap pt-0.5">
              <button
                type="button"
                onClick={() => setShowTextPasteBox((v) => !v)}
                className="text-[11px] font-bold text-zinc-600 inline-flex items-center gap-1"
              >
                <ClipboardPaste className="w-3.5 h-3.5 team-text" />
                {t('Pegar texto OCR', 'Paste OCR text')}
              </button>
              <button
                type="button"
                onClick={() => setShowManualForm((v) => !v)}
                className="text-[11px] font-bold text-zinc-600 inline-flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5 team-text" />
                {t('Añadir manual', 'Add manually')}
                {showManualForm ? <ChevronUp className="w-3 h-3" /> : <ChevronDown className="w-3 h-3" />}
              </button>
            </div>

            {showTextPasteBox && (
              <div className="space-y-2 pt-1">
                <textarea
                  rows={3}
                  value={pastedOcrText}
                  onChange={(e) => setPastedOcrText(e.target.value)}
                  placeholder={t(
                    'Pega aquí el texto copiado de la captura de amistad de Pokémon GO...',
                    'Paste text copied from a Pokémon GO friendship screenshot...'
                  )}
                  className="w-full p-2.5 rounded-2xl bg-zinc-100 text-xs text-zinc-900"
                />
                <button
                  type="button"
                  onClick={handleParsePastedFriendship}
                  className="w-full py-2 rounded-2xl team-btn text-xs font-extrabold"
                >
                  {t('Leer y guardar amistad', 'Parse & save friendship')}
                </button>
              </div>
            )}

            {showManualForm && (
              <form onSubmit={handleAddManualFriendship} className="space-y-2 pt-1 border-t border-zinc-200/70">
                <input
                  type="text"
                  value={manualName}
                  onChange={(e) => setManualName(e.target.value)}
                  placeholder={t('Nick del amigo en Pokémon GO', 'Friend nickname in Pokémon GO')}
                  className="w-full px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
                />
                <div className="grid grid-cols-2 gap-2">
                  <select
                    value={manualTier}
                    onChange={(e) => setManualTier(e.target.value as FriendshipTargetTier)}
                    className="px-2.5 py-2 rounded-xl bg-zinc-100 text-xs font-bold text-zinc-900"
                  >
                    {FRIENDSHIP_TIER_ORDER.map((id) => (
                      <option key={id} value={id}>
                        {isEn ? FRIENDSHIP_TIERS[id].labelEn : FRIENDSHIP_TIERS[id].labelEs}
                      </option>
                    ))}
                  </select>
                  <input
                    type="number"
                    min={1}
                    max={90}
                    value={manualPoints}
                    onChange={(e) => setManualPoints(Math.max(1, Math.min(90, Number(e.target.value) || 1)))}
                    className="px-3 py-2 rounded-xl bg-zinc-100 text-xs font-mono font-bold text-zinc-900"
                  />
                </div>
                <div className="flex items-center justify-between">
                  <label className="inline-flex items-center gap-1.5 text-xs font-bold text-zinc-700">
                    <input
                      type="checkbox"
                      checked={manualLucky}
                      onChange={(e) => setManualLucky(e.target.checked)}
                      className="accent-[var(--team-accent)]"
                    />
                    ✨ {t('Amistad con suerte', 'Lucky Friend')}
                  </label>
                  <button
                    type="submit"
                    className="px-4 py-1.5 rounded-full team-btn text-xs font-extrabold"
                  >
                    {t('Guardar', 'Save')}
                  </button>
                </div>
              </form>
            )}
          </div>

          {/* Lucky Egg XP Summary Card */}
          <div className="soft-card rounded-3xl p-4 space-y-3" data-testid="lucky-egg-summary">
            <div className="flex items-center justify-between gap-2">
              <div className="text-xs font-black text-zinc-900 flex items-center gap-1.5">
                <Sparkles className="w-4 h-4 text-amber-400" />
                {t('Previsión de XP y Huevo Suerte', 'XP & Lucky Egg Forecast')}
              </div>
              <span className="text-[10.5px] font-mono font-bold text-zinc-500">
                {summary.totalCount} {t('en seguimiento', 'tracked')}
              </span>
            </div>

            <div className="grid grid-cols-3 gap-2 text-center">
              <div className="p-2.5 rounded-2xl bg-emerald-500/12 border border-emerald-500/30">
                <div className="text-[10px] font-bold text-emerald-400">
                  {t('Listos (1 pt)', 'Ready (1 pt)')}
                </div>
                <div className="text-lg font-black font-mono text-zinc-900">
                  {summary.readyCount}
                </div>
                <div className="text-[9.5px] text-zinc-500">
                  {t('amigos', 'friends')}
                </div>
              </div>
              <div className="p-2.5 rounded-2xl bg-zinc-100/80">
                <div className="text-[10px] font-bold text-zinc-500">
                  {t('XP Base', 'Base XP')}
                </div>
                <div className="text-sm font-black font-mono text-zinc-900 mt-1">
                  {formatXp(summary.readyBaseXp, isEn)}
                </div>
                <div className="text-[9.5px] text-zinc-500">
                  {t('sin huevo', 'no egg')}
                </div>
              </div>
              <div className="p-2.5 rounded-2xl bg-amber-500/12 border border-amber-500/35">
                <div className="text-[10px] font-bold text-amber-400">
                  🥚 {t('Huevo ×2', 'Lucky Egg ×2')}
                </div>
                <div className="text-sm font-black font-mono text-amber-400 mt-1">
                  {formatXp(summary.readyLuckyEggXp, isEn)}
                </div>
                <div className="text-[9.5px] text-zinc-500">XP</div>
              </div>
            </div>

            {summary.readyCount > 0 && (
              <div className="rounded-2xl p-2.5 bg-emerald-500/12 border border-emerald-500/35 text-[11px] font-bold text-emerald-400">
                🥚{' '}
                {t(
                  `Tienes ${summary.readyCount} amistad${summary.readyCount === 1 ? '' : 'es'} a 1 punto: ganarías ${formatXp(summary.readyBaseXp, false)} XP (${formatXp(summary.readyLuckyEggXp, false)} XP con Huevo Suerte).`,
                  `You have ${summary.readyCount} friend${summary.readyCount === 1 ? '' : 's'} at 1 point: ${formatXp(summary.readyBaseXp, true)} XP (${formatXp(summary.readyLuckyEggXp, true)} XP with Lucky Egg).`
                )}
              </div>
            )}

            {summary.soonCount > 0 && (
              <div className="text-[11px] text-zinc-500 flex items-center justify-between px-1">
                <span>
                  {t(
                    `Próximos (2–5 pts): ${summary.soonCount} amigos`,
                    `Coming soon (2–5 pts): ${summary.soonCount} friends`
                  )}
                </span>
                <span className="font-mono font-bold text-zinc-700">
                  +{formatXp(summary.soonBaseXp, isEn)} / {formatXp(summary.soonLuckyEggXp, isEn)} 🥚
                </span>
              </div>
            )}
          </div>

          {/* Tracked Lists */}
          {summary.totalCount === 0 ? (
            <div className="soft-card rounded-3xl p-5 text-center space-y-1.5">
              <Users className="w-6 h-6 text-zinc-400 mx-auto" />
              <div className="text-xs font-extrabold text-zinc-700">
                {t('Aún no has escaneado amistades', 'No friendships scanned yet')}
              </div>
              <div className="text-[11px] text-zinc-500">
                {t(
                  'Usa el escáner flotante o importa capturas de los corazones de tus amigos en Pokémon GO para calcular tu Huevo Suerte.',
                  'Use the floating scanner or import friend heart screenshots from Pokémon GO to plan your Lucky Egg.'
                )}
              </div>
            </div>
          ) : (
            <div className="space-y-3">
              {summary.readyNow.length > 0 && (
                <div className="space-y-2">
                  <div className="text-[11px] font-extrabold uppercase tracking-wider text-emerald-500 px-1">
                    {t(`Listos a 1 punto (${summary.readyNow.length})`, `Ready at 1 point (${summary.readyNow.length})`)}
                  </div>
                  {summary.readyNow.map(renderFriendshipCard)}
                </div>
              )}

              {summary.soon.length > 0 && (
                <div className="space-y-2">
                  <div className="text-[11px] font-extrabold uppercase tracking-wider text-amber-400 px-1">
                    {t(`A punto de subir · 2–5 pts (${summary.soon.length})`, `Almost ready · 2–5 pts (${summary.soon.length})`)}
                  </div>
                  {summary.soon.map(renderFriendshipCard)}
                </div>
              )}

              {summary.later.length > 0 && (
                <div className="space-y-2">
                  <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
                    {t(`En progreso · 6+ pts (${summary.later.length})`, `In progress · 6+ pts (${summary.later.length})`)}
                  </div>
                  {summary.later.map(renderFriendshipCard)}
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* TAB 2: VIVILLON POSTCARD OCR SCANNER + EXISTING VIVILLON FINDER */}
      {activeTab === 'vivillon' && (
        <div className="space-y-3.5">
          {/* Postcard Location -> Vivillon Pattern OCR Scanner */}
          <div className="soft-card rounded-3xl p-4 space-y-3">
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-2.5 min-w-0">
                <div className="w-9 h-9 rounded-2xl bg-emerald-500/18 text-emerald-400 flex items-center justify-center shrink-0">
                  <MapPin className="w-4 h-4" />
                </div>
                <div className="min-w-0">
                  <div className="text-xs font-black text-zinc-900">
                    {t('Escáner de Postales Vivillon (OCR)', 'Vivillon Postcard OCR Scanner')}
                  </div>
                  <div className="text-[10.5px] text-zinc-500 leading-snug">
                    {t(
                      'Escanea una postal o escribe su ubicación; indica el motivo exacto o posibilidades y aprende tus correcciones.',
                      'Scan a postcard or type its location; reports exact pattern or possibilities and learns corrections.'
                    )}
                  </div>
                </div>
              </div>
            </div>

            <div className="flex items-center gap-2">
              {isNativeAndroid && (
                <label className="px-3 py-2 rounded-2xl team-btn text-[11px] font-extrabold inline-flex items-center gap-1.5 cursor-pointer shrink-0">
                  <ImageUp className="w-3.5 h-3.5" />
                  {scanningPostcard ? '...' : t('Escanear postal', 'Scan postcard')}
                  <input
                    type="file"
                    accept="image/*"
                    onChange={(e) => void handleScanPostcardScreenshot(e)}
                    className="hidden"
                    disabled={scanningPostcard}
                  />
                </label>
              )}
              <input
                type="text"
                value={postcardInput}
                onChange={(e) => {
                  setPostcardInput(e.target.value);
                  setPostcardRawLocation(e.target.value);
                }}
                placeholder={t(
                  'Ej: Brand, Bayern, Alemania · Fuengirola, Andalucía, España',
                  'e.g. Brand, Bayern, Germany · Honolulu, Hawaii, USA'
                )}
                className="flex-1 min-w-0 px-3 py-2 rounded-2xl bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400"
              />
            </div>

            {postcardMatch ? (
              <div className="rounded-2xl bg-zinc-100/80 border border-zinc-200/80 p-3 space-y-2.5">
                <div className="flex items-center justify-between gap-2.5">
                  <div className="flex items-center gap-2.5 min-w-0">
                    <img
                      src={getVivillonSpriteUrl(postcardMatch.primary, false)}
                      alt={getVivillonLocalizedName(postcardMatch.primary, lang)}
                      className="w-11 h-11 object-contain shrink-0"
                    />
                    <div className="min-w-0">
                      <div className="flex items-center gap-1.5 flex-wrap">
                        <span className="text-sm font-black text-zinc-900">
                          {getVivillonLocalizedName(postcardMatch.primary, lang)}
                        </span>
                        <span
                          className={`px-2 py-0.5 rounded-full text-[9.5px] font-extrabold border ${
                            postcardMatch.confidence === 'exact'
                              ? 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40'
                              : 'bg-amber-500/20 text-amber-400 border-amber-500/40'
                          }`}
                        >
                          {postcardMatch.learnedFromCorrection
                            ? t('Confirmado ✓', 'Confirmed ✓')
                            : postcardMatch.confidence === 'exact'
                              ? t('Exacto', 'Exact')
                              : t('Zona fronteriza', 'Border zone')}
                        </span>
                        {isVivillonPatternStillWanted(postcardMatch.primary.id) && (
                          <span className="px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 text-[9.5px] font-extrabold">
                            {t('Te falta', 'Needed')}
                          </span>
                        )}
                      </div>
                      <div className="text-[11px] text-zinc-500 truncate">
                        📍 {postcardMatch.locationText}
                        {postcardMatch.senderName ? ` · @${postcardMatch.senderName}` : ''}
                      </div>
                    </div>
                  </div>
                </div>

                {postcardMatch.alternatives.length > 0 && (
                  <div className="text-[11px] font-bold text-amber-400">
                    {t('Posibilidades:', 'Possibilities:')}{' '}
                    {[postcardMatch.primary, ...postcardMatch.alternatives]
                      .map((p) => getVivillonLocalizedName(p, lang))
                      .join(' · ')}
                  </div>
                )}

                <div className="text-[10.5px] text-zinc-500 leading-snug">
                  {isEn ? postcardMatch.reasonEn : postcardMatch.reasonEs}
                </div>

                {/* Confirm / Correct to teach the app! */}
                <div className="pt-1 border-t border-zinc-200/70 space-y-1.5">
                  <div className="text-[10px] font-bold text-zinc-500">
                    {t(
                      '¿Sabes cuál dio exactamente esta postal? Guárdalo para futuras lecturas:',
                      'Know the exact pattern from this postcard? Save it for future scans:'
                    )}
                  </div>
                  <div className="flex flex-wrap items-center gap-1.5">
                    {[postcardMatch.primary, ...postcardMatch.alternatives].map((pat) => (
                      <button
                        key={pat.id}
                        type="button"
                        onClick={() =>
                          void handleLearnPostcardPattern(
                            postcardMatch.locationText,
                            pat.id,
                            postcardMatch.senderName
                          )
                        }
                        className="px-2.5 py-1 rounded-full bg-white border border-zinc-200 text-[10.5px] font-extrabold text-zinc-800"
                      >
                        ✓ {getVivillonLocalizedName(pat, lang)}
                      </button>
                    ))}
                    <select
                      value={postcardOverridePicker}
                      onChange={(e) => {
                        const val = e.target.value;
                        setPostcardOverridePicker('');
                        if (val) {
                          void handleLearnPostcardPattern(
                            postcardMatch.locationText,
                            val,
                            postcardMatch.senderName
                          );
                        }
                      }}
                      className="px-2 py-1 rounded-full bg-white border border-zinc-200 text-[10.5px] font-bold text-zinc-700"
                    >
                      <option value="">{t('Corregir a otro...', 'Correct to other...')}</option>
                      {VIVILLON_PATTERNS.filter((p) => !p.isEvent).map((p) => (
                        <option key={p.id} value={p.id}>
                          {getVivillonLocalizedName(p, lang)}
                        </option>
                      ))}
                    </select>
                  </div>
                </div>
              </div>
            ) : postcardRawLocation.trim().length >= 3 ? (
              <div className="rounded-2xl bg-zinc-100/80 border border-zinc-200/80 p-3 space-y-2">
                <div className="text-[11px] font-bold text-zinc-700">
                  {t(
                    `Ubicación «${postcardRawLocation}» sin regla fija. Elige su motivo para guardarlo:`,
                    `Location "${postcardRawLocation}" has no fixed rule. Pick its pattern to teach the app:`
                  )}
                </div>
                <select
                  value=""
                  onChange={(e) => {
                    if (e.target.value) {
                      void handleLearnPostcardPattern(postcardRawLocation, e.target.value);
                    }
                  }}
                  className="w-full px-3 py-1.5 rounded-xl bg-white border border-zinc-200 text-xs font-bold text-zinc-900"
                >
                  <option value="">{t('Elegir motivo Vivillon...', 'Choose Vivillon pattern...')}</option>
                  {VIVILLON_PATTERNS.filter((p) => !p.isEvent).map((p) => (
                    <option key={p.id} value={p.id}>
                      {getVivillonLocalizedName(p, lang)}
                    </option>
                  ))}
                </select>
              </div>
            ) : null}
          </div>

          {/* Existing Vivillon Friend Finder (100% preserved) */}
          <VivillonFinderPanel
            profile={profile}
            myHundo={myHundo}
            myShiny={myShiny}
            myOffers={myOffers}
            serverFriends={serverFriends}
            incomingRequests={incomingRequests}
            outgoingRequests={outgoingRequests}
            hiddenUserIds={hiddenUserIds}
            activeRoomCode={activeRoomCode}
            backendMode={backendMode}
            customBackendUrl={customBackendUrl}
            onSendFriendRequest={onSendFriendRequest}
            onAcceptFriendRequest={onAcceptFriendRequest}
            onHideUser={onHideUser}
            onRestoreHidden={onRestoreHidden}
            onOpenProfile={onOpenProfile}
            onToast={onToast}
          />
        </div>
      )}

      {/* TAB 3: DISCOVER TRAINERS (FRIENDS OF FRIENDS + MOST ACTIVE) */}
      {activeTab === 'discover' && (
        <div className="space-y-3.5">
          <div className="soft-card rounded-3xl p-4 flex items-center justify-between gap-2">
            <div>
              <div className="text-sm font-black text-zinc-900">
                {t('Descubrir Entrenadores', 'Discover Trainers')}
              </div>
              <div className="text-[11px] text-zinc-500">
                {t(
                  'Amigos de tus amigos y jugadores más activos en TradeSync PG',
                  'Friends of your friends and most active TradeSync PG trainers'
                )}
              </div>
            </div>
            <button
              type="button"
              onClick={() => void loadDiscover()}
              disabled={discoverLoading}
              aria-label={t('Actualizar descubrimiento', 'Refresh discovery')}
              className="p-2 rounded-full bg-zinc-100 text-zinc-600 shrink-0"
            >
              <RefreshCw className={`w-4 h-4 ${discoverLoading ? 'animate-spin' : ''}`} />
            </button>
          </div>

          {/* Section 1: Friends of Friends */}
          <div className="space-y-2">
            <div className="text-[11px] font-extrabold uppercase tracking-wider text-indigo-400 px-1">
              {t(`Amigos de tus amigos (${friendsOfFriends.length})`, `Friends of friends (${friendsOfFriends.length})`)}
            </div>
            {friendsOfFriends.length === 0 ? (
              <div className="soft-card rounded-3xl p-4 text-xs text-zinc-500 text-center">
                {t(
                  'Cuando tus amigos añadan a otros entrenadores que aún no tengas, aparecerán aquí.',
                  'When your friends connect with other trainers you haven’t added yet, they will appear here.'
                )}
              </div>
            ) : (
              friendsOfFriends.map(renderDiscoverCard)
            )}
          </div>

          {/* Section 2: Most Active Trainers */}
          <div className="space-y-2">
            <div className="text-[11px] font-extrabold uppercase tracking-wider text-emerald-500 px-1">
              {t(`Jugadores más activos (${mostActive.length})`, `Most active trainers (${mostActive.length})`)}
            </div>
            {mostActive.length === 0 ? (
              <div className="soft-card rounded-3xl p-4 text-xs text-zinc-500 text-center">
                {discoverLoading
                  ? t('Buscando entrenadores activos...', 'Loading active trainers...')
                  : t('Ya estás conectado con todos los entrenadores activos disponibles.', 'You are already connected with all available active trainers.')}
              </div>
            ) : (
              mostActive.map(renderDiscoverCard)
            )}
          </div>
        </div>
      )}
    </div>
  );
};
