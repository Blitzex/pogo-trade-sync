import React, { useMemo, useState } from 'react';
import {
  Radar,
  MapPin,
  Search,
  Send,
  Trash2,
  ClipboardPaste,
  ExternalLink,
  Clock,
  Sparkles,
  CheckCircle2,
  ClipboardList,
  RefreshCw,
  Bell,
  Shield,
} from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesName,
  getLocalizedSpeciesNameById,
} from '../../data/pokedex';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { DEFAULT_EVENTS_CATALOG } from '../events/eventsCatalog';
import { loadCachedRemoteEventsSync, mergeCatalogEvents } from '../../services/dataCatalogService';
import { translateEventText } from '../../i18n/dynamicTranslator';
import { useI18n } from '../../i18n/useI18n';
import type { CategoryState, PrivateGeoLocation, RadarSettings } from '../../types/appTypes';
import {
  DEFAULT_RADAR_SETTINGS,
  buildGoogleMapsUrl,
  calculateDistanceKm,
  computeEndOfTodayTimestamp,
  evaluateFriendSightings,
  extractActiveWantedMissions,
  formatDistanceLabel,
  formatRemainingSightingTime,
  getWantedStatusForSpecies,
  parseCoordinatesAndSpecies,
  type FriendSighting,
  type SightingKind,
} from './sightingsEngine';

interface RadarSightingsPanelProps {
  myUsername: string;
  myHundo: CategoryState;
  myShiny: CategoryState;
  privateGeoLocation?: PrivateGeoLocation;
  radarSettings?: RadarSettings;
  sightings: FriendSighting[];
  loadingSightings?: boolean;
  onUpdateRadarSettings: (next: RadarSettings) => void;
  onOpenProfile?: () => void;
  onRefreshSightings: () => Promise<void>;
  onReportSighting: (payload: {
    kind: SightingKind;
    dexId: number;
    pokemonName: string;
    lat: number;
    lng: number;
    taskText?: string;
    stopName?: string;
    note?: string;
    expiresAt: number;
  }) => Promise<boolean>;
  onDeleteSighting: (sightingId: string) => Promise<void>;
  onToast: (msg: string) => void;
}

const RADIUS_OPTIONS = [1, 3, 5, 10, 25, 50];

export const RadarSightingsPanel: React.FC<RadarSightingsPanelProps> = ({
  myUsername,
  myHundo,
  myShiny,
  privateGeoLocation,
  radarSettings,
  sightings,
  loadingSightings = false,
  onUpdateRadarSettings,
  onOpenProfile,
  onRefreshSightings,
  onReportSighting,
  onDeleteSighting,
  onToast,
}) => {
  const { lang, t } = useI18n();
  const baseCfg: RadarSettings = { ...DEFAULT_RADAR_SETTINGS, ...(radarSettings ?? {}) };
  const resolvedLat =
    privateGeoLocation && Number.isFinite(privateGeoLocation.lat)
      ? privateGeoLocation.lat
      : baseCfg.homeLat;
  const resolvedLng =
    privateGeoLocation && Number.isFinite(privateGeoLocation.lon)
      ? privateGeoLocation.lon
      : baseCfg.homeLng;
  const cfg: RadarSettings = {
    ...baseCfg,
    homeLat: resolvedLat,
    homeLng: resolvedLng,
    homeLabel: privateGeoLocation?.label ?? baseCfg.homeLabel,
  };

  const [activeFeedTab, setActiveFeedTab] = useState<'matched' | 'all' | 'missions'>('matched');
  const [composerKind, setComposerKind] = useState<SightingKind | null>(null);
  const [speciesQuery, setSpeciesQuery] = useState('');
  const [selectedDexId, setSelectedDexId] = useState<number>(0);
  const [reportLat, setReportLat] = useState<string>('');
  const [reportLng, setReportLng] = useState<string>('');
  const [taskText, setTaskText] = useState('');
  const [stopName, setStopName] = useState('');
  const [note, setNote] = useState('');
  const [submitting, setSubmitting] = useState(false);

  // Quick coordinate paste checker (WhatsApp / Telegram / Discord)
  const [pasteInput, setPasteInput] = useState('');
  const [pasteManualDexId, setPasteManualDexId] = useState<number>(0);

  const hasHomeLocation =
    typeof cfg.homeLat === 'number' &&
    typeof cfg.homeLng === 'number' &&
    Number.isFinite(cfg.homeLat) &&
    Number.isFinite(cfg.homeLng);

  const nowMs = Date.now();

  const { matched, allActive } = useMemo(
    () =>
      evaluateFriendSightings({
        sightings,
        myHundo,
        myShiny,
        radarSettings: cfg,
        myNormalizedUsername: myUsername,
        nowMs,
      }),
    [sightings, myHundo, myShiny, cfg, myUsername, nowMs]
  );

  const activeMissions = useMemo(() => {
    const remoteEvents = loadCachedRemoteEventsSync();
    const merged = mergeCatalogEvents(DEFAULT_EVENTS_CATALOG, remoteEvents);
    return extractActiveWantedMissions({
      events: merged,
      myHundo,
      myShiny,
      includeShinyWanted: cfg.includeShinyWanted,
      nowMs,
    });
  }, [myHundo, myShiny, cfg.includeShinyWanted, nowMs]);

  const searchMatches = useMemo(() => {
    const q = normalizeToken(speciesQuery);
    if (!q) return [];
    return POKEDEX.filter(
      (p) =>
        normalizeToken(p.name).includes(q) ||
        String(p.id) === q ||
        formatDexNumber(p.id).includes(q)
    ).slice(0, 6);
  }, [speciesQuery]);

  const parsedPaste = useMemo(() => parseCoordinatesAndSpecies(pasteInput), [pasteInput]);
  const pasteEffectiveDexId = parsedPaste.dexId ?? (pasteManualDexId || null);
  const pasteSpecies = pasteEffectiveDexId ? POKEDEX_BY_ID.get(pasteEffectiveDexId) : null;
  const pasteWanted = pasteEffectiveDexId
    ? getWantedStatusForSpecies(pasteEffectiveDexId, myHundo, myShiny)
    : null;
  const pasteDistanceKm =
    hasHomeLocation && parsedPaste.lat != null && parsedPaste.lng != null
      ? calculateDistanceKm(cfg.homeLat!, cfg.homeLng!, parsedPaste.lat, parsedPaste.lng)
      : null;

  const handlePasteReportCoords = async () => {
    try {
      if (navigator.clipboard?.readText) {
        const clip = await navigator.clipboard.readText();
        const parsed = parseCoordinatesAndSpecies(clip);
        if (parsed.lat != null && parsed.lng != null) {
          setReportLat(String(parsed.lat));
          setReportLng(String(parsed.lng));
          if (parsed.dexId && !selectedDexId) {
            setSelectedDexId(parsed.dexId);
            setSpeciesQuery(parsed.pokemonName ?? '');
          }
          onToast(t('Coordenadas pegadas', 'Coordinates pasted'));
          return;
        }
      }
      onToast(
        t(
          'No se detectaron coordenadas en el portapapeles. Pega latitud y longitud manualmente.',
          'No coordinates found in clipboard. Enter latitude and longitude manually.'
        )
      );
    } catch {
      onToast(t('Pega las coordenadas manualmente en los campos.', 'Paste coordinates manually into the fields.'));
    }
  };

  const openComposer = (kind: SightingKind, prefill?: { dexId?: number; lat?: number; lng?: number }) => {
    setComposerKind(kind);
    if (prefill?.dexId) {
      const sp = POKEDEX_BY_ID.get(prefill.dexId);
      setSelectedDexId(prefill.dexId);
      setSpeciesQuery(sp?.name ?? '');
    }
    if (prefill?.lat != null && prefill?.lng != null) {
      setReportLat(String(prefill.lat));
      setReportLng(String(prefill.lng));
    } else if (hasHomeLocation && !reportLat && !reportLng) {
      setReportLat(String(cfg.homeLat));
      setReportLng(String(cfg.homeLng));
    }
  };

  const handleSubmitSighting = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!composerKind) return;
    const sp = POKEDEX_BY_ID.get(selectedDexId);
    if (!sp) {
      onToast(t('Selecciona primero el Pokémon', 'Select a Pokémon first'));
      return;
    }
    const lat = Number(reportLat.replace(',', '.'));
    const lng = Number(reportLng.replace(',', '.'));
    if (!Number.isFinite(lat) || !Number.isFinite(lng) || Math.abs(lat) > 90 || Math.abs(lng) > 180) {
      onToast(t('Introduce o pega coordenadas válidas del avistamiento', 'Enter or paste valid sighting coordinates'));
      return;
    }

    setSubmitting(true);
    try {
      const expiresAt =
        composerKind === 'mission'
          ? computeEndOfTodayTimestamp(Date.now())
          : Date.now() + 30 * 60_000;
      const ok = await onReportSighting({
        kind: composerKind,
        dexId: sp.id,
        pokemonName: sp.name,
        lat,
        lng,
        taskText: composerKind === 'mission' ? taskText.trim() : '',
        stopName: composerKind === 'mission' ? stopName.trim() : '',
        note: note.trim(),
        expiresAt,
      });
      if (ok) {
        setComposerKind(null);
        setSpeciesQuery('');
        setSelectedDexId(0);
        setTaskText('');
        setStopName('');
        setNote('');
      }
    } finally {
      setSubmitting(false);
    }
  };

  const handlePasteFromClipboard = async () => {
    try {
      if (navigator.clipboard?.readText) {
        const clip = await navigator.clipboard.readText();
        if (clip.trim()) {
          setPasteInput(clip.trim());
          return;
        }
      }
      onToast(t('Pega el mensaje o coordenadas en el cuadro de texto', 'Paste the message or coordinates into the box'));
    } catch {
      onToast(t('Pega manualmente el texto en el cuadro', 'Paste the text manually into the box'));
    }
  };

  const displayedList = activeFeedTab === 'matched' ? matched : allActive;

  return (
    <div className="space-y-3.5">
      {/* Header + Local Privacy Zone & Radius Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-10 h-10 rounded-2xl bg-emerald-500/18 text-emerald-400 flex items-center justify-center shrink-0">
              <Radar className="w-5 h-5" />
            </div>
            <div className="min-w-0">
              <div className="text-sm font-black text-zinc-900">
                {t('Radar de Avistamientos', 'Sightings Radar')}
              </div>
              <div className="text-[11px] text-zinc-500 leading-snug">
                {t(
                  'Solo te avisa de Pokémon que te faltan y están dentro de tu radio',
                  'Only alerts you for Pokémon you still need within your distance radius'
                )}
              </div>
            </div>
          </div>
          <button
            type="button"
            onClick={() => void onRefreshSightings()}
            disabled={loadingSightings}
            aria-label={t('Actualizar avisos', 'Refresh sightings')}
            className="p-2 rounded-full bg-zinc-100 text-zinc-600 shrink-0"
          >
            <RefreshCw className={`w-4 h-4 ${loadingSightings ? 'animate-spin' : ''}`} />
          </button>
        </div>

        {/* Local Reference Coordinates from Profile's Private Location (strictly local, never uploaded) */}
        <div className="rounded-2xl bg-zinc-100/80 border border-zinc-200/80 p-3 space-y-2.5">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-1.5 text-xs font-extrabold text-zinc-900 min-w-0">
              <MapPin className="w-3.5 h-3.5 team-text shrink-0" />
              <span className="truncate">
                {privateGeoLocation?.label
                  ? `${t('Tu zona privada:', 'Your private zone:')} ${privateGeoLocation.label}`
                  : hasHomeLocation
                    ? `${t('Tu zona:', 'Your zone:')} ${cfg.homeLat!.toFixed(4)}, ${cfg.homeLng!.toFixed(4)}`
                    : t('Sin zona privada configurada', 'No private zone configured')}
              </span>
            </div>
            {onOpenProfile && (
              <button
                type="button"
                onClick={onOpenProfile}
                className={`px-2.5 py-1 rounded-full text-[10.5px] font-extrabold shrink-0 ${
                  hasHomeLocation ? 'bg-zinc-200/80 text-zinc-700' : 'team-btn'
                }`}
              >
                {hasHomeLocation
                  ? t('Cambiar en Perfil', 'Change in Profile')
                  : t('Configurar en Perfil', 'Set in Profile')}
              </button>
            )}
          </div>

          {/* Radius selector */}
          <div className="space-y-1.5">
            <div className="flex items-center justify-between text-[10.5px] font-bold text-zinc-500">
              <span>{t('Radio máximo de aviso', 'Max alert radius')}</span>
              <span className="font-mono text-zinc-900">{cfg.radiusKm} km</span>
            </div>
            <div className="grid grid-cols-6 gap-1">
              {RADIUS_OPTIONS.map((km) => (
                <button
                  key={km}
                  type="button"
                  onClick={() => onUpdateRadarSettings({ ...cfg, radiusKm: km })}
                  className={`py-1 rounded-xl text-[10.5px] font-mono font-extrabold border transition ${
                    cfg.radiusKm === km
                      ? 'team-pill-active'
                      : 'bg-white/70 text-zinc-600 border-zinc-200/70'
                  }`}
                >
                  {km}k
                </button>
              ))}
            </div>
          </div>

          {/* Toggles */}
          <div className="flex flex-wrap items-center gap-3 pt-0.5 text-[11px] font-bold text-zinc-700">
            <label className="inline-flex items-center gap-1.5 cursor-pointer">
              <input
                type="checkbox"
                checked={cfg.includeShinyWanted}
                onChange={(e) =>
                  onUpdateRadarSettings({ ...cfg, includeShinyWanted: e.target.checked })
                }
                className="rounded accent-[var(--team-accent)]"
              />
              {t('Incluir faltantes Shiny', 'Include missing Shinies')}
            </label>
            <label className="inline-flex items-center gap-1.5 cursor-pointer">
              <input
                type="checkbox"
                checked={cfg.notifyMatches}
                onChange={(e) =>
                  onUpdateRadarSettings({ ...cfg, notifyMatches: e.target.checked })
                }
                className="rounded accent-[var(--team-accent)]"
              />
              <Bell className="w-3 h-3 team-text" />
              {t('Notificar coincidencias', 'Notify matches')}
            </label>
          </div>

          <div className="flex items-center gap-1.5 text-[10px] text-zinc-500">
            <Shield className="w-3 h-3 text-emerald-500 shrink-0" />
            <span>
              {t(
                'Tu ubicación y radio se calculan solo en tu móvil; nunca se envían al servidor.',
                'Your location and radius are evaluated locally on your device only.'
              )}
            </span>
          </div>
        </div>

        {/* 2 Quick Report Buttons for Friends */}
        <div className="grid grid-cols-2 gap-2">
          <button
            type="button"
            onClick={() => openComposer('hundo')}
            data-testid="radar-report-hundo-btn"
            className="py-2.5 px-3 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
          >
            <Sparkles className="w-3.5 h-3.5 shrink-0" />
            <span>{t('Avisar 100% aquí', 'Report 100% here')}</span>
          </button>
          <button
            type="button"
            onClick={() => openComposer('mission')}
            data-testid="radar-report-mission-btn"
            className="py-2.5 px-3 rounded-2xl bg-indigo-500/18 border border-indigo-500/35 text-indigo-400 text-xs font-extrabold flex items-center justify-center gap-1.5"
          >
            <ClipboardList className="w-3.5 h-3.5 shrink-0" />
            <span>{t('Avisar misión aquí', 'Report quest here')}</span>
          </button>
        </div>
      </div>

      {/* Report Composer Form */}
      {composerKind && (
        <form
          onSubmit={(e) => void handleSubmitSighting(e)}
          className="soft-card rounded-3xl p-4 space-y-3 border border-[var(--team-accent)]/40"
        >
          <div className="flex items-center justify-between gap-2">
            <div className="text-xs font-black text-zinc-900">
              {composerKind === 'hundo'
                ? t('Avisar 100% salvaje a tus amigos (~30 min)', 'Report wild 100% to friends (~30 min)')
                : t('Avisar misión de Poképarada (hasta las 00:00)', 'Report PokéStop quest (until midnight)')}
            </div>
            <button
              type="button"
              onClick={() => setComposerKind(null)}
              className="text-[11px] font-bold text-zinc-500"
            >
              {t('Cancelar', 'Cancel')}
            </button>
          </div>

          <div className="relative">
            <Search className="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={speciesQuery}
              onChange={(e) => setSpeciesQuery(e.target.value)}
              placeholder={t('Buscar Pokémon (ej: Gible, Pikachu...)', 'Search Pokémon (e.g. Gible, Pikachu...)')}
              className="w-full pl-9 pr-3 py-2 rounded-2xl bg-zinc-100 text-xs text-zinc-900"
            />
          </div>

          {searchMatches.length > 0 && selectedDexId !== searchMatches[0]?.id && (
            <div className="flex flex-wrap gap-1.5">
              {searchMatches.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => {
                    setSelectedDexId(p.id);
                    setSpeciesQuery(p.name);
                  }}
                  className="px-2.5 py-1 rounded-full bg-zinc-100 text-xs font-bold text-zinc-800"
                >
                  #{formatDexNumber(p.id)} {p.name}
                </button>
              ))}
            </div>
          )}

          {selectedDexId > 0 && POKEDEX_BY_ID.get(selectedDexId) && (
            <div className="flex items-center gap-2 p-2 rounded-2xl bg-zinc-100/80">
              <CreatureAvatar
                dexId={selectedDexId}
                name={POKEDEX_BY_ID.get(selectedDexId)!.name}
                size="sm"
              />
              <div className="text-xs font-extrabold text-zinc-900">
                #{formatDexNumber(selectedDexId)} {POKEDEX_BY_ID.get(selectedDexId)!.name}
              </div>
            </div>
          )}

          <div className="space-y-1.5">
            <div className="flex items-center justify-between gap-2">
              <span className="text-[10.5px] font-bold text-zinc-500">
                {t('Coordenadas del avistamiento', 'Sighting coordinates')}
              </span>
              <button
                type="button"
                onClick={() => void handlePasteReportCoords()}
                className="text-[10.5px] font-extrabold team-text inline-flex items-center gap-1 shrink-0"
              >
                <ClipboardPaste className="w-3 h-3" />
                {t('Pegar coordenadas', 'Paste coordinates')}
              </button>
            </div>
            <div className="grid grid-cols-2 gap-2">
              <input
                type="text"
                value={reportLat}
                onChange={(e) => setReportLat(e.target.value)}
                placeholder={t('Latitud (ej. 40.4168)', 'Latitude (e.g. 40.4168)')}
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs font-mono text-zinc-900"
              />
              <input
                type="text"
                value={reportLng}
                onChange={(e) => setReportLng(e.target.value)}
                placeholder={t('Longitud (ej. -3.7038)', 'Longitude (e.g. -3.7038)')}
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs font-mono text-zinc-900"
              />
            </div>
          </div>

          {composerKind === 'mission' && (
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
              <input
                type="text"
                value={taskText}
                onChange={(e) => setTaskText(e.target.value)}
                placeholder={t('Tarea (ej: Haz 3 excelentes)', 'Task (e.g. Make 3 Excellent Throws)')}
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
              />
              <input
                type="text"
                value={stopName}
                onChange={(e) => setStopName(e.target.value)}
                placeholder={t('Nombre de la Poképarada (opcional)', 'PokéStop name (optional)')}
                className="px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
              />
            </div>
          )}

          <input
            type="text"
            value={note}
            onChange={(e) => setNote(e.target.value)}
            placeholder={t('Nota opcional (ej: junto a la plaza, sin RA...)', 'Optional note (e.g. near square, no AR...)')}
            className="w-full px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
          />

          <button
            type="submit"
            disabled={submitting}
            className="w-full py-2.5 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
          >
            <Send className="w-3.5 h-3.5" />
            {submitting
              ? t('Publicando aviso...', 'Publishing sighting...')
              : t('Enviar aviso a mis amigos', 'Send alert to my friends')}
          </button>
        </form>
      )}

      {/* Quick Coordinate / Message Checker (WhatsApp / Telegram / Discord) */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="flex items-center justify-between gap-2">
          <div className="text-xs font-black text-zinc-900 flex items-center gap-1.5">
            <ClipboardPaste className="w-4 h-4 team-text shrink-0" />
            {t('Comprobar coordenadas (WhatsApp / Telegram)', 'Check coordinates (WhatsApp / Telegram)')}
          </div>
          <button
            type="button"
            onClick={() => void handlePasteFromClipboard()}
            className="px-2.5 py-1 rounded-full bg-zinc-100 text-[10.5px] font-bold text-zinc-700 shrink-0"
          >
            {t('Pegar', 'Paste')}
          </button>
        </div>

        <input
          type="text"
          value={pasteInput}
          onChange={(e) => setPasteInput(e.target.value)}
          placeholder={t(
            'Pega coordenadas o mensaje (ej: Gible 100% 40.4168, -3.7038)',
            'Paste coordinates or message (e.g. Gible 100% 40.4168, -3.7038)'
          )}
          className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400"
        />

        {(parsedPaste.lat != null || parsedPaste.dexId != null) && (
          <div className="rounded-2xl bg-zinc-100/80 border border-zinc-200/80 p-3 space-y-2">
            <div className="flex items-center justify-between gap-2 flex-wrap">
              <div className="flex items-center gap-2 min-w-0">
                {pasteSpecies && (
                  <CreatureAvatar dexId={pasteSpecies.id} name={pasteSpecies.name} size="sm" />
                )}
                <div className="min-w-0">
                  <div className="text-xs font-black text-zinc-900 truncate">
                    {pasteSpecies
                      ? `#${formatDexNumber(pasteSpecies.id)} ${getLocalizedSpeciesName(pasteSpecies, lang)}`
                      : t('Coordenadas detectadas', 'Coordinates detected')}
                  </div>
                  {parsedPaste.lat != null && parsedPaste.lng != null && (
                    <div className="text-[10.5px] font-mono text-zinc-500">
                      {parsedPaste.lat.toFixed(5)}, {parsedPaste.lng.toFixed(5)}
                      {pasteDistanceKm != null
                        ? ` · ${formatDistanceLabel(pasteDistanceKm, lang)}`
                        : ''}
                    </div>
                  )}
                </div>
              </div>

              {pasteWanted && (
                <div className="flex items-center gap-1 flex-wrap">
                  {pasteWanted.wantedHundo ? (
                    <span className="px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-400 border border-emerald-500/35 text-[10px] font-extrabold">
                      {t('¡Te falta 100%!', 'Need 100%!')}
                    </span>
                  ) : (
                    <span className="px-2 py-0.5 rounded-full bg-zinc-200/80 text-zinc-600 text-[10px] font-bold">
                      {t('Ya tienes 100%', 'Have 100%')}
                    </span>
                  )}
                  {pasteWanted.wantedShiny && (
                    <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 border border-amber-500/35 text-[10px] font-extrabold">
                      {t('Falta Shiny', 'Need Shiny')}
                    </span>
                  )}
                </div>
              )}
            </div>

            {!parsedPaste.dexId && (
              <div className="flex items-center gap-2">
                <select
                  value={pasteManualDexId}
                  onChange={(e) => setPasteManualDexId(Number(e.target.value))}
                  className="flex-1 px-2.5 py-1.5 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
                >
                  <option value={0}>
                    {t('Elegir Pokémon para comprobar tu lista...', 'Pick Pokémon to check your lists...')}
                  </option>
                  {POKEDEX.map((p) => (
                    <option key={p.id} value={p.id}>
                      #{formatDexNumber(p.id)} {getLocalizedSpeciesName(p, lang)}
                    </option>
                  ))}
                </select>
              </div>
            )}

            <div className="flex items-center gap-2 flex-wrap">
              {parsedPaste.lat != null && parsedPaste.lng != null && (
                <a
                  href={buildGoogleMapsUrl(parsedPaste.lat, parsedPaste.lng)}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex-1 py-1.5 px-3 rounded-xl team-btn text-[11px] font-extrabold inline-flex items-center justify-center gap-1.5"
                >
                  <ExternalLink className="w-3.5 h-3.5" />
                  {t('Abrir en Google Maps', 'Open in Google Maps')}
                </a>
              )}
              {parsedPaste.lat != null && parsedPaste.lng != null && (
                <button
                  type="button"
                  onClick={() =>
                    openComposer(parsedPaste.suggestedKind, {
                      dexId: pasteEffectiveDexId ?? undefined,
                      lat: parsedPaste.lat!,
                      lng: parsedPaste.lng!,
                    })
                  }
                  className="py-1.5 px-3 rounded-xl bg-zinc-200/80 text-zinc-800 text-[11px] font-extrabold inline-flex items-center gap-1"
                >
                  <Send className="w-3 h-3" />
                  {t('Avisar a amigos', 'Share with friends')}
                </button>
              )}
            </div>
          </div>
        )}
      </div>

      {/* Feed Tabs: Para ti (filtered) | Todos amigos | Misiones hoy */}
      <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
        <button
          type="button"
          onClick={() => setActiveFeedTab('matched')}
          className={`py-1.5 px-2 rounded-full text-[11px] font-extrabold transition truncate ${
            activeFeedTab === 'matched' ? 'segmented-active shadow-xs' : 'text-zinc-500'
          }`}
        >
          {t(`Para ti (${matched.length})`, `For you (${matched.length})`)}
        </button>
        <button
          type="button"
          onClick={() => setActiveFeedTab('all')}
          className={`py-1.5 px-2 rounded-full text-[11px] font-extrabold transition truncate ${
            activeFeedTab === 'all' ? 'segmented-active shadow-xs' : 'text-zinc-500'
          }`}
        >
          {t(`Amigos (${allActive.length})`, `Friends (${allActive.length})`)}
        </button>
        <button
          type="button"
          onClick={() => setActiveFeedTab('missions')}
          className={`py-1.5 px-2 rounded-full text-[11px] font-extrabold transition truncate ${
            activeFeedTab === 'missions' ? 'segmented-active shadow-xs' : 'text-zinc-500'
          }`}
        >
          {t(`Misiones (${activeMissions.length})`, `Quests (${activeMissions.length})`)}
        </button>
      </div>

      {/* Sightings List */}
      {activeFeedTab !== 'missions' ? (
        displayedList.length === 0 ? (
          <div className="soft-card rounded-3xl p-5 text-center space-y-1.5">
            <CheckCircle2 className="w-6 h-6 text-zinc-400 mx-auto" />
            <div className="text-xs font-extrabold text-zinc-700">
              {activeFeedTab === 'matched'
                ? t(
                    'Sin avistamientos activos que te falten en tu radio',
                    'No active missing sightings within your radius'
                  )
                : t('Ningún amigo ha publicado avistamientos activos', 'No active sightings from friends right now')}
            </div>
            <div className="text-[11px] text-zinc-500">
              {t(
                'Cuando un amigo avise de un 100% o una misión que te falte cerca de ti, aparecerá aquí con notificación y distancia.',
                'When a friend reports a 100% or quest you need nearby, it will appear here with distance and alert.'
              )}
            </div>
          </div>
        ) : (
          <div className="space-y-2.5">
            {displayedList.map((item) => {
              const s = item.sighting;
              const isMission = s.kind === 'mission';
              return (
                <div
                  key={s.id}
                  className={`soft-card rounded-3xl p-3.5 space-y-2.5 ${
                    item.matchesUserCriteria ? 'border-emerald-500/40' : ''
                  }`}
                >
                  <div className="flex items-start justify-between gap-2">
                    <div className="flex items-center gap-2.5 min-w-0">
                      <CreatureAvatar
                        dexId={s.dexId}
                        name={getLocalizedSpeciesNameById(s.dexId, lang, s.pokemonName)}
                        size="sm"
                      />
                      <div className="min-w-0">
                        <div className="flex items-center gap-1.5 flex-wrap">
                          <span className="text-sm font-black text-zinc-900 truncate">
                            {getLocalizedSpeciesNameById(s.dexId, lang, s.pokemonName)}
                          </span>
                          <span
                            className={`px-2 py-0.5 rounded-full text-[9.5px] font-extrabold border ${
                              isMission
                                ? 'bg-indigo-500/18 text-indigo-400 border-indigo-500/35'
                                : 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40'
                            }`}
                          >
                            {isMission ? t('Misión Poképarada', 'PokéStop Quest') : '100% IV'}
                          </span>
                          {item.wantedHundo && (
                            <span className="px-1.5 py-0.5 rounded-full bg-amber-500/20 text-amber-400 text-[9.5px] font-extrabold">
                              {t('Te falta 100%', 'Need 100%')}
                            </span>
                          )}
                        </div>
                        <div className="text-[11px] text-zinc-500 flex items-center gap-1.5 flex-wrap mt-0.5">
                          <span>@{s.reporterUsername}</span>
                          <span>·</span>
                          <span className="font-mono font-bold text-zinc-700">
                            {formatDistanceLabel(item.distanceKm, lang)}
                          </span>
                          <span>·</span>
                          <span className="inline-flex items-center gap-0.5">
                            <Clock className="w-3 h-3" />
                            {formatRemainingSightingTime(s.expiresAt, s.kind, nowMs, lang)}
                          </span>
                        </div>
                      </div>
                    </div>

                    {item.isOwnReport && (
                      <button
                        type="button"
                        onClick={() => void onDeleteSighting(s.id)}
                        aria-label={t('Borrar aviso', 'Delete sighting')}
                        className="p-1.5 rounded-full bg-rose-500/15 text-rose-400 shrink-0"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>

                  {(s.taskText || s.stopName || s.note) && (
                    <div className="rounded-2xl bg-zinc-100/80 px-3 py-2 text-[11px] text-zinc-700 space-y-0.5">
                      {s.taskText && (
                        <div>
                          <strong className="text-zinc-900">{t('Tarea:', 'Task:')}</strong> {s.taskText}
                        </div>
                      )}
                      {s.stopName && (
                        <div>
                          <strong className="text-zinc-900">{t('Parada:', 'PokéStop:')}</strong> {s.stopName}
                        </div>
                      )}
                      {s.note && <div className="text-zinc-500">{s.note}</div>}
                    </div>
                  )}

                  <a
                    href={buildGoogleMapsUrl(s.lat, s.lng)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="w-full py-2 px-3 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
                  >
                    <ExternalLink className="w-3.5 h-3.5" />
                    {t('Abrir en Google Maps', 'Open in Google Maps')}
                  </a>
                </div>
              );
            })}
          </div>
        )
      ) : activeMissions.length === 0 ? (
        <div className="soft-card rounded-3xl p-5 text-center space-y-1.5">
          <ClipboardList className="w-6 h-6 text-zinc-400 mx-auto" />
          <div className="text-xs font-extrabold text-zinc-700">
            {t(
              'No hay misiones de eventos activos que te falten ahora mismo',
              'No active event quests match your missing lists right now'
            )}
          </div>
          <div className="text-[11px] text-zinc-500">
            {t(
              'Se actualiza automáticamente con las misiones de campo de cada evento activo.',
              'Auto-updates from the field research tasks of every active event.'
            )}
          </div>
        </div>
      ) : (
        <div className="space-y-2.5">
          {activeMissions.map((m, idx) => (
            <div key={`${m.eventId}-${idx}`} className="soft-card rounded-3xl p-3.5 space-y-2">
              <div className="flex items-start justify-between gap-2">
                <div className="text-xs font-black text-zinc-900 leading-snug">
                  {translateEventText(m.task, lang)}
                </div>
                <span className="px-2 py-0.5 rounded-full bg-zinc-100 text-[9.5px] font-bold text-zinc-500 shrink-0">
                  {translateEventText(m.eventName, lang)}
                </span>
              </div>
              <div className="flex flex-wrap gap-2">
                {m.rewards.map((r) => (
                  <div
                    key={`${r.dexId}-${r.displayName}`}
                    className="flex items-center gap-1.5 px-2.5 py-1 rounded-2xl bg-zinc-100/80 border border-zinc-200/80"
                  >
                    <CreatureAvatar dexId={r.dexId} name={r.displayName} size="sm" />
                    <div className="text-[11px]">
                      <div className="font-extrabold text-zinc-900 leading-tight">
                        {translateEventText(r.displayName, lang)}
                      </div>
                      <div className="text-[9.5px] font-mono text-zinc-500">
                        {r.wantedHundo ? '100% ' : ''}
                        {r.wantedShiny ? '★Shiny ' : ''}
                        {r.maxCp100 ? `· PC ${r.maxCp100}` : ''}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
