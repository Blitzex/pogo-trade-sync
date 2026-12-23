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
  User,
  Bug,
  Lock,
  MapPin,
  Search,
  Globe,
} from 'lucide-react';
import { VIVILLON_PATTERNS } from '../../data/vivillon';
import { copyTextToClipboard, formatFriendCode } from '../../services/storageService';
import { ES_STRINGS } from '../../i18n/es';
import {
  getRegionalSpawnsForLocation,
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

interface ProfileModalProps {
  open: boolean;
  profile: TrainerProfile;
  privateGeoLocation?: PrivateGeoLocation;
  onSave: (next: TrainerProfile, nextPrivateGeo?: PrivateGeoLocation | null) => void;
  onViewLocalRegionals?: () => void;
  onClose: () => void;
  onToast: (msg: string) => void;
}

const TEAMS: { id: TrainerTeam; label: string; color: string }[] = [
  { id: 'mystic', label: 'Sabiduría', color: 'bg-[#5865F2] text-white' },
  { id: 'valor', label: 'Valor', color: 'bg-[#F23F43] text-white' },
  { id: 'instinct', label: 'Instinto', color: 'bg-[#F0B232] text-[#141310]' },
];

export const ProfileModal: React.FC<ProfileModalProps> = ({
  open,
  profile,
  privateGeoLocation,
  onSave,
  onViewLocalRegionals,
  onClose,
  onToast,
}) => {
  const [city, setCity] = useState(profile.city || '');
  const [level, setLevel] = useState(String(profile.trainerLevel ?? 40));
  const [team, setTeam] = useState<TrainerTeam>(profile.team);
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
    setCity(profile.city || '');
    setLevel(String(profile.trainerLevel ?? 40));
    setTeam(profile.team);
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
  }, [open, profile, privateGeoLocation]);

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
      { id: `fc-${Date.now()}`, code: '', label: `Código ${prev.length + 1}` },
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
    onToast(`Código copiado: ${formatFriendCode(digits)}`);
    setTimeout(() => setCopiedId(null), 1500);
  };

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    const cleanedCodes = friendCodes
      .map((f) => ({ ...f, code: formatFriendCode(f.code), label: f.label?.trim() || undefined }))
      .filter((f) => f.code.length > 0);

    onSave(
      {
        ...profile,
        city: city.trim(),
        trainerLevel: Math.max(1, Math.min(80, parseInt(level, 10) || 40)),
        team,
        vivillonPatternId: vivillonId || undefined,
        vivillonDirectoryOptIn: vivillonDirOptIn,
        friendCodes: cleanedCodes,
      },
      geoLocation ?? null
    );
    onToast('Perfil de entrenador actualizado');
    onClose();
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label="Perfil de entrenador"
    >
      <form
        onSubmit={handleSave}
        className="w-full max-w-md rounded-3xl soft-card overflow-hidden flex flex-col max-h-[90vh]"
      >
        <div className="px-5 py-4 border-b border-zinc-200/80 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="w-10 h-10 rounded-2xl team-btn flex items-center justify-center">
              <User className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-base font-black text-zinc-900">{profile.username}</h2>
              <div className="text-[11px] text-zinc-500 flex items-center gap-1">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-500" />
                Nick único protegido
              </div>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Cerrar perfil"
            className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="p-4 overflow-y-auto space-y-4">
          {/* Team selector */}
          <div className="space-y-1.5">
            <span className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
              Equipo
            </span>
            <div className="grid grid-cols-3 gap-2">
              {TEAMS.map((t) => (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => setTeam(t.id)}
                  className={`py-2 rounded-2xl text-xs font-extrabold border transition ${
                    team === t.id
                      ? `${t.color} border-transparent`
                      : 'bg-zinc-100 border-zinc-200/80 text-zinc-500'
                  }`}
                >
                  {t.label}
                </button>
              ))}
            </div>
          </div>

          {/* City & Level */}
          <div className="grid grid-cols-2 gap-2.5">
            <div className="space-y-1">
              <label htmlFor="prof-city" className="text-[11px] font-extrabold text-zinc-500">
                Ciudad / Zona
              </label>
              <input
                id="prof-city"
                type="text"
                value={city}
                onChange={(e) => setCity(e.target.value)}
                placeholder="Tu ciudad"
                className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-semibold text-zinc-900"
              />
            </div>
            <div className="space-y-1">
              <label htmlFor="prof-level" className="text-[11px] font-extrabold text-zinc-500">
                Nivel (1–80)
              </label>
              <input
                id="prof-level"
                type="number"
                min={1}
                max={80}
                value={level}
                onChange={(e) => setLevel(e.target.value)}
                className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-mono font-bold text-zinc-900"
              />
            </div>
          </div>

          {/* Private Geo Zone for Local Regionals (strictly hidden from all other users) */}
          <div className="p-3 rounded-2xl bg-sky-500/10 border border-sky-500/25 space-y-2">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-1.5 text-[11px] font-black text-sky-500">
                <Lock className="w-3.5 h-3.5 shrink-0" />
                <span>Mi zona exacta para regionales</span>
              </div>
              <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-600 text-[9.5px] font-bold">
                Solo tú la ves
              </span>
            </div>
            <p className="text-[10.5px] text-zinc-600 leading-snug">
              Indica tu ciudad o zona (ej. Ceuta, Madrid, Canarias, Tokio…) para saber exactamente qué Pokémon y formas regionales salen ahí. Nunca se comparte con amigos ni en el buscador.
            </p>

            {geoLocation && (
              <div className="p-2.5 rounded-xl bg-white border border-sky-500/30 flex items-center justify-between gap-2">
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1 truncate">
                    <MapPin className="w-3.5 h-3.5 text-sky-500 shrink-0" />
                    <span className="truncate">{geoLocation.label}</span>
                  </div>
                  <div className="text-[10px] text-zinc-500 mt-0.5">
                    {new Set(getRegionalSpawnsForLocation(geoLocation).map((s) => s.dexId)).size} especies regionales en esta zona
                  </div>
                </div>
                <div className="flex items-center gap-1 shrink-0">
                  {onViewLocalRegionals && (
                    <button
                      type="button"
                      onClick={() => {
                        onSave(
                          {
                            ...profile,
                            city: city.trim(),
                            trainerLevel: Math.max(1, Math.min(80, parseInt(level, 10) || 40)),
                            team,
                            vivillonPatternId: vivillonId || undefined,
                            vivillonDirectoryOptIn: vivillonDirOptIn,
                            friendCodes: friendCodes
                              .map((f) => ({
                                ...f,
                                code: formatFriendCode(f.code),
                                label: f.label?.trim() || undefined,
                              }))
                              .filter((f) => f.code.length > 0),
                          },
                          geoLocation
                        );
                        onViewLocalRegionals();
                      }}
                      className="px-2.5 py-1 rounded-full bg-sky-500/20 text-sky-500 text-[10px] font-extrabold flex items-center gap-1"
                    >
                      <Globe className="w-3 h-3" />
                      Ver aquí
                    </button>
                  )}
                  <button
                    type="button"
                    onClick={() => setGeoLocation(undefined)}
                    aria-label="Quitar zona privada"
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
                    ? `Cambiar ciudad (actual: ${geoLocation.label})...`
                    : 'Buscar ciudad o zona (ej: Ceuta, Madrid, Tokio)...'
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
                        setGeoLocation({
                          label: place.label,
                          lat: place.lat,
                          lon: place.lon,
                          countryCode: place.countryCode,
                          admin1: place.admin1,
                          updatedAt: Date.now(),
                        });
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
                    {geoSearching ? 'Buscando ubicación...' : 'Sin resultados. Prueba con otra ciudad cercana.'}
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
              Región de Vivillon (tu postal)
            </label>
            <select
              id="prof-vivillon"
              value={vivillonId}
              onChange={(e) => setVivillonId(e.target.value)}
              className="w-full px-3 py-2.5 rounded-2xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              <option value="">Sin especificar</option>
              {VIVILLON_PATTERNS.slice(0, 18).map((v) => (
                <option key={v.id} value={v.id}>
                  {v.name} — {v.regionHint}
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
                  {ES_STRINGS.vivillonFinder.optInLabel}
                </div>
                <div className="text-[10.5px] text-zinc-500 leading-snug mt-0.5">
                  {ES_STRINGS.vivillonFinder.optInHint}
                </div>
              </div>
            </label>
          </div>

          {/* Friend Codes (1 by default + Add extra button + QR) */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
                Código de amigo (12 dígitos)
              </span>
              <button
                type="button"
                onClick={addExtraCode}
                className="text-[11px] font-extrabold team-text flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5" />
                Añadir otro código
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
                      placeholder="Etiqueta opcional (ej: Principal, Secundaria)"
                      className="w-full px-2.5 py-1 rounded-xl bg-white text-[11px] font-semibold text-zinc-800"
                    />
                  )}
                  <div className="flex items-center gap-1.5">
                    <input
                      type="text"
                      inputMode="numeric"
                      aria-label={`Código de amigo ${idx + 1}`}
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
                      title="Copiar código"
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
                      title="Mostrar código QR"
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
                        aria-label="Eliminar código"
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
                <img src={qrDataUrl} alt="QR Código de Amigo" className="w-44 h-44" />
                <div className="text-xs font-mono font-black text-zinc-900">
                  {friendCodes[qrCodeIdx]?.code}
                </div>
                <div className="text-[10px] text-zinc-500">
                  Escanea directamente desde «Añadir amigos» en Pokémon GO
                </div>
              </div>
            )}
          </div>

          {/* Account privacy notice (replaces obsolete legacy hex recovery key) */}
          <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/70 flex items-center gap-2.5">
            <ShieldCheck className="w-4 h-4 team-text shrink-0" />
            <div className="text-[11px] text-zinc-600 leading-snug">
              Tu perfil está protegido con tu usuario y contraseña. Puedes cambiar tu contraseña o guardar una copia en la nube desde <strong>Ajustes → Cuenta</strong>.
            </div>
          </div>
        </div>

        <div className="p-4 border-t border-zinc-200/80 flex gap-2">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2.5 rounded-2xl bg-zinc-200 text-zinc-700 text-xs font-bold"
          >
            Cancelar
          </button>
          <button
            type="submit"
            className="flex-1 py-2.5 rounded-2xl team-btn text-xs font-extrabold"
          >
            Guardar perfil
          </button>
        </div>
      </form>
    </div>
  );
};
