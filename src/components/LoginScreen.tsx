import React, { useEffect, useMemo, useState } from 'react';
import {
  Shield,
  Upload,
  Sparkles,
  UserCheck,
  ChevronRight,
  RefreshCw,
  Users,
  PlusCircle,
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
import { decodeRoomInviteCode } from '../sync/syncEngine';
import { generateFriendlyRoomCode, normalizeRoomCode } from '../sync/roomCrypto';
import { parsePogoFilter } from '../engine/pogoFilterEngine';
import { APP_INFO } from '../config/appInfo';
import {
  isSessionLinkedToProfile,
  loadAccountSessionSync,
  loginAccountWithPassword,
  registerAccountWithPassword,
  type AccountSession,
} from '../services/accountAuthService';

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

const TEAMS: { id: TrainerTeam; name: string; activeBg: string }[] = [
  { id: 'mystic', name: 'Sabiduría', activeBg: 'bg-[#5865F2] text-white' },
  { id: 'valor', name: 'Valor', activeBg: 'bg-[#F23F43] text-white' },
  { id: 'instinct', name: 'Instinto', activeBg: 'bg-[#F0B232] text-[#141310]' },
];

export const LoginScreen: React.FC<LoginScreenProps> = ({
  savedProfiles,
  onLogin,
  onRestoreBackup,
}) => {
  const [authTab, setAuthTab] = useState<'register' | 'signin'>('register');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [showPass, setShowPass] = useState(false);
  const [city, setCity] = useState('');
  const [trainerLevel, setTrainerLevel] = useState('40');
  const [team, setTeam] = useState<TrainerTeam>('mystic');
  const [roomAction, setRoomAction] = useState<'create' | 'join'>('create');
  const [roomNameInput, setRoomNameInput] = useState('');
  const [generatedCode, setGeneratedCode] = useState(() => generateFriendlyRoomCode());
  const [maxMembers, setMaxMembers] = useState<number>(0);
  const [joinCodeInput, setJoinCodeInput] = useState('');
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
      setError('Introduce tu nombre de usuario y contraseña.');
      return;
    }

    setBusy(true);
    try {
      const res = await loginAccountWithPassword({
        username: trimmed,
        password,
      });
      if (!res.ok || !res.session) {
        setError(res.error ?? 'Usuario o contraseña incorrectos.');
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
        trainerLevel: 40,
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
      setError('Introduce un nombre de entrenador de al menos 2 caracteres.');
      return;
    }
    if (password.length < 6) {
      setError('Crea una contraseña de al menos 6 caracteres para proteger tu cuenta.');
      return;
    }

    let chosenRoom: SyncRoomConfig;
    if (roomAction === 'create') {
      const code = normalizeRoomCode(generatedCode) || generateFriendlyRoomCode();
      chosenRoom = {
        mode: 'custom',
        endpointUrl: '',
        roomCode: code,
        roomName: roomNameInput.trim() || code,
        maxMembers,
        authSecret: '',
        pollIntervalMs: 8000,
      };
    } else {
      const decoded = decodeRoomInviteCode(joinCodeInput);
      if (!decoded.ok) {
        setError(decoded.error);
        return;
      }
      chosenRoom = decoded.config;
    }

    let initialList: InitialListChoice = { kind: 'empty' };
    if (listMode === 'paste') {
      if (!initialHundoCode.trim()) {
        setError('Pega tu código de Pokémon GO o elige "Empezar vacía".');
        return;
      }
      initialList = { kind: 'paste', hundoCode: initialHundoCode };
    }

    const parsedLevel = Math.max(1, Math.min(80, parseInt(trainerLevel, 10) || 40));
    const profile: TrainerProfile = {
      id: createProfileId(trimmed),
      username: trimmed,
      city: city.trim(),
      team,
      trainerLevel: parsedLevel,
      friendCodes: [],
      createdAt: Date.now(),
    };

    setBusy(true);
    try {
      const reg = await registerAccountWithPassword({
        username: trimmed,
        password,
        profileId: profile.id,
      });
      if (!reg.ok || !reg.session) {
        if (reg.code === 'username_taken') {
          setAuthTab('signin');
          setError('Ese usuario ya existe. Inicia sesión con tu contraseña.');
          return;
        }
        setError(reg.error ?? 'No se pudo registrar tu cuenta.');
        return;
      }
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
        <div className="text-center space-y-2">
          <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl team-btn shadow-lg">
            <Sparkles className="w-8 h-8" />
          </div>
          <h1 className="text-2xl font-black tracking-tight text-zinc-900">{APP_INFO.appName}</h1>
          <p className="text-sm text-zinc-500">
            Cienes, Shinies, PvP, Exhibiciones XXL y tus listas privadas sincronizadas con tu cuenta.
          </p>
        </div>

        {/* Saved local profiles: resume immediately if authenticated, otherwise require password */}
        {savedProfiles.length > 0 && (
          <div className="soft-card rounded-3xl p-4 space-y-2">
            <p className="text-xs font-extrabold uppercase tracking-wider text-zinc-500">
              Cuentas en este dispositivo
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
                            ? `Sesión activa · Nv. ${p.trainerLevel ?? 40}`
                            : 'Toca para iniciar sesión con tu contraseña'}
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
            Crear cuenta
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
            Iniciar sesión
          </button>
        </div>

        {authTab === 'signin' ? (
          <form onSubmit={handleSignInSubmit} className="soft-card rounded-3xl p-5 space-y-4">
            <div className="space-y-1.5">
              <label
                htmlFor="signin-username"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                Usuario
              </label>
              <input
                id="signin-username"
                type="text"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Tu nombre de entrenador"
                className="w-full px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                required
              />
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="signin-password"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                Contraseña
              </label>
              <div className="relative">
                <input
                  id="signin-password"
                  type={showPass ? 'text' : 'password'}
                  autoComplete="current-password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="Tu contraseña privada"
                  className="w-full pl-3.5 pr-10 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowPass((v) => !v)}
                  aria-label="Mostrar u ocultar contraseña"
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 text-zinc-500"
                >
                  {showPass ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
              <p className="text-[11px] text-zinc-500">
                Al entrar se descargan y descifran automáticamente tu perfil y todas tus listas privadas.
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
              {busy ? 'Iniciando sesión...' : 'Entrar con mi cuenta'}
            </button>
          </form>
        ) : (
          <form onSubmit={handleRegisterSubmit} className="soft-card rounded-3xl p-5 space-y-4">
            <div className="space-y-1.5">
              <label
                htmlFor="trainer-username"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                Nombre de entrenador
              </label>
              <input
                id="trainer-username"
                type="text"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Tu nick único en Pokémon GO"
                className="w-full px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                required
              />
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="trainer-password"
                className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
              >
                Contraseña privada
              </label>
              <div className="relative">
                <input
                  id="trainer-password"
                  type={showPass ? 'text' : 'password'}
                  autoComplete="new-password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="Mínimo 6 caracteres"
                  className="w-full pl-3.5 pr-10 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowPass((v) => !v)}
                  aria-label="Mostrar u ocultar contraseña"
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 text-zinc-500"
                >
                  {showPass ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
              <p className="text-[11px] text-zinc-500">
                Protege tu perfil y cifra tu copia privada en la nube para entrar desde cualquier móvil.
              </p>
            </div>

            <div className="grid grid-cols-2 gap-2">
              <div className="space-y-1.5">
                <label
                  htmlFor="trainer-city"
                  className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
                >
                  Ciudad (opcional)
                </label>
                <input
                  id="trainer-city"
                  type="text"
                  value={city}
                  onChange={(e) => setCity(e.target.value)}
                  placeholder="Ciudad"
                  className="w-full px-3 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                />
              </div>

              <div className="space-y-1.5">
                <label
                  htmlFor="trainer-level"
                  className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider"
                >
                  Nivel (1-80)
                </label>
                <input
                  id="trainer-level"
                  type="number"
                  min={1}
                  max={80}
                  value={trainerLevel}
                  onChange={(e) => setTrainerLevel(e.target.value)}
                  className="w-full px-3 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm font-mono text-zinc-900 focus:outline-none focus:border-[var(--team-accent)]"
                />
              </div>
            </div>

            <div className="space-y-1.5">
              <span className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider block">
                Equipo
              </span>
              <div className="grid grid-cols-3 gap-2">
                {TEAMS.map((t) => (
                  <button
                    key={t.id}
                    type="button"
                    onClick={() => setTeam(t.id)}
                    className={`py-2 px-2 rounded-2xl text-xs font-extrabold border transition ${
                      team === t.id
                        ? `${t.activeBg} border-transparent shadow-sm`
                        : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                    }`}
                  >
                    {t.name}
                  </button>
                ))}
              </div>
            </div>

            {/* Initial List Selection */}
            <div className="pt-2 border-t border-zinc-200/80 space-y-2.5">
              <span className="text-xs font-extrabold text-zinc-700 uppercase tracking-wider block">
                Tu lista inicial de Cienes (100%)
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
                  Empezar vacía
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
                  Pegar mi código
                </button>
              </div>

              {listMode === 'empty' ? (
                <p className="text-[11px] text-zinc-500">
                  Empiezas con 0 Pokémon seleccionados. Podrás marcarlos en la Pokédex o pegar tu código cuando quieras.
                </p>
              ) : (
                <div className="space-y-1">
                  <textarea
                    rows={3}
                    value={initialHundoCode}
                    onChange={(e) => setInitialHundoCode(e.target.value)}
                    placeholder="Pega aquí tu código actual de Pokémon GO (ej: 026,083,//kanto,...&!4*&!variocolor...)"
                    className="w-full p-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-xs font-mono text-zinc-900 focus:outline-none focus:border-[var(--team-accent)]"
                  />
                  {initialHundoCode.trim() && (
                    <p className="text-[11px] team-text font-bold">
                      Detectados {pastedPreviewCount} Pokémon en tu código.
                    </p>
                  )}
                </div>
              )}
            </div>

            {/* Room Setup */}
            <div className="pt-2 border-t border-zinc-200/80 space-y-3">
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => setRoomAction('create')}
                  className={`py-2 px-2.5 rounded-2xl text-xs font-bold border flex items-center justify-center gap-1.5 transition ${
                    roomAction === 'create'
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                  }`}
                >
                  <PlusCircle className="w-3.5 h-3.5" />
                  Crear sala nueva
                </button>
                <button
                  type="button"
                  onClick={() => setRoomAction('join')}
                  className={`py-2 px-2.5 rounded-2xl text-xs font-bold border flex items-center justify-center gap-1.5 transition ${
                    roomAction === 'join'
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                  }`}
                >
                  <Users className="w-3.5 h-3.5" />
                  Unirme a una sala
                </button>
              </div>

              {roomAction === 'create' ? (
                <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/80 space-y-2">
                  <input
                    type="text"
                    value={roomNameInput}
                    onChange={(e) => setRoomNameInput(e.target.value)}
                    placeholder="Nombre de la sala (ej: Grupo Intercambios)"
                    className="w-full px-3 py-1.5 rounded-xl bg-white border border-zinc-200/80 text-xs text-zinc-900 placeholder:text-zinc-500 focus:outline-none"
                  />
                  <div className="flex items-center justify-between">
                    <label htmlFor="create-room-code" className="text-[11px] text-zinc-500">
                      Código de sala:
                    </label>
                    <button
                      type="button"
                      onClick={() => setGeneratedCode(generateFriendlyRoomCode())}
                      className="text-[11px] team-text flex items-center gap-1 font-bold"
                    >
                      <RefreshCw className="w-3 h-3" /> Aleatorio
                    </button>
                  </div>
                  <input
                    id="create-room-code"
                    type="text"
                    value={generatedCode}
                    onChange={(e) => setGeneratedCode(e.target.value.toUpperCase())}
                    placeholder="Ej: PIKA-7K4M"
                    className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200/80 text-center font-mono text-base font-black tracking-widest team-text uppercase focus:outline-none"
                  />
                  <div className="flex items-center justify-between gap-2 text-[11px] text-zinc-500">
                    <span>Límite de miembros:</span>
                    <select
                      aria-label="Límite de miembros"
                      value={maxMembers}
                      onChange={(e) => setMaxMembers(Number(e.target.value))}
                      className="px-2 py-1 rounded-lg bg-white border border-zinc-200/80 text-xs font-bold text-zinc-900"
                    >
                      <option value={0}>Sin límite</option>
                      <option value={2}>2 jugadores</option>
                      <option value={4}>4 jugadores</option>
                      <option value={8}>8 jugadores</option>
                      <option value={16}>16 jugadores</option>
                    </select>
                  </div>
                </div>
              ) : (
                <div className="space-y-1.5">
                  <label htmlFor="join-room-code" className="text-[11px] text-zinc-700 font-bold">
                    Escribe el código de la sala:
                  </label>
                  <input
                    id="join-room-code"
                    type="text"
                    value={joinCodeInput}
                    onChange={(e) => setJoinCodeInput(e.target.value.toUpperCase())}
                    placeholder="Ej: PIKA-7K4M"
                    className="w-full px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-center font-mono text-base font-bold tracking-widest uppercase text-zinc-900 focus:outline-none"
                  />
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
                ? 'Creando cuenta...'
                : roomAction === 'create'
                  ? `Crear sala y entrar${username.trim() ? ` como ${username.trim()}` : ''}`
                  : `Unirme y entrar${username.trim() ? ` como ${username.trim()}` : ''}`}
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
              Respaldo manual desde archivo (.json)
            </span>
            <ChevronRight className={`w-4 h-4 transition ${showBackupInput ? 'rotate-90' : ''}`} />
          </button>

          {showBackupInput && (
            <div className="space-y-2.5 pt-1">
              <label className="block w-full text-center py-2 px-3 rounded-2xl border border-dashed border-zinc-300 text-xs text-zinc-700 cursor-pointer">
                Seleccionar archivo .json de respaldo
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
                placeholder="O pega aquí el JSON exportado de tu otro móvil..."
                className="w-full p-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-xs font-mono text-zinc-900 focus:outline-none"
              />
              <button
                type="button"
                onClick={handleRestore}
                className="w-full py-2.5 rounded-2xl bg-emerald-600 text-white text-xs font-extrabold transition"
              >
                Restaurar cuenta y listas
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
