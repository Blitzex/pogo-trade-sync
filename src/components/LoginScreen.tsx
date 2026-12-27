import React, { useEffect, useMemo, useState } from 'react';
import {
  Shield,
  Upload,
  Sparkles,
  UserCheck,
  ChevronRight,
  ClipboardPaste,
  FilePlus2,
  Lock,
  LogIn,
  UserPlus,
  Eye,
  EyeOff,
} from 'lucide-react';
import type {
  TrainerProfile,
  TrainerTeam,
  SyncRoomConfig,
  AccountBackupPayload,
} from '../types/appTypes';
import {
  createProfileId,
  parseAndValidateBackup,
} from '../services/storageService';
import { generateFriendlyRoomCode } from '../sync/roomCrypto';
import { parsePogoFilter } from '../engine/pogoFilterEngine';
import { APP_INFO } from '../config/appInfo';
import { IosInstallBanner } from './IosInstallBanner';
import {
  captureReferrerFromUrl,
  clearPendingReferrer,
  isSessionLinkedToProfile,
  loadAccountSessionSync,
  loginAccountWithPassword,
  registerAccountWithPassword,
  type AccountSession,
} from '../services/accountAuthService';
import { getTeamLabel } from '../theme/teamTheme';
import { useI18n } from '../i18n/useI18n';
import { setAppLanguage } from '../i18n/es';

export type InitialListChoice =
  | { kind: 'empty' }
  | { kind: 'paste'; hundoCode: string; shinyCode?: string };

interface LoginScreenProps {
  savedProfiles: TrainerProfile[];
  onLogin: (
    profile: TrainerProfile,
    roomConfig?: SyncRoomConfig,
    initialList?: InitialListChoice,
    session?: AccountSession
  ) => void;
  onRestoreBackup: (payload: AccountBackupPayload, session?: AccountSession) => void;
}

const TEAMS: { id: TrainerTeam; activeBg: string }[] = [
  { id: 'mystic', activeBg: 'bg-[#5865F2] text-white' },
  { id: 'valor', activeBg: 'bg-[#F23F43] text-white' },
  { id: 'instinct', activeBg: 'bg-[#F0B232] text-[#141310]' },
];

export const LoginScreen: React.FC<LoginScreenProps> = ({
  savedProfiles,
  onLogin,
  onRestoreBackup,
}) => {
  const { lang, isEn, t } = useI18n();
  const [referrerUsername] = useState<string>(() => captureReferrerFromUrl());
  const [authTab, setAuthTab] = useState<'register' | 'signin'>('register');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [showPass, setShowPass] = useState(false);
  const [team, setTeam] = useState<TrainerTeam>('mystic');
  const [listMode, setListMode] = useState<'empty' | 'paste'>('empty');
  const [initialHundoCode, setInitialHundoCode] = useState('');
  const [showBackupInput, setShowBackupInput] = useState(false);
  const [backupJson, setBackupJson] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const activeLocalSession = useMemo(() => loadAccountSessionSync(), []);

  useEffect(() => {
    document.documentElement.dataset.team = team;
  }, [team]);

  const pastedPreviewCount = useMemo(() => {
    if (listMode !== 'paste' || !initialHundoCode.trim()) return 0;
    return parsePogoFilter(initialHundoCode).config.dexEntries.length;
  }, [listMode, initialHundoCode]);

  const handleSignInSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    const trimmed = username.trim();
    if (trimmed.length < 2 || !password) {
      setError(t('Introduce tu nombre de usuario y contraseña.', 'Enter your username and password.'));
      return;
    }

    setBusy(true);
    try {
      const res = await loginAccountWithPassword({
        username: trimmed,
        password,
      });
      if (!res.ok || !res.session) {
        setError(res.error ?? t('Usuario o contraseña incorrectos.', 'Incorrect username or password.'));
        return;
      }

      if (res.restoredBackup) {
        onRestoreBackup(res.restoredBackup, res.session);
        return;
      }

      const existingLocal = savedProfiles.find(
        (p) => p.username.trim().toLowerCase() === res.session!.username.trim().toLowerCase()
      );
      if (existingLocal) {
        onLogin(existingLocal, undefined, undefined, res.session);
        return;
      }

      const freshProfile: TrainerProfile = {
        id: res.session.profileId || createProfileId(res.session.username),
        username: res.session.username,
        city: '',
        team,
        friendCodes: [],
        createdAt: Date.now(),
      };
      const code = generateFriendlyRoomCode();
      onLogin(
        freshProfile,
        {
          mode: 'custom',
          endpointUrl: '',
          roomCode: code,
          roomName: code,
          maxMembers: 0,
          authSecret: '',
          pollIntervalMs: 8000,
        },
        { kind: 'empty' },
        res.session
      );
    } finally {
      setBusy(false);
    }
  };

  const handleRegisterSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    const trimmed = username.trim();
    if (trimmed.length < 2) {
      setError(t('Introduce un nombre de entrenador de al menos 2 caracteres.', 'Enter a trainer name of at least 2 characters.'));
      return;
    }
    if (password.length < 6) {
      setError(
        t(
          'Crea una contraseña de al menos 6 caracteres para proteger tu cuenta.',
          'Create a password of at least 6 characters to protect your account.'
        )
      );
      return;
    }

    const personalCode = generateFriendlyRoomCode();
    const chosenRoom: SyncRoomConfig = {
      mode: 'custom',
      endpointUrl: '',
      roomCode: personalCode,
      roomName: trimmed,
      maxMembers: 0,
      authSecret: '',
      pollIntervalMs: 8000,
    };

    let initialList: InitialListChoice = { kind: 'empty' };
    if (listMode === 'paste') {
      if (!initialHundoCode.trim()) {
        setError(
          t(
            'Pega tu código de Pokémon GO o elige "Empezar vacía".',
            'Paste your Pokémon GO search string or choose "Start empty".'
          )
        );
        return;
      }
      initialList = { kind: 'paste', hundoCode: initialHundoCode };
    }

    const profile: TrainerProfile = {
      id: createProfileId(trimmed),
      username: trimmed,
      city: '',
      team,
      friendCodes: [],
      profileSetupCompleted: false,
      createdAt: Date.now(),
    };

    setBusy(true);
    try {
      const reg = await registerAccountWithPassword({
        username: trimmed,
        password,
        profileId: profile.id,
        referrerUsername: referrerUsername.trim() || undefined,
      });
      if (!reg.ok || !reg.session) {
        if (reg.code === 'username_taken') {
          setAuthTab('signin');
          setError(
            t(
              'Ese usuario ya existe. Inicia sesión con tu contraseña.',
              'That username already exists. Sign in with your password.'
            )
          );
          return;
        }
        setError(reg.error ?? t('No se pudo registrar tu cuenta.', 'Could not register your account.'));
        return;
      }
      clearPendingReferrer();
      onLogin(profile, chosenRoom, initialList, reg.session);
    } finally {
      setBusy(false);
    }
  };

  const handleRestore = () => {
    setError(null);
    const res = parseAndValidateBackup(backupJson);
    if (!res.ok) {
      setError(res.error);
      return;
    }
    onRestoreBackup(res.payload);
  };

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const text = String(reader.result ?? '');
      setBackupJson(text);
      const res = parseAndValidateBackup(text);
      if (res.ok) {
        onRestoreBackup(res.payload);
      } else {
        setError(res.error);
      }
    };
    reader.readAsText(file);
  };

  return (
    <div className="min-h-screen flex flex-col justify-center px-4 py-8 safe-top safe-bottom">
      <div className="max-w-md w-full mx-auto space-y-5">
        <div className="flex justify-end">
          <div className="inline-flex items-center gap-1 p-1 rounded-full soft-card border border-zinc-200/80">
            {(
              [
                ['es', 'ES'],
                ['en', 'EN'],
                ['ja', '日本語'],
              ] as const
            ).map(([code, label]) => (
              <button
                key={code}
                type="button"
                onClick={() => setAppLanguage(code)}
                className={`px-2.5 py-1 rounded-full text-[11px] font-extrabold transition ${
                  lang === code ? 'team-btn shadow-xs' : 'text-zinc-500 hover:text-zinc-800'
                }`}
              >
                {label}
              </button>
            ))}
          </div>
        </div>
        <div className="text-center space-y-2">
          <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl team-btn shadow-lg">
            <Sparkles className="w-8 h-8" />
          </div>
          <h1 className="text-2xl font-black tracking-tight text-zinc-900">{APP_INFO.appName}</h1>
          {referrerUsername && (
            <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-500/15 border border-emerald-500/35 text-emerald-500 text-[11px] font-extrabold">
              <UserCheck className="w-3.5 h-3.5 shrink-0" />
              <span>
                {t(
                  `Invitado por @${referrerUsername} · Seréis amigos al registrarte`,
                  `Invited by @${referrerUsername} · Auto-added as friends on signup`
                )}
              </span>
            </div>
          )}
          <p className="text-sm text-zinc-500">
            {t(
              'Cienes, Shinies, PvP, Exhibiciones XXL y tus listas privadas sincronizadas con tu cuenta.',
              'Hundos, Shinies, PvP, XXL Showcases, and your private lists synced with your account.'
            )}
          </p>
        </div>

        <IosInstallBanner />

        {/* Saved local profiles: resume immediately if authenticated, otherwise require password */}
        {savedProfiles.length > 0 && (
          <div className="soft-card rounded-3xl p-4 space-y-2">
            <p className="text-xs font-extrabold uppercase tracking-wider text-zinc-500">
              {t('Cuentas en este dispositivo', 'Accounts on this device')}
            </p>
            <div className="space-y-2">
              {savedProfiles.map((p) => {
                const hasLiveSession = isSessionLinkedToProfile(activeLocalSession, p.username);
                return (
                  <button
                    key={p.id}
                    type="button"
                    onClick={() => {
                      if (hasLiveSession && activeLocalSession) {
                        onLogin(p, undefined, undefined, activeLocalSession);
                      } else {
                        setUsername(p.username);
                        setPassword('');
                        setAuthTab('signin');
                        setError(null);
                      }
                    }}
                    className="w-full flex items-center justify-between px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/70 transition active:scale-[0.99]"
                  >
                    <div className="flex items-center gap-3">
                      {hasLiveSession ? (
                        <UserCheck className="w-4 h-4 team-text" />
                      ) : (
                        <Lock className="w-4 h-4 text-amber-500" />
                      )}
                      <div className="text-left">
                        <div className="font-bold text-sm text-zinc-900">{p.username}</div>
                        <div className="text-xs text-zinc-500">
                          {hasLiveSession
                            ? p.trainerLevel
                              ? t(
                                  `Sesión activa · Nv. ${p.trainerLevel}`,
                                  `Active session · Lv. ${p.trainerLevel}`
                                )
                              : t('Sesión activa', 'Active session')
                            : t(
                                'Toca para iniciar sesión con tu contraseña',
                                'Tap to sign in with your password'
                              )}
                        </div>
                      </div>
                    </div>
                    <ChevronRight className="w-4 h-4 text-zinc-400" />
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {/* Mode Switcher: Crear cuenta | Iniciar sesión */}
        <div className="grid grid-cols-2 gap-1.5 p-1 rounded-2xl soft-card">
          <button
            type="button"
            onClick={() => {
              setAuthTab('register');
              setError(null);
            }}
            className={`py-2.5 rounded-xl text-xs font-extrabold flex items-center justify-center gap-1.5 transition ${
              authTab === 'register' ? 'team-btn shadow-xs' : 'text-zinc-500'
            }`}
          >
            <UserPlus className="w-3.5 h-3.5" />
            {t('Crear cuenta', 'Create account')}
          </button>
          <button
            type="button"
            onClick={() => {
              setAuthTab('signin');
              setError(null);
            }}
            className={`py-2.5 rounded-xl text-xs font-extrabold flex items-center justify-center gap-1.5 transition ${
              authTab === 'signin' ? 'team-btn shadow-xs' : 'text-zinc-500'
            }`}
          >
            <LogIn className="w-3.5 h-3.5" />
            {t('Iniciar sesión', 'Sign in')}
          </button>
        </div>

        {authTab === 'signin' ? (
          <form onSubmit={handleSignInSubmit} className="soft-card rounded-3xl p-5 space-y-4">
            <div className="space-y-1.5">
              <label
                htmlFor="signin-username"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                {t('Usuario', 'Username')}
              </label>
              <input
                id="signin-username"
                type="text"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder={t('Tu nombre de entrenador', 'Your trainer name')}
                className="w-full px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                required
              />
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="signin-password"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                {t('Contraseña', 'Password')}
              </label>
              <div className="relative">
                <input
                  id="signin-password"
                  type={showPass ? 'text' : 'password'}
                  autoComplete="current-password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder={t('Tu contraseña privada', 'Your private password')}
                  className="w-full pl-3.5 pr-10 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowPass((v) => !v)}
                  aria-label={t('Mostrar u ocultar contraseña', 'Show or hide password')}
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 text-zinc-500"
                >
                  {showPass ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
              <p className="text-[11px] text-zinc-500">
                {t(
                  'Al entrar se descargan y descifran automáticamente tu perfil y todas tus listas privadas.',
                  'Signing in automatically downloads and decrypts your profile and all your private lists.'
                )}
              </p>
            </div>

            {error && (
              <div className="p-3 rounded-2xl bg-rose-500/15 border border-rose-500/40 text-xs text-rose-500 font-semibold">
                {error}
              </div>
            )}

            <button
              type="submit"
              disabled={busy}
              className="w-full py-3 rounded-2xl team-btn font-extrabold text-sm shadow-lg flex items-center justify-center gap-2 transition active:scale-[0.98] disabled:opacity-60"
            >
              <LogIn className="w-4 h-4" />
              {busy ? t('Iniciando sesión...', 'Signing in...') : t('Entrar con mi cuenta', 'Sign in to my account')}
            </button>
          </form>
        ) : (
          <form onSubmit={handleRegisterSubmit} className="soft-card rounded-3xl p-5 space-y-4">
            <div className="space-y-1.5">
              <label
                htmlFor="trainer-username"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                {t('Nombre de entrenador', 'Trainer name')}
              </label>
              <input
                id="trainer-username"
                type="text"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder={t('Tu nick único en Pokémon GO', 'Your unique Pokémon GO nickname')}
                className="w-full px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                required
              />
              <p className="text-[11px] text-sky-500 leading-snug font-medium">
                {t(
                  'Recomendación: ponte exactamente el mismo nick que en Pokémon GO para facilitar la sincronización automática de amistades, XP y postales de Vivillon.',
                  'Tip: use your exact Pokémon GO nickname so friends, friendship XP, and Vivillon postcards sync automatically.'
                )}
              </p>
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="trainer-password"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                {t('Contraseña privada', 'Private password')}
              </label>
              <div className="relative">
                <input
                  id="trainer-password"
                  type={showPass ? 'text' : 'password'}
                  autoComplete="new-password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder={t('Mínimo 6 caracteres', 'At least 6 characters')}
                  className="w-full pl-3.5 pr-10 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowPass((v) => !v)}
                  aria-label={t('Mostrar u ocultar contraseña', 'Show or hide password')}
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 text-zinc-500"
                >
                  {showPass ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
              <p className="text-[11px] text-zinc-500">
                {t(
                  'Protege tu perfil y cifra tu copia privada en la nube para entrar desde cualquier móvil. Justo al entrar podrás configurar tu avatar, equipo, nivel y Vivillon.',
                  'Protects your profile and encrypts your private cloud backup so you can sign in from any phone. Right after signing in you can set up your avatar, team, level, and Vivillon.'
                )}
              </p>
            </div>

            <div className="space-y-1.5">
              <span className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider block">
                {t('Equipo', 'Team')}
              </span>
              <div className="grid grid-cols-3 gap-2">
                {TEAMS.map((tm) => (
                  <button
                    key={tm.id}
                    type="button"
                    onClick={() => setTeam(tm.id)}
                    className={`py-2 px-2 rounded-2xl text-xs font-extrabold border transition ${
                      team === tm.id
                        ? `${tm.activeBg} border-transparent shadow-sm`
                        : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                    }`}
                  >
                    {getTeamLabel(tm.id, lang)}
                  </button>
                ))}
              </div>
            </div>

            {/* Initial List Selection */}
            <div className="pt-2 border-t border-zinc-200/80 space-y-2.5">
              <span className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider block">
                {t('Tu lista inicial de Cienes (100%)', 'Your initial Hundo (100%) list')}
              </span>
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => setListMode('empty')}
                  className={`py-2.5 px-3 rounded-2xl text-xs font-bold border flex items-center justify-center gap-1.5 transition ${
                    listMode === 'empty'
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                  }`}
                >
                  <FilePlus2 className="w-3.5 h-3.5" />
                  {t('Empezar vacía', 'Start empty')}
                </button>
                <button
                  type="button"
                  onClick={() => setListMode('paste')}
                  className={`py-2.5 px-3 rounded-2xl text-xs font-bold border flex items-center justify-center gap-1.5 transition ${
                    listMode === 'paste'
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                  }`}
                >
                  <ClipboardPaste className="w-3.5 h-3.5" />
                  {t('Pegar mi código', 'Paste my string')}
                </button>
              </div>

              {listMode === 'empty' ? (
                <p className="text-[11px] text-zinc-500">
                  {t(
                    'Empiezas con 0 Pokémon seleccionados. Podrás marcarlos en la Pokédex o pegar tu código cuando quieras.',
                    'Start with 0 Pokémon selected. You can mark them in the Pokédex or paste your string anytime.'
                  )}
                </p>
              ) : (
                <div className="space-y-1">
                  <textarea
                    rows={3}
                    value={initialHundoCode}
                    onChange={(e) => setInitialHundoCode(e.target.value)}
                    placeholder={t(
                      'Pega aquí tu código actual de Pokémon GO (ej: 026,083,//kanto,...&!4*&!variocolor...)',
                      'Paste your current Pokémon GO search string here (e.g. 026,083,//kanto,...&!4*&!shiny...)'
                    )}
                    className="w-full p-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-xs font-mono text-zinc-900 focus:outline-none focus:border-[var(--team-accent)]"
                  />
                  {initialHundoCode.trim() && (
                    <p className="text-[11px] team-text font-bold">
                      {t(
                        `Detectados ${pastedPreviewCount} Pokémon en tu código.`,
                        `Detected ${pastedPreviewCount} Pokémon in your search string.`
                      )}
                    </p>
                  )}
                </div>
              )}
            </div>

            {error && (
              <div className="p-3 rounded-2xl bg-rose-500/15 border border-rose-500/40 text-xs text-rose-500 font-semibold">
                {error}
              </div>
            )}

            <button
              type="submit"
              disabled={busy}
              className="w-full py-3 rounded-2xl team-btn font-extrabold text-sm shadow-lg flex items-center justify-center gap-2 transition active:scale-[0.98] disabled:opacity-60"
            >
              <Shield className="w-4 h-4" />
              {busy
                ? t('Creando cuenta...', 'Creating account...')
                : isEn
                  ? `Create account & enter${username.trim() ? ` as ${username.trim()}` : ''}`
                  : `Crear cuenta y entrar${username.trim() ? ` como ${username.trim()}` : ''}`}
            </button>
          </form>
        )}

        <div className="soft-card rounded-3xl p-4 space-y-3">
          <button
            type="button"
            onClick={() => setShowBackupInput((v) => !v)}
            className="w-full flex items-center justify-between text-xs font-bold text-zinc-700"
          >
            <span className="flex items-center gap-2">
              <Upload className="w-4 h-4 text-emerald-500" />
              {t('Respaldo manual desde archivo (.json)', 'Manual backup from file (.json)')}
            </span>
            <ChevronRight className={`w-4 h-4 transition ${showBackupInput ? 'rotate-90' : ''}`} />
          </button>

          {showBackupInput && (
            <div className="space-y-2.5 pt-1">
              <label className="block w-full text-center py-2 px-3 rounded-2xl border border-dashed border-zinc-300 text-xs text-zinc-700 cursor-pointer">
                {t('Seleccionar archivo .json de respaldo', 'Select backup .json file')}
                <input
                  type="file"
                  accept=".json,application/json"
                  onChange={handleFileUpload}
                  className="hidden"
                />
              </label>
              <textarea
                rows={3}
                value={backupJson}
                onChange={(e) => setBackupJson(e.target.value)}
                placeholder={t(
                  'O pega aquí el JSON exportado de tu otro móvil...',
                  'Or paste the exported JSON from your other phone here...'
                )}
                className="w-full p-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-xs font-mono text-zinc-900 focus:outline-none"
              />
              <button
                type="button"
                onClick={handleRestore}
                className="w-full py-2.5 rounded-2xl bg-emerald-600 text-white text-xs font-extrabold transition"
              >
                {t('Restaurar cuenta y listas', 'Restore account & lists')}
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
