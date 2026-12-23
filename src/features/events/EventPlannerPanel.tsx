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
} from 'lucide-react';
import { POKEDEX_BY_ID, formatDexNumber } from '../../data/pokedex';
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
  getUnownMarkKey,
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
  onChangePlayedEvents,
  onChangeCustomEvents,
  onToast,
}) => {
  const [viewMode, setViewMode] = useState<'planner' | 'history'>('planner');
  const [refreshingCatalog, setRefreshingCatalog] = useState(false);
  const [lastCatalogSyncLabel, setLastCatalogSyncLabel] = useState<string | null>(null);
  const [remoteEvents, setRemoteEvents] = useState<EventTemplate[]>(() =>
    loadCachedRemoteEventsSync()
  );

  const allEvents: EventTemplate[] = useMemo(
    () => [
      ...mergeCatalogEvents(DEFAULT_EVENTS_CATALOG, remoteEvents),
      ...customEvents.map((c) => ({
        id: c.id,
        name: c.name,
        dateRange: c.dateRange,
        category: 'custom' as const,
        sections: c.sections,
      })),
    ],
    [customEvents, remoteEvents]
  );

  const [selectedEventId, setSelectedEventId] = useState<string>(allEvents[0]?.id ?? 'go-tour-alola-2027');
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

  const activeEvent = allEvents.find((e) => e.id === selectedEventId) ?? allEvents[0];
  const savedMarks = eventPlans[activeEvent.id] ?? {};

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
      autoCrossEnabled && !activeEvent.awaitingOfficialInfo
        ? autoMatchEventWithLists(activeEvent, myHundo, myShiny, savedMarks)
        : savedMarks,
    [autoCrossEnabled, activeEvent, myHundo, myShiny, savedMarks]
  );

  useEffect(() => {
    if (!allEvents.some((e) => e.id === selectedEventId) && allEvents[0]) {
      setSelectedEventId(allEvents[0].id);
    }
  }, [allEvents, selectedEventId]);

  const summary = useMemo(() => summarizeEventMarks(activeEvent, marks), [activeEvent, marks]);

  const setMarkInterest = (markKey: string, dexId: number, interest: EventInterestLevel) => {
    const prev = marks[markKey] ?? { dexId, interest: 'interested', tags: [] };
    onChangeEventMarks(activeEvent.id, {
      ...savedMarks,
      [markKey]: { ...prev, dexId, interest },
    });
  };

  const toggleMarkTag = (markKey: string, dexId: number, tag: EventMarkTag) => {
    const prev = marks[markKey] ?? { dexId, interest: 'interested', tags: [] };
    const has = prev.tags.includes(tag);
    const nextTags = has ? prev.tags.filter((t) => t !== tag) : [...prev.tags, tag];
    onChangeEventMarks(activeEvent.id, {
      ...savedMarks,
      [markKey]: { ...prev, dexId, tags: nextTags },
    });
  };

  const handleAutoCrossMatch = () => {
    const matched = autoMatchEventWithLists(activeEvent, myHundo, myShiny, savedMarks);
    onChangeEventMarks(activeEvent.id, matched);
    const s = summarizeEventMarks(activeEvent, matched);
    onToast(`Cruzado con tus listas: ${s.interested} interesan · ${s.priority} prioridades`);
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
    if (!onChangePlayedEvents) return;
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
    unownLetter?: string;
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
      unownLetter,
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
          {unownLetter ? (
            <div className="w-10 h-10 rounded-xl bg-violet-500/18 border border-violet-500/35 text-violet-400 flex items-center justify-center font-black text-base shrink-0">
              {unownLetter}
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
                onClick={() => toggleMarkTag(markKey, dexId, t)}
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

      {/* VIEW 1: PLANIFICADOR */}
      {viewMode === 'planner' && (
        <>
          {/* Header + Event Selector */}
          <div className="soft-card rounded-3xl p-4 space-y-3 luxury-accent-border">
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-2 min-w-0">
                <div className="w-9 h-9 rounded-2xl bg-violet-500/20 text-violet-400 flex items-center justify-center shrink-0">
                  <Calendar className="w-5 h-5" />
                </div>
                <div className="min-w-0">
                  <div className="text-sm font-black text-zinc-900">Planificador de Eventos</div>
                  <div className="text-[11px] text-zinc-500">
                    Cruza hábitats, Unown y raids con tus listas
                  </div>
                </div>
              </div>

              <div className="flex items-center gap-1.5 shrink-0">
                <button
                  type="button"
                  onClick={() => void handleManualRefreshEventData()}
                  disabled={refreshingCatalog}
                  title="Buscar nuevos detalles oficiales del evento"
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

            {/* Event Pills */}
            <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
              {allEvents.map((ev) => (
                <button
                  key={ev.id}
                  type="button"
                  onClick={() => setSelectedEventId(ev.id)}
                  className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-bold border transition ${
                    ev.id === activeEvent.id
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-zinc-200 text-zinc-700'
                  }`}
                >
                  {ev.name}
                </button>
              ))}
            </div>

            {/* Custom Event Form */}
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

            {/* Global Gratis vs. Entrada Bonus Block (collapsible to save vertical space!) */}
            {activeEvent.bonuses && (
              <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200 space-y-2.5">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <button
                    type="button"
                    onClick={() => setBonusesExpanded((v) => !v)}
                    aria-expanded={bonusesExpanded}
                    className="flex-1 min-w-0 text-left text-[11px] font-black text-zinc-900 flex items-center gap-1.5"
                  >
                    <Ticket className="w-3.5 h-3.5 team-text shrink-0" />
                    <span className="truncate">
                      {ES_STRINGS.events.bonusBlockTitle} · {activeEvent.dateRange}
                    </span>
                    <span className="ml-auto inline-flex items-center gap-0.5 px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-700 text-[10px] font-bold shrink-0">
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
                Guardar cruce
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
                    setSelectedEventId(DEFAULT_EVENTS_CATALOG[0].id);
                    onToast('Evento personalizado eliminado');
                  }}
                  aria-label="Eliminar evento personalizado"
                  className="p-2 rounded-full bg-rose-100 text-rose-700"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* Summary Counters */}
            {!activeEvent.awaitingOfficialInfo && (
              <div className="grid grid-cols-3 gap-2 text-center text-[11px] font-bold">
                <div className="p-2 rounded-2xl bg-amber-500/15 border border-amber-500/30 text-amber-400">
                  🔥 {summary.priority} Prioridad
                </div>
                <div className="p-2 rounded-2xl bg-sky-500/15 border border-sky-500/30 text-sky-400">
                  ⭐ {summary.interested} Interesa
                </div>
                <div className="p-2 rounded-2xl bg-rose-500/15 border border-rose-500/30 text-rose-400">
                  ✕ {summary.skip} Paso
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
                placeholder="Notas del día (ej: jugado en Retiro con Escopeta, salió Poipole ★...)"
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
                      <Sparkles className="w-3.5 h-3.5 team-text shrink-0" />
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

                <div className="space-y-2">
                  {unownLetters && unownLetters.length > 0
                    ? unownLetters.map((letter) => {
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
                    : section.dexIds.map((dexId) => {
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
                </div>
              </div>
            );
          })}
        </>
      )}
    </div>
  );
};
