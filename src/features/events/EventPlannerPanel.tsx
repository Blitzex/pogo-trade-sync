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
} from 'lucide-react';
import { POKEDEX_BY_ID, formatDexNumber } from '../../data/pokedex';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { ES_STRINGS } from '../../i18n/es';
import { copyTextToClipboard } from '../../services/storageService';
import { getTeamTheme } from '../../theme/teamTheme';
import type {
  CategoryState,
  CustomEventPlan,
  EventInterestLevel,
  EventTargetMark,
  TrainerProfile,
} from '../../types/appTypes';
import { DEFAULT_EVENTS_CATALOG, type EventTemplate } from './eventsCatalog';
import {
  autoMatchEventWithLists,
  buildEventSearchString,
  summarizeEventMarks,
  type EventMarkTag,
} from './eventPlannerEngine';
import { downloadEventCardPng } from './EventCardExporter';

interface EventPlannerPanelProps {
  profile: TrainerProfile;
  myHundo: CategoryState;
  myShiny: CategoryState;
  eventPlans: Record<string, Record<number, EventTargetMark>>;
  customEvents: CustomEventPlan[];
  onChangeEventMarks: (eventId: string, marks: Record<number, EventTargetMark>) => void;
  onChangeCustomEvents: (next: CustomEventPlan[]) => void;
  onToast: (msg: string) => void;
}

const INTEREST_OPTIONS: { id: EventInterestLevel; label: string; style: string }[] = [
  { id: 'priority', label: 'Prioridad', style: 'bg-amber-500/20 text-amber-400 border-amber-500/45' },
  { id: 'interested', label: 'Interesa', style: 'bg-sky-500/20 text-sky-300 border-sky-500/45' },
  { id: 'skip', label: 'Paso', style: 'bg-zinc-200/60 text-zinc-500 border-transparent' },
];

const TAG_OPTIONS: EventMarkTag[] = ['100%', 'Shiny', 'Shundo', 'PvP', 'XXL'];

export const EventPlannerPanel: React.FC<EventPlannerPanelProps> = ({
  profile,
  myHundo,
  myShiny,
  eventPlans,
  customEvents,
  onChangeEventMarks,
  onChangeCustomEvents,
  onToast,
}) => {
  const allEvents: EventTemplate[] = useMemo(
    () => [
      ...DEFAULT_EVENTS_CATALOG,
      ...customEvents.map((c) => ({
        id: c.id,
        name: c.name,
        dateRange: c.dateRange,
        category: 'custom' as const,
        sections: c.sections,
      })),
    ],
    [customEvents]
  );

  const [selectedEventId, setSelectedEventId] = useState<string>(allEvents[0]?.id ?? 'go-tour-alola-2027');
  const [hasTicket, setHasTicket] = useState<boolean>(false);
  const [autoCrossEnabled, setAutoCrossEnabled] = useState<boolean>(true);
  const [creatingEvent, setCreatingEvent] = useState(false);
  const [newName, setNewName] = useState('');
  const [newDates, setNewDates] = useState('');
  const [newDexList, setNewDexList] = useState('');

  const activeEvent = allEvents.find((e) => e.id === selectedEventId) ?? allEvents[0];
  const savedMarks = eventPlans[activeEvent.id] ?? {};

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

  const setMarkInterest = (dexId: number, interest: EventInterestLevel) => {
    const prev = marks[dexId] ?? { dexId, interest: 'interested', tags: [] };
    onChangeEventMarks(activeEvent.id, {
      ...marks,
      [dexId]: { ...prev, interest },
    });
  };

  const toggleMarkTag = (dexId: number, tag: EventMarkTag) => {
    const prev = marks[dexId] ?? { dexId, interest: 'priority', tags: [] };
    const has = prev.tags.includes(tag);
    const nextTags = has ? prev.tags.filter((t) => t !== tag) : [...prev.tags, tag];
    onChangeEventMarks(activeEvent.id, {
      ...marks,
      [dexId]: { ...prev, tags: nextTags },
    });
  };

  const handleAutoCrossMatch = () => {
    const matched = autoMatchEventWithLists(activeEvent, myHundo, myShiny, marks);
    onChangeEventMarks(activeEvent.id, matched);
    const s = summarizeEventMarks(activeEvent, matched);
    onToast(`Cruzado con tus listas: ${s.priority} prioridades detectadas`);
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

  return (
    <div className="space-y-3.5">
      {/* Header + Event Selector */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div className="flex items-center gap-2">
            <div className="w-9 h-9 rounded-2xl bg-violet-500/20 text-violet-400 flex items-center justify-center shrink-0">
              <Calendar className="w-5 h-5" />
            </div>
            <div>
              <div className="text-sm font-black text-zinc-900">Planificador de Eventos</div>
              <div className="text-[11px] text-zinc-500">
                Cruza hábitats y raids con tus faltantes 100% y Shiny
              </div>
            </div>
          </div>

          <button
            type="button"
            onClick={() => setCreatingEvent((v) => !v)}
            className="px-3 py-1.5 rounded-full bg-zinc-100 text-xs font-bold text-zinc-800 flex items-center gap-1"
          >
            <Plus className="w-3.5 h-3.5" />
            Nuevo
          </button>
        </div>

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
                  : 'bg-zinc-100 border-transparent text-zinc-600'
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
            className="p-3 rounded-2xl bg-zinc-100/80 space-y-2 border border-zinc-200/70"
          >
            <input
              type="text"
              value={newName}
              onChange={(e) => setNewName(e.target.value)}
              placeholder="Nombre del evento (ej: Día Comunidad Mayo)"
              className="w-full px-3 py-2 rounded-xl bg-white text-xs text-zinc-900"
            />
            <input
              type="text"
              value={newDates}
              onChange={(e) => setNewDates(e.target.value)}
              placeholder="Fecha y horario (ej: Domingo 14:00–17:00)"
              className="w-full px-3 py-2 rounded-xl bg-white text-xs text-zinc-900"
            />
            <input
              type="text"
              value={newDexList}
              onChange={(e) => setNewDexList(e.target.value)}
              placeholder="Números de Pokédex separados por comas (ej: 25, 133, 443, 800)"
              className="w-full px-3 py-2 rounded-xl bg-white text-xs font-mono text-zinc-900"
            />
            <button
              type="submit"
              className="w-full py-2 rounded-full team-btn text-xs font-extrabold"
            >
              Crear evento personalizado
            </button>
          </form>
        )}

        {/* Global Gratis vs. Entrada Bonus Block + Live Ticket Toggle */}
        {activeEvent.bonuses && (
          <div className="p-3 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <div className="text-[11px] font-black text-zinc-900 flex items-center gap-1.5">
                <Ticket className="w-3.5 h-3.5 team-text shrink-0" />
                {ES_STRINGS.events.bonusBlockTitle} · {activeEvent.dateRange}
              </div>
              <label className="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-white border border-zinc-200/80 text-[11px] font-extrabold text-zinc-900 cursor-pointer shrink-0">
                <input
                  type="checkbox"
                  checked={hasTicket}
                  onChange={(e) => setHasTicket(e.target.checked)}
                  className="accent-emerald-500 w-3.5 h-3.5"
                />
                {ES_STRINGS.events.haveTicketToggle}
              </label>
            </div>

            <div className="px-2.5 py-1.5 rounded-xl bg-amber-500/15 border border-amber-500/30 text-[11px] font-bold text-amber-500 flex items-center justify-between gap-2">
              <span>{ES_STRINGS.events.shinyRateGeneral}:</span>
              <span className="text-right font-mono text-[10.5px]">
                {hasTicket ? activeEvent.bonuses.ticketShinyRate : activeEvent.bonuses.freeShinyRate}
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
              <div className="p-2.5 rounded-xl bg-white/60 border border-zinc-200/60 space-y-1">
                <div className="text-[10px] font-black uppercase tracking-wider text-emerald-500">
                  {ES_STRINGS.events.freeBonuses}
                </div>
                <ul className="space-y-1 text-zinc-600 list-disc pl-3.5">
                  {activeEvent.bonuses.free.map((b, i) => (
                    <li key={i}>{b}</li>
                  ))}
                </ul>
              </div>
              <div
                className={`p-2.5 rounded-xl border space-y-1 transition ${
                  hasTicket
                    ? 'bg-violet-500/12 border-violet-500/40'
                    : 'bg-zinc-200/50 border-zinc-200/60 opacity-65'
                }`}
              >
                <div className="text-[10px] font-black uppercase tracking-wider text-violet-400">
                  {ES_STRINGS.events.ticketBonuses} {hasTicket ? '· Activo' : '· Inactivo'}
                </div>
                <ul className="space-y-1 text-zinc-600 list-disc pl-3.5">
                  {activeEvent.bonuses.ticket.map((b, i) => (
                    <li key={i}>{b}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}

        {/* Action Toolbar + Auto-Crossmatch Toggle */}
        <div className="flex flex-wrap items-center gap-1.5">
          <label className="flex items-center gap-1.5 px-3 py-2 rounded-full bg-zinc-100 text-[11px] font-extrabold text-zinc-800 cursor-pointer">
            <input
              type="checkbox"
              checked={autoCrossEnabled}
              onChange={(e) => setAutoCrossEnabled(e.target.checked)}
              className="accent-emerald-500 w-3.5 h-3.5"
            />
            <Wand2 className="w-3.5 h-3.5 team-text shrink-0" />
            {ES_STRINGS.events.crossmatchToggle}
          </label>
          <button
            type="button"
            onClick={handleAutoCrossMatch}
            disabled={activeEvent.awaitingOfficialInfo}
            className="py-2 px-3 rounded-full team-btn text-xs font-extrabold flex items-center justify-center gap-1 disabled:opacity-50"
          >
            Guardar cruce
          </button>
          <button
            type="button"
            onClick={() => void handleCopyPrioritySearch()}
            disabled={activeEvent.awaitingOfficialInfo}
            className="py-2 px-3 rounded-full bg-zinc-100 text-xs font-bold text-zinc-800 flex items-center gap-1 disabled:opacity-50"
          >
            <Copy className="w-3.5 h-3.5" />
            Filtro ({summary.priority})
          </button>
          <button
            type="button"
            onClick={() => void handleExportPng()}
            disabled={activeEvent.awaitingOfficialInfo}
            className="py-2 px-3 rounded-full bg-zinc-100 text-xs font-bold text-zinc-800 flex items-center gap-1 disabled:opacity-50"
          >
            <Download className="w-3.5 h-3.5" />
            PNG
          </button>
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
            <div className="p-2 rounded-2xl bg-amber-500/15 text-amber-400">
              🔥 {summary.priority} Prioridad
            </div>
            <div className="p-2 rounded-2xl bg-sky-500/15 text-sky-300">
              ⭐ {summary.interested} Interesa
            </div>
            <div className="p-2 rounded-2xl bg-zinc-100 text-zinc-500">
              ✓ {summary.skip} Paso
            </div>
          </div>
        )}
      </div>

      {/* Official Wait State for GO Fest Global / Wild Area */}
      {activeEvent.awaitingOfficialInfo && (
        <div className="soft-card rounded-3xl p-6 text-center space-y-2 border border-amber-500/30">
          <div className="w-10 h-10 rounded-2xl bg-amber-500/15 text-amber-400 flex items-center justify-center mx-auto">
            <Clock className="w-5 h-5" />
          </div>
          <div className="text-sm font-black text-zinc-900">{ES_STRINGS.events.officialWaitBadge}</div>
          <p className="text-xs text-zinc-500 leading-relaxed max-w-sm mx-auto">
            {activeEvent.officialStatusNote || ES_STRINGS.events.officialWaitHint}
          </p>
        </div>
      )}

      {/* Sections */}
      {activeEvent.sections.map((section) => {
        const sectionRequiresTicket = section.access === 'ticket';
        return (
          <div
            key={section.id}
            className={`soft-card rounded-3xl p-4 space-y-2.5 ${
              sectionRequiresTicket && !hasTicket ? 'opacity-65' : ''
            }`}
          >
            <div className="flex items-start justify-between gap-2">
              <div className="min-w-0">
                <div className="text-xs font-extrabold uppercase tracking-wider text-zinc-500 flex items-center gap-1.5">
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
              {section.dexIds.map((dexId) => {
                const sp = POKEDEX_BY_ID.get(dexId);
                const meta = section.pokemonMeta?.[dexId];
                const access = meta?.access ?? section.access ?? 'free';
                const lockedByTicket = access === 'ticket' && !hasTicket;
                const mark = marks[dexId] ?? { dexId, interest: 'interested', tags: [] };
                return (
                  <div
                    key={`${section.id}-${dexId}`}
                    className={`p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-2 ${
                      lockedByTicket ? 'opacity-65' : ''
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2">
                      <div className="flex items-center gap-2 min-w-0">
                        <CreatureAvatar dexId={dexId} name={sp?.name ?? ''} size="sm" />
                        <div className="min-w-0">
                          <div className="flex items-center gap-1.5 flex-wrap">
                            <span className="text-xs font-black text-zinc-900 truncate">
                              {sp?.name ?? `#${dexId}`}
                            </span>
                            <span
                              className={`px-1.5 py-0.5 rounded-full text-[9px] font-extrabold ${
                                access === 'ticket'
                                  ? 'bg-violet-500/20 text-violet-400'
                                  : access === 'exclusive'
                                  ? 'bg-rose-500/20 text-rose-400'
                                  : 'bg-emerald-500/15 text-emerald-500'
                              }`}
                            >
                              {access === 'ticket'
                                ? ES_STRINGS.events.tagTicket
                                : access === 'exclusive'
                                ? ES_STRINGS.events.tagExclusive
                                : ES_STRINGS.events.tagFree}
                            </span>
                            {(meta?.boostedShiny || (hasTicket && access !== 'free')) && (
                              <span className="px-1.5 py-0.5 rounded-full bg-amber-500/20 text-amber-500 text-[9px] font-extrabold">
                                ★ {meta?.shinyRateLabel || 'Shiny ↑'}
                              </span>
                            )}
                          </div>
                          <div className="text-[10px] font-mono text-zinc-500">
                            #{formatDexNumber(dexId)}
                            {meta?.note ? ` · ${meta.note}` : ''}
                          </div>
                        </div>
                      </div>

                      <div className="flex items-center gap-1 shrink-0">
                        {INTEREST_OPTIONS.map((opt) => (
                          <button
                            key={opt.id}
                            type="button"
                            onClick={() => setMarkInterest(dexId, opt.id)}
                            className={`px-2 py-1 rounded-full text-[10px] font-extrabold border transition ${
                              mark.interest === opt.id
                                ? opt.style
                                : 'bg-zinc-100/70 text-zinc-400 border-transparent'
                            }`}
                          >
                            {opt.label}
                          </button>
                        ))}
                      </div>
                    </div>

                    {/* Optional target tags including Objetivo Shundo */}
                    <div className="flex flex-wrap items-center gap-1 pl-1">
                      {TAG_OPTIONS.map((t) => {
                        const active = mark.tags.includes(t);
                        return (
                          <button
                            key={t}
                            type="button"
                            onClick={() => toggleMarkTag(dexId, t)}
                            className={`px-2 py-0.5 rounded-full text-[10px] font-bold border ${
                              active
                                ? t === 'Shundo'
                                  ? 'bg-amber-400/25 border-amber-400/60 text-amber-400'
                                  : 'team-pill-active'
                                : 'bg-zinc-100/70 text-zinc-500 border-transparent'
                            }`}
                          >
                            {t === 'Shundo' ? '★ Shundo' : t}
                          </button>
                        );
                      })}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        );
      })}
    </div>
  );
};
