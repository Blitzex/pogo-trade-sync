import React, { useEffect, useMemo, useState } from 'react';
import {
  Sparkles,
  ImageUp,
  Layers,
  Power,
  Clock,
  Check,
  AlertTriangle,
  Trash2,
  Plus,
  Users,
  MapPin,
  RefreshCw,
  UserPlus,
  ClipboardPaste,
  ChevronDown,
  ChevronUp,
  Link2,
  Pencil,
} from 'lucide-react';
import { Capacitor } from '@capacitor/core';
import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  getVivillonSpriteUrl,
} from '../../data/vivillon';
import { APP_INFO } from '../../config/appInfo';
import { recordWebScreenshotTelemetry } from '../../services/telemetryService';
import { TrainerAvatar } from '../../components/TrainerAvatar';
import { DEFAULT_IV_RENAME_RULES, type IvRenameRules } from '../../engine/ivRenameEngine';
import { getDateLocale, tr, useI18n } from '../../i18n/useI18n';
import { VivillonFinderPanel } from '../vivillonFinder/VivillonFinderPanel';
import {
  consumePendingFriendshipScansNative,
  consumePendingPostcardScansNative,
  getOverlayStatus,
  recognizeFriendshipImageNative,
  recognizePostcardImageNative,
  syncOverlayQuickData,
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
  formatInactivityDuration,
  formatLastUpdatedFreshness,
  getTierXp,
  groupFriendshipsByTier,
  isRemoteTradeAvailable,
  mergeOcrDuplicateFriendships,
  normalizeFriendHandle,
  parseFriendshipOcrText,
  resolveEffectiveFriendshipVivillon,
  upsertFriendshipEntryWithStatus,
} from './friendshipXpEngine';
import {
  formatPostcardVivillonVerdict,
  loadLearnedPostcardOverrides,
  mergeRemotePostcardOverrides,
  normalizePostcardLocationKey,
  resolveVivillonFromPostcardText,
  saveLearnedPostcardOverride,
  type PostcardVivillonMatch,
} from './postcardVivillonEngine';

export type FriendshipExperienceSection = 'xp' | 'postcards' | 'vivillon' | 'discover';

interface FriendshipsExperiencePanelProps {
  section: FriendshipExperienceSection;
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
  onChangeFriendshipEntries: (
    next:
      | FriendshipTrackerEntry[]
      | ((prev: FriendshipTrackerEntry[]) => FriendshipTrackerEntry[])
  ) => void;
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

function formatXp(n: number, lang: 'es' | 'en' | 'ja'): string {
  return n.toLocaleString(getDateLocale(lang));
}

function formatRelativeOnline(ts: number, lang: 'es' | 'en' | 'ja'): string {
  if (!ts) return lang === 'ja' ? '最近' : lang === 'en' ? 'Recently' : 'Reciente';
  const diffMin = Math.max(1, Math.floor((Date.now() - ts) / 60_000));
  if (diffMin < 15) return lang === 'ja' ? 'オンライン' : lang === 'en' ? 'Active now' : 'Activo ahora';
  if (diffMin < 60) return lang === 'ja' ? `${diffMin}分前` : lang === 'en' ? `${diffMin}m ago` : `Hace ${diffMin} min`;
  const diffH = Math.floor(diffMin / 60);
  if (diffH < 24) return lang === 'ja' ? `${diffH}時間前` : lang === 'en' ? `${diffH}h ago` : `Hace ${diffH} h`;
  const diffD = Math.floor(diffH / 24);
  return lang === 'ja' ? `${diffD}日前` : lang === 'en' ? `${diffD}d ago` : `Hace ${diffD} d`;
}

export const FriendshipsExperiencePanel: React.FC<FriendshipsExperiencePanelProps> = ({
  section,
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
  const [manualRemoteAvailable, setManualRemoteAvailable] = useState(true);
  const [xpGroupMode, setXpGroupMode] = useState<'tier' | 'points'>('tier');
  const [expandedGroups, setExpandedGroups] = useState<Record<string, boolean>>({});
  const [stagnantAlertExpanded, setStagnantAlertExpanded] = useState(false);
  const [linkingEntryId, setLinkingEntryId] = useState<string | null>(null);
  const [renamingEntryId, setRenamingEntryId] = useState<string | null>(null);
  const [renamingDraft, setRenamingDraft] = useState('');

  // Tab 2 (Postcard Vivillon OCR Scanner) state
  const [scanningPostcard, setScanningPostcard] = useState(false);
  const [postcardInput, setPostcardInput] = useState('');
  const [postcardMatch, setPostcardMatch] = useState<PostcardVivillonMatch | null>(null);
  const [postcardRawLocation, setPostcardRawLocation] = useState('');
  const [postcardSenderName, setPostcardSenderName] = useState('');
  const [postcardSyncedFriend, setPostcardSyncedFriend] = useState('');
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

  const tierGroups = useMemo(
    () => groupFriendshipsByTier(friendshipEntries),
    [friendshipEntries]
  );

  const stagnantEntries = useMemo(
    () =>
      friendshipEntries
        .filter(
          (e) =>
            !e.friendshipLevelPending &&
            typeof e.stagnantConfirmedSince === 'number' &&
            e.stagnantConfirmedSince > 0
        )
        .sort((a, b) => (a.stagnantConfirmedSince ?? 0) - (b.stagnantConfirmedSince ?? 0)),
    [friendshipEntries]
  );

  const pendingLevelEntries = useMemo(
    () =>
      friendshipEntries
        .filter((e) => Boolean(e.friendshipLevelPending))
        .sort((a, b) => b.updatedAt - a.updatedAt),
    [friendshipEntries]
  );

  const ocrMergePreview = useMemo(
    () => mergeOcrDuplicateFriendships(friendshipEntries),
    [friendshipEntries]
  );

  const toggleGroupExpanded = (groupKey: string) => {
    setExpandedGroups((prev) => ({ ...prev, [groupKey]: !prev[groupKey] }));
  };

  const openGroupForEntry = (tier: FriendshipTargetTier, points: number) => {
    const ptsKey = points <= 1 ? 'pts:ready' : points <= 5 ? 'pts:soon' : 'pts:later';
    setExpandedGroups((prev) => ({
      ...prev,
      [`tier:${tier}`]: true,
      [ptsKey]: true,
    }));
  };

  // Sync overlay status + pull pending overlay friendship scans + pull learned postcard overrides
  useEffect(() => {
    void getOverlayStatus().then(setOverlayStatus);
    void fetchRemotePostcardOverrides(customBackendUrl).then((remote) => {
      if (remote && mergeRemotePostcardOverrides(remote) > 0) {
        setOverrideTick((n) => n + 1);
      }
      if (isNativeAndroid) {
        void syncOverlayQuickData({
          postcardOverridesJson: JSON.stringify(loadLearnedPostcardOverrides()),
        });
      }
    });
    if (isNativeAndroid) {
      void consumePendingFriendshipScansNative().then((queued) => {
        if (queued.length === 0) return;
        const stagnant: Array<{ name: string; days: number }> = [];
        let count = 0;
        onChangeFriendshipEntries((prev) => {
          let next = [...prev];
          for (const item of queued) {
            if (!item.trainerName) continue;
            const validTier = FRIENDSHIP_TIER_ORDER.includes(item.targetTier as FriendshipTargetTier)
              ? (item.targetTier as FriendshipTargetTier)
              : 'good';
            const res = upsertFriendshipEntryWithStatus(next, {
              trainerName: item.trainerName,
              targetTier: validTier,
              pointsRemaining: item.pointsRemaining,
              isLuckyFriend: item.isLuckyFriend,
              updatedAt: item.updatedAt || Date.now(),
              source: 'ocr_overlay',
            });
            next = res.entries;
            if (res.stagnantDays >= 7) {
              stagnant.push({ name: item.trainerName, days: res.stagnantDays });
            }
            count++;
          }
          return next;
        });
        if (count > 0) {
          if (stagnant.length === 1) {
            onToast(
              t(
                `⏳ Sin avance: ${stagnant[0].name} lleva ${stagnant[0].days} días sin subir amistad contigo`,
                `⏳ No progress: ${stagnant[0].name} hasn't leveled up with you in ${stagnant[0].days} days`
              )
            );
          } else if (stagnant.length > 1) {
            onToast(
              t(
                `⏳ ${stagnant.length} amistades llevan +1 semana sin subir contigo`,
                `⏳ ${stagnant.length} friends have had no progress for 1+ week`
              )
            );
          } else {
            onToast(
              t(
                `Importadas ${count} amistades del escáner flotante`,
                `Imported ${count} friendships from floating scanner`
              )
            );
          }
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
    if (section === 'discover' && !discoverLoadedOnce) {
      void loadDiscover();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [section, discoverLoadedOnce]);

  // Re-evaluate postcard input whenever overrideTick changes (preserving detected sender!)
  useEffect(() => {
    if (!postcardInput.trim()) {
      setPostcardMatch(null);
      return;
    }
    const knownNames = friendshipEntries.map((e) => e.trainerName);
    const resolved = resolveVivillonFromPostcardText(postcardInput, knownNames);
    if (resolved && !resolved.senderName && postcardSenderName) {
      setPostcardMatch({ ...resolved, senderName: postcardSenderName });
    } else {
      setPostcardMatch(resolved);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [postcardInput, overrideTick]);

  const handleTogglePostcardOverlay = async () => {
    const { status, message } = await toggleFloatingOverlayUnified(
      overlayStatus.running,
      rules,
      '',
      profile.team,
      { initialTab: 'postcard' }
    );
    onToast(message);
    setOverlayStatus(status);
  };

  useEffect(() => {
    if (section !== 'postcards') return;
    const applyPostcardItems = (
      queued: Array<{
        locationText: string;
        senderName?: string;
        rawText?: string;
      }>,
      showImportedToast: boolean
    ) => {
      if (queued.length === 0) return;
      const knownNames = friendshipEntries.map((e) => e.trainerName);
      const latest = queued[queued.length - 1];
      const raw = latest.rawText || latest.locationText || '';
      const latestMatch = resolveVivillonFromPostcardText(raw, knownNames);
      const latestSender = (latest.senderName || latestMatch?.senderName || '').trim();
      setPostcardSenderName(latestSender);
      setPostcardRawLocation(latest.locationText || latestMatch?.locationText || '');
      setPostcardInput(latest.locationText || raw);
      setPostcardMatch(
        latestMatch
          ? { ...latestMatch, senderName: latestSender || latestMatch.senderName }
          : null
      );
      let attached = 0;
      let lastSynced = '';
      const validAttachments: Array<{ sender: string; patternId: string; locationText?: string }> = [];
      for (const item of queued) {
        const m = resolveVivillonFromPostcardText(item.rawText || item.locationText || '', knownNames);
        const sender = (item.senderName || m?.senderName || '').trim();
        if (m && m.confidence === 'exact' && sender) {
          validAttachments.push({
            sender,
            patternId: m.primary.id,
            locationText: item.locationText || m.locationText,
          });
          attached++;
          lastSynced = sender;
        }
      }
      if (attached > 0) {
        onChangeFriendshipEntries((prev) => {
          let nextList = [...prev];
          for (const att of validAttachments) {
            nextList = attachPostcardVivillonToFriend(
              nextList,
              att.sender,
              att.patternId,
              Date.now(),
              att.locationText
            );
          }
          return nextList;
        });
        setPostcardSyncedFriend(lastSynced);
      } else {
        setPostcardSyncedFriend('');
      }
      if (showImportedToast) {
        onToast(
          lastSynced
            ? t(
                `Postal importada · Vivillon guardado en @${lastSynced}`,
                `Postcard imported · Vivillon saved to @${lastSynced}`
              )
            : t(
                `Importada${queued.length === 1 ? '' : 's'} ${queued.length} postal${queued.length === 1 ? '' : 'es'} del escáner flotante`,
                `Imported ${queued.length} postcard${queued.length === 1 ? '' : 's'} from floating scanner`
              )
        );
      }
    };

    const pullPendingPostcards = () => {
      // 1. Check handoff from App.tsx foreground sync
      try {
        const rawCached = sessionStorage.getItem('tradesync_last_overlay_postcard_v1');
        if (rawCached) {
          sessionStorage.removeItem('tradesync_last_overlay_postcard_v1');
          const parsed = JSON.parse(rawCached) as {
            locationText?: string;
            senderName?: string;
            rawText?: string;
          };
          if (parsed?.locationText || parsed?.rawText) {
            applyPostcardItems(
              [
                {
                  locationText: parsed.locationText || '',
                  senderName: parsed.senderName,
                  rawText: parsed.rawText,
                },
              ],
              false
            );
          }
        }
      } catch {
        // ignore
      }
      // 2. Drain any fresh native scans from floating overlay
      if (isNativeAndroid) {
        void consumePendingPostcardScansNative().then((queued) => {
          if (queued.length > 0) applyPostcardItems(queued, true);
        });
      }
    };
    pullPendingPostcards();
    const onVis = () => {
      if (document.visibilityState === 'visible') pullPendingPostcards();
    };
    document.addEventListener('visibilitychange', onVis);
    return () => document.removeEventListener('visibilitychange', onVis);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [section]);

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
      const stagnantDetected: Array<{ name: string; days: number }> = [];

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
            const res = upsertFriendshipEntryWithStatus(next, {
              trainerName: parsed.trainerName,
              targetTier: parsed.targetTier,
              pointsRemaining: parsed.pointsRemaining,
              isLuckyFriend: parsed.isLuckyFriend,
              updatedAt: Date.now(),
              source: 'ocr_screenshot',
            });
            next = res.entries;
            if (res.stagnantDays >= 7) {
              stagnantDetected.push({ name: parsed.trainerName, days: res.stagnantDays });
            }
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
        const firstNew = next[0];
        if (firstNew) openGroupForEntry(firstNew.targetTier, firstNew.pointsRemaining);
        if (stagnantDetected.length === 1) {
          onToast(
            t(
              `⏳ Sin avance: ${stagnantDetected[0].name} lleva ${stagnantDetected[0].days} días sin subir amistad contigo`,
              `⏳ No progress: ${stagnantDetected[0].name} hasn't leveled up with you in ${stagnantDetected[0].days} days`
            )
          );
        } else if (stagnantDetected.length > 1) {
          onToast(
            t(
              `OCR listo (${successCount}) · ⏳ ${stagnantDetected.length} llevan +1 semana sin subir`,
              `OCR done (${successCount}) · ⏳ ${stagnantDetected.length} inactive for 1+ week`
            )
          );
        } else {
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
        }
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
    const sanitizedSnippet = pastedOcrText
      .split(/\r?\n/)
      .map((line) => line.trim())
      .filter(Boolean)
      // Redact first short identifier line (trainer nickname) so zero PII ever leaves the device
      .map((line, idx) =>
        idx === 0 && !/\d/.test(line) && line.length <= 24 ? '[TRAINER]' : line
      )
      .join(' | ')
      .slice(0, 260);
    if (!parsed) {
      recordWebScreenshotTelemetry({
        mode: 'friend_text',
        ok: false,
        lang,
        res: 'parse_failed',
        errOcr: sanitizedSnippet,
      });
      onToast(
        t(
          'No se reconocieron los puntos de amistad en el texto pegado.',
          'Could not detect friendship points in the pasted text.'
        )
      );
      return;
    }
    recordWebScreenshotTelemetry({
      mode: 'friend_text',
      ok: true,
      lang,
      res: `${parsed.targetTier}:${parsed.pointsRemaining}${parsed.isLuckyFriend ? ' lucky' : ''}`,
      errOcr: sanitizedSnippet,
    });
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
    const res = upsertFriendshipEntryWithStatus(friendshipEntries, {
      trainerName: name,
      targetTier: parsed.targetTier,
      pointsRemaining: parsed.pointsRemaining,
      isLuckyFriend: parsed.isLuckyFriend,
      updatedAt: Date.now(),
      source: 'ocr_screenshot',
    });
    onChangeFriendshipEntries(res.entries);
    openGroupForEntry(parsed.targetTier, parsed.pointsRemaining);
    setPastedOcrText('');
    setShowTextPasteBox(false);
    onToast(
      res.stagnantDays >= 7
        ? t(
            `⏳ Sin avance: ${name} lleva ${res.stagnantDays} días sin subir amistad contigo`,
            `⏳ No progress: ${name} hasn't leveled up with you in ${res.stagnantDays} days`
          )
        : t(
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
    const res = upsertFriendshipEntryWithStatus(friendshipEntries, {
      trainerName: manualName.trim(),
      targetTier: manualTier,
      pointsRemaining: manualPoints,
      isLuckyFriend: manualLucky,
      remoteTradeAvailable: manualTier === 'forever_repeat' ? manualRemoteAvailable : undefined,
      updatedAt: Date.now(),
      source: 'manual',
    });
    onChangeFriendshipEntries(res.entries);
    openGroupForEntry(manualTier, manualPoints);
    setManualName('');
    setManualPoints(1);
    setManualLucky(false);
    setManualRemoteAvailable(true);
    setShowManualForm(false);
    onToast(
      res.stagnantDays >= 7
        ? t(
            `⏳ Sin avance: ${res.entry.trainerName} lleva ${res.stagnantDays} días sin subir amistad`,
            `⏳ No progress: ${res.entry.trainerName} hasn't leveled up in ${res.stagnantDays} days`
          )
        : t('Amistad guardada en tu registro de XP', 'Friendship saved to XP tracker')
    );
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
      const knownNames = friendshipEntries.map((entry) => entry.trainerName);
      const match = resolveVivillonFromPostcardText(raw, knownNames);
      const sender = (match?.senderName || res?.senderName || '').trim();
      setPostcardSenderName(sender);
      setPostcardRawLocation(res?.locationText || match?.locationText || raw.slice(0, 80));
      setPostcardInput(res?.locationText || raw);
      setPostcardMatch(match ? { ...match, senderName: sender || match.senderName } : null);
      if (match) {
        if (sender && match.confidence === 'exact') {
          onChangeFriendshipEntries((prev) =>
            attachPostcardVivillonToFriend(
              prev,
              sender,
              match.primary.id,
              Date.now(),
              res?.locationText || match.locationText
            )
          );
          setPostcardSyncedFriend(sender);
          onToast(
            t(
              `🦋 ${formatPostcardVivillonVerdict(match, lang)} · Guardado en @${sender}`,
              `🦋 ${formatPostcardVivillonVerdict(match, lang)} · Saved to @${sender}`
            )
          );
        } else {
          setPostcardSyncedFriend('');
          onToast(
            `🦋 ${formatPostcardVivillonVerdict(match, lang)} · ${match.locationText}`
          );
        }
      } else {
        setPostcardSyncedFriend('');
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
    const effectiveSender = (senderName || postcardSenderName || '').trim();
    const remoteRes = await saveRemotePostcardOverride({
      session,
      username: profile.username,
      profileId: profile.id,
      locationKey: normalizePostcardLocationKey(locationText),
      patternId,
      appVersion: APP_INFO.versionName,
      serverUrl: customBackendUrl,
    });

    if (remoteRes.ok && remoteRes.status === 'disputed') {
      if (remoteRes.currentPatternId) {
        saveLearnedPostcardOverride(locationText, remoteRes.currentPatternId);
        setOverrideTick((n) => n + 1);
        if (isNativeAndroid) {
          void syncOverlayQuickData({
            postcardOverridesJson: JSON.stringify(loadLearnedPostcardOverrides()),
          });
        }
      }
      onToast(
        t(
          `Ya había un motivo guardado para «${locationText}». Enviado como reporte para revisarlo a mano.`,
          `A pattern was already saved for "${locationText}". Sent as a report for manual review.`
        )
      );
      return;
    }

    saveLearnedPostcardOverride(locationText, patternId);
    setOverrideTick((n) => n + 1);
    if (isNativeAndroid) {
      void syncOverlayQuickData({
        postcardOverridesJson: JSON.stringify(loadLearnedPostcardOverrides()),
      });
    }
    if (effectiveSender) {
      onChangeFriendshipEntries((prev) =>
        attachPostcardVivillonToFriend(
          prev,
          effectiveSender,
          patternId,
          Date.now(),
          locationText
        )
      );
      setPostcardSyncedFriend(effectiveSender);
    }
    const pat = VIVILLON_PATTERNS.find((p) => p.id === patternId);
    const patName = pat ? getVivillonLocalizedName(pat, lang) : patternId;
    onToast(
      effectiveSender
        ? t(
            `¡Guardado para todos! «${locationText}» → ${patName} (y en @${effectiveSender})`,
            `Saved for everyone! "${locationText}" → ${patName} (and @${effectiveSender})`
          )
        : t(
            `¡Guardado para todos! «${locationText}» → ${patName}`,
            `Saved for everyone! "${locationText}" → ${patName}`
          )
    );
  };

  const getVivillonPatternNeedStatus = (
    patternId: string
  ): { missingHundo: boolean; missingShiny: boolean } => {
    const wantsScatterbugHundo = Boolean(
      myHundo.filter?.dexEntries?.some(
        (e) => e.dexId === 664 || e.dexId === 665 || e.dexId === 666
      )
    );
    const wantsScatterbugShiny = Boolean(
      myShiny.filter?.dexEntries?.some(
        (e) => e.dexId === 664 || e.dexId === 665 || e.dexId === 666
      )
    );
    const hasHundo = Boolean(myHundo.filter?.excludedVivillon?.[patternId]);
    const hasShiny = Boolean(myShiny.filter?.excludedVivillon?.[patternId]);
    return {
      missingHundo: wantsScatterbugHundo && !hasHundo,
      missingShiny: wantsScatterbugShiny && !hasShiny,
    };
  };

  const renderFriendshipCard = (entry: FriendshipTrackerEntry) => {
    const tierInfo = FRIENDSHIP_TIERS[entry.targetTier] ?? FRIENDSHIP_TIERS.good;
    const xp = getTierXp(entry.targetTier);
    const freshness = formatLastUpdatedFreshness(entry.updatedAt, Date.now(), lang);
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
              {renamingEntryId === entry.id ? (
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    const clean = renamingDraft.trim();
                    if (!clean) {
                      setRenamingEntryId(null);
                      return;
                    }
                    const nextId = normalizeFriendHandle(clean);
                    const duplicate = friendshipEntries.find(
                      (item) => item.id === nextId && item.id !== entry.id
                    );
                    const renamed: FriendshipTrackerEntry = {
                      ...entry,
                      id: nextId,
                      trainerName: clean,
                      vivillonPatternId: entry.vivillonPatternId ?? duplicate?.vivillonPatternId,
                      linkedAccountUsername:
                        entry.linkedAccountUsername ?? duplicate?.linkedAccountUsername,
                      updatedAt: Date.now(),
                    };
                    const nextList = friendshipEntries
                      .filter((item) => item.id !== entry.id && item.id !== nextId)
                      .concat([]);
                    onChangeFriendshipEntries([renamed, ...nextList]);
                    setRenamingEntryId(null);
                    setRenamingDraft('');
                    onToast(t(`Renombrado a ${clean}`, `Renamed to ${clean}`));
                  }}
                  className="inline-flex items-center gap-1"
                >
                  <input
                    type="text"
                    value={renamingDraft}
                    onChange={(e) => setRenamingDraft(e.target.value)}
                    autoFocus
                    className="w-32 px-2 py-0.5 rounded-lg bg-zinc-100 text-xs font-bold text-zinc-900 border border-zinc-300"
                  />
                  <button
                    type="submit"
                    aria-label={t('Guardar nick', 'Save nickname')}
                    className="p-1 rounded-lg team-btn"
                  >
                    <Check className="w-3 h-3" />
                  </button>
                </form>
              ) : (
                <>
                  <span className="text-sm font-black text-zinc-900 truncate">
                    {entry.trainerName}
                  </span>
                  <button
                    type="button"
                    onClick={() => {
                      setRenamingEntryId(entry.id);
                      setRenamingDraft(entry.trainerName);
                    }}
                    aria-label={t('Editar nick', 'Edit nickname')}
                    title={t('Corregir nick', 'Fix nickname')}
                    className="p-1 rounded-lg text-zinc-400 hover:text-zinc-700"
                  >
                    <Pencil className="w-3 h-3" />
                  </button>
                </>
              )}
              <button
                type="button"
                onClick={() => {
                  const updatedItem: FriendshipTrackerEntry = {
                    ...entry,
                    isLuckyFriend: !entry.isLuckyFriend,
                    updatedAt: Date.now(),
                  };
                  onChangeFriendshipEntries(
                    friendshipEntries.map((item) =>
                      item.id === entry.id ? updatedItem : item
                    )
                  );
                  syncLinkedEntryToServer(updatedItem);
                }}
                aria-pressed={entry.isLuckyFriend}
                title={
                  entry.isLuckyFriend
                    ? t('Quitar amistad con suerte', 'Unmark Lucky Friend')
                    : t('Marcar amistad con suerte', 'Mark as Lucky Friend')
                }
                className={`px-2 py-0.5 rounded-full border text-[9.5px] font-extrabold transition ${
                  entry.isLuckyFriend
                    ? 'bg-amber-500/20 text-amber-400 border-amber-500/40'
                    : 'bg-zinc-100/80 text-zinc-500 border-zinc-200/80'
                }`}
              >
                ✨ {entry.isLuckyFriend ? t('Suerte', 'Lucky') : t('Sin suerte', 'Not lucky')}
              </button>
              {vivPat && (() => {
                const vivNeed = getVivillonPatternNeedStatus(vivPat.id);
                const missingAny = vivNeed.missingHundo || vivNeed.missingShiny;
                const missingSuffix =
                  vivNeed.missingHundo && vivNeed.missingShiny
                    ? ` · ${t('Falta 100%/★', 'Need 100%/★')}`
                    : vivNeed.missingHundo
                      ? ` · ${t('Falta 100%', 'Need 100%')}`
                      : vivNeed.missingShiny
                        ? ` · ${t('Falta ★', 'Need ★')}`
                        : '';
                return (
                  <span
                    className={`px-2 py-0.5 rounded-full border text-[9.5px] font-extrabold ${
                      missingAny
                        ? 'bg-indigo-500/15 text-indigo-400 border-indigo-500/35'
                        : 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30'
                    }`}
                    title={
                      effViv.fromAccountProfile
                        ? t('Motivo de su perfil en la app', 'From their app profile')
                        : t('Detectado por sus postales', 'Detected from their postcards')
                    }
                  >
                    🦋 {getVivillonLocalizedName(vivPat, lang)}
                    {missingSuffix}
                  </span>
                );
              })()}
              {tierInfo.unlocksRemoteTrade && (() => {
                const remoteOn = isRemoteTradeAvailable(entry);
                return (
                  <button
                    type="button"
                    onClick={() => {
                      const nextRemote = !remoteOn;
                      const updatedItem: FriendshipTrackerEntry = {
                        ...entry,
                        remoteTradeAvailable: nextRemote,
                        updatedAt: Date.now(),
                      };
                      onChangeFriendshipEntries(
                        friendshipEntries.map((item) =>
                          item.id === entry.id ? updatedItem : item
                        )
                      );
                      onToast(
                        nextRemote
                          ? t(`Remoto activado para ${entry.trainerName}`, `Remote Trade active for ${entry.trainerName}`)
                          : t(`Remoto marcado como usado para ${entry.trainerName}`, `Remote Trade marked as used for ${entry.trainerName}`)
                      );
                    }}
                    aria-pressed={remoteOn}
                    title={
                      remoteOn
                        ? t('Pulsa para marcar el intercambio remoto de esta iteración como usado', 'Tap to mark this iteration Remote Trade as used')
                        : t('Pulsa para reactivar el intercambio remoto disponible', 'Tap to reactivate available Remote Trade')
                    }
                    className={`px-2 py-0.5 rounded-full border text-[9.5px] font-extrabold transition ${
                      remoteOn
                        ? 'bg-sky-500/18 text-sky-400 border-sky-500/35'
                        : 'bg-zinc-100/80 text-zinc-500 border-zinc-200/80 line-through'
                    }`}
                  >
                    {remoteOn ? t('Remoto ✓', 'Remote ✓') : t('Remoto usado', 'Remote used')}
                  </button>
                );
              })()}
            </div>
            <div className="text-[11px] font-bold text-zinc-600 flex items-center gap-1.5 flex-wrap">
              <span>
                {lang === 'ja' ? tierInfo.labelJa : isEn ? tierInfo.labelEn : tierInfo.labelEs}
              </span>
              <span>·</span>
              <span className="font-mono text-zinc-900">
                {formatXp(xp.base, lang)} XP
              </span>
              <span className="font-mono text-emerald-500">
                ({formatXp(xp.luckyEgg, lang)} 🥚)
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
                <button
                  type="button"
                  onClick={() =>
                    setLinkingEntryId((cur) => (cur === entry.id ? null : entry.id))
                  }
                  className="text-[10px] font-bold text-indigo-400 inline-flex items-center gap-1"
                >
                  <Link2 className="w-3 h-3 shrink-0" />@{linkedFriend.username}
                </button>
              )}
              {!linkedFriend && serverFriends.length > 0 && (
                <button
                  type="button"
                  onClick={() =>
                    setLinkingEntryId((cur) => (cur === entry.id ? null : entry.id))
                  }
                  className="text-[10px] font-bold text-zinc-400 hover:text-zinc-700 inline-flex items-center gap-1"
                >
                  <Link2 className="w-3 h-3 shrink-0" />
                  {t('Vincular', 'Link')}
                </button>
              )}
            </div>
            {typeof entry.stagnantConfirmedSince === 'number' &&
              entry.stagnantConfirmedSince > 0 && (
                <div className="mt-1 px-2.5 py-1 rounded-xl bg-amber-500/15 border border-amber-500/35 text-[10.5px] font-bold text-amber-400 inline-flex items-center gap-1.5">
                  <AlertTriangle className="w-3 h-3 shrink-0" />
                  {t(
                    `Sin subir amistad desde hace ${formatInactivityDuration(entry.stagnantConfirmedSince, Date.now(), false)}`,
                    `No friendship progress for ${formatInactivityDuration(entry.stagnantConfirmedSince, Date.now(), true)}`
                  )}
                </div>
              )}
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

        {/* Collapsible account-linking selector (keeps cards compact!) */}
        {serverFriends.length > 0 && linkingEntryId === entry.id && (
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
                setLinkingEntryId(null);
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
                const nowMs = Date.now();
                const updatedItem: FriendshipTrackerEntry = {
                  ...entry,
                  pointsRemaining: Math.max(1, entry.pointsRemaining - 1),
                  updatedAt: nowMs,
                  lastProgressChangedAt: nowMs,
                  stagnantConfirmedSince: undefined,
                };
                const updated = friendshipEntries.map((item) =>
                  item.id === entry.id ? updatedItem : item
                );
                onChangeFriendshipEntries(updated);
                syncLinkedEntryToServer(updatedItem);
              }}
              className="flex-1 py-1.5 px-2.5 rounded-xl bg-zinc-100 text-zinc-800 text-[11px] font-extrabold inline-flex items-center justify-center gap-1"
            >
              {t('Interactuado hoy (-1)', 'Interacted today (-1)')}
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
              openGroupForEntry(advanced.targetTier, advanced.pointsRemaining);
              syncLinkedEntryToServer(advanced);
              onToast(
                t(
                  `¡${entry.trainerName} subió de nivel! +${formatXp(xp.base, 'es')} XP (${formatXp(xp.luckyEgg, 'es')} con Huevo)`,
                  `${entry.trainerName} leveled up! +${formatXp(xp.base, lang)} XP`
                )
              );
            }}
            className="flex-1 py-1.5 px-2.5 rounded-xl bg-emerald-500/18 border border-emerald-500/35 text-emerald-400 text-[11px] font-extrabold inline-flex items-center justify-center gap-1"
          >
            <Check className="w-3.5 h-3.5 shrink-0" />
            {entry.pointsRemaining === 1
              ? t('¡Nivel subido!', 'Leveled up!')
              : t('Subir nivel', 'Next level')}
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
                <span>{formatRelativeOnline(item.lastOnlineAt, lang)}</span>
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
      {/* SECTION 1: XP & LUCKY EGG (OCR-FIRST) */}
      {section === 'xp' && (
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
                        {lang === 'ja'
                          ? FRIENDSHIP_TIERS[id].labelJa
                          : isEn
                          ? FRIENDSHIP_TIERS[id].labelEn
                          : FRIENDSHIP_TIERS[id].labelEs}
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
                <div className="flex items-center justify-between gap-2 flex-wrap">
                  <div className="flex items-center gap-3 flex-wrap">
                    <label className="inline-flex items-center gap-1.5 text-xs font-bold text-zinc-700">
                      <input
                        type="checkbox"
                        checked={manualLucky}
                        onChange={(e) => setManualLucky(e.target.checked)}
                        className="accent-[var(--team-accent)]"
                      />
                      ✨ {t('Con suerte', 'Lucky')}
                    </label>
                    {manualTier === 'forever_repeat' && (
                      <label className="inline-flex items-center gap-1.5 text-xs font-bold text-sky-500">
                        <input
                          type="checkbox"
                          checked={manualRemoteAvailable}
                          onChange={(e) => setManualRemoteAvailable(e.target.checked)}
                          className="accent-[var(--team-accent)]"
                        />
                        {t('Remoto disponible', 'Remote ready')}
                      </label>
                    )}
                  </div>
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
                  {formatXp(summary.readyBaseXp, lang)}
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
                  {formatXp(summary.readyLuckyEggXp, lang)}
                </div>
                <div className="text-[9.5px] text-zinc-500">XP</div>
              </div>
            </div>

            {summary.readyCount > 0 && (
              <div className="rounded-2xl p-2.5 bg-emerald-500/12 border border-emerald-500/35 text-[11px] font-bold text-emerald-400">
                🥚{' '}
                {t(
                  `Tienes ${summary.readyCount} amistad${summary.readyCount === 1 ? '' : 'es'} a 1 punto: ganarías ${formatXp(summary.readyBaseXp, 'es')} XP (${formatXp(summary.readyLuckyEggXp, 'es')} XP con Huevo Suerte).`,
                  `You have ${summary.readyCount} friend${summary.readyCount === 1 ? '' : 's'} at 1 point: ${formatXp(summary.readyBaseXp, lang)} XP (${formatXp(summary.readyLuckyEggXp, lang)} XP with Lucky Egg).`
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
                  +{formatXp(summary.soonBaseXp, lang)} / {formatXp(summary.soonLuckyEggXp, lang)} 🥚
                </span>
              </div>
            )}
          </div>

          {/* Collapsible Stagnation Alert (>= 1 week without progress confirmed by re-scan) */}
          {stagnantEntries.length > 0 && (
            <div className="soft-card rounded-3xl p-3.5 border border-amber-500/35 space-y-2">
              <button
                type="button"
                onClick={() => setStagnantAlertExpanded((v) => !v)}
                className="w-full flex items-center justify-between gap-2 text-left"
              >
                <div className="flex items-center gap-2 min-w-0">
                  <AlertTriangle className="w-4 h-4 text-amber-400 shrink-0" />
                  <span className="text-xs font-black text-amber-400 truncate">
                    {t(
                      `Sin avance (+1 semana) · ${stagnantEntries.length} amistad${stagnantEntries.length === 1 ? '' : 'es'}`,
                      `No progress (1+ week) · ${stagnantEntries.length} friend${stagnantEntries.length === 1 ? '' : 's'}`
                    )}
                  </span>
                </div>
                {stagnantAlertExpanded ? (
                  <ChevronUp className="w-4 h-4 text-amber-400 shrink-0" />
                ) : (
                  <ChevronDown className="w-4 h-4 text-amber-400 shrink-0" />
                )}
              </button>
              {stagnantAlertExpanded && (
                <div className="space-y-1.5 pt-1">
                  {stagnantEntries.map((st) => (
                    <div
                      key={`stag-${st.id}`}
                      className="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl bg-amber-500/10 text-[11px]"
                    >
                      <span className="font-extrabold text-zinc-900 truncate">
                        {st.trainerName}
                      </span>
                      <span className="text-amber-400 font-bold shrink-0">
                        {formatInactivityDuration(
                          st.stagnantConfirmedSince ?? st.updatedAt,
                          Date.now(),
                          lang
                        )}
                      </span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {ocrMergePreview.mergedCount > 0 && (
            <div className="soft-card rounded-2xl p-3 border border-indigo-500/35 bg-indigo-500/8 flex items-center justify-between gap-2.5">
              <div className="min-w-0">
                <div className="text-[11.5px] font-black text-indigo-400">
                  {t(
                    `${ocrMergePreview.mergedCount} duplicado${ocrMergePreview.mergedCount === 1 ? '' : 's'} por símbolos OCR detectado${ocrMergePreview.mergedCount === 1 ? '' : 's'}`,
                    `${ocrMergePreview.mergedCount} OCR symbol duplicate${ocrMergePreview.mergedCount === 1 ? '' : 's'} detected`
                  )}
                </div>
                <div className="text-[10px] text-zinc-500 truncate mt-0.5">
                  {ocrMergePreview.mergedPairs
                    .slice(0, 3)
                    .map((p) => `${p.absorbed} → ${p.kept}`)
                    .join(' · ')}
                  {ocrMergePreview.mergedPairs.length > 3
                    ? ` +${ocrMergePreview.mergedPairs.length - 3}`
                    : ''}
                </div>
              </div>
              <button
                type="button"
                onClick={() => {
                  onChangeFriendshipEntries(ocrMergePreview.entries);
                  onToast(
                    t(
                      `Fusionados ${ocrMergePreview.mergedCount} duplicados OCR (conservando corazones y Vivillon)`,
                      `Merged ${ocrMergePreview.mergedCount} OCR duplicates (keeping hearts & Vivillon)`
                    )
                  );
                }}
                className="shrink-0 px-3 py-1.5 rounded-full team-btn text-[11px] font-extrabold active:scale-95 transition"
              >
                {t('Fusionar', 'Merge')}
              </button>
            </div>
          )}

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
            <div className="space-y-2.5">
              {/* Group / Sort Bar + Expand/Collapse All */}
              <div className="flex items-center justify-between gap-2 flex-wrap px-0.5">
                <div className="inline-flex items-center rounded-full bg-zinc-100 p-0.5 border border-zinc-200/80">
                  <button
                    type="button"
                    onClick={() => setXpGroupMode('tier')}
                    className={`px-3 py-1 rounded-full text-[11px] font-extrabold transition ${
                      xpGroupMode === 'tier' ? 'team-btn' : 'text-zinc-600'
                    }`}
                  >
                    {t('Por nivel', 'By level')}
                  </button>
                  <button
                    type="button"
                    onClick={() => setXpGroupMode('points')}
                    className={`px-3 py-1 rounded-full text-[11px] font-extrabold transition ${
                      xpGroupMode === 'points' ? 'team-btn' : 'text-zinc-600'
                    }`}
                  >
                    {t('Por puntos', 'By points')}
                  </button>
                </div>

                {(() => {
                  const activeKeys =
                    xpGroupMode === 'tier'
                      ? tierGroups.map((g) => `tier:${g.tier}`)
                      : [
                          ...(summary.readyNow.length > 0 ? ['pts:ready'] : []),
                          ...(summary.soon.length > 0 ? ['pts:soon'] : []),
                          ...(summary.later.length > 0 ? ['pts:later'] : []),
                        ];
                  const allOpen =
                    activeKeys.length > 0 && activeKeys.every((k) => Boolean(expandedGroups[k]));
                  return (
                    <button
                      type="button"
                      onClick={() => {
                        const nextMap: Record<string, boolean> = { ...expandedGroups };
                        for (const k of activeKeys) nextMap[k] = !allOpen;
                        setExpandedGroups(nextMap);
                      }}
                      className="text-[11px] font-bold text-zinc-500 inline-flex items-center gap-1"
                    >
                      {allOpen ? (
                        <>
                          <ChevronUp className="w-3.5 h-3.5" />
                          {t('Plegar todo', 'Collapse all')}
                        </>
                      ) : (
                        <>
                          <ChevronDown className="w-3.5 h-3.5" />
                          {t('Desplegar todo', 'Expand all')}
                        </>
                      )}
                    </button>
                  );
                })()}
              </div>

              {xpGroupMode === 'tier' ? (
                <div className="space-y-2.5">
                  {tierGroups.map((group) => {
                    const info = FRIENDSHIP_TIERS[group.tier];
                    const groupKey = `tier:${group.tier}`;
                    const isOpen = Boolean(expandedGroups[groupKey]);
                    return (
                      <div key={groupKey} className="space-y-2">
                        <button
                          type="button"
                          onClick={() => toggleGroupExpanded(groupKey)}
                          className="w-full soft-card rounded-2xl px-3.5 py-2.5 flex items-center justify-between gap-2 text-left"
                        >
                          <div className="min-w-0 flex-1">
                            <div className="flex items-center gap-1.5 flex-wrap">
                              <span className="text-xs font-black text-zinc-900">
                                {lang === 'ja' ? info.labelJa : isEn ? info.labelEn : info.labelEs}
                              </span>
                              <span className="px-1.5 py-0.5 rounded-full bg-zinc-100 text-[10px] font-mono font-bold text-zinc-600">
                                {group.entries.length}
                              </span>
                              {group.readyCount > 0 && (
                                <span className="px-1.5 py-0.5 rounded-full bg-emerald-500/18 text-emerald-400 text-[9.5px] font-extrabold">
                                  {group.readyCount} {t('listo', 'ready')}
                                  {group.readyCount === 1 || lang !== 'es' ? '' : 's'}
                                </span>
                              )}
                              {group.luckyCount > 0 && (
                                <span className="px-1.5 py-0.5 rounded-full bg-amber-500/18 text-amber-400 text-[9.5px] font-extrabold">
                                  ✨ {group.luckyCount}
                                </span>
                              )}
                              {info.unlocksRemoteTrade && group.remoteAvailableCount > 0 && (
                                <span className="px-1.5 py-0.5 rounded-full bg-sky-500/18 text-sky-400 text-[9.5px] font-extrabold">
                                  {t('Remoto', 'Remote')}: {group.remoteAvailableCount}
                                </span>
                              )}
                            </div>
                            <div className="text-[10px] text-zinc-500 mt-0.5 font-mono">
                              {formatXp(info.baseXp, lang)} XP · {formatXp(info.luckyEggXp, lang)} 🥚
                            </div>
                          </div>
                          {isOpen ? (
                            <ChevronUp className="w-4 h-4 text-zinc-400 shrink-0" />
                          ) : (
                            <ChevronDown className="w-4 h-4 text-zinc-400 shrink-0" />
                          )}
                        </button>
                        {isOpen && (
                          <div className="space-y-2 pl-1">
                            {group.entries.map(renderFriendshipCard)}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              ) : (
                <div className="space-y-2.5">
                  {[
                    {
                      key: 'pts:ready',
                      title: t('Listos a 1 punto', 'Ready at 1 point'),
                      accent: 'text-emerald-500',
                      items: summary.readyNow,
                    },
                    {
                      key: 'pts:soon',
                      title: t('A punto de subir · 2–5 pts', 'Almost ready · 2–5 pts'),
                      accent: 'text-amber-400',
                      items: summary.soon,
                    },
                    {
                      key: 'pts:later',
                      title: t('En progreso · 6+ pts', 'In progress · 6+ pts'),
                      accent: 'text-zinc-500',
                      items: summary.later,
                    },
                  ]
                    .filter((bucket) => bucket.items.length > 0)
                    .map((bucket) => {
                      const isOpen = Boolean(expandedGroups[bucket.key]);
                      const luckyInBucket = bucket.items.filter((e) => e.isLuckyFriend).length;
                      const remoteInBucket = bucket.items.filter((e) =>
                        isRemoteTradeAvailable(e)
                      ).length;
                      return (
                        <div key={bucket.key} className="space-y-2">
                          <button
                            type="button"
                            onClick={() => toggleGroupExpanded(bucket.key)}
                            className="w-full soft-card rounded-2xl px-3.5 py-2.5 flex items-center justify-between gap-2 text-left"
                          >
                            <div className="flex items-center gap-1.5 flex-wrap min-w-0">
                              <span className={`text-xs font-black ${bucket.accent}`}>
                                {bucket.title}
                              </span>
                              <span className="px-1.5 py-0.5 rounded-full bg-zinc-100 text-[10px] font-mono font-bold text-zinc-600">
                                {bucket.items.length}
                              </span>
                              {luckyInBucket > 0 && (
                                <span className="px-1.5 py-0.5 rounded-full bg-amber-500/18 text-amber-400 text-[9.5px] font-extrabold">
                                  ✨ {luckyInBucket}
                                </span>
                              )}
                              {remoteInBucket > 0 && (
                                <span className="px-1.5 py-0.5 rounded-full bg-sky-500/18 text-sky-400 text-[9.5px] font-extrabold">
                                  {t('Remoto', 'Remote')}: {remoteInBucket}
                                </span>
                              )}
                            </div>
                            {isOpen ? (
                              <ChevronUp className="w-4 h-4 text-zinc-400 shrink-0" />
                            ) : (
                              <ChevronDown className="w-4 h-4 text-zinc-400 shrink-0" />
                            )}
                          </button>
                          {isOpen && (
                            <div className="space-y-2 pl-1">
                              {bucket.items.map(renderFriendshipCard)}
                            </div>
                          )}
                        </div>
                      );
                    })}
                </div>
              )}
            </div>
          )}

          {/* Postcard-only friends (Vivillon & location saved, waiting for friendship hearts scan) */}
          {pendingLevelEntries.length > 0 && (
            <div className="space-y-2 pt-1">
              <button
                type="button"
                onClick={() => toggleGroupExpanded('pending_level')}
                className="w-full soft-card rounded-2xl px-3.5 py-2.5 flex items-center justify-between gap-2 text-left border border-indigo-500/25"
              >
                <div className="min-w-0 flex-1">
                  <div className="flex items-center gap-1.5 flex-wrap">
                    <span className="text-xs font-black text-zinc-900">
                      {t('Solo postal escaneada (nivel pendiente)', 'Postcard only (level pending)')}
                    </span>
                    <span className="px-1.5 py-0.5 rounded-full bg-indigo-500/15 text-[10px] font-mono font-bold text-indigo-400">
                      {pendingLevelEntries.length}
                    </span>
                  </div>
                  <div className="text-[10px] text-zinc-500 mt-0.5">
                    {t(
                      'Escanea sus corazones de amistad para añadir su nivel y contar su XP (no suman en Buena Amistad).',
                      'Scan their friendship hearts to add their level and XP (not counted in Good Friend).'
                    )}
                  </div>
                </div>
                {expandedGroups.pending_level ? (
                  <ChevronUp className="w-4 h-4 text-zinc-400 shrink-0" />
                ) : (
                  <ChevronDown className="w-4 h-4 text-zinc-400 shrink-0" />
                )}
              </button>
              {expandedGroups.pending_level && (
                <div className="space-y-1.5 pl-1">
                  {pendingLevelEntries.map((entry) => {
                    const pat = entry.vivillonPatternId
                      ? VIVILLON_PATTERNS.find((p) => p.id === entry.vivillonPatternId)
                      : null;
                    return (
                      <div
                        key={`pending-${entry.id}`}
                        className="soft-card rounded-2xl px-3 py-2 flex items-center justify-between gap-2"
                      >
                        <div className="min-w-0 flex-1">
                          <div className="flex items-center gap-1.5 flex-wrap">
                            <span className="text-xs font-black text-zinc-900 truncate">
                              {entry.trainerName}
                            </span>
                            {pat && (
                              <span className="px-2 py-0.5 rounded-full bg-indigo-500/15 border border-indigo-500/30 text-indigo-400 text-[9.5px] font-extrabold">
                                🦋 {getVivillonLocalizedName(pat, lang)}
                              </span>
                            )}
                          </div>
                          {entry.vivillonLocations && entry.vivillonLocations.length > 0 && (
                            <div className="text-[10px] text-zinc-500 truncate mt-0.5">
                              {entry.vivillonLocations[0]}
                            </div>
                          )}
                        </div>
                        <button
                          type="button"
                          aria-label={t(`Eliminar ${entry.trainerName}`, `Remove ${entry.trainerName}`)}
                          onClick={() =>
                            onChangeFriendshipEntries((prev) =>
                              prev.filter((item) => item.id !== entry.id)
                            )
                          }
                          className="p-1.5 rounded-xl bg-rose-500/10 text-rose-400 shrink-0"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* SECTION 2: VIVILLON POSTCARD OCR SCANNER */}
      {section === 'postcards' && (
        <div className="space-y-3.5">
          {/* Postcard Location -> Vivillon Pattern OCR Scanner (Floating + Screenshot OCR) */}
          <div className="soft-card rounded-3xl p-4 space-y-3">
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-2.5 min-w-0">
                <div className="w-10 h-10 rounded-2xl bg-emerald-500/18 text-emerald-400 flex items-center justify-center shrink-0">
                  <MapPin className="w-5 h-5" />
                </div>
                <div className="min-w-0">
                  <div className="text-sm font-black text-zinc-900">
                    {t('Escáner OCR de Postales Vivillon', 'Vivillon Postcard OCR Scanner')}
                  </div>
                  <div className="text-[11px] text-zinc-500 leading-snug">
                    {t(
                      'Escanea en vivo sobre Pokémon GO o importa una captura de regalo; dice el motivo exacto o posibilidades y aprende tus correcciones.',
                      'Scan live over Pokémon GO or import a gift screenshot; reports exact pattern or possibilities and learns corrections.'
                    )}
                  </div>
                </div>
              </div>
            </div>

            {isNativeAndroid && (
              <div className="flex items-center justify-between gap-2 p-2.5 rounded-2xl bg-zinc-100/80 border border-zinc-200/80">
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                    {t('Escáner flotante de Postales', 'Live Postcard Floating Scanner')}
                    <span
                      className={`w-2 h-2 rounded-full ${
                        overlayStatus.running ? 'bg-emerald-500' : 'bg-zinc-300'
                      }`}
                    />
                  </div>
                  <div className="text-[10.5px] text-zinc-500 truncate">
                    {t(
                      'Abre un regalo en Pokémon GO y toca la burbuja para ver su Vivillon',
                      'Open a gift in Pokémon GO and tap the bubble to see its Vivillon'
                    )}
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => void handleTogglePostcardOverlay()}
                  className={`px-3.5 py-1.5 rounded-full text-xs font-extrabold inline-flex items-center gap-1 shrink-0 ${
                    overlayStatus.running ? 'bg-rose-100 text-rose-700' : 'team-btn'
                  }`}
                >
                  <Power className="w-3.5 h-3.5" />
                  {overlayStatus.running ? t('Quitar', 'Stop') : t('Activar', 'Enable')}
                </button>
              </div>
            )}

            <label className="w-full py-2.5 px-4 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-2 cursor-pointer">
              <ImageUp className="w-4 h-4 shrink-0" />
              <span>
                {scanningPostcard
                  ? t('Analizando postal con OCR...', 'Scanning postcard with OCR...')
                  : isNativeAndroid
                    ? t('Escanear captura de postal (OCR)', 'Scan postcard screenshot (OCR)')
                    : t('Importar captura / Escribir ubicación abajo', 'Import screenshot / Enter location below')}
              </span>
              <input
                type="file"
                accept="image/*"
                onChange={(e) => void handleScanPostcardScreenshot(e)}
                className="hidden"
                disabled={scanningPostcard}
              />
            </label>

            <input
              type="text"
              value={postcardInput}
              onChange={(e) => {
                setPostcardInput(e.target.value);
                setPostcardRawLocation(e.target.value);
              }}
              placeholder={t(
                'O pega/escribe la ubicación (ej: Brand, Bayern, Alemania)',
                'Or paste/type location (e.g. Brand, Bayern, Germany)'
              )}
              className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400"
            />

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
                        {(() => {
                          const need = getVivillonPatternNeedStatus(postcardMatch.primary.id);
                          if (!need.missingHundo && !need.missingShiny) {
                            return (
                              <span className="px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 text-[9.5px] font-extrabold">
                                {t('Lo tienes ✓', 'Obtained ✓')}
                              </span>
                            );
                          }
                          const label =
                            need.missingHundo && need.missingShiny
                              ? t('Te falta (100% y ★)', 'Needed (100% & ★)')
                              : need.missingHundo
                                ? t('Te falta (100%)', 'Needed (100%)')
                                : t('Te falta (★ Shiny)', 'Needed (★ Shiny)');
                          return (
                            <span className="px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 text-[9.5px] font-extrabold">
                              {label}
                            </span>
                          );
                        })()}
                      </div>
                      <div className="text-[11px] text-zinc-500 truncate">
                        📍 {postcardMatch.locationText}
                        {(postcardSenderName || postcardMatch.senderName)
                          ? ` · @${postcardSenderName || postcardMatch.senderName}`
                          : ''}
                      </div>
                      {postcardSyncedFriend && (
                        <div className="text-[10px] font-extrabold text-emerald-500 mt-0.5">
                          ✓ {t(
                            `Sincronizado en la ficha de @${postcardSyncedFriend}`,
                            `Synced to @${postcardSyncedFriend}'s XP card`
                          )}
                        </div>
                      )}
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
                  {tr(postcardMatch.reasonEs, postcardMatch.reasonEn, lang)}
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
                              postcardSenderName || postcardMatch.senderName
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
                            postcardSenderName || postcardMatch.senderName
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
                      void handleLearnPostcardPattern(
                        postcardRawLocation,
                        e.target.value,
                        postcardSenderName || undefined
                      );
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
        </div>
      )}

      {/* SECTION 3: EXISTING VIVILLON FRIEND FINDER */}
      {section === 'vivillon' && (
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
      )}

      {/* SECTION 4: DISCOVER TRAINERS (FRIENDS OF FRIENDS + MOST ACTIVE) */}
      {section === 'discover' && (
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
