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
  Zap,
} from 'lucide-react';
import type {
  TrainerProfile,
  TrainerTeam,
  SyncRoomConfig,
  AccountBackupPayload,
} from '../types/appTypes';
import { createProfileId, parseAndValidateBackup } from '../services/storageService';
import { decodeRoomInviteCode } from '../sync/syncEngine';
import { generateFriendlyRoomCode, normalizeRoomCode } from '../sync/roomCrypto';
import { parsePogoFilter } from '../engine/pogoFilterEngine';

export type InitialListChoice =
  | { kind: 'empty' }
  | { kind: 'paste'; hundoCode: string; shinyCode?: string }
  | { kind: 'blitzex-preset' };

interface LoginScreenProps {
  savedProfiles: TrainerProfile[];
  onLogin: (
    profile: TrainerProfile,
    roomConfig?: SyncRoomConfig,
    initialList?: InitialListChoice
  ) => void;
  onRestoreBackup: (payload: AccountBackupPayload) => void;
}

const TEAMS: { id: TrainerTeam; name: string; color: string; ring: string }[] = [
  { id: 'mystic', name: 'Sabiduría', color: 'from-blue-500 to-cyan-500', ring: 'ring-blue-400' },
  { id: 'valor', name: 'Valor', color: 'from-red-500 to-orange-500', ring: 'ring-red-400' },
  { id: 'instinct', name: 'Instinto', color: 'from-amber-400 to-yellow-500', ring: 'ring-amber-400' },
];

export const LoginScreen: React.FC<LoginScreenProps> = ({
  savedProfiles,
  onLogin,
  onRestoreBackup,
}) => {
  const [username, setUsername] = useState('');
  const [city, setCity] = useState('');
  const [trainerLevel, setTrainerLevel] = useState('40');
  const [team, setTeam] = useState<TrainerTeam>('mystic');
  const [pin, setPin] = useState('');
  const [roomAction, setRoomAction] = useState<'create' | 'join'>('create');
  const [generatedCode, setGeneratedCode] = useState(() => generateFriendlyRoomCode());
  const [joinCodeInput, setJoinCodeInput] = useState('');
  const [listMode, setListMode] = useState<'empty' | 'paste' | 'blitzex'>('empty');
  const [initialHundoCode, setInitialHundoCode] = useState('');
  const [showBackupInput, setShowBackupInput] = useState(false);
  const [backupJson, setBackupJson] = useState('');
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    document.documentElement.dataset.team = team;
  }, [team]);

  const pastedPreviewCount = useMemo(() => {
    if (listMode !== 'paste' || !initialHundoCode.trim()) return 0;
    return parsePogoFilter(initialHundoCode).config.dexEntries.length;
  }, [listMode, initialHundoCode]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    const trimmed = username.trim();
    if (trimmed.length < 2) {
      setError('Introduce un nombre de entrenador de al menos 2 caracteres.');
      return;
    }

    let chosenRoom: SyncRoomConfig;
    if (roomAction === 'create') {
      chosenRoom = {
        mode: 'instant',
        endpointUrl: '',
        roomCode: normalizeRoomCode(generatedCode) || generateFriendlyRoomCode(),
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
    } else if (listMode === 'blitzex') {
      initialList = { kind: 'blitzex-preset' };
    }

    const parsedLevel = Math.max(1, Math.min(80, parseInt(trainerLevel, 10) || 50));
    const profile: TrainerProfile = {
      id: createProfileId(trimmed),
      username: trimmed,
      city: city.trim() || 'España',
      team,
      trainerLevel: parsedLevel,
      pin: pin.trim() || undefined,
      createdAt: Date.now(),
    };

    onLogin(profile, chosenRoom, initialList);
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
    <div className="min-h-screen bg-[#0b1020] text-slate-100 flex flex-col justify-center px-4 py-8 safe-top safe-bottom">
      <div className="max-w-md w-full mx-auto space-y-5">
        <div className="text-center space-y-2">
          <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-gradient-to-br from-cyan-500 via-blue-600 to-indigo-700 shadow-lg shadow-cyan-500/20">
            <Sparkles className="w-8 h-8 text-white" />
          </div>
          <h1 className="text-2xl font-bold tracking-tight">PoGO Trade Sync</h1>
          <p className="text-sm text-slate-400">
            Cienes (100%), Shinies y Disfraces sincronizados en tiempo real. Sin registros ni páginas externas.
          </p>
        </div>

        {savedProfiles.length > 0 && (
          <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-2">
            <p className="text-xs font-semibold uppercase tracking-wider text-slate-400">
              Entrenadores guardados en este móvil
            </p>
            <div className="space-y-2">
              {savedProfiles.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => onLogin(p)}
                  className="w-full flex items-center justify-between px-3 py-2.5 rounded-xl bg-slate-800/70 hover:bg-slate-800 border border-slate-700/60 transition"
                >
                  <div className="flex items-center gap-3">
                    <UserCheck className="w-4 h-4 text-cyan-400" />
                    <div className="text-left">
                      <div className="font-semibold text-sm">{p.username}</div>
                      <div className="text-xs text-slate-400">{p.city}</div>
                    </div>
                  </div>
                  <ChevronRight className="w-4 h-4 text-slate-400" />
                </button>
              ))}
            </div>
          </div>
        )}

        <form
          onSubmit={handleSubmit}
          className="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 space-y-4 shadow-xl"
        >
          <div className="space-y-1.5">
            <label
              htmlFor="trainer-username"
              className="text-xs font-semibold text-slate-300 uppercase tracking-wider"
            >
              Nombre de entrenador
            </label>
            <input
              id="trainer-username"
              type="text"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              placeholder="Ej: Blitzex o ElSirEscopeta"
              className="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-slate-700 text-sm focus:outline-none focus:border-cyan-400"
              required
            />
          </div>

          <div className="grid grid-cols-3 gap-2">
            <div className="space-y-1.5">
              <label
                htmlFor="trainer-city"
                className="text-xs font-semibold text-slate-300 uppercase tracking-wider"
              >
                Ciudad
              </label>
              <input
                id="trainer-city"
                type="text"
                value={city}
                onChange={(e) => setCity(e.target.value)}
                placeholder="Madrid"
                className="w-full px-3 py-2.5 rounded-xl bg-slate-950 border border-slate-700 text-sm focus:outline-none focus:border-cyan-400"
              />
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="trainer-level"
                className="text-xs font-semibold text-slate-300 uppercase tracking-wider"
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
                className="w-full px-3 py-2.5 rounded-xl bg-slate-950 border border-slate-700 text-sm font-mono focus:outline-none focus:border-cyan-400"
              />
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="trainer-pin"
                className="text-xs font-semibold text-slate-300 uppercase tracking-wider"
              >
                PIN (opc.)
              </label>
              <input
                id="trainer-pin"
                type="password"
                inputMode="numeric"
                maxLength={6}
                value={pin}
                onChange={(e) => setPin(e.target.value)}
                placeholder="4 díg."
                className="w-full px-3 py-2.5 rounded-xl bg-slate-950 border border-slate-700 text-sm focus:outline-none focus:border-cyan-400"
              />
            </div>
          </div>

          <div className="space-y-1.5">
            <span className="text-xs font-semibold text-slate-300 uppercase tracking-wider block">
              Equipo
            </span>
            <div className="grid grid-cols-3 gap-2">
              {TEAMS.map((t) => (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => setTeam(t.id)}
                  className={`py-2 px-2 rounded-xl text-xs font-semibold border transition ${
                    team === t.id
                      ? `bg-gradient-to-r ${t.color} text-white border-transparent ring-2 ${t.ring}`
                      : 'bg-slate-950 border-slate-800 text-slate-400 hover:text-slate-200'
                  }`}
                >
                  {t.name}
                </button>
              ))}
            </div>
          </div>

          {/* Initial List Selection (Never forces someone else's Pokémon!) */}
          <div className="pt-1 border-t border-slate-800 space-y-2.5">
            <span className="text-xs font-semibold text-slate-300 uppercase tracking-wider block">
              Tu lista inicial de Cienes (100%)
            </span>
            <div className="grid grid-cols-3 gap-1.5">
              <button
                type="button"
                onClick={() => setListMode('empty')}
                className={`py-2 px-2 rounded-xl text-[11px] font-bold border flex flex-col items-center gap-1 transition ${
                  listMode === 'empty'
                    ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                <FilePlus2 className="w-3.5 h-3.5" />
                Empezar vacía
              </button>
              <button
                type="button"
                onClick={() => setListMode('paste')}
                className={`py-2 px-2 rounded-xl text-[11px] font-bold border flex flex-col items-center gap-1 transition ${
                  listMode === 'paste'
                    ? 'bg-purple-500/20 border-purple-400 text-purple-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                <ClipboardPaste className="w-3.5 h-3.5" />
                Pegar mi código
              </button>
              <button
                type="button"
                onClick={() => setListMode('blitzex')}
                className={`py-2 px-2 rounded-xl text-[11px] font-bold border flex flex-col items-center gap-1 transition ${
                  listMode === 'blitzex'
                    ? 'bg-amber-500/20 border-amber-400 text-amber-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                <Zap className="w-3.5 h-3.5" />
                Lista Blitzex
              </button>
            </div>

            {listMode === 'empty' && (
              <p className="text-[11px] text-slate-400">
                Empiezas con 0 Pokémon seleccionados (solo filtros base de intercambio). Luego puedes ir tocando los que te falten o pegar tu código cuando quieras.
              </p>
            )}

            {listMode === 'paste' && (
              <div className="space-y-1">
                <textarea
                  rows={3}
                  value={initialHundoCode}
                  onChange={(e) => setInitialHundoCode(e.target.value)}
                  placeholder="Pega aquí tu código actual de Pokémon GO (ej: 026,083,//kanto,...&!4*&!variocolor...)"
                  className="w-full p-2.5 rounded-xl bg-slate-950 border border-purple-500/40 text-xs font-mono focus:outline-none focus:border-purple-400"
                />
                {initialHundoCode.trim() && (
                  <p className="text-[11px] text-purple-300 font-semibold">
                    Detectados {pastedPreviewCount} Pokémon en tu código.
                  </p>
                )}
              </div>
            )}

            {listMode === 'blitzex' && (
              <p className="text-[11px] text-amber-200/90">
                Carga directamente la plantilla guardada con la lista de Cienes de Blitzex.
              </p>
            )}
          </div>

          {/* 100% In-App Instant Room Creation / Joining */}
          <div className="pt-1 border-t border-slate-800 space-y-3">
            <div className="grid grid-cols-2 gap-2">
              <button
                type="button"
                onClick={() => setRoomAction('create')}
                className={`py-2 px-2.5 rounded-xl text-xs font-bold border flex items-center justify-center gap-1.5 transition ${
                  roomAction === 'create'
                    ? 'bg-emerald-500/20 border-emerald-400 text-emerald-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                <PlusCircle className="w-3.5 h-3.5" />
                Crear sala nueva
              </button>
              <button
                type="button"
                onClick={() => setRoomAction('join')}
                className={`py-2 px-2.5 rounded-xl text-xs font-bold border flex items-center justify-center gap-1.5 transition ${
                  roomAction === 'join'
                    ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                <Users className="w-3.5 h-3.5" />
                Unirme a una sala
              </button>
            </div>

            {roomAction === 'create' ? (
              <div className="p-3 rounded-xl bg-slate-950 border border-emerald-500/35 space-y-2">
                <div className="flex items-center justify-between">
                  <label htmlFor="create-room-code" className="text-[11px] text-slate-400">
                    Código de tu sala (puedes escribir uno propio):
                  </label>
                  <button
                    type="button"
                    onClick={() => setGeneratedCode(generateFriendlyRoomCode())}
                    className="text-[11px] text-emerald-300 hover:text-emerald-200 flex items-center gap-1 font-semibold"
                  >
                    <RefreshCw className="w-3 h-3" /> Aleatorio
                  </button>
                </div>
                <input
                  id="create-room-code"
                  type="text"
                  value={generatedCode}
                  onChange={(e) => setGeneratedCode(e.target.value.toUpperCase())}
                  placeholder="Ej: PIKA-7K4M o MADRID-SEVILLA"
                  className="w-full px-3 py-2 rounded-lg bg-slate-900 border border-emerald-500/40 text-center font-mono text-lg font-black tracking-widest text-emerald-300 uppercase focus:outline-none focus:border-emerald-400"
                />
                <p className="text-[11px] text-slate-400 text-center">
                  Pásale este código a tu amigo para sincronizar en tiempo real (cifrado de extremo a extremo).
                </p>
              </div>
            ) : (
              <div className="space-y-1.5">
                <label htmlFor="join-room-code" className="text-[11px] text-slate-300 font-semibold">
                  Escribe el código que te dio tu amigo:
                </label>
                <input
                  id="join-room-code"
                  type="text"
                  value={joinCodeInput}
                  onChange={(e) => setJoinCodeInput(e.target.value.toUpperCase())}
                  placeholder="Ej: PIKA-7K4M"
                  className="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-cyan-500/50 text-center font-mono text-base font-bold tracking-widest uppercase focus:outline-none focus:border-cyan-400"
                />
              </div>
            )}
          </div>

          {error && (
            <div className="p-3 rounded-xl bg-red-500/15 border border-red-500/40 text-xs text-red-200">
              {error}
            </div>
          )}

          <button
            type="submit"
            className="w-full py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white font-bold text-sm shadow-lg shadow-cyan-500/20 flex items-center justify-center gap-2 transition active:scale-[0.98]"
          >
            <Shield className="w-4 h-4" />
            {roomAction === 'create'
              ? `Crear sala y entrar${username.trim() ? ` como ${username.trim()}` : ''}`
              : `Unirme y entrar${username.trim() ? ` como ${username.trim()}` : ''}`}
          </button>
        </form>

        <div className="bg-slate-900/60 border border-slate-800/80 rounded-2xl p-4 space-y-3">
          <button
            type="button"
            onClick={() => setShowBackupInput((v) => !v)}
            className="w-full flex items-center justify-between text-xs font-semibold text-slate-300"
          >
            <span className="flex items-center gap-2">
              <Upload className="w-4 h-4 text-emerald-400" />
              ¿Cambiaste de móvil? Restaurar copia de seguridad
            </span>
            <ChevronRight className={`w-4 h-4 transition ${showBackupInput ? 'rotate-90' : ''}`} />
          </button>

          {showBackupInput && (
            <div className="space-y-2.5 pt-1">
              <label className="block w-full text-center py-2 px-3 rounded-xl border border-dashed border-slate-700 hover:border-emerald-400 text-xs text-slate-300 cursor-pointer">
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
                className="w-full p-2.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono focus:outline-none focus:border-emerald-400"
              />
              <button
                type="button"
                onClick={handleRestore}
                className="w-full py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold transition"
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
