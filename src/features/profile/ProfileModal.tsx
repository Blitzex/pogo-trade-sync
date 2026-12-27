import React, { useEffect, useState } from 'react';
import QRCode from 'qrcode';
import {
  X,
  Copy,
  Check,
  Plus,
  Trash2,
  QrCode,
  ShieldCheck,
  Bug,
  Lock,
  MapPin,
  Search,
  Globe,
  Share2,
} from 'lucide-react';
import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  getVivillonLocalizedRegionHint,
  getVivillonSpriteUrl,
} from '../../data/vivillon';
import {
  TRAINER_AVATARS,
  TRAINER_AVATAR_CATEGORIES,
  getUnownInitialKey,
  type TrainerAvatarCategory,
} from '../../data/trainerAvatars';
import { TrainerAvatar } from '../../components/TrainerAvatar';
import {
  copyTextToClipboard,
  formatFriendCode,
  shareTextNative,
} from '../../services/storageService';
import { getTeamLabel } from '../../theme/teamTheme';
import { useI18n } from '../../i18n/useI18n';
import {
  getRegionalSpawnsForLocation,
  getVivillonPatternForLocation,
  searchGeoPlaces,
  searchOfflineGeoPlaces,
  type GeoPlaceSuggestion,
} from '../../engine/regionalSpawnEngine';
import type {
  FriendCodeEntry,
  PrivateGeoLocation,
  TrainerProfile,
  TrainerTeam,
} from '../../types/appTypes';

export type ProfileSetupMode = 'edit' | 'register' | 'complete_existing' | 'review_level';

/**
 * Returns true if a trainer profile is missing essential details (level, team, Vivillon pattern,
 * or has never completed initial profile setup).
 */
export function isTrainerProfileIncomplete(profile: TrainerProfile): boolean {
  return (
    !profile.profileSetupCompleted ||
    !profile.team ||
    !profile.trainerLevel ||
    profile.trainerLevel < 1 ||
    !profile.vivillonPatternId
  );
}

interface ProfileModalProps {
  open: boolean;
  profile: TrainerProfile;
  myFriendCode?: string;
  privateGeoLocation?: PrivateGeoLocation;
  setupMode?: ProfileSetupMode;
  onSave: (next: TrainerProfile, nextPrivateGeo?: PrivateGeoLocation | null) => void;
  onViewLocalRegionals?: () => void;
  onClose: () => void;
  onToast: (msg: string) => void;
}

const TEAMS: { id: TrainerTeam; color: string }[] = [
  { id: 'mystic', color: 'bg-[#5865F2] text-white' },
  { id: 'valor', color: 'bg-[#F23F43] text-white' },
  { id: 'instinct', color: 'bg-[#F0B232] text-[#141310]' },
];

const AVATAR_CATEGORY_EN: Record<TrainerAvatarCategory, string> = {
  pogo: 'Pokémon GO',
  protagonist: 'Protagonists',
  champion: 'Champions & Rivals',
  npc: 'Professors & NPCs',
};

const AVATAR_CATEGORY_JA: Record<TrainerAvatarCategory, string> = {
  pogo: 'Pokémon GO',
  protagonist: '主人公',
  champion: 'チャンピオン・ライバル',
  npc: '博士・トレーナー',
};

const AVATAR_LABEL_JA: Record<string, string> = {
  'trainer:red': 'レッド',
  'trainer:blue': 'グリーン',
  'trainer:leaf': 'リーフ',
  'trainer:ethan': 'ヒビキ',
  'trainer:lyra': 'コトネ',
  'trainer:silver': 'シルバー',
  'trainer:brendan': 'ユウキ',
  'trainer:may': 'ハルカ',
  'trainer:lucas': 'コウキ',
  'trainer:dawn': 'ヒカリ',
  'trainer:hilbert': 'トウヤ',
  'trainer:hilda': 'トウコ',
  'trainer:rosa': 'メイ',
  'trainer:nate': 'キョウヘイ',
  'trainer:calem': 'カルム',
  'trainer:victor': 'マサル',
  'trainer:akari': 'ショウ',
  'trainer:rei': 'テル',
  'trainer:cynthia': 'シロナ',
  'trainer:steven': 'ダイゴ',
  'trainer:leon': 'ダンデ',
  'trainer:volo': 'ウォロ',
  'trainer:lillie': 'リーリエ',
  'trainer:marnie': 'マリィ',
  'trainer:nemona': 'ネモ',
  'trainer:arven': 'ペパー',
  'trainer:penny': 'ボタン',
  'trainer:sada': 'オーリム博士',
  'trainer:rocketgrunt': 'ロケット団したっぱ ♂',
  'trainer:rocketgruntf': 'ロケット団したっぱ ♀',
  'trainer:acetrainer': 'エリートトレーナー ♂',
  'trainer:acetrainerf': 'エリートトレーナー ♀',
  'trainer:hexmaniac': 'オカルトマニア',
  'trainer:ballguy': 'ボールガイ',
};

const AVATAR_LABEL_EN: Record<string, string> = {
  'trainer:red': 'Red',
  'trainer:blue': 'Blue',
  'trainer:leaf': 'Leaf',
  'trainer:ethan': 'Ethan',
  'trainer:lyra': 'Lyra',
  'trainer:silver': 'Silver',
  'trainer:brendan': 'Brendan',
  'trainer:may': 'May',
  'trainer:lucas': 'Lucas (Sinnoh)',
  'trainer:dawn': 'Dawn',
  'trainer:hilbert': 'Hilbert',
  'trainer:hilda': 'Hilda',
  'trainer:rosa': 'Rosa',
  'trainer:nate': 'Nate',
  'trainer:calem': 'Calem',
  'trainer:victor': 'Victor',
  'trainer:akari': 'Akari',
  'trainer:rei': 'Rei',
  'trainer:cynthia': 'Cynthia',
  'trainer:steven': 'Steven',
  'trainer:leon': 'Leon',
  'trainer:volo': 'Volo',
  'trainer:lillie': 'Lillie',
  'trainer:marnie': 'Marnie',
  'trainer:nemona': 'Nemona',
  'trainer:arven': 'Arven',
  'trainer:penny': 'Penny',
  'trainer:sada': 'Prof. Sada',
  'trainer:rocketgrunt': 'Rocket Grunt ♂',
  'trainer:rocketgruntf': 'Rocket Grunt ♀',
  'trainer:acetrainer': 'Ace Trainer ♂',
  'trainer:acetrainerf': 'Ace Trainer ♀',
  'trainer:hexmaniac': 'Hex Maniac',
  'trainer:ballguy': 'Ball Guy',
};

function getLocalizedAvatarLabel(id: string, lang: 'es' | 'en' | 'ja'): string | undefined {
  const found = TRAINER_AVATARS.find((item) => item.id === id);
  if (!found) return undefined;
  if (lang === 'ja') return AVATAR_LABEL_JA[id] ?? AVATAR_LABEL_EN[id] ?? found.label;
  return lang === 'en' ? (AVATAR_LABEL_EN[id] ?? found.label) : found.label;
}

export const ProfileModal: React.FC<ProfileModalProps> = ({
  open,
  profile,
  myFriendCode,
  privateGeoLocation,
  setupMode = 'edit',
  onSave,
  onViewLocalRegionals,
  onClose,
  onToast,
}) => {
  const { lang, isEn, t, strings } = useI18n();
  const [level, setLevel] = useState(profile.trainerLevel ? String(profile.trainerLevel) : '');
  const [team, setTeam] = useState<TrainerTeam>(profile.team);
  const [avatarId, setAvatarId] = useState<string>(profile.avatarId ?? '');
  const [avatarPickerOpen, setAvatarPickerOpen] = useState(false);
  const [avatarCategory, setAvatarCategory] = useState<TrainerAvatarCategory>('pogo');
  const [vivillonId, setVivillonId] = useState(profile.vivillonPatternId ?? '');
  const [vivillonDirOptIn, setVivillonDirOptIn] = useState(Boolean(profile.vivillonDirectoryOptIn));
  const [geoLocation, setGeoLocation] = useState<PrivateGeoLocation | undefined>(privateGeoLocation);
  const [geoQuery, setGeoQuery] = useState('');
  const [geoResults, setGeoResults] = useState<GeoPlaceSuggestion[]>([]);
  const [geoSearching, setGeoSearching] = useState(false);
  const [friendCodes, setFriendCodes] = useState<FriendCodeEntry[]>(() =>
    profile.friendCodes && profile.friendCodes.length > 0
      ? profile.friendCodes
      : [{ id: 'primary', code: '', label: '' }]
  );
  const [qrCodeIdx, setQrCodeIdx] = useState<number | null>(null);
  const [qrDataUrl, setQrDataUrl] = useState<string | null>(null);
  const [copiedId, setCopiedId] = useState<string | null>(null);

  useEffect(() => {
    if (!open) return;
    setLevel(profile.trainerLevel ? String(profile.trainerLevel) : '');
    setTeam(profile.team);
    setAvatarId(profile.avatarId ?? '');
    setAvatarPickerOpen(false);
    setVivillonId(profile.vivillonPatternId ?? '');
    setVivillonDirOptIn(Boolean(profile.vivillonDirectoryOptIn));
    setGeoLocation(privateGeoLocation);
    setGeoQuery('');
    setGeoResults([]);
    setFriendCodes(
      profile.friendCodes && profile.friendCodes.length > 0
        ? profile.friendCodes
        : [{ id: 'primary', code: '', label: '' }]
    );
    setQrCodeIdx(null);
    // Reset local form fields only when the modal opens or switches profile (never wipe user typing on background sync!)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, profile.id]);

  useEffect(() => {
    const q = geoQuery.trim();
    if (q.length < 2) {
      setGeoResults([]);
      setGeoSearching(false);
      return;
    }
    setGeoResults(searchOfflineGeoPlaces(q));
    let cancelled = false;
    setGeoSearching(true);
    const timer = setTimeout(() => {
      void searchGeoPlaces(q).then((res) => {
        if (!cancelled) {
          setGeoResults(res);
          setGeoSearching(false);
        }
      });
    }, 280);
    return () => {
      cancelled = true;
      clearTimeout(timer);
    };
  }, [geoQuery]);

  useEffect(() => {
    if (qrCodeIdx === null) {
      setQrDataUrl(null);
      return;
    }
    const rawDigits = (friendCodes[qrCodeIdx]?.code ?? '').replace(/\D/g, '');
    if (rawDigits.length !== 12) {
      setQrDataUrl(null);
      return;
    }
    let cancelled = false;
    void QRCode.toDataURL(rawDigits, {
      width: 220,
      margin: 2,
      color: { dark: '#15171e', light: '#ffffff' },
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
  }, [qrCodeIdx, friendCodes]);

  if (!open) return null;

  const updateCode = (index: number, patch: Partial<FriendCodeEntry>) => {
    setFriendCodes((prev) =>
      prev.map((item, idx) =>
        idx === index
          ? {
              ...item,
              ...patch,
              code: patch.code !== undefined ? formatFriendCode(patch.code) : item.code,
            }
          : item
      )
    );
  };

  const addExtraCode = () => {
    setFriendCodes((prev) => [
      ...prev,
      { id: `fc-${Date.now()}`, code: '', label: t(`Código ${prev.length + 1}`, `Code ${prev.length + 1}`) },
    ]);
  };

  const removeCode = (index: number) => {
    setFriendCodes((prev) => {
      if (prev.length <= 1) return [{ id: 'primary', code: '', label: '' }];
      return prev.filter((_, i) => i !== index);
    });
    if (qrCodeIdx === index) setQrCodeIdx(null);
  };

  const handleCopyCode = async (id: string, code: string) => {
    const digits = code.replace(/\D/g, '');
    if (!digits) return;
    await copyTextToClipboard(digits);
    setCopiedId(id);
    onToast(t(`Código copiado: ${formatFriendCode(digits)}`, `Code copied: ${formatFriendCode(digits)}`));
    setTimeout(() => setCopiedId(null), 1500);
  };

  const handleCopyAppFriendCode = async () => {
    if (!myFriendCode) {
      onToast(
        t(
          'Conectando con el servidor para generar tu código de la app...',
          'Connecting to server to generate your app code...'
        )
      );
      return;
    }
    await copyTextToClipboard(myFriendCode);
    setCopiedId('app-friend-code');
    onToast(t(`Tu código de amigo ${myFriendCode} copiado`, `Your friend code ${myFriendCode} copied`));
    setTimeout(() => setCopiedId(null), 1500);
  };

  const handleShareAppFriendCode = async () => {
    if (!myFriendCode) {
      onToast(t('Conectando con el servidor...', 'Connecting to server...'));
      return;
    }
    const msg = t(
      `Envíame solicitud de amistad en TradeSync PG con mi código: ${myFriendCode} (o buscando @${profile.username})`,
      `Send me a friend request on TradeSync PG with my code: ${myFriendCode} (or search @${profile.username})`
    );
    await shareTextNative(
      t('Mi código de amigo en TradeSync PG', 'My TradeSync PG Friend Code'),
      msg
    );
    onToast(t('Código listo para compartir', 'Code ready to share'));
  };

  const parseResolvedLevel = (): number | undefined => {
    const parsed = parseInt(level.trim(), 10);
    if (!Number.isFinite(parsed) || parsed < 1) return undefined;
    return Math.max(1, Math.min(80, parsed));
  };

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    const resolvedLevel = parseResolvedLevel();
    if (setupMode === 'register' && !resolvedLevel) {
      onToast(
        t(
          'Introduce tu nivel de entrenador (1–80)',
          'Enter your trainer level (1–80)'
        )
      );
      return;
    }
    const cleanedCodes = friendCodes
      .map((f) => ({ ...f, code: formatFriendCode(f.code), label: f.label?.trim() || undefined }))
      .filter((f) => f.code.length > 0);

    onSave(
      {
        ...profile,
        city: '',
        trainerLevel: resolvedLevel,
        team,
        avatarId: avatarId || undefined,
        vivillonPatternId: vivillonId || undefined,
        vivillonDirectoryOptIn: vivillonDirOptIn,
        friendCodes: cleanedCodes,
        profileSetupCompleted: true,
      },
      geoLocation ?? null
    );
    onToast(
      setupMode === 'register'
        ? t('¡Perfil configurado! Bienvenido a TradeSync PG', 'Profile set up! Welcome to TradeSync PG')
        : t('Perfil de entrenador actualizado', 'Trainer profile updated')
    );
    onClose();
  };

  const isFirstSetup = setupMode === 'register';
  const isPromptedUpdate = setupMode === 'complete_existing';
  const isLevelReview = setupMode === 'review_level';

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label={t('Perfil de entrenador', 'Trainer profile')}
    >
      <form
        onSubmit={handleSave}
        className="w-full max-w-md rounded-3xl soft-card overflow-hidden flex flex-col max-h-[90vh]"
      >
        <div className="px-5 py-4 border-b border-zinc-200/80 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <TrainerAvatar
              username={profile.username}
              avatarId={avatarId || undefined}
              team={team}
              size="md"
            />
            <div>
              <h2 className="text-base font-black text-zinc-900">
                {isFirstSetup
                  ? t('Configura tu perfil', 'Set up your profile')
                  : isLevelReview
                    ? t('Revisa tu nivel de entrenador', 'Check your trainer level')
                    : isPromptedUpdate
                      ? t('Completa tu perfil', 'Complete your profile')
                      : profile.username}
              </h2>
              <div className="text-[11px] text-zinc-500 flex items-center gap-1">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-500" />
                {isFirstSetup
                  ? `@${profile.username} · ${t('Paso inicial antes de empezar', 'Quick setup before getting started')}`
                  : isLevelReview
                    ? `@${profile.username} · ${t('Confirma si realmente eres Nv. 40', 'Confirm if you are really Lv. 40')}`
                    : isPromptedUpdate
                      ? `@${profile.username} · ${t('Faltan algunos datos recomendados', 'Some recommended details are missing')}`
                      : t('Nick único protegido', 'Protected unique username')}
              </div>
            </div>
          </div>
          {!isFirstSetup && (
            <button
              type="button"
              onClick={onClose}
              aria-label={t('Cerrar perfil', 'Close profile')}
              className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        <div className="p-4 overflow-y-auto space-y-4">
          {/* App Friend Code Card (lives in Profile where it belongs) */}
          {!isFirstSetup && (
            <div className="p-3.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2.5">
              <div className="flex items-center justify-between gap-2">
                <div>
                  <div className="text-[10px] text-zinc-500 font-bold uppercase tracking-wider">
                    {t('Tu código de amigo (TradeSync PG)', 'Your Friend Code (TradeSync PG)')}
                  </div>
                  <div className="text-xl font-mono font-black team-text tracking-widest mt-0.5 select-all">
                    {myFriendCode || t('Conectando...', 'Connecting...')}
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-[10px] text-zinc-500 font-semibold">{t('Tu nick', 'Your username')}</div>
                  <div className="text-xs font-extrabold text-zinc-800">@{profile.username}</div>
                </div>
              </div>
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => void handleCopyAppFriendCode()}
                  className="py-2 rounded-xl bg-zinc-200 text-zinc-900 text-xs font-bold flex items-center justify-center gap-1.5"
                >
                  {copiedId === 'app-friend-code' ? (
                    <Check className="w-3.5 h-3.5 text-emerald-500" />
                  ) : (
                    <Copy className="w-3.5 h-3.5" />
                  )}
                  {copiedId === 'app-friend-code' ? t('Copiado', 'Copied') : t('Copiar código', 'Copy code')}
                </button>
                <button
                  type="button"
                  onClick={() => void handleShareAppFriendCode()}
                  className="py-2 rounded-xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
                >
                  <Share2 className="w-3.5 h-3.5" />
                  {t('Compartir', 'Share')}
                </button>
              </div>
            </div>
          )}

          {/* Profile Icon Selector (Unown initial by default + 57 offline Pokémon Trainers & NPCs) */}
          <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2.5 min-w-0">
                <TrainerAvatar
                  username={profile.username}
                  avatarId={avatarId || undefined}
                  team={team}
                  size="md"
                />
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-zinc-900">
                    {t('Icono de perfil', 'Profile icon')}
                  </div>
                  <div className="text-[10.5px] text-zinc-500 truncate">
                    {avatarId
                      ? getLocalizedAvatarLabel(avatarId, lang) || t('Entrenador Pokémon', 'Pokémon Trainer')
                      : getUnownInitialKey(profile.username)
                        ? t('Por defecto: Unown de tu inicial', 'Default: Unown of your initial')
                        : t('Por defecto: Icono genérico de entrenador', 'Default: Generic trainer icon')}
                  </div>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setAvatarPickerOpen((v) => !v)}
                className="px-3 py-1.5 rounded-full bg-zinc-200 text-zinc-900 text-[11px] font-extrabold shrink-0"
              >
                {avatarPickerOpen ? t('Ocultar', 'Hide') : t('Cambiar', 'Change')}
              </button>
            </div>

            {avatarPickerOpen && (
              <div className="space-y-2.5 pt-2 border-t border-zinc-200/80">
                <button
                  type="button"
                  onClick={() => setAvatarId('')}
                  className={`w-full p-2 rounded-xl border flex items-center gap-2.5 text-left transition ${
                    !avatarId
                      ? 'team-pill-active'
                      : 'bg-white border-zinc-200 text-zinc-700'
                  }`}
                >
                  <TrainerAvatar username={profile.username} team={team} size="sm" />
                  <div className="min-w-0">
                    <div className="text-[11px] font-extrabold">
                      {getUnownInitialKey(profile.username)
                        ? t(
                            `Unown inicial de «${profile.username}» (Por defecto)`,
                            `Initial Unown for "${profile.username}" (Default)`
                          )
                        : t('Icono genérico de entrenador (Por defecto)', 'Generic trainer icon (Default)')}
                    </div>
                    <div className="text-[10px] text-zinc-500">
                      {getUnownInitialKey(profile.username)
                        ? t(
                            'Sprite oficial de Unown según la primera letra de tu nick',
                            'Official Unown sprite matching the first letter of your username'
                          )
                        : t(
                            'Tu nick empieza por un número o símbolo sin Unown',
                            'Your username starts with a number or symbol without an Unown'
                          )}
                    </div>
                  </div>
                </button>

                <div className="flex items-center gap-1 overflow-x-auto no-scrollbar">
                  {TRAINER_AVATAR_CATEGORIES.map((cat) => (
                    <button
                      key={cat.id}
                      type="button"
                      onClick={() => setAvatarCategory(cat.id)}
                      className={`shrink-0 px-2.5 py-1 rounded-full text-[10.5px] font-extrabold border transition ${
                        avatarCategory === cat.id
                          ? 'team-pill-active'
                          : 'bg-white border-zinc-200 text-zinc-600'
                      }`}
                    >
                      {lang === 'ja'
                        ? AVATAR_CATEGORY_JA[cat.id]
                        : isEn
                          ? AVATAR_CATEGORY_EN[cat.id]
                          : cat.label}
                    </button>
                  ))}
                </div>

                <div className="grid grid-cols-4 gap-1.5 max-h-52 overflow-y-auto pr-0.5">
                  {TRAINER_AVATARS.filter((item) => item.category === avatarCategory).map((item) => {
                    const selected = avatarId === item.id;
                    const displayLabel =
                      lang === 'ja'
                        ? (AVATAR_LABEL_JA[item.id] ?? AVATAR_LABEL_EN[item.id] ?? item.label)
                        : isEn
                          ? (AVATAR_LABEL_EN[item.id] ?? item.label)
                          : item.label;
                    return (
                      <button
                        key={item.id}
                        type="button"
                        onClick={() => setAvatarId(item.id)}
                        className={`p-1.5 rounded-xl border flex flex-col items-center gap-1 transition ${
                          selected
                            ? 'team-pill-active shadow-xs'
                            : 'bg-white border-zinc-200 text-zinc-700 hover:border-zinc-300'
                        }`}
                      >
                        <TrainerAvatar avatarId={item.id} team={team} size="sm" />
                        <span className="text-[9.5px] font-bold leading-tight text-center truncate w-full">
                          {displayLabel}
                        </span>
                      </button>
                    );
                  })}
                </div>
              </div>
            )}
          </div>

          {/* Team selector */}
          <div className="space-y-1.5">
            <span className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
              {t('Equipo', 'Team')}
            </span>
            <div className="grid grid-cols-3 gap-2">
              {TEAMS.map((tm) => (
                <button
                  key={tm.id}
                  type="button"
                  onClick={() => setTeam(tm.id)}
                  className={`py-2 rounded-2xl text-xs font-extrabold border transition ${
                    team === tm.id
                      ? `${tm.color} border-transparent`
                      : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                  }`}
                >
                  {getTeamLabel(tm.id, lang)}
                </button>
              ))}
            </div>
          </div>

          {/* Trainer Level (city removed — private geo zone + Vivillon cover location privately) */}
          <div
            className={`space-y-1.5 ${
              isLevelReview
                ? 'p-3 rounded-2xl bg-amber-500/12 border border-amber-500/40'
                : ''
            }`}
          >
            <label htmlFor="prof-level" className="text-[11px] font-extrabold text-zinc-500">
              {t('Nivel de entrenador (1–80)', 'Trainer level (1–80)')}
            </label>
            {isLevelReview && (
              <p className="text-[11px] text-amber-400 font-semibold leading-snug">
                {t(
                  'Antes se ponía Nv. 40 por defecto al crear perfil. Pon tu nivel real o pulsa Guardar si de verdad eres Nv. 40.',
                  'Lv. 40 was previously filled in by default. Update it to your real level or tap Save if you are actually Lv. 40.'
                )}
              </p>
            )}
            <input
              id="prof-level"
              type="number"
              min={1}
              max={80}
              value={level}
              placeholder={t('Ej. 50', 'e.g. 50')}
              onChange={(e) => setLevel(e.target.value)}
              className={`w-full px-3 py-2 rounded-2xl text-xs font-mono font-bold text-zinc-900 ${
                isLevelReview ? 'bg-white border border-amber-500/50' : 'bg-zinc-100'
              }`}
            />
          </div>

          {/* Private Geo Zone for Local Regionals (strictly hidden from all other users) */}
          <div className="p-3 rounded-2xl bg-sky-500/10 border border-sky-500/25 space-y-2">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-1.5 text-[11px] font-black text-sky-500">
                <Lock className="w-3.5 h-3.5 shrink-0" />
                <span>{t('Mi zona exacta para regionales', 'My exact area for regionals')}</span>
              </div>
              <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-600 text-[9.5px] font-bold">
                {t('Solo tú la ves', 'Only visible to you')}
              </span>
            </div>
            <p className="text-[10.5px] text-zinc-600 leading-snug">
              {t(
                'Indica tu ciudad o zona (ej. Madrid, París, Tokio…) para saber exactamente qué Pokémon y formas regionales salen ahí. Nunca se comparte con amigos ni en el buscador.',
                'Enter your city or area (e.g. Madrid, Paris, Tokyo...) to see exactly which regional Pokémon and forms spawn there. Never shared with friends or in the finder.'
              )}
            </p>

            {geoLocation && (
              <div className="p-2.5 rounded-xl bg-white border border-sky-500/30 flex items-center justify-between gap-2">
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1 truncate">
                    <MapPin className="w-3.5 h-3.5 text-sky-500 shrink-0" />
                    <span className="truncate">{geoLocation.label}</span>
                  </div>
                  <div className="text-[10px] text-zinc-500 mt-0.5">
                    {new Set(getRegionalSpawnsForLocation(geoLocation).map((s) => s.dexId)).size}{' '}
                    {t('especies regionales en esta zona', 'regional species in this area')}
                  </div>
                  {(() => {
                    const viv = getVivillonPatternForLocation(geoLocation);
                    const vivName = getVivillonLocalizedName(viv, lang);
                    return (
                      <div className="mt-1 inline-flex items-center gap-1.5 text-[10.5px] font-bold text-zinc-700">
                        <img
                          src={getVivillonSpriteUrl(viv, false)}
                          alt={`Vivillon ${vivName}`}
                          className="w-4 h-4 object-contain shrink-0"
                        />
                        <span>{t('Postales: Vivillon', 'Postcards: Vivillon')} {vivName}</span>
                      </div>
                    );
                  })()}
                </div>
                <div className="flex items-center gap-1 shrink-0">
                  {onViewLocalRegionals && (
                    <button
                      type="button"
                      onClick={() => {
                        onSave(
                          {
                            ...profile,
                            city: '',
                            trainerLevel: parseResolvedLevel(),
                            team,
                            avatarId: avatarId || undefined,
                            vivillonPatternId: vivillonId || undefined,
                            vivillonDirectoryOptIn: vivillonDirOptIn,
                            friendCodes: friendCodes
                              .map((f) => ({
                                ...f,
                                code: formatFriendCode(f.code),
                                label: f.label?.trim() || undefined,
                              }))
                              .filter((f) => f.code.length > 0),
                            profileSetupCompleted: true,
                          },
                          geoLocation
                        );
                        onViewLocalRegionals();
                      }}
                      className="px-2.5 py-1 rounded-full bg-sky-500/20 text-sky-500 text-[10px] font-extrabold flex items-center gap-1"
                    >
                      <Globe className="w-3 h-3" />
                      {t('Ver aquí', 'View here')}
                    </button>
                  )}
                  <button
                    type="button"
                    onClick={() => setGeoLocation(undefined)}
                    aria-label={t('Quitar zona privada', 'Remove private area')}
                    className="p-1.5 rounded-full bg-zinc-200 text-zinc-600"
                  >
                    <X className="w-3 h-3" />
                  </button>
                </div>
              </div>
            )}

            <div className="relative">
              <Search className="w-3.5 h-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={geoQuery}
                onChange={(e) => setGeoQuery(e.target.value)}
                placeholder={
                  geoLocation
                    ? t(
                        `Cambiar ciudad (actual: ${geoLocation.label})...`,
                        `Change city (current: ${geoLocation.label})...`
                      )
                    : t(
                        'Buscar ciudad o zona (ej: Madrid, París, Tokio)...',
                        'Search city or area (e.g. Madrid, Paris, Tokyo)...'
                      )
                }
                className="w-full pl-8 pr-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
              />
            </div>

            {geoQuery.trim().length >= 2 && (
              <div className="rounded-xl bg-white border border-zinc-200 divide-y divide-zinc-200/70 max-h-40 overflow-y-auto">
                {geoResults.length > 0 ? (
                  geoResults.map((place, idx) => (
                    <button
                      key={`${place.label}-${place.countryCode}-${idx}`}
                      type="button"
                      onClick={() => {
                        const nextGeo: PrivateGeoLocation = {
                          label: place.label,
                          lat: place.lat,
                          lon: place.lon,
                          countryCode: place.countryCode,
                          admin1: place.admin1,
                          updatedAt: Date.now(),
                        };
                        setGeoLocation(nextGeo);
                        if (!vivillonId) {
                          const detectedViv = getVivillonPatternForLocation(nextGeo);
                          if (detectedViv?.id) setVivillonId(detectedViv.id);
                        }
                        setGeoQuery('');
                        setGeoResults([]);
                      }}
                      className="w-full px-3 py-2 text-left hover:bg-zinc-100 flex items-center justify-between gap-2"
                    >
                      <div className="min-w-0">
                        <div className="text-xs font-bold text-zinc-900 truncate">{place.label}</div>
                        <div className="text-[10px] text-zinc-500 truncate">{place.subtitle}</div>
                      </div>
                      <span className="text-[10px] font-mono text-zinc-400 shrink-0">
                        {place.countryCode}
                      </span>
                    </button>
                  ))
                ) : (
                  <div className="px-3 py-2 text-[11px] text-zinc-500">
                    {geoSearching
                      ? t('Buscando ubicación...', 'Searching location...')
                      : t('Sin resultados. Prueba con otra ciudad cercana.', 'No results. Try a nearby city.')}
                  </div>
                )}
              </div>
            )}
          </div>

          {/* Vivillon Region Selector (18 official patterns) */}
          <div className="space-y-1">
            <label
              htmlFor="prof-vivillon"
              className="text-[11px] font-extrabold text-zinc-500 flex items-center gap-1"
            >
              <Bug className="w-3.5 h-3.5" />
              {t('Región de Vivillon (tu postal)', 'Vivillon region (your postcard)')}
            </label>
            <select
              id="prof-vivillon"
              value={vivillonId}
              onChange={(e) => setVivillonId(e.target.value)}
              className="w-full px-3 py-2.5 rounded-2xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              <option value="">{t('Sin especificar', 'Unspecified')}</option>
              {VIVILLON_PATTERNS.slice(0, 18).map((v) => (
                <option key={v.id} value={v.id}>
                  {getVivillonLocalizedName(v, lang)} — {getVivillonLocalizedRegionHint(v, lang)}
                </option>
              ))}
            </select>
            <label className="mt-2 flex items-start gap-2.5 p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 cursor-pointer">
              <input
                type="checkbox"
                checked={vivillonDirOptIn}
                onChange={(e) => setVivillonDirOptIn(e.target.checked)}
                className="mt-0.5 accent-emerald-500 w-4 h-4 shrink-0"
              />
              <div className="min-w-0">
                <div className="text-xs font-extrabold text-zinc-900">
                  {strings.vivillonFinder.optInLabel}
                </div>
                <div className="text-[10.5px] text-zinc-500 leading-snug mt-0.5">
                  {strings.vivillonFinder.optInHint}
                </div>
              </div>
            </label>
          </div>

          {/* Friend Codes (1 by default + Add extra button + QR) */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
                {t('Código de Pokémon GO (12 dígitos)', 'Pokémon GO Friend Code (12 digits)')}
              </span>
              <button
                type="button"
                onClick={addExtraCode}
                className="text-[11px] font-extrabold team-text flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5" />
                {t('Añadir otro código', 'Add another code')}
              </button>
            </div>

            {friendCodes.map((entry, idx) => {
              const cleanDigits = entry.code.replace(/\D/g, '');
              const isValid12 = cleanDigits.length === 12;
              return (
                <div
                  key={entry.id}
                  className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 space-y-2"
                >
                  {friendCodes.length > 1 && (
                    <input
                      type="text"
                      value={entry.label ?? ''}
                      onChange={(e) => updateCode(idx, { label: e.target.value })}
                      placeholder={t('Etiqueta opcional (ej: Principal, Secundaria)', 'Optional label (e.g. Main, Alt)')}
                      className="w-full px-2.5 py-1 rounded-xl bg-white text-[11px] font-semibold text-zinc-800"
                    />
                  )}
                  <div className="flex items-center gap-1.5">
                    <input
                      type="text"
                      inputMode="numeric"
                      aria-label={t(`Código de amigo ${idx + 1}`, `Friend code ${idx + 1}`)}
                      value={entry.code}
                      onChange={(e) => updateCode(idx, { code: e.target.value })}
                      placeholder="0000 0000 0000"
                      maxLength={14}
                      className="flex-1 px-3 py-2 rounded-xl bg-white text-sm font-mono font-bold tracking-wider text-zinc-900"
                    />
                    <button
                      type="button"
                      disabled={!isValid12}
                      onClick={() => void handleCopyCode(entry.id, entry.code)}
                      title={t('Copiar código', 'Copy code')}
                      className="w-9 h-9 rounded-xl bg-zinc-200 text-zinc-800 flex items-center justify-center disabled:opacity-35"
                    >
                      {copiedId === entry.id ? (
                        <Check className="w-4 h-4 text-emerald-500" />
                      ) : (
                        <Copy className="w-4 h-4" />
                      )}
                    </button>
                    <button
                      type="button"
                      disabled={!isValid12}
                      onClick={() => setQrCodeIdx(qrCodeIdx === idx ? null : idx)}
                      title={t('Mostrar código QR', 'Show QR code')}
                      className={`w-9 h-9 rounded-xl flex items-center justify-center disabled:opacity-35 ${
                        qrCodeIdx === idx ? 'team-btn' : 'bg-zinc-200 text-zinc-800'
                      }`}
                    >
                      <QrCode className="w-4 h-4" />
                    </button>
                    {friendCodes.length > 1 && (
                      <button
                        type="button"
                        onClick={() => removeCode(idx)}
                        aria-label={t('Eliminar código', 'Remove code')}
                        className="w-9 h-9 rounded-xl bg-rose-100 text-rose-700 flex items-center justify-center"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    )}
                  </div>
                </div>
              );
            })}

            {qrDataUrl && qrCodeIdx !== null && (
              <div className="p-4 rounded-2xl bg-white flex flex-col items-center gap-2 border border-zinc-200">
                <img src={qrDataUrl} alt={t('QR Código de Amigo', 'Friend Code QR')} className="w-44 h-44" />
                <div className="text-xs font-mono font-black text-zinc-900">
                  {friendCodes[qrCodeIdx]?.code}
                </div>
                <div className="text-[10px] text-zinc-500">
                  {t(
                    'Escanea directamente desde «Añadir amigos» en Pokémon GO',
                    'Scan directly from "Add Friend" in Pokémon GO'
                  )}
                </div>
              </div>
            )}
          </div>

          {/* Account privacy notice (replaces obsolete legacy hex recovery key) */}
          <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center gap-2.5">
            <ShieldCheck className="w-4 h-4 team-text shrink-0" />
            <div className="text-[11px] text-zinc-600 leading-snug">
              {lang === 'ja' ? (
                <>
                  プロフィールはユーザー名とパスワードで保護されています。パスワードの変更やクラウドバックアップは<strong>設定 → アカウント</strong>から行えます。
                </>
              ) : isEn ? (
                <>
                  Your profile is protected with your username and password. You can change your password or save a cloud backup in <strong>Settings → Account</strong>.
                </>
              ) : (
                <>
                  Tu perfil está protegido con tu usuario y contraseña. Puedes cambiar tu contraseña o guardar una copia en la nube desde <strong>Ajustes → Cuenta</strong>.
                </>
              )}
            </div>
          </div>
        </div>

        <div className="p-4 border-t border-zinc-200/80 flex gap-2">
          {!isFirstSetup && (
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2.5 rounded-2xl bg-zinc-200 text-zinc-700 text-xs font-bold"
            >
              {isPromptedUpdate || isLevelReview ? t('Ahora no', 'Not now') : t('Cancelar', 'Cancel')}
            </button>
          )}
          <button
            type="submit"
            className="flex-1 py-2.5 rounded-2xl team-btn text-xs font-extrabold"
          >
            {isFirstSetup
              ? t('Guardar y entrar a Inicio', 'Save & go to Home')
              : isPromptedUpdate
                ? t('Guardar y continuar', 'Save & continue')
                : t('Guardar perfil', 'Save profile')}
          </button>
        </div>
      </form>
    </div>
  );
};
