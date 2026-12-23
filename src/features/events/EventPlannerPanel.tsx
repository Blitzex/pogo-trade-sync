import React, { useEffect, useMemo, useState } from 'react';
import {
  Calendar,
  Sparkles,
  Download,
  Copy,
  Plus,
  Trash2,
  Wand2,
  Ticket,
  Clock,
  RefreshCw,
  History,
  BookmarkCheck,
  X,
  ChevronDown,
  ChevronUp,
  ChevronLeft,
  ChevronRight,
  ClipboardList,
  Gift,
} from 'lucide-react';
import { POKEDEX_BY_ID, formatDexNumber, getPokemonSpriteUrl } from '../../data/pokedex';
import { UNOWN_ALPHABET, getFormAssetUrl } from '../../data/pokemonForms';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { ES_STRINGS } from '../../i18n/es';
import { copyTextToClipboard } from '../../services/storageService';
import {
  loadCachedRemoteEventsSync,
  mergeCatalogEvents,
  refreshDataCatalog,
  subscribeDataCatalogUpdates,
} from '../../services/dataCatalogService';
import { getTeamTheme } from '../../theme/teamTheme';
import type {
  CategoryState,
  CustomEventPlan,
  EventInterestLevel,
  EventTargetMark,
  PlayedEventRecord,
  TrainerProfile,
} from '../../types/appTypes';
import { DEFAULT_EVENTS_CATALOG, type EventTemplate } from './eventsCatalog';
import {
  autoMatchEventWithLists,
  buildEventSearchString,
  countEventMissionTasks,
  getEventLiveStatus,
  getUnownMarkKey,
  groupEventsForPlanner,
  groupSectionMissions,
  isEventCurrentlyLive,
  summarizeEventMarks,
  type EventMarkTag,
} from './eventPlannerEngine';
import { downloadEventCardPng } from './EventCardExporter';

interface EventPlannerPanelProps {
  profile: TrainerProfile;
  myHundo: CategoryState;
  myShiny: CategoryState;
  eventPlans: Record<string, Record<string, EventTargetMark>>;
  playedEvents?: PlayedEventRecord[];
  customEvents: CustomEventPlan[];
  onChangeEventMarks: (eventId: string, marks: Record<string, EventTargetMark>) => void;
  onMarkObtainedInList?: (category: 'hundo' | 'shiny', dexId: number, pokemonName: string) => void;
  onChangePlayedEvents?: (next: PlayedEventRecord[]) => void;
  onChangeCustomEvents: (next: CustomEventPlan[]) => void;
  onToast: (msg: string) => void;
}

const INTEREST_OPTIONS: { id: EventInterestLevel; label: string; style: string }[] = [
  { id: 'priority', label: '🔥 Prioridad', style: 'bg-amber-500/22 text-amber-400 border-amber-500/60 shadow-xs' },
  { id: 'interested', label: '⭐ Interesa', style: 'bg-sky-500/22 text-sky-400 border-sky-500/60 shadow-xs' },
  { id: 'skip', label: '✕ Paso', style: 'bg-rose-500/20 text-rose-400 border-rose-500/55 shadow-xs' },
];

const TAG_OPTIONS: EventMarkTag[] = ['100%', 'Shiny', 'Shundo', 'PvP', 'XXL'];

export const EventPlannerPanel: React.FC<EventPlannerPanelProps> = ({
  profile,
  myHundo,
  myShiny,
  eventPlans,
  playedEvents = [],
  customEvents,
  onChangeEventMarks,
  onMarkObtainedInList,
  onChangePlayedEvents,
  onChangeCustomEvents,
  onToast,
}) => {
  const [viewMode, setViewMode] = useState<'planner' | 'history'>('planner');
  const [refreshingCatalog, setRefreshingCatalog] = useState(false);
  const [lastCatalogSyncLabel, setLastCatalogSyncLabel] = useState<string | null>(null);
  const [nowMs, setNowMs] = useState<number>(() => Date.now());
  const [liveRemovalPrompt, setLiveRemovalPrompt] = useState<{
    markKey: string;
    dexId: number;
    displayName: string;
    category: 'hundo' | 'shiny';
  } | null>(null);
  const [remoteEvents, setRemoteEvents] = useState<EventTemplate[]>(() =>
    loadCachedRemoteEventsSync()
  );

  // Tick every 60s so temporary events activate/deactivate in real time without reinstalling
  useEffect(() => {
    const id = setInterval(() => setNowMs(Date.now()), 60_000);
    return () => clearInterval(id);
  }, []);

  const allEvents: EventTemplate[] = useMemo(() => {
    const merged = [
      ...mergeCatalogEvents(DEFAULT_EVENTS_CATALOG, remoteEvents),
      ...customEvents.map((c) => ({
        id: c.id,
        name: c.name,
        dateRange: c.dateRange,
        category: 'custom' as const,
        sections: c.sections,
      })),
    ];
    return groupEventsForPlanner(merged, nowMs);
  }, [customEvents, remoteEvents, nowMs]);

  const [selectedEventId, setSelectedEventId] = useState<string | null>(null);
  const [hasTicket, setHasTicket] = useState<boolean>(false);
  const [bonusesExpanded, setBonusesExpanded] = useState<boolean>(false);
  const [autoCrossEnabled, setAutoCrossEnabled] = useState<boolean>(true);
  const [creatingEvent, setCreatingEvent] = useState(false);
  const [newName, setNewName] = useState('');
  const [newDates, setNewDates] = useState('');
  const [newDexList, setNewDexList] = useState('');

  // Save to Played History drawer
  const [savingPlayed, setSavingPlayed] = useState(false);
  const [playedShinies, setPlayedShinies] = useState('0');
  const [playedHundos, setPlayedHundos] = useState('0');
  const [playedShundos, setPlayedShundos] = useState('0');
  const [playedNotes, setPlayedNotes] = useState('');

  const activeEvent = selectedEventId
    ? allEvents.find((e) => e.id === selectedEventId) ?? null
    : null;
  const savedMarks = activeEvent ? eventPlans[activeEvent.id] ?? {} : {};

  // Automatically check DataCatalogService on mount & subscribe so Tour de Alola / upcoming events stay current
  useEffect(() => {
    const unsub = subscribeDataCatalogUpdates(() => {
      setRemoteEvents(loadCachedRemoteEventsSync());
    });
    void refreshDataCatalog().then((res) => {
      if (res.ok && res.status.source === 'cached_remote') {
        setRemoteEvents(loadCachedRemoteEventsSync());
        setLastCatalogSyncLabel('Actualizado hoy');
      }
    });
    return unsub;
  }, []);

  const handleManualRefreshEventData = async () => {
    setRefreshingCatalog(true);
    try {
      const res = await refreshDataCatalog();
      const nowTime = new Date().toLocaleTimeString('es-ES', { hour: '2-digit', minute: '2-digit' });
      setLastCatalogSyncLabel(`Comprobado ${nowTime}`);
      if (res.ok && res.status.source === 'cached_remote') {
        setRemoteEvents(loadCachedRemoteEventsSync());
      }
      onToast(
        res.ok && res.status.source === 'cached_remote'
          ? res.message
          : 'Sin cambios nuevos todavía; se actualizará en cuanto se anuncien detalles oficiales.'
      );
    } finally {
      setRefreshingCatalog(false);
    }
  };

  // Cross-match with trainer lists ON by default (toggleable)
  const marks = useMemo(
    () =>
      activeEvent && autoCrossEnabled && !activeEvent.awaitingOfficialInfo
        ? autoMatchEventWithLists(activeEvent, myHundo, myShiny, savedMarks)
        : savedMarks,
    [autoCrossEnabled, activeEvent, myHundo, myShiny, savedMarks]
  );

  useEffect(() => {
    if (selectedEventId && !allEvents.some((e) => e.id === selectedEventId)) {
      setSelectedEventId(null);
    }
  }, [allEvents, selectedEventId]);

  const summary = useMemo(
    () =>
      activeEvent
        ? summarizeEventMarks(activeEvent, marks)
        : { total: 0, priority: 0, interested: 0, skip: 0, priorityDexIds: [] as number[] },
    [activeEvent, marks]
  );

  const setMarkInterest = (markKey: string, dexId: number, interest: EventInterestLevel) => {
    if (!activeEvent) return;
    const prev = marks[markKey] ?? { dexId, interest: 'interested', tags: [] };
    onChangeEventMarks(activeEvent.id, {
      ...savedMarks,
      [markKey]: { ...prev, dexId, interest },
    });
  };

  const toggleMarkTag = (
    markKey: string,
    dexId: number,
    tag: EventMarkTag,
    displayName?: string,
    isBaseDexEntry = true
  ) => {
    if (!activeEvent) return;
    const prev = marks[markKey] ?? { dexId, interest: 'interested', tags: [] };
    const has = prev.tags.includes(tag);
    const nextTags = has ? prev.tags.filter((t) => t !== tag) : [...prev.tags, tag];
    onChangeEventMarks(activeEvent.id, {
      ...savedMarks,
      [markKey]: { ...prev, dexId, tags: nextTags },
    });

    // ONLY during active event hours: if the user UNCHECKS 100% or Shiny on a species that is
    // currently missing in their list, offer an optional (non-automatic!) prompt to mark it obtained.
    if (
      has &&
      isBaseDexEntry &&
      onMarkObtainedInList &&
      (tag === '100%' || tag === 'Shiny') &&
      isEventCurrentlyLive(activeEvent, nowMs)
    ) {
      const cat: 'hundo' | 'shiny' = tag === '100%' ? 'hundo' : 'shiny';
      const missingInList =
        cat === 'hundo'
          ? myHundo.filter.dexEntries.some((e) => e.dexId === dexId)
          : myShiny.filter.dexEntries.some((e) => e.dexId === dexId);
      if (missingInList) {
        setLiveRemovalPrompt({
          markKey,
          dexId,
          displayName: displayName || POKEDEX_BY_ID.get(dexId)?.name || `#${dexId}`,
          category: cat,
        });
      }
    } else if (liveRemovalPrompt?.markKey === markKey) {
      setLiveRemovalPrompt(null);
    }
  };

  const handleAutoCrossMatch = () => {
    if (!activeEvent) return;
    const matched = autoMatchEventWithLists(activeEvent, myHundo, myShiny, {});
    onChangeEventMarks(activeEvent.id, matched);
    const s = summarizeEventMarks(activeEvent, matched);
    onToast(`Recruzado con tus listas: ${s.interested} interesan · ${s.skip} paso`);
  };

  const handleCopyPrioritySearch = async () => {
    const str = buildEventSearchString(summary.priorityDexIds);
    if (!str) {
      onToast('Marca al menos un Pokémon como Prioridad');
      return;
    }
    await copyTextToClipboard(str);
    onToast(`Cadena de ${summary.priority} prioridades copiada`);
  };

  const handleExportPng = async () => {
    if (!activeEvent) return;
    const theme = getTeamTheme(profile.team);
    const ok = await downloadEventCardPng({
      event: activeEvent,
      username: profile.username,
      marks,
      accentHex: theme.accentHex,
    });
    onToast(ok ? 'Infografía de evento descargada (PNG)' : 'No se pudo generar la imagen');
  };

  const handleSavePlayedRecord = (e: React.FormEvent) => {
    e.preventDefault();
    if (!onChangePlayedEvents || !activeEvent) return;
    const record: PlayedEventRecord = {
      id: `played-${Date.now()}`,
      eventId: activeEvent.id,
      eventName: activeEvent.name,
      dateRange: activeEvent.dateRange,
      playedAt: Date.now(),
      hasTicket,
      priorityCount: summary.priority,
      shiniesCaught: Math.max(0, parseInt(playedShinies, 10) || 0),
      hundosCaught: Math.max(0, parseInt(playedHundos, 10) || 0),
      shundosCaught: Math.max(0, parseInt(playedShundos, 10) || 0),
      notes: playedNotes.trim() || undefined,
    };
    onChangePlayedEvents([record, ...playedEvents]);
    setSavingPlayed(false);
    setPlayedShinies('0');
    setPlayedHundos('0');
    setPlayedShundos('0');
    setPlayedNotes('');
    onToast(`"${activeEvent.name}" guardado en tu historial de eventos`);
  };

  const handleCreateCustomEvent = (e: React.FormEvent) => {
    e.preventDefault();
    const name = newName.trim();
    const dexIds = Array.from(
      new Set(
        newDexList
          .split(/[^0-9]+/)
          .map((s) => parseInt(s, 10))
          .filter((n) => n >= 1 && n <= 1025)
      )
    );
    if (!name || dexIds.length === 0) {
      onToast('Escribe un nombre y al menos un nº de Pokédex (ej: 25, 133, 443)');
      return;
    }
    const id = `evt-${Date.now()}`;
    const next: CustomEventPlan = {
      id,
      name,
      dateRange: newDates.trim() || 'Evento personalizado',
      sections: [{ id: 'main', title: 'Pokémon destacados', dexIds }],
      marks: {},
      isCustom: true,
      updatedAt: Date.now(),
    };
    onChangeCustomEvents([next, ...customEvents]);
    setSelectedEventId(id);
    setCreatingEvent(false);
    setNewName('');
    setNewDates('');
    setNewDexList('');
    onToast(`Evento "${name}" creado`);
  };

  const renderEntryCard = (opts: {
    keyId: string;
    markKey: string;
    dexId: number;
    displayName: string;
    subtitle: string;
    access: 'free' | 'ticket' | 'exclusive';
    boostedShiny?: boolean;
    shinyRateLabel?: string;
    maxCp100?: number;
    unownLetter?: string;
    customIconFile?: string;
    customIconUrl?: string;
    isBaseDexEntry?: boolean;
  }) => {
    const {
      keyId,
      markKey,
      dexId,
      displayName,
      subtitle,
      access,
      boostedShiny,
      shinyRateLabel,
      maxCp100,
      unownLetter,
      customIconFile,
      customIconUrl,
      isBaseDexEntry = true,
    } = opts;
    const lockedByTicket = access === 'ticket' && !hasTicket;
    const mark = marks[markKey] ?? { dexId, interest: 'interested', tags: [] };

    return (
      <div
        key={keyId}
        className={`p-3 rounded-2xl bg-zinc-50 border border-zinc-200 space-y-2.5 ${
          lockedByTicket ? 'opacity-70' : ''
        }`}
      >
        {/* Row 1: Full-width Sprite + Name + Access/Shiny Badges (ZERO squeezing or truncation!) */}
        <div className="flex items-center gap-2.5">
          {unownLetter ? (() => {
            const unownEntry = UNOWN_ALPHABET.find(
              (u) => u.label.toUpperCase() === unownLetter.toUpperCase()
            );
            const unownImg =
              (unownEntry && getFormAssetUrl(unownEntry.iconFile, unownEntry.shinyIconFile, false)) ||
              getPokemonSpriteUrl(201, false);
            return (
              <div className="w-11 h-11 rounded-xl bg-violet-500/12 border border-violet-500/30 flex items-center justify-center overflow-hidden shrink-0">
                <img
                  src={unownImg}
                  alt={`Unown ${unownLetter}`}
                  loading="lazy"
                  className="w-11 h-11 object-contain scale-[1.25]"
                />
              </div>
            );
          })() : customIconUrl || customIconFile ? (
            <div className="w-11 h-11 rounded-xl bg-zinc-100 border border-zinc-200 flex items-center justify-center overflow-hidden shrink-0">
              <img
                src={
                  customIconUrl ||
                  (customIconFile ? getFormAssetUrl(customIconFile, null, false) : undefined) ||
                  getPokemonSpriteUrl(dexId, false)
                }
                alt={displayName}
                loading="lazy"
                className="w-10 h-10 object-contain"
                onError={(e) => {
                  const fb = getPokemonSpriteUrl(dexId, false);
                  if (e.currentTarget.src !== fb) e.currentTarget.src = fb;
                }}
              />
            </div>
          ) : (
            <CreatureAvatar dexId={dexId} name={displayName} size="sm" />
          )}
          <div className="min-w-0 flex-1 space-y-1">
            <div className="flex items-center gap-1.5 flex-wrap">
              <span className="text-xs font-black text-zinc-900 leading-tight">
                {displayName}
              </span>
              <span
                className={`px-2 py-0.5 rounded-full text-[9.5px] font-extrabold shrink-0 ${
                  access === 'ticket'
                    ? 'bg-violet-500/20 text-violet-400 border border-violet-500/30'
                    : access === 'exclusive'
                      ? 'bg-rose-500/20 text-rose-400 border border-rose-500/30'
                      : 'bg-emerald-500/18 text-emerald-400 border border-emerald-500/30'
                }`}
              >
                {access === 'ticket'
                  ? ES_STRINGS.events.tagTicket
                  : access === 'exclusive'
                    ? ES_STRINGS.events.tagExclusive
                    : ES_STRINGS.events.tagFree}
              </span>
              {(boostedShiny || (hasTicket && access !== 'free')) && (
                <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 border border-amber-500/35 text-[9.5px] font-extrabold shrink-0">
                  ★ {shinyRateLabel || 'Shiny ↑'}
                </span>
              )}
              {maxCp100 && maxCp100 > 0 && (
                <span className="px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 border border-indigo-500/30 text-[9.5px] font-extrabold font-mono shrink-0">
                  100% PC {maxCp100}
                </span>
              )}
            </div>
            <div className="text-[10.5px] font-mono text-zinc-500 leading-snug">
              {subtitle}
            </div>
          </div>
        </div>

        {/* Row 2: Full-width 3-col Priority Selector */}
        <div className="grid grid-cols-3 gap-1.5">
          {INTEREST_OPTIONS.map((opt) => {
            const active = mark.interest === opt.id;
            return (
              <button
                key={opt.id}
                type="button"
                onClick={() => setMarkInterest(markKey, dexId, opt.id)}
                className={`py-1.5 rounded-xl text-[10.5px] font-extrabold border transition text-center ${
                  active
                    ? opt.style
                    : 'bg-white text-zinc-600 border-zinc-200 hover:border-zinc-300'
                }`}
              >
                {opt.label}
              </button>
            );
          })}
        </div>

        {/* Row 3: Goal pills including Objetivo Shundo */}
        <div className="flex flex-wrap items-center gap-1.5">
          {TAG_OPTIONS.map((t) => {
            const active = mark.tags.includes(t);
            return (
              <button
                key={t}
                type="button"
                onClick={() => toggleMarkTag(markKey, dexId, t, displayName, isBaseDexEntry)}
                className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold border transition ${
                  active
                    ? t === 'Shundo'
                      ? 'bg-amber-400/25 border-amber-400/60 text-amber-400'
                      : 'team-pill-active'
                    : 'bg-white text-zinc-600 border-zinc-200'
                }`}
              >
                {t === 'Shundo' ? '★ Shundo' : t}
              </button>
            );
          })}
        </div>

        {liveRemovalPrompt && liveRemovalPrompt.markKey === markKey && onMarkObtainedInList && (
          <div className="p-2.5 rounded-xl bg-emerald-500/12 border border-emerald-500/35 flex flex-wrap items-center justify-between gap-2 text-[10.5px]">
            <span className="text-zinc-800 font-semibold">
              ¿Ya conseguiste a <strong>{liveRemovalPrompt.displayName}</strong>{' '}
              ({liveRemovalPrompt.category === 'hundo' ? '100%' : 'Shiny'})?
            </span>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                onClick={() => {
                  onMarkObtainedInList(
                    liveRemovalPrompt.category,
                    liveRemovalPrompt.dexId,
                    liveRemovalPrompt.displayName
                  );
                  setLiveRemovalPrompt(null);
                }}
                className="px-2.5 py-1 rounded-full bg-emerald-500 text-zinc-950 font-extrabold text-[10px]"
              >
                Quitar de mi lista
              </button>
              <button
                type="button"
                onClick={() => setLiveRemovalPrompt(null)}
                className="px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-700 font-bold text-[10px]"
              >
                Mantener
              </button>
            </div>
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="space-y-3.5">
      {/* Top Sub-tab: Planificador | Historial jugados */}
      <div className="grid grid-cols-2 gap-1 p-1 rounded-full bg-zinc-200 border border-zinc-300">
        <button
          type="button"
          onClick={() => setViewMode('planner')}
          className={`py-1.5 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 transition ${
            viewMode === 'planner' ? 'segmented-active shadow-xs' : 'text-zinc-700'
          }`}
        >
          <Calendar className="w-3.5 h-3.5" />
          Planificador
        </button>
        <button
          type="button"
          onClick={() => setViewMode('history')}
          className={`py-1.5 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 transition ${
            viewMode === 'history' ? 'segmented-active shadow-xs' : 'text-zinc-700'
          }`}
        >
          <History className="w-3.5 h-3.5" />
          Historial jugados ({playedEvents.length})
        </button>
      </div>

      {/* VIEW 2: HISTORIAL DE EVENTOS JUGADOS */}
      {viewMode === 'history' && (
        <div className="space-y-2.5">
          {playedEvents.length === 0 ? (
            <div className="soft-card rounded-3xl p-6 text-center space-y-2">
              <History className="w-7 h-7 text-zinc-400 mx-auto" />
              <div className="text-xs font-extrabold text-zinc-900">
                Todavía no has guardado eventos jugados
              </div>
              <p className="text-[11px] text-zinc-500 max-w-xs mx-auto">
                Cuando juegues un Tour, GO Fest, Área Silvestre o Día de la Comunidad, pulsa «Guardar en historial» en el Planificador para conservar tus capturas y notas.
              </p>
            </div>
          ) : (
            playedEvents.map((rec) => (
              <div key={rec.id} className="soft-card rounded-2xl p-3.5 space-y-2 luxury-accent-border">
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <div className="text-xs font-black text-zinc-900">{rec.eventName}</div>
                    <div className="text-[10.5px] text-zinc-500">
                      {rec.dateRange} · Guardado el{' '}
                      {new Date(rec.playedAt).toLocaleDateString('es-ES')}
                    </div>
                  </div>
                  <div className="flex items-center gap-1.5 shrink-0">
                    <span
                      className={`px-2 py-0.5 rounded-full text-[9.5px] font-bold ${
                        rec.hasTicket
                          ? 'bg-violet-500/20 text-violet-400'
                          : 'bg-emerald-500/15 text-emerald-400'
                      }`}
                    >
                      {rec.hasTicket ? 'Con entrada' : 'Gratis'}
                    </span>
                    {onChangePlayedEvents && (
                      <button
                        type="button"
                        onClick={() => {
                          onChangePlayedEvents(playedEvents.filter((x) => x.id !== rec.id));
                          onToast('Registro eliminado del historial');
                        }}
                        className="p-1 rounded-full text-zinc-400 hover:text-rose-500"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                </div>
                <div className="grid grid-cols-3 gap-1.5 text-center text-[11px] font-extrabold">
                  <div className="p-1.5 rounded-xl bg-amber-500/15 text-amber-400">
                    ✨ {rec.shiniesCaught} Shinies
                  </div>
                  <div className="p-1.5 rounded-xl bg-indigo-500/15 text-indigo-400">
                    💯 {rec.hundosCaught} 100%
                  </div>
                  <div className="p-1.5 rounded-xl bg-rose-500/15 text-rose-400">
                    ★ {rec.shundosCaught} Shundos
                  </div>
                </div>
                {rec.notes && (
                  <p className="text-[11px] text-zinc-600 bg-zinc-100 rounded-xl px-2.5 py-1.5">
                    {rec.notes}
                  </p>
                )}
              </div>
            ))
          )}
        </div>
      )}

      {/* VIEW 1A: SUBMENU LIST OF EVENTS (clean vertical cards — zero clipped horizontal pills!) */}
      {viewMode === 'planner' && !activeEvent && (
        <div className="space-y-3">
          <div className="soft-card rounded-3xl p-4 space-y-3 luxury-accent-border">
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-2 min-w-0">
                <div className="w-9 h-9 rounded-2xl bg-violet-500/20 text-violet-400 flex items-center justify-center shrink-0">
                  <Calendar className="w-5 h-5" />
                </div>
                <div className="min-w-0">
                  <div className="text-sm font-black text-zinc-900">Planificador de Eventos</div>
                  <div className="text-[11px] text-zinc-500">
                    Elige un evento para cruzar hábitats, misiones, Unown y raids con tus listas
                  </div>
                </div>
              </div>

              <div className="flex items-center gap-1.5 shrink-0">
                <button
                  type="button"
                  onClick={() => void handleManualRefreshEventData()}
                  disabled={refreshingCatalog}
                  title="Buscar nuevos eventos oficiales"
                  className="p-2 rounded-full bg-zinc-200 text-zinc-900"
                >
                  <RefreshCw className={`w-3.5 h-3.5 ${refreshingCatalog ? 'animate-spin' : ''}`} />
                </button>
                <button
                  type="button"
                  onClick={() => setCreatingEvent((v) => !v)}
                  className="px-3 py-1.5 rounded-full bg-zinc-200 text-xs font-bold text-zinc-900 flex items-center gap-1"
                >
                  <Plus className="w-3.5 h-3.5" />
                  Nuevo
                </button>
              </div>
            </div>

            {lastCatalogSyncLabel && (
              <div className="text-[10px] text-zinc-500 flex items-center gap-1">
                <RefreshCw className="w-3 h-3 text-emerald-500" />
                Novedades oficiales: {lastCatalogSyncLabel} (auto-actualizable)
              </div>
            )}

            {creatingEvent && (
              <form
                onSubmit={handleCreateCustomEvent}
                className="p-3 rounded-2xl bg-zinc-100 space-y-2 border border-zinc-200"
              >
                <input
                  type="text"
                  value={newName}
                  onChange={(e) => setNewName(e.target.value)}
                  placeholder="Nombre del evento (ej: Día Comunidad Mayo)"
                  className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
                />
                <input
                  type="text"
                  value={newDates}
                  onChange={(e) => setNewDates(e.target.value)}
                  placeholder="Fecha y horario (ej: Domingo 14:00–17:00)"
                  className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
                />
                <input
                  type="text"
                  value={newDexList}
                  onChange={(e) => setNewDexList(e.target.value)}
                  placeholder="Números de Pokédex separados por comas (ej: 25, 133, 443, 800)"
                  className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs font-mono text-zinc-900"
                />
                <button
                  type="submit"
                  className="w-full py-2 rounded-full team-btn text-xs font-extrabold"
                >
                  Crear evento personalizado
                </button>
              </form>
            )}
          </div>

          <div className="space-y-2.5">
            {allEvents.map((ev) => {
              const liveState = getEventLiveStatus(ev, nowMs);
              const previewDexIds = Array.from(
                new Set(
                  ev.sections.flatMap((s) => [
                    ...(s.customEntries ?? []).map((c) => c.dexId),
                    ...s.dexIds,
                  ])
                )
              ).slice(0, 3);
              const evMarks =
                autoCrossEnabled && !ev.awaitingOfficialInfo
                  ? autoMatchEventWithLists(ev, myHundo, myShiny, eventPlans[ev.id] ?? {})
                  : eventPlans[ev.id] ?? {};
              const evSummary = ev.awaitingOfficialInfo ? null : summarizeEventMarks(ev, evMarks);
              const missionCount = countEventMissionTasks(ev);
              const isBundle = ev.id === 'active-rotations-bundle';

              return (
                <button
                  key={ev.id}
                  type="button"
                  onClick={() => {
                    setSelectedEventId(ev.id);
                    setBonusesExpanded(false);
                    setLiveRemovalPrompt(null);
                  }}
                  className="w-full soft-card rounded-3xl p-4 text-left hover:border-zinc-300 transition active:scale-[0.99] flex items-center justify-between gap-3"
                >
                  <div className="min-w-0 flex-1 space-y-1.5">
                    <div className="flex items-center gap-1.5 flex-wrap">
                      {liveState === 'live' ? (
                        <span className="px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-500 text-[9.5px] font-black uppercase">
                          En curso
                        </span>
                      ) : liveState === 'soon' ? (
                        <span className="px-2 py-0.5 rounded-full bg-sky-500/20 text-sky-500 text-[9.5px] font-black uppercase">
                          Pronto
                        </span>
                      ) : ev.category === 'gotour' || ev.category === 'gofest' || ev.category === 'wildarea' ? (
                        <span className="px-2 py-0.5 rounded-full bg-violet-500/20 text-violet-400 text-[9.5px] font-black uppercase">
                          Gran evento
                        </span>
                      ) : ev.category === 'custom' ? (
                        <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 text-[9.5px] font-black uppercase">
                          Personalizado
                        </span>
                      ) : null}
                      {isBundle && (
                        <span className="px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 text-[9.5px] font-bold">
                          Agrupado
                        </span>
                      )}
                      <span className="text-[10.5px] text-zinc-500 truncate">{ev.dateRange}</span>
                    </div>

                    <div className="text-sm font-black text-zinc-900 leading-snug">{ev.name}</div>

                    <div className="flex items-center gap-2 flex-wrap text-[10.5px] font-bold text-zinc-500">
                      {ev.awaitingOfficialInfo ? (
                        <span className="inline-flex items-center gap-1 text-amber-400">
                          <Clock className="w-3 h-3" /> Pendiente de detalles oficiales
                        </span>
                      ) : evSummary ? (
                        <>
                          {evSummary.priority > 0 && (
                            <span className="text-amber-400">🔥 {evSummary.priority} prioridad</span>
                          )}
                          <span className="text-sky-400">⭐ {evSummary.interested} interesan</span>
                          <span>· {evSummary.total} Pokémon</span>
                          {missionCount > 0 && (
                            <span className="inline-flex items-center gap-0.5 text-emerald-400">
                              <ClipboardList className="w-3 h-3 shrink-0" />
                              {ES_STRINGS.events.missionsCount(missionCount)}
                            </span>
                          )}
                        </>
                      ) : null}
                    </div>
                  </div>

                  <div className="flex items-center gap-1.5 shrink-0">
                    {previewDexIds.length > 0 && (
                      <div className="flex -space-x-2">
                        {previewDexIds.map((dexId) => (
                          <div
                            key={dexId}
                            className="w-8 h-8 rounded-full bg-zinc-100 border border-zinc-200/80 flex items-center justify-center overflow-hidden"
                          >
                            <CreatureAvatar
                              dexId={dexId}
                              name={POKEDEX_BY_ID.get(dexId)?.name ?? `#${dexId}`}
                              size="sm"
                            />
                          </div>
                        ))}
                      </div>
                    )}
                    <ChevronRight className="w-4 h-4 text-zinc-400" />
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      )}

      {/* VIEW 1B: SELECTED EVENT PLANNER DETAIL */}
      {viewMode === 'planner' && activeEvent && (
        <>
          {/* Header + Back to Events Submenu */}
          <div className="soft-card rounded-3xl p-4 space-y-3 luxury-accent-border">
            <div className="flex items-center justify-between gap-2">
              <button
                type="button"
                data-subback="true"
                onClick={() => {
                  setSelectedEventId(null);
                  setLiveRemovalPrompt(null);
                  setSavingPlayed(false);
                }}
                className="px-3 py-1.5 rounded-full bg-zinc-200 text-zinc-900 text-xs font-extrabold flex items-center gap-1 shrink-0"
              >
                <ChevronLeft className="w-3.5 h-3.5" />
                Eventos
              </button>
              <div className="min-w-0 flex-1 text-center">
                <div className="text-sm font-black text-zinc-900 truncate">{activeEvent.name}</div>
                <div className="text-[10.5px] text-zinc-500 truncate">{activeEvent.dateRange}</div>
              </div>
              <button
                type="button"
                onClick={() => void handleManualRefreshEventData()}
                disabled={refreshingCatalog}
                title="Actualizar detalles oficiales"
                className="p-2 rounded-full bg-zinc-200 text-zinc-900 shrink-0"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${refreshingCatalog ? 'animate-spin' : ''}`} />
              </button>
            </div>

            {/* Global Gratis vs. Entrada Bonus Block (collapsible to save vertical space!) */}
            {activeEvent.bonuses && (
              <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200 space-y-2.5">
                <button
                  type="button"
                  onClick={() => setBonusesExpanded((v) => !v)}
                  aria-expanded={bonusesExpanded}
                  className="w-full text-left flex items-center justify-between gap-2"
                >
                  <div className="min-w-0 flex items-start gap-1.5">
                    <Ticket className="w-3.5 h-3.5 team-text shrink-0 mt-0.5" />
                    <div className="min-w-0 leading-tight">
                      <div className="text-[11.5px] font-black text-zinc-900">
                        {ES_STRINGS.events.bonusBlockTitle}
                      </div>
                      <div className="text-[10px] text-zinc-500 mt-0.5">
                        {activeEvent.dateRange}
                      </div>
                    </div>
                  </div>
                  <span className="inline-flex items-center gap-0.5 px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-700 text-[10px] font-bold shrink-0">
                    {bonusesExpanded ? (
                      <>
                        Ocultar
                        <ChevronUp className="w-3 h-3" />
                      </>
                    ) : (
                      <>
                        Ver ({activeEvent.bonuses.free.length + activeEvent.bonuses.ticket.length})
                        <ChevronDown className="w-3 h-3" />
                      </>
                    )}
                  </span>
                </button>

                <div className="flex items-center justify-between gap-2 pt-1.5 border-t border-zinc-200/70">
                  <span className="text-[10.5px] text-zinc-500">
                    {hasTicket ? 'Modo con entrada activo' : 'Modo gratuito activo'}
                  </span>
                  <label className="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-white border border-zinc-300 text-[11px] font-extrabold text-zinc-900 cursor-pointer shrink-0">
                    <input
                      type="checkbox"
                      checked={hasTicket}
                      onChange={(e) => setHasTicket(e.target.checked)}
                      className="accent-rose-600 w-3.5 h-3.5"
                    />
                    {ES_STRINGS.events.haveTicketToggle}
                  </label>
                </div>

                {bonusesExpanded && (
                  <>
                    <div className="px-2.5 py-1.5 rounded-xl bg-amber-500/15 border border-amber-500/35 text-[11px] font-bold text-amber-400 flex flex-wrap items-center justify-between gap-1">
                      <span>{ES_STRINGS.events.shinyRateGeneral}:</span>
                      <span className="font-mono text-[10.5px]">
                        {hasTicket
                          ? activeEvent.bonuses.ticketShinyRate
                          : activeEvent.bonuses.freeShinyRate}
                      </span>
                    </div>

                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
                      <div className="p-2.5 rounded-xl bg-white border border-emerald-500/30 space-y-1">
                        <div className="text-[10px] font-black uppercase tracking-wider text-emerald-500">
                          {ES_STRINGS.events.freeBonuses}
                        </div>
                        <ul className="space-y-1 text-zinc-700 list-disc pl-3.5 leading-snug">
                          {activeEvent.bonuses.free.map((b, i) => (
                            <li key={i}>{b}</li>
                          ))}
                        </ul>
                      </div>
                      <div
                        className={`p-2.5 rounded-xl border space-y-1 transition ${
                          hasTicket
                            ? 'bg-violet-500/15 border-violet-500/45'
                            : 'bg-white border-zinc-200 opacity-80'
                        }`}
                      >
                        <div className="text-[10px] font-black uppercase tracking-wider text-violet-400">
                          {ES_STRINGS.events.ticketBonuses} {hasTicket ? '· Activo' : '· Inactivo'}
                        </div>
                        <ul className="space-y-1 text-zinc-700 list-disc pl-3.5 leading-snug">
                          {activeEvent.bonuses.ticket.map((b, i) => (
                            <li key={i}>{b}</li>
                          ))}
                        </ul>
                      </div>
                    </div>
                  </>
                )}
              </div>
            )}

            {/* Action Toolbar + Auto-Crossmatch Toggle + Save to Played History */}
            <div className="flex flex-wrap items-center gap-1.5">
              <label className="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-zinc-200 text-[11px] font-extrabold text-zinc-900 cursor-pointer">
                <input
                  type="checkbox"
                  checked={autoCrossEnabled}
                  onChange={(e) => setAutoCrossEnabled(e.target.checked)}
                  className="accent-rose-600 w-3.5 h-3.5"
                />
                <Wand2 className="w-3.5 h-3.5 team-text shrink-0" />
                {ES_STRINGS.events.crossmatchToggle}
              </label>
              <button
                type="button"
                onClick={handleAutoCrossMatch}
                disabled={activeEvent.awaitingOfficialInfo}
                className="py-1.5 px-3 rounded-full team-btn text-xs font-extrabold disabled:opacity-50"
              >
                Recruzar listas
              </button>
              <button
                type="button"
                onClick={() => void handleCopyPrioritySearch()}
                disabled={activeEvent.awaitingOfficialInfo}
                className="py-1.5 px-3 rounded-full bg-zinc-200 text-xs font-bold text-zinc-900 flex items-center gap-1 disabled:opacity-50"
              >
                <Copy className="w-3.5 h-3.5" />
                Filtro ({summary.priority})
              </button>
              <button
                type="button"
                onClick={() => void handleExportPng()}
                disabled={activeEvent.awaitingOfficialInfo}
                className="py-1.5 px-3 rounded-full bg-zinc-200 text-xs font-bold text-zinc-900 flex items-center gap-1 disabled:opacity-50"
              >
                <Download className="w-3.5 h-3.5" />
                PNG
              </button>
              {onChangePlayedEvents && (
                <button
                  type="button"
                  onClick={() => setSavingPlayed(true)}
                  className="py-1.5 px-3 rounded-full bg-emerald-500/18 border border-emerald-500/35 text-emerald-400 text-xs font-bold flex items-center gap-1"
                >
                  <BookmarkCheck className="w-3.5 h-3.5" />
                  Guardar jugado
                </button>
              )}
              {activeEvent.category === 'custom' && (
                <button
                  type="button"
                  onClick={() => {
                    onChangeCustomEvents(customEvents.filter((c) => c.id !== activeEvent.id));
                    setSelectedEventId(null);
                    onToast('Evento personalizado eliminado');
                  }}
                  aria-label="Eliminar evento personalizado"
                  className="p-2 rounded-full bg-rose-100 text-rose-700"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* Summary Counters (uniform 2-line layout across all 3 cards) */}
            {!activeEvent.awaitingOfficialInfo && (
              <div className="grid grid-cols-3 gap-2 text-center">
                <div className="py-2 px-1.5 rounded-2xl bg-amber-500/15 border border-amber-500/30 text-amber-400">
                  <div className="text-xs font-black leading-tight">🔥 {summary.priority}</div>
                  <div className="text-[10px] font-bold mt-0.5 opacity-90">Prioridad</div>
                </div>
                <div className="py-2 px-1.5 rounded-2xl bg-sky-500/15 border border-sky-500/30 text-sky-400">
                  <div className="text-xs font-black leading-tight">⭐ {summary.interested}</div>
                  <div className="text-[10px] font-bold mt-0.5 opacity-90">Interesa</div>
                </div>
                <div className="py-2 px-1.5 rounded-2xl bg-rose-500/15 border border-rose-500/30 text-rose-400">
                  <div className="text-xs font-black leading-tight">✕ {summary.skip}</div>
                  <div className="text-[10px] font-bold mt-0.5 opacity-90">Paso</div>
                </div>
              </div>
            )}
          </div>

          {/* Save Played Event Modal */}
          {savingPlayed && (
            <form
              onSubmit={handleSavePlayedRecord}
              className="soft-card rounded-3xl p-4 space-y-3 border border-emerald-500/40"
            >
              <div className="flex items-center justify-between">
                <div className="text-xs font-black text-zinc-900">
                  Guardar «{activeEvent.name}» en historial
                </div>
                <button
                  type="button"
                  onClick={() => setSavingPlayed(false)}
                  className="p-1 rounded-full bg-zinc-200 text-zinc-900"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              </div>
              <div className="grid grid-cols-3 gap-2">
                <label className="space-y-1 text-[10px] font-bold text-zinc-600">
                  <span>Shinies</span>
                  <input
                    type="number"
                    min={0}
                    value={playedShinies}
                    onChange={(e) => setPlayedShinies(e.target.value)}
                    className="w-full px-2.5 py-1.5 rounded-xl bg-zinc-100 text-xs font-mono text-zinc-900"
                  />
                </label>
                <label className="space-y-1 text-[10px] font-bold text-zinc-600">
                  <span>100% IV</span>
                  <input
                    type="number"
                    min={0}
                    value={playedHundos}
                    onChange={(e) => setPlayedHundos(e.target.value)}
                    className="w-full px-2.5 py-1.5 rounded-xl bg-zinc-100 text-xs font-mono text-zinc-900"
                  />
                </label>
                <label className="space-y-1 text-[10px] font-bold text-zinc-600">
                  <span>Shundos ★</span>
                  <input
                    type="number"
                    min={0}
                    value={playedShundos}
                    onChange={(e) => setPlayedShundos(e.target.value)}
                    className="w-full px-2.5 py-1.5 rounded-xl bg-zinc-100 text-xs font-mono text-zinc-900"
                  />
                </label>
              </div>
              <input
                type="text"
                value={playedNotes}
                onChange={(e) => setPlayedNotes(e.target.value)}
                placeholder="Notas del día (ej: parque, amigos, capturas destacadas...)"
                className="w-full px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
              />
              <button
                type="submit"
                className="w-full py-2 rounded-full team-btn text-xs font-extrabold"
              >
                Guardar en historial de eventos
              </button>
            </form>
          )}

          {/* Official Wait State for GO Fest Global / Wild Area */}
          {activeEvent.awaitingOfficialInfo && (
            <div className="soft-card rounded-3xl p-6 text-center space-y-2 border border-amber-500/35">
              <div className="w-10 h-10 rounded-2xl bg-amber-500/15 text-amber-400 flex items-center justify-center mx-auto">
                <Clock className="w-5 h-5" />
              </div>
              <div className="text-sm font-black text-zinc-900">
                {ES_STRINGS.events.officialWaitBadge}
              </div>
              <p className="text-xs text-zinc-500 leading-relaxed max-w-sm mx-auto">
                {activeEvent.officialStatusNote || ES_STRINGS.events.officialWaitHint}
              </p>
            </div>
          )}

          {/* Sections */}
          {activeEvent.sections.map((section) => {
            const sectionRequiresTicket = section.access === 'ticket';
            const unownLetters = section.unownLetters;
            const { groups: missionGroups, nonMissionCustomEntries } =
              groupSectionMissions(section);
            const hasMissions = missionGroups.length > 0;

            return (
              <div
                key={section.id}
                className={`soft-card rounded-3xl p-4 space-y-2.5 ${
                  sectionRequiresTicket && !hasTicket ? 'opacity-80' : ''
                }`}
              >
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <div className="text-xs font-extrabold uppercase tracking-wider text-zinc-700 flex items-center gap-1.5">
                      {hasMissions ? (
                        <ClipboardList className="w-3.5 h-3.5 team-text shrink-0" />
                      ) : (
                        <Sparkles className="w-3.5 h-3.5 team-text shrink-0" />
                      )}
                      <span>{section.title}</span>
                    </div>
                    {section.subtitle && (
                      <div className="text-[11px] text-zinc-500 mt-0.5">{section.subtitle}</div>
                    )}
                  </div>
                  {sectionRequiresTicket && (
                    <span className="px-2 py-0.5 rounded-full bg-violet-500/20 text-violet-400 text-[10px] font-extrabold shrink-0">
                      {ES_STRINGS.events.tagTicket}
                    </span>
                  )}
                </div>

                <div className="space-y-2.5">
                  {unownLetters && unownLetters.length > 0 ? (
                    unownLetters.map((letter) => {
                      const meta = section.pokemonMeta?.[201];
                      const access = meta?.access ?? section.access ?? 'ticket';
                      const has100 = Boolean(
                        myHundo.unownObtained?.[letter] ||
                          myHundo.unownObtained?.[letter.toLowerCase()]
                      );
                      const hasShiny = Boolean(
                        myShiny.unownObtained?.[letter] ||
                          myShiny.unownObtained?.[letter.toLowerCase()]
                      );
                      const syncLabel =
                        has100 && hasShiny
                          ? 'Ya obtenido (100% y Shiny)'
                          : has100
                            ? 'Tienes 100% · Falta Shiny'
                            : hasShiny
                              ? 'Tienes Shiny · Falta 100%'
                              : 'Falta en tus listas de Unown';
                      return renderEntryCard({
                        keyId: `${section.id}-unown-${letter}`,
                        markKey: getUnownMarkKey(letter),
                        dexId: 201,
                        displayName: `Unown ${letter}`,
                        subtitle: `#201 · ${syncLabel}`,
                        access,
                        boostedShiny: meta?.boostedShiny,
                        shinyRateLabel: meta?.shinyRateLabel,
                        unownLetter: letter,
                      });
                    })
                  ) : (
                    <>
                      {missionGroups.map((group, gIdx) => (
                        <div
                          key={`${section.id}-mission-${gIdx}`}
                          className="rounded-2xl bg-zinc-100/80 border border-zinc-200/80 p-2.5 space-y-2"
                        >
                          <div className="flex items-start justify-between gap-2 px-0.5">
                            <div className="flex items-start gap-1.5 min-w-0">
                              <ClipboardList className="w-3.5 h-3.5 team-text shrink-0 mt-0.5" />
                              <div className="text-[11.5px] font-black text-zinc-900 leading-snug">
                                {group.task}
                              </div>
                            </div>
                            <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-700 text-[9.5px] font-extrabold shrink-0">
                              {group.entries.length > 0
                                ? `${group.entries.length} Pokémon`
                                : ES_STRINGS.events.missionItemOnly}
                            </span>
                          </div>

                          {group.entries.length > 0 && (
                            <div className="space-y-2">
                              {group.entries.map((custom, eIdx) => {
                                const access = custom.access ?? section.access ?? 'free';
                                return renderEntryCard({
                                  keyId: `${section.id}-m${gIdx}-e${eIdx}-${custom.markKey}`,
                                  markKey: custom.markKey,
                                  dexId: custom.dexId,
                                  displayName: custom.displayName,
                                  subtitle: `#${formatDexNumber(custom.dexId)}${custom.subtitle ? ` · ${custom.subtitle}` : ''}`,
                                  access,
                                  boostedShiny: custom.boostedShiny,
                                  shinyRateLabel: custom.shinyRateLabel,
                                  maxCp100: custom.maxCp100,
                                  customIconFile: custom.iconFile,
                                  customIconUrl: custom.iconUrl,
                                  isBaseDexEntry: !custom.defaultInterested,
                                });
                              })}
                            </div>
                          )}

                          {group.itemRewards.length > 0 && (
                            <div className="px-2.5 py-2 rounded-xl bg-white border border-zinc-200/90 flex items-start gap-1.5 text-[11px] text-zinc-700">
                              <Gift className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
                              <span className="leading-snug">
                                {group.entries.length > 0 && (
                                  <strong className="text-zinc-900">
                                    {ES_STRINGS.events.missionAlsoRewards}:{' '}
                                  </strong>
                                )}
                                {group.itemRewards.join(' · ')}
                              </span>
                            </div>
                          )}
                        </div>
                      ))}

                      {nonMissionCustomEntries.map((custom) => {
                        const access = custom.access ?? section.access ?? 'free';
                        return renderEntryCard({
                          keyId: `${section.id}-custom-${custom.markKey}`,
                          markKey: custom.markKey,
                          dexId: custom.dexId,
                          displayName: custom.displayName,
                          subtitle: `#${formatDexNumber(custom.dexId)}${custom.subtitle ? ` · ${custom.subtitle}` : ''}`,
                          access,
                          boostedShiny: custom.boostedShiny,
                          shinyRateLabel: custom.shinyRateLabel,
                          maxCp100: custom.maxCp100,
                          customIconFile: custom.iconFile,
                          customIconUrl: custom.iconUrl,
                          isBaseDexEntry: !custom.defaultInterested,
                        });
                      })}
                      {section.dexIds.map((dexId) => {
                        const sp = POKEDEX_BY_ID.get(dexId);
                        const meta = section.pokemonMeta?.[dexId];
                        const access = meta?.access ?? section.access ?? 'free';
                        return renderEntryCard({
                          keyId: `${section.id}-${dexId}`,
                          markKey: String(dexId),
                          dexId,
                          displayName: sp?.name ?? `#${dexId}`,
                          subtitle: `#${formatDexNumber(dexId)}${meta?.note ? ` · ${meta.note}` : ''}`,
                          access,
                          boostedShiny: meta?.boostedShiny,
                          shinyRateLabel: meta?.shinyRateLabel,
                        });
                      })}
                    </>
                  )}
                </div>
              </div>
            );
          })}
        </>
      )}
    </div>
  );
};
