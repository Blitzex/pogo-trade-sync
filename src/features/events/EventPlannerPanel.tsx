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
  Globe,
} from 'lucide-react';
import {
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesNameById,
  getPokemonSpriteUrl,
} from '../../data/pokedex';
import { getSpeciesLocationHint } from '../../data/regionalLocations';
import { getFormVariantsForDex } from '../../data/pokemonCombatStats';
import { UNOWN_ALPHABET, getFormAssetUrl, getSpeciesSpriteForNotes } from '../../data/pokemonForms';
import { DEFAULT_COSTUMES, getCostumeIconUrl } from '../../data/costumes';
import { getV4UnownSpriteUrl, isV4SpritesEnabled } from '../../services/v4SpritesFlagService';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { REGION_VISUAL_THEMES } from '../../components/PokedexGrid';
import { analyzeRaidBoss } from '../raids/raidEngine';
import { getDateLocale, useI18n } from '../../i18n/useI18n';
import {
  translateDateRangeText,
  translateEventSpawnName,
  translateEventText,
  translateRegionalLocationText,
} from '../../i18n/dynamicTranslator';
import { copyTextToClipboard } from '../../services/storageService';
import {
  loadCachedRemoteEventsSync,
  mergeCatalogEvents,
  refreshDataCatalog,
  subscribeDataCatalogUpdates,
} from '../../services/dataCatalogService';
import { getTeamTheme } from '../../theme/teamTheme';
import type {
  AppLanguage,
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

const INTEREST_OPTIONS: {
  id: EventInterestLevel;
  labelEs: string;
  labelEn: string;
  labelJa: string;
  style: string;
}[] = [
  {
    id: 'priority',
    labelEs: '🔥 Prioridad',
    labelEn: '🔥 Priority',
    labelJa: '🔥 最優先',
    style: 'bg-amber-500/22 text-amber-400 border-amber-500/60 shadow-xs',
  },
  {
    id: 'interested',
    labelEs: '⭐ Interesa',
    labelEn: '⭐ Interested',
    labelJa: '⭐ 気になる',
    style: 'bg-sky-500/22 text-sky-400 border-sky-500/60 shadow-xs',
  },
  {
    id: 'skip',
    labelEs: '✕ Paso',
    labelEn: '✕ Skip',
    labelJa: '✕ スキップ',
    style: 'bg-rose-500/20 text-rose-400 border-rose-500/55 shadow-xs',
  },
];

const TAG_OPTIONS: EventMarkTag[] = ['100%', 'Shiny', 'Shundo', 'PvP', 'XXL'];

const EN_EVENT_CATALOG_COPY: Record<string, string> = {
  '4 hábitats rotativos cada hora (Melemele, Akala, Ula-Ula, Poni)':
    '4 hourly rotating habitats (Melemele, Akala, Ula-Ula, Poni)',
  'Debut variocolor de Código Cero / Silvally y nuevos disfraces de Pikachu (Elio y Selene)':
    'Shiny debut of Type: Null / Silvally and new Pikachu costumes (Elio & Selene)',
  '1/2 distancia de eclosión en Huevos de 2, 5 y 10 km (Oricorio y Comfey)':
    '1/2 Hatch Distance on 2, 5, and 10 km Eggs (Oricorio & Comfey)',
  'Hasta 6 intercambios especiales por día y 1/2 coste de Polvos Estelares':
    'Up to 6 Special Trades per day and 1/2 Stardust cost',
  'Probabilidad de variocolor potenciada en salvajes, Incienso e Incursiones':
    'Boosted Shiny odds in the wild, Incense, and Raids',
  'Investigación Magistral: Poipole variocolor garantizado':
    'Masterwork Research: Guaranteed Shiny Poipole',
  'Unown A, L, M, N, O, S, U atraídos por Incienso con ratio variocolor potenciado':
    'Unown A, L, M, N, O, S, U attracted to Incense with boosted Shiny odds',
  'Encuentros adicionales exclusivos y bonificación de Caramelos ++ en Incursiones':
    'Exclusive bonus encounters and extra Candy XL in Raids',
  'Estándar (~1/512 · 1/20 en Incursiones 5★)':
    'Standard (~1/512 · 1/20 in 5★ Raids)',
  'Potenciada (~1/64–1/128 general · 1/20 en 5★)':
    'Boosted (~1/64–1/128 overall · 1/20 in 5★)',
  'Código Cero/Silvally shiny, 4 disfraces nuevos de Pikachu (Raids 1★) y Poipole shiny (entrada)':
    'Shiny Type: Null/Silvally, 4 new Pikachu costumes (1★ Raids), and Shiny Poipole (ticket)',
  'Disfraz nuevo Tour Alola (Sol/Luna) · Raids 1★':
    'New Alola Tour costume (Sun/Moon) · 1★ Raids',
  'Disfraz nuevo Tour Alola (Ultrasol) · Raids 1★':
    'New Alola Tour costume (Ultra Sun) · 1★ Raids',
  'Disfraz nuevo Tour Alola (Ultraluna) · Raids 1★':
    'New Alola Tour costume (Ultra Moon) · 1★ Raids',
  'Debut Shiny': 'Shiny Debut',
  'Evolución Código Cero': 'Type: Null Evolution',
  'Poipole ★ (Con entrada)': 'Poipole ★ (Ticket)',
  'Probabilidad ~5–10 % de los Rockruff (salvaje, raids 1★ y tareas)':
    '~5–10% chance among Rockruff (wild, 1★ raids & tasks)',
  'Rockruff Normal (Diurno / Nocturno)': 'Standard Rockruff (Midday / Midnight)',
  'Forma Alola': 'Alolan Form',
  'Oricorio (4 estilos), Comfey, Turtonator, Drampa y Togedemaru':
    'Oricorio (4 styles), Comfey, Turtonator, Drampa & Togedemaru',
  'Huevos · 4 estilos': 'Eggs · 4 styles',
  '1/64 (Entrada)': '1/64 (Ticket)',
  'Incienso · Letra de evento': 'Incense · Event letter',
  'Esperando información oficial. Se actualizará automáticamente en cuanto se anuncien los hábitats, incursiones y exclusivos del próximo GO Fest Global.':
    'Awaiting official info. Will auto-update as soon as habitats, raids, and exclusives for the next GO Fest Global are announced.',
  'Hábitats globales y rotaciones abiertas a todos los entrenadores (pendiente de anuncio oficial)':
    'Global habitats and rotations open to all trainers (pending official announcement)',
  'Probabilidad de shiny potenciada, Investigación Especial y spawns exclusivos de Incienso (pendiente de anuncio oficial)':
    'Boosted Shiny odds, Special Research, and exclusive Incense spawns (pending official announcement)',
  'Por confirmar (potenciada con entrada)': 'TBA (boosted with ticket)',
  'Esperando información oficial. Mantendrá soporte completo para Pokémon Formidables (Mighty), exclusivos con entrada y Combates Max en cuanto se publique el anuncio.':
    'Awaiting official info. Will include full support for Mighty Pokémon, ticketed exclusives, and Max Battles once officially announced.',
  'Pokémon Formidables (Mighty) y Safari Balls en el evento global (pendiente de anuncio oficial)':
    'Mighty Pokémon and Safari Balls during the global event (pending official announcement)',
  'Mayor probabilidad variocolor, Formidables adicionales y recompensas exclusivas (pendiente de anuncio oficial)':
    'Boosted Shiny odds, extra Mighty Pokémon, and exclusive rewards (pending official announcement)',
};

function localizeCustomEntryDisplayName(
  dexId: number,
  rawName: string,
  lang: AppLanguage
): string {
  const baseSp = POKEDEX_BY_ID.get(dexId)?.name ?? '';
  const localizedSp = getLocalizedSpeciesNameById(dexId, lang, baseSp);
  return translateEventSpawnName(rawName, lang, baseSp, localizedSp);
}

function localizeEventCopy(raw: string, lang: AppLanguage): string {
  if (!raw) return raw;
  const exact = EN_EVENT_CATALOG_COPY[raw];
  if (lang === 'en' && exact) return exact;
  const direct = translateEventText(raw, lang);
  if (direct.includes(' · ')) {
    return direct
      .split(' · ')
      .map((part) => {
        if (lang === 'en' && EN_EVENT_CATALOG_COPY[part]) return EN_EVENT_CATALOG_COPY[part];
        return translateEventText(part, lang);
      })
      .join(' · ');
  }
  return direct;
}

function resolveV4CustomEventSprite(
  dexId: number,
  displayName: string,
  customIconFile?: string,
  customIconUrl?: string
): string {
  if (customIconFile) {
    const exactByFile = DEFAULT_COSTUMES.find((c) => c.iconFile === customIconFile);
    if (exactByFile) {
      return getCostumeIconUrl(exactByFile, false) ?? getPokemonSpriteUrl(dexId, false);
    }
  }
  const hint = normalizeToken(`${displayName} ${customIconUrl ?? ''}`);
  const dexCostumes = DEFAULT_COSTUMES.filter((c) => c.dexId === dexId);
  if (dexCostumes.length > 0) {
    const keywordMatch =
      (hint.includes('chistera') || hint.includes('top hat')
        ? dexCostumes.find((c) => normalizeToken(c.costumeName).includes('chistera') || c.id.includes('jan-2023'))
        : undefined) ??
      (hint.includes('lazo') || hint.includes('ribbon') || hint.includes('bow')
        ? dexCostumes.find((c) => normalizeToken(c.costumeName).includes('lazo') || c.id.includes('jan-2024'))
        : undefined) ??
      (hint.includes('ano nuevo') || hint.includes('new year')
        ? dexCostumes.find((c) => normalizeToken(c.eventHint).includes('ano nuevo') || c.id.includes('jan-2022'))
        : undefined) ??
      (hint.includes('fiesta') || hint.includes('party')
        ? dexCostumes.find((c) => normalizeToken(c.costumeName).includes('fiesta') || c.id.includes('jan-2020'))
        : undefined) ??
      (hint.includes('invernal') || hint.includes('winter')
        ? dexCostumes.find((c) => c.id.includes('winter') || normalizeToken(c.costumeName).includes('invierno'))
        : undefined) ??
      (hint.includes('festivo') || hint.includes('navid') || hint.includes('holiday') || hint.includes('santa')
        ? dexCostumes.find((c) => c.id.includes('holiday') || normalizeToken(c.costumeName).includes('navid'))
        : undefined) ??
      (hint.includes('flores') || hint.includes('flower crown')
        ? dexCostumes.find((c) => normalizeToken(c.costumeName).includes('corona de flores'))
        : undefined) ??
      (hint.includes('bruja') || hint.includes('witch')
        ? dexCostumes.find((c) => normalizeToken(c.costumeName).includes('bruja'))
        : undefined) ??
      (hint.includes('halloween')
        ? dexCostumes.find((c) => c.id.includes('halloween') || c.id.includes('fall'))
        : undefined);
    if (keywordMatch) {
      return getCostumeIconUrl(keywordMatch, false) ?? getPokemonSpriteUrl(dexId, false);
    }
  }
  const regionalNote = hint.includes('alola')
    ? 'alola'
    : hint.includes('galar')
      ? 'galar'
      : hint.includes('hisui')
        ? 'hisui'
        : hint.includes('paldea')
          ? 'paldea'
          : hint.includes('origen') || hint.includes('origin')
            ? 'origen'
            : null;
  return regionalNote
    ? getSpeciesSpriteForNotes(dexId, [regionalNote], false)
    : getPokemonSpriteUrl(dexId, false);
}

function isRaidSection(section: { id: string; title: string }): boolean {
  const hay = normalizeToken(`${section.id} ${section.title}`);
  return /\b(raid|raids|incursion|incursiones|megaincursion|megaincursiones|mega)\b/.test(hay);
}

function isEggHint(text?: string): boolean {
  if (!text) return false;
  const hay = normalizeToken(text);
  return /\b(huevo|huevos|egg|eggs|eclosion|hatch)\b/.test(hay);
}

function isEggSection(section: { id: string; title: string }): boolean {
  return isEggHint(`${section.id} ${section.title}`);
}

function getRaidHundoCpPair(
  dexId: number,
  displayName?: string,
  markKey?: string
): { lv20: number; lv25: number } | null {
  const variants = getFormVariantsForDex(dexId);
  let formId: string | undefined;
  if (variants.length > 0 && (displayName || markKey)) {
    const hint = normalizeToken(`${displayName ?? ''} ${markKey ?? ''}`);
    // In Mega Raids the post-raid catch encounter is always the base non-Mega species!
    const isMegaEncounter = hint.includes('mega');
    if (!isMegaEncounter) {
      const matched = variants.find((v) => {
        const fid = normalizeToken(v.formId);
        const lbl = normalizeToken(v.label);
        if (fid.includes('mega')) return false;
        if (fid && hint.includes(fid)) return true;
        const tokens = lbl.split(/\s+/).filter((w) => w.length >= 4 && w !== 'forma');
        return tokens.some((tok) => hint.includes(tok));
      });
      formId = matched?.formId;
    }
  }
  const analysis = analyzeRaidBoss(dexId, formId);
  if (!analysis || analysis.lv20HundoCp <= 0) return null;
  return { lv20: analysis.lv20HundoCp, lv25: analysis.lv25HundoCp };
}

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
  const { lang, isEn, t, strings } = useI18n();
  const [viewMode, setViewMode] = useState<'planner' | 'history'>('planner');
  const [refreshingCatalog, setRefreshingCatalog] = useState(false);
  const [lastCatalogSync, setLastCatalogSync] = useState<
    { kind: 'today' } | { kind: 'checked'; time: string } | null
  >(null);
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
  const [ticketsByEvent, setTicketsByEvent] = useState<Record<string, boolean>>(() => {
    try {
      if (typeof localStorage === 'undefined') return {};
      const raw = localStorage.getItem('tradesync_event_tickets_v1');
      if (!raw) return {};
      const parsed = JSON.parse(raw) as Record<string, unknown>;
      const clean: Record<string, boolean> = {};
      for (const [k, v] of Object.entries(parsed)) {
        if (typeof v === 'boolean') clean[k] = v;
      }
      return clean;
    } catch {
      return {};
    }
  });
  const setHasTicket = (next: boolean | ((prev: boolean) => boolean)) => {
    if (!selectedEventId) return;
    setTicketsByEvent((prevMap) => {
      const curr = Boolean(prevMap[selectedEventId]);
      const resolved = typeof next === 'function' ? next(curr) : next;
      const updated = { ...prevMap, [selectedEventId]: resolved };
      try {
        if (typeof localStorage !== 'undefined') {
          const entries = Object.entries(updated).slice(-60);
          localStorage.setItem(
            'tradesync_event_tickets_v1',
            JSON.stringify(Object.fromEntries(entries))
          );
        }
      } catch {
        // ignore storage quota errors
      }
      return updated;
    });
  };
  const [bonusesExpanded, setBonusesExpanded] = useState<boolean>(false);
  const [autoCrossEnabled, setAutoCrossEnabled] = useState<boolean>(true);
  const [interestFiltersByEvent, setInterestFiltersByEvent] = useState<
    Record<string, 'all' | 'wanted' | 'priority'>
  >(() => {
    try {
      if (typeof localStorage === 'undefined') return {};
      const raw = localStorage.getItem('tradesync_event_interest_filters_v1');
      if (!raw) return {};
      const parsed = JSON.parse(raw) as Record<string, unknown>;
      const clean: Record<string, 'all' | 'wanted' | 'priority'> = {};
      for (const [k, v] of Object.entries(parsed)) {
        if (v === 'all' || v === 'wanted' || v === 'priority') clean[k] = v;
      }
      return clean;
    } catch {
      return {};
    }
  });
  const interestFilter: 'all' | 'wanted' | 'priority' = selectedEventId
    ? interestFiltersByEvent[selectedEventId] ?? 'all'
    : 'all';
  const setInterestFilter = (
    next:
      | 'all'
      | 'wanted'
      | 'priority'
      | ((prev: 'all' | 'wanted' | 'priority') => 'all' | 'wanted' | 'priority')
  ) => {
    if (!selectedEventId) return;
    setInterestFiltersByEvent((prevMap) => {
      const curr = prevMap[selectedEventId] ?? 'all';
      const resolved = typeof next === 'function' ? next(curr) : next;
      const updated = { ...prevMap, [selectedEventId]: resolved };
      try {
        if (typeof localStorage !== 'undefined') {
          const entries = Object.entries(updated).slice(-60);
          localStorage.setItem(
            'tradesync_event_interest_filters_v1',
            JSON.stringify(Object.fromEntries(entries))
          );
        }
      } catch {
        // ignore storage quota errors
      }
      return updated;
    });
  };
  const [collapsedSections, setCollapsedSections] = useState<Record<string, boolean>>({});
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

  // Only show the green "Gratis" badge & Ticket toggle when the event actually has a paid/ticketed counterpart
  const eventHasPaidPart = useMemo(() => {
    if (!activeEvent) return false;
    if ((activeEvent.bonuses?.ticket?.length ?? 0) > 0) return true;
    return activeEvent.sections.some(
      (s) =>
        s.access === 'ticket' ||
        s.access === 'exclusive' ||
        (s.customEntries ?? []).some((c) => c.access === 'ticket' || c.access === 'exclusive') ||
        Object.values(s.pokemonMeta ?? {}).some(
          (m) => m.access === 'ticket' || m.access === 'exclusive'
        )
    );
  }, [activeEvent]);
  const hasTicket = Boolean(selectedEventId && eventHasPaidPart && ticketsByEvent[selectedEventId]);

  // Automatically check DataCatalogService on mount & subscribe so Tour de Alola / upcoming events stay current
  useEffect(() => {
    const unsub = subscribeDataCatalogUpdates(() => {
      setRemoteEvents(loadCachedRemoteEventsSync());
    });
    void refreshDataCatalog().then((res) => {
      if (res.ok && res.status.source === 'cached_remote') {
        setRemoteEvents(loadCachedRemoteEventsSync());
        setLastCatalogSync({ kind: 'today' });
      }
    });
    return unsub;
  }, []);

  const handleManualRefreshEventData = async () => {
    setRefreshingCatalog(true);
    try {
      const res = await refreshDataCatalog();
      const nowTime = new Date().toLocaleTimeString(getDateLocale(lang), {
        hour: '2-digit',
        minute: '2-digit',
      });
      setLastCatalogSync({ kind: 'checked', time: nowTime });
      if (res.ok && res.status.source === 'cached_remote') {
        setRemoteEvents(loadCachedRemoteEventsSync());
      }
      const syncedMessage =
        lang === 'ja'
          ? res.message.replace(/^Base de datos actualizada\b/i, 'データベースを更新しました')
          : isEn
            ? res.message.replace(/^Base de datos actualizada\b/i, 'Database updated')
            : res.message;
      onToast(
        res.ok && res.status.source === 'cached_remote'
          ? syncedMessage
          : t(
              'Sin cambios nuevos todavía; se actualizará en cuanto se anuncien detalles oficiales.',
              'No new updates yet; it will refresh as soon as official details are announced.'
            )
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
          displayName:
            displayName || getLocalizedSpeciesNameById(dexId, lang) || `#${dexId}`,
          category: cat,
        });
      }
    } else if (liveRemovalPrompt?.markKey === markKey) {
      setLiveRemovalPrompt(null);
    }
  };

  const handleAutoCrossMatch = () => {
    if (!activeEvent) return;
    // Clear frozen manual overrides so the event stays dynamically synced with myHundo & myShiny
    const matched = autoMatchEventWithLists(activeEvent, myHundo, myShiny, {});
    onChangeEventMarks(activeEvent.id, {});
    const s = summarizeEventMarks(activeEvent, matched);
    onToast(
      t(
        `Recruzado con tus listas: ${s.interested} interesan · ${s.skip} paso`,
        `Matched with your lists: ${s.interested} interested · ${s.skip} skip`
      )
    );
  };

  const handleCopyPrioritySearch = async () => {
    const str = buildEventSearchString(summary.priorityDexIds);
    if (!str) {
      onToast(
        t('Marca al menos un Pokémon como Prioridad', 'Mark at least one Pokémon as Priority')
      );
      return;
    }
    await copyTextToClipboard(str);
    onToast(
      t(
        `Cadena de ${summary.priority} prioridades copiada`,
        `Search string for ${summary.priority} priorities copied`
      )
    );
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
    onToast(
      ok
        ? t('Infografía de evento descargada (PNG)', 'Event card downloaded (PNG)')
        : t('No se pudo generar la imagen', 'Could not generate image')
    );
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
    onToast(
      t(
        `"${activeEvent.name}" guardado en tu historial de eventos`,
        `"${localizeEventCopy(activeEvent.name, lang)}" saved to your event history`
      )
    );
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
      onToast(
        t(
          'Escribe un nombre y al menos un nº de Pokédex (ej: 25, 133, 443)',
          'Enter a name and at least one Pokédex # (e.g. 25, 133, 443)'
        )
      );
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
    onToast(t(`Evento "${name}" creado`, `Event "${name}" created`));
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
    raidCp100?: { lv20: number; lv25: number } | null;
    eggCp100?: number | null;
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
      raidCp100,
      eggCp100,
      unownLetter,
      customIconFile,
      customIconUrl,
      isBaseDexEntry = true,
    } = opts;
    const lockedByTicket = access === 'ticket' && !hasTicket;
    const mark = marks[markKey] ?? { dexId, interest: 'interested', tags: [] };
    const speciesRegion = POKEDEX_BY_ID.get(dexId)?.region ?? 'Kanto';
    const genTheme = REGION_VISUAL_THEMES[speciesRegion] ?? REGION_VISUAL_THEMES.Kanto;
    const isHighlighted = !lockedByTicket && mark.interest !== 'skip';
    const rawGeo = getSpeciesLocationHint(dexId);
    const localizedGeo = rawGeo ? translateRegionalLocationText(rawGeo, lang) : undefined;
    const cleanSubtitle = subtitle.replace(/^#\d+\s*·\s*/, '').trim();

    return (
      <div
        key={keyId}
        style={isHighlighted ? { borderColor: genTheme.borderColor } : undefined}
        className={`rounded-2xl overflow-hidden border transition ${
          isHighlighted
            ? 'bg-white shadow-xs'
            : 'bg-zinc-100/75 border-zinc-200/70 opacity-75'
        }`}
      >
        {/* Unified 3px generation gradient bar (Pokémon HOME visual grammar) */}
        {isHighlighted && (
          <div className="h-[3px] w-full shrink-0" style={{ background: genTheme.barGradient }} />
        )}

        {/* Unified tinted top header strip: ● N.° 0025 + fixed right-aligned Access & Shiny pills */}
        <div
          style={
            isHighlighted
              ? { background: genTheme.stripGradient, borderBottomColor: genTheme.borderColor }
              : undefined
          }
          className={`px-3 py-1.5 flex items-center justify-between gap-2 text-[10px] font-extrabold ${
            isHighlighted ? 'text-zinc-900 border-b' : 'bg-zinc-200/70 text-zinc-500'
          }`}
        >
          <span className="font-mono flex items-center gap-1.5 min-w-0">
            <span
              style={isHighlighted ? { background: genTheme.barGradient } : undefined}
              className={`w-2 h-2 rounded-full shrink-0 ${
                isHighlighted ? '' : 'bg-zinc-400'
              }`}
            />
            <span className="truncate">
              {t('N.°', 'No.')} {String(dexId).padStart(4, '0')}
            </span>
            {localizedGeo && (
              <span
                title={t(
                  `Exclusivo regional: ${localizedGeo}`,
                  `Regional exclusive: ${localizedGeo}`
                )}
                className="w-4 h-4 rounded-full bg-sky-500/15 border border-sky-500/30 flex items-center justify-center shrink-0"
              >
                <Globe className="w-2.5 h-2.5 text-sky-400 shrink-0" />
              </span>
            )}
          </span>
          <div className="flex items-center gap-1 shrink-0">
            {(access !== 'free' || eventHasPaidPart) && (
              <span
                className={`px-2 py-0.5 rounded-full text-[9px] font-extrabold shrink-0 ${
                  access === 'ticket'
                    ? 'bg-violet-500/20 text-violet-400 border border-violet-500/30'
                    : access === 'exclusive'
                      ? 'bg-rose-500/20 text-rose-400 border border-rose-500/30'
                      : 'bg-emerald-500/18 text-emerald-400 border border-emerald-500/30'
                }`}
              >
                {access === 'ticket'
                  ? strings.events.tagTicket
                  : access === 'exclusive'
                    ? strings.events.tagExclusive
                    : strings.events.tagFree}
              </span>
            )}
            {(boostedShiny || (hasTicket && access !== 'free')) && (
              <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 border border-amber-500/35 text-[9px] font-extrabold shrink-0 whitespace-nowrap">
                ★ {shinyRateLabel ? localizeEventCopy(shinyRateLabel, lang) : 'Shiny ↑'}
              </span>
            )}
          </div>
        </div>

        {/* Card Body */}
        <div className="p-3 space-y-2.5">
          {/* Row 1: Sprite + Localized Name + CP pill + Subtitle */}
          <div className="flex items-center gap-3">
            {unownLetter ? (() => {
              const unownEntry = UNOWN_ALPHABET.find(
                (u) => u.label.toUpperCase() === unownLetter.toUpperCase()
              );
              const unownImg = isV4SpritesEnabled()
                ? getV4UnownSpriteUrl(unownEntry?.id ?? unownLetter, false)
                : (unownEntry && getFormAssetUrl(unownEntry.iconFile, unownEntry.shinyIconFile, false)) ||
                  getPokemonSpriteUrl(201, false);
              return (
                <div className="w-14 h-14 rounded-xl bg-violet-500/12 border border-violet-500/30 flex items-center justify-center overflow-hidden shrink-0">
                  <img
                    src={unownImg}
                    alt={`Unown ${unownLetter}`}
                    loading="lazy"
                    className="w-12 h-12 object-contain scale-[1.2]"
                  />
                </div>
              );
            })() : customIconUrl || customIconFile ? (() => {
              const resolvedSrc = isV4SpritesEnabled()
                ? resolveV4CustomEventSprite(dexId, displayName, customIconFile, customIconUrl)
                : customIconUrl ||
                  (customIconFile ? getFormAssetUrl(customIconFile, null, false) : undefined) ||
                  getPokemonSpriteUrl(dexId, false);
              return (
                <div className="w-14 h-14 rounded-xl bg-zinc-100/90 border border-zinc-200/80 flex items-center justify-center overflow-hidden shrink-0">
                  <img
                    src={resolvedSrc}
                    alt={displayName}
                    loading="lazy"
                    className="w-12 h-12 object-contain"
                    onError={(e) => {
                      const fb = getPokemonSpriteUrl(dexId, false);
                      if (e.currentTarget.src !== fb) e.currentTarget.src = fb;
                    }}
                  />
                </div>
              );
            })() : (
              <CreatureAvatar dexId={dexId} name={displayName} size="md" />
            )}
            <div className="min-w-0 flex-1 space-y-1">
              <div className="text-[13px] font-extrabold text-zinc-900 leading-snug">
                {displayName}
              </div>
              {maxCp100 && maxCp100 > 0 && (
                <div>
                  <span className="inline-block px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 border border-indigo-500/30 text-[9.5px] font-extrabold font-mono">
                    {t(`100% PC ${maxCp100}`, `100% CP ${maxCp100}`, `100% CP ${maxCp100}`)}
                  </span>
                </div>
              )}
              {!maxCp100 && raidCp100 && (
                <div>
                  <span className="inline-block px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 border border-indigo-500/30 text-[9.5px] font-extrabold font-mono">
                    {t(
                      `100% Nv.20 ${raidCp100.lv20} · Nv.25 ${raidCp100.lv25}`,
                      `100% Lv.20 ${raidCp100.lv20} · Lv.25 ${raidCp100.lv25}`,
                      `100% PL20 ${raidCp100.lv20} · PL25 ${raidCp100.lv25}`
                    )}
                  </span>
                </div>
              )}
              {!maxCp100 && !raidCp100 && eggCp100 && eggCp100 > 0 && (
                <div>
                  <span className="inline-block px-2 py-0.5 rounded-full bg-teal-500/18 text-teal-400 border border-teal-500/30 text-[9.5px] font-extrabold font-mono">
                    {t(`100% Huevo ${eggCp100}`, `100% Egg ${eggCp100}`, `100% タマゴ ${eggCp100}`)}
                  </span>
                </div>
              )}
              {cleanSubtitle && (
                <div className="text-[10.5px] text-zinc-500 leading-snug">
                  {cleanSubtitle}
                </div>
              )}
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
                      : 'bg-zinc-50 text-zinc-600 border-zinc-200 hover:border-zinc-300'
                  }`}
                >
                  {t(opt.labelEs, opt.labelEn, opt.labelJa)}
                </button>
              );
            })}
          </div>

          {/* Row 3: Goal pills including Objetivo Shundo */}
          <div className="flex flex-wrap items-center gap-1.5">
            {TAG_OPTIONS.map((tagOpt) => {
              const active = mark.tags.includes(tagOpt);
              return (
                <button
                  key={tagOpt}
                  type="button"
                  onClick={() => toggleMarkTag(markKey, dexId, tagOpt, displayName, isBaseDexEntry)}
                  className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold border transition ${
                    active
                      ? tagOpt === 'Shundo'
                        ? 'bg-amber-400/25 border-amber-400/60 text-amber-400'
                        : 'team-pill-active'
                      : 'bg-zinc-50 text-zinc-600 border-zinc-200'
                  }`}
                >
                  {tagOpt === 'Shundo' ? '★ Shundo' : tagOpt}
                </button>
              );
            })}
          </div>

          {liveRemovalPrompt && liveRemovalPrompt.markKey === markKey && onMarkObtainedInList && (
            <div className="p-2.5 rounded-xl bg-emerald-500/12 border border-emerald-500/35 flex flex-wrap items-center justify-between gap-2 text-[10.5px]">
              <span className="text-zinc-800 font-semibold">
                {lang === 'ja' ? (
                  <>
                    <strong>{liveRemovalPrompt.displayName}</strong>（
                    {liveRemovalPrompt.category === 'hundo' ? '100%' : '色違い'}）を捕まえましたか？
                  </>
                ) : isEn ? (
                  <>
                    Already caught <strong>{liveRemovalPrompt.displayName}</strong>{' '}
                    ({liveRemovalPrompt.category === 'hundo' ? '100%' : 'Shiny'})?
                  </>
                ) : (
                  <>
                    ¿Ya conseguiste a <strong>{liveRemovalPrompt.displayName}</strong>{' '}
                    ({liveRemovalPrompt.category === 'hundo' ? '100%' : 'Shiny'})?
                  </>
                )}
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
                  {t('Quitar de mi lista', 'Remove from my list', 'リストから外す')}
                </button>
                <button
                  type="button"
                  onClick={() => setLiveRemovalPrompt(null)}
                  className="px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-700 font-bold text-[10px]"
                >
                  {t('Mantener', 'Keep', '残す')}
                </button>
              </div>
            </div>
          )}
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
          {t('Planificador', 'Planner')}
        </button>
        <button
          type="button"
          onClick={() => setViewMode('history')}
          className={`py-1.5 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 transition ${
            viewMode === 'history' ? 'segmented-active shadow-xs' : 'text-zinc-700'
          }`}
        >
          <History className="w-3.5 h-3.5" />
          {t(`Historial jugados (${playedEvents.length})`, `Played history (${playedEvents.length})`)}
        </button>
      </div>

      {/* VIEW 2: HISTORIAL DE EVENTOS JUGADOS */}
      {viewMode === 'history' && (
        <div className="space-y-2.5">
          {playedEvents.length === 0 ? (
            <div className="soft-card rounded-3xl p-6 text-center space-y-2">
              <History className="w-7 h-7 text-zinc-400 mx-auto" />
              <div className="text-xs font-extrabold text-zinc-900">
                {t('Todavía no has guardado eventos jugados', 'No played events saved yet')}
              </div>
              <p className="text-[11px] text-zinc-500 max-w-xs mx-auto">
                {t(
                  'Cuando juegues un Tour, GO Fest, Área Silvestre o Día de la Comunidad, pulsa «Guardar en historial» en el Planificador para conservar tus capturas y notas.',
                  'When you play a Tour, GO Fest, Wild Area, or Community Day, tap "Save played" in the Planner to keep your catches and notes.'
                )}
              </p>
            </div>
          ) : (
            playedEvents.map((rec) => (
              <div key={rec.id} className="soft-card rounded-2xl p-3.5 space-y-2 luxury-accent-border">
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <div className="text-xs font-black text-zinc-900">
                      {localizeEventCopy(rec.eventName, lang)}
                    </div>
                    <div className="text-[10.5px] text-zinc-500">
                      {translateDateRangeText(rec.dateRange, lang)} ·{' '}
                      {t(
                        `Guardado el ${new Date(rec.playedAt).toLocaleDateString('es-ES')}`,
                        `Saved on ${new Date(rec.playedAt).toLocaleDateString('en-US')}`
                      )}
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
                      {rec.hasTicket ? strings.events.tagTicket : strings.events.tagFree}
                    </span>
                    {onChangePlayedEvents && (
                      <button
                        type="button"
                        onClick={() => {
                          onChangePlayedEvents(playedEvents.filter((x) => x.id !== rec.id));
                          onToast(
                            t('Registro eliminado del historial', 'Record removed from history')
                          );
                        }}
                        aria-label={t('Eliminar registro del historial', 'Delete history record')}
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
                  <div className="text-sm font-black text-zinc-900">
                    {t('Planificador de Eventos', 'Event Planner')}
                  </div>
                  <div className="text-[11px] text-zinc-500">
                    {t(
                      'Elige un evento para cruzar hábitats, misiones, Unown y raids con tus listas',
                      'Pick an event to match habitats, research tasks, Unown, and raids with your lists'
                    )}
                  </div>
                </div>
              </div>

              <div className="flex items-center gap-1.5 shrink-0">
                <button
                  type="button"
                  onClick={() => void handleManualRefreshEventData()}
                  disabled={refreshingCatalog}
                  title={t('Buscar nuevos eventos oficiales', 'Check for new official events')}
                  aria-label={t('Buscar nuevos eventos oficiales', 'Check for new official events')}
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
                  {t('Nuevo', 'New')}
                </button>
              </div>
            </div>

            {lastCatalogSync && (
              <div className="text-[10px] text-zinc-500 flex items-center gap-1">
                <RefreshCw className="w-3 h-3 text-emerald-500" />
                {t(
                  `Novedades oficiales: ${lastCatalogSync.kind === 'today' ? 'Actualizado hoy' : `Comprobado ${lastCatalogSync.time}`} (auto-actualizable)`,
                  `Official updates: ${lastCatalogSync.kind === 'today' ? 'Updated today' : `Checked ${lastCatalogSync.time}`} (auto-updating)`
                )}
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
                  placeholder={t(
                    'Nombre del evento (ej: Día Comunidad Mayo)',
                    'Event name (e.g. May Community Day)'
                  )}
                  className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
                />
                <input
                  type="text"
                  value={newDates}
                  onChange={(e) => setNewDates(e.target.value)}
                  placeholder={t(
                    'Fecha y horario (ej: Domingo 14:00–17:00)',
                    'Date and time (e.g. Sunday 2:00–5:00 PM)'
                  )}
                  className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
                />
                <input
                  type="text"
                  value={newDexList}
                  onChange={(e) => setNewDexList(e.target.value)}
                  placeholder={t(
                    'Números de Pokédex separados por comas (ej: 25, 133, 443, 800)',
                    'Pokédex numbers separated by commas (e.g. 25, 133, 443, 800)'
                  )}
                  className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs font-mono text-zinc-900"
                />
                <button
                  type="submit"
                  className="w-full py-2 rounded-full team-btn text-xs font-extrabold"
                >
                  {t('Crear evento personalizado', 'Create custom event')}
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
                    setCollapsedSections({});
                    setLiveRemovalPrompt(null);
                  }}
                  className="w-full soft-card rounded-3xl p-4 text-left hover:border-zinc-300 transition active:scale-[0.99] flex items-center justify-between gap-3"
                >
                  <div className="min-w-0 flex-1 space-y-1.5">
                    <div className="flex items-center gap-1.5 flex-wrap">
                      {liveState === 'live' ? (
                        <span className="px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-500 text-[9.5px] font-black uppercase">
                          {t('En curso', 'Live')}
                        </span>
                      ) : liveState === 'soon' ? (
                        <span className="px-2 py-0.5 rounded-full bg-sky-500/20 text-sky-500 text-[9.5px] font-black uppercase">
                          {t('Pronto', 'Soon')}
                        </span>
                      ) : ev.category === 'gotour' || ev.category === 'gofest' || ev.category === 'wildarea' ? (
                        <span className="px-2 py-0.5 rounded-full bg-violet-500/20 text-violet-400 text-[9.5px] font-black uppercase">
                          {t('Gran evento', 'Major event')}
                        </span>
                      ) : ev.category === 'custom' ? (
                        <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 text-[9.5px] font-black uppercase">
                          {t('Personalizado', 'Custom')}
                        </span>
                      ) : null}
                      {isBundle && (
                        <span className="px-2 py-0.5 rounded-full bg-indigo-500/18 text-indigo-400 text-[9.5px] font-bold">
                          {t('Agrupado', 'Bundled')}
                        </span>
                      )}
                      <span className="text-[10.5px] text-zinc-500 truncate">
                        {translateDateRangeText(ev.dateRange, lang)}
                      </span>
                    </div>

                    <div className="text-sm font-black text-zinc-900 leading-snug">
                      {localizeEventCopy(ev.name, lang)}
                    </div>

                    <div className="flex items-center gap-2 flex-wrap text-[10.5px] font-bold text-zinc-500">
                      {ev.awaitingOfficialInfo ? (
                        <span className="inline-flex items-center gap-1 text-amber-400">
                          <Clock className="w-3 h-3" />{' '}
                          {t('Pendiente de detalles oficiales', 'Awaiting official details')}
                        </span>
                      ) : evSummary ? (
                        <>
                          {evSummary.priority > 0 && (
                            <span className="text-amber-400">
                              🔥 {evSummary.priority} {t('prioridad', 'priority')}
                            </span>
                          )}
                          <span className="text-sky-400">
                            ⭐ {evSummary.interested} {t('interesan', 'interested')}
                          </span>
                          <span>· {evSummary.total} Pokémon</span>
                          {missionCount > 0 && (
                            <span className="inline-flex items-center gap-0.5 text-emerald-400">
                              <ClipboardList className="w-3 h-3 shrink-0" />
                              {strings.events.missionsCount(missionCount)}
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
                              name={getLocalizedSpeciesNameById(dexId, lang)}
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
                {t('Eventos', 'Events')}
              </button>
              <div className="min-w-0 flex-1 text-center">
                <div className="text-sm font-black text-zinc-900 truncate">
                  {localizeEventCopy(activeEvent.name, lang)}
                </div>
                <div className="text-[10.5px] text-zinc-500 truncate">
                  {translateDateRangeText(activeEvent.dateRange, lang)}
                </div>
              </div>
              <button
                type="button"
                onClick={() => void handleManualRefreshEventData()}
                disabled={refreshingCatalog}
                title={t('Actualizar detalles oficiales', 'Refresh official details')}
                aria-label={t('Actualizar detalles oficiales', 'Refresh official details')}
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
                        {strings.events.bonusBlockTitle}
                      </div>
                      <div className="text-[10px] text-zinc-500 mt-0.5">
                        {translateDateRangeText(activeEvent.dateRange, lang)}
                      </div>
                    </div>
                  </div>
                  <span className="inline-flex items-center gap-0.5 px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-700 text-[10px] font-bold shrink-0">
                    {bonusesExpanded ? (
                      <>
                        {t('Ocultar', 'Hide')}
                        <ChevronUp className="w-3 h-3" />
                      </>
                    ) : (
                      <>
                        {t('Ver', 'Show')} (
                        {activeEvent.bonuses.free.length + activeEvent.bonuses.ticket.length})
                        <ChevronDown className="w-3 h-3" />
                      </>
                    )}
                  </span>
                </button>

                {eventHasPaidPart && (
                  <div className="flex items-center justify-between gap-2 pt-1.5 border-t border-zinc-200/70">
                    <span className="text-[10.5px] text-zinc-500">
                      {hasTicket
                        ? t('Modo con entrada activo', 'Ticket mode active')
                        : t('Modo gratuito activo', 'Free mode active')}
                    </span>
                    <label className="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-white border border-zinc-300 text-[11px] font-extrabold text-zinc-900 cursor-pointer shrink-0">
                      <input
                        type="checkbox"
                        checked={hasTicket}
                        onChange={(e) => setHasTicket(e.target.checked)}
                        className="accent-rose-600 w-3.5 h-3.5"
                      />
                      {strings.events.haveTicketToggle}
                    </label>
                  </div>
                )}

                {bonusesExpanded && (
                  <>
                    <div className="px-2.5 py-1.5 rounded-xl bg-amber-500/15 border border-amber-500/35 text-[11px] font-bold text-amber-400 flex flex-wrap items-center justify-between gap-1">
                      <span>{strings.events.shinyRateGeneral}:</span>
                      <span className="font-mono text-[10.5px]">
                        {localizeEventCopy(
                          hasTicket && eventHasPaidPart
                            ? activeEvent.bonuses.ticketShinyRate
                            : activeEvent.bonuses.freeShinyRate,
                          lang
                        )}
                      </span>
                    </div>

                    <div
                      className={`grid grid-cols-1 ${
                        activeEvent.bonuses.ticket.length > 0 ? 'sm:grid-cols-2' : ''
                      } gap-2 text-[11px]`}
                    >
                      <div className="p-2.5 rounded-xl bg-white border border-emerald-500/30 space-y-1">
                        <div className="text-[10px] font-black uppercase tracking-wider text-emerald-500">
                          {activeEvent.bonuses.ticket.length > 0
                            ? strings.events.freeBonuses
                            : t('Bonos del evento', 'Event bonuses')}
                        </div>
                        <ul className="space-y-1 text-zinc-700 list-disc pl-3.5 leading-snug">
                          {activeEvent.bonuses.free.map((b, i) => (
                            <li key={i}>{localizeEventCopy(b, lang)}</li>
                          ))}
                        </ul>
                      </div>
                      {activeEvent.bonuses.ticket.length > 0 && (
                        <div
                          className={`p-2.5 rounded-xl border space-y-1 transition ${
                            hasTicket
                              ? 'bg-violet-500/15 border-violet-500/45'
                              : 'bg-white border-zinc-200 opacity-80'
                          }`}
                        >
                          <div className="text-[10px] font-black uppercase tracking-wider text-violet-400">
                            {strings.events.ticketBonuses}{' '}
                            {hasTicket ? t('· Activo', '· Active') : t('· Inactivo', '· Inactive')}
                          </div>
                          <ul className="space-y-1 text-zinc-700 list-disc pl-3.5 leading-snug">
                            {activeEvent.bonuses.ticket.map((b, i) => (
                              <li key={i}>{localizeEventCopy(b, lang)}</li>
                            ))}
                          </ul>
                        </div>
                      )}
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
                {strings.events.crossmatchToggle}
              </label>
              <button
                type="button"
                onClick={handleAutoCrossMatch}
                disabled={activeEvent.awaitingOfficialInfo}
                className="py-1.5 px-3 rounded-full team-btn text-xs font-extrabold disabled:opacity-50"
              >
                {t('Recruzar listas', 'Re-match lists')}
              </button>
              <button
                type="button"
                onClick={() => void handleCopyPrioritySearch()}
                disabled={activeEvent.awaitingOfficialInfo}
                className="py-1.5 px-3 rounded-full bg-zinc-200 text-xs font-bold text-zinc-900 flex items-center gap-1 disabled:opacity-50"
              >
                <Copy className="w-3.5 h-3.5" />
                {t('Filtro', 'Filter')} ({summary.priority})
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
                  {t('Guardar jugado', 'Save played')}
                </button>
              )}
              {activeEvent.category === 'custom' && (
                <button
                  type="button"
                  onClick={() => {
                    onChangeCustomEvents(customEvents.filter((c) => c.id !== activeEvent.id));
                    setSelectedEventId(null);
                    onToast(t('Evento personalizado eliminado', 'Custom event deleted'));
                  }}
                  aria-label={t('Eliminar evento personalizado', 'Delete custom event')}
                  className="p-2 rounded-full bg-rose-100 text-rose-700"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* Summary Counters (uniform 2-line layout across all 3 cards) + Quick Interest Filter & Collapse All */}
            {!activeEvent.awaitingOfficialInfo && (
              <div className="space-y-2.5">
                <div className="grid grid-cols-3 gap-2 text-center">
                  <button
                    type="button"
                    onClick={() =>
                      setInterestFilter((prev) => (prev === 'priority' ? 'all' : 'priority'))
                    }
                    className={`py-2 px-1.5 rounded-2xl border transition ${
                      interestFilter === 'priority'
                        ? 'bg-amber-500/25 border-amber-400 text-amber-300 ring-1 ring-amber-400/50'
                        : 'bg-amber-500/15 border-amber-500/30 text-amber-400'
                    }`}
                  >
                    <div className="text-xs font-black leading-tight">🔥 {summary.priority}</div>
                    <div className="text-[10px] font-bold mt-0.5 opacity-90">
                      {t('Prioridad', 'Priority')}
                    </div>
                  </button>
                  <button
                    type="button"
                    onClick={() =>
                      setInterestFilter((prev) => (prev === 'wanted' ? 'all' : 'wanted'))
                    }
                    className={`py-2 px-1.5 rounded-2xl border transition ${
                      interestFilter === 'wanted'
                        ? 'bg-sky-500/25 border-sky-400 text-sky-300 ring-1 ring-sky-400/50'
                        : 'bg-sky-500/15 border-sky-500/30 text-sky-400'
                    }`}
                  >
                    <div className="text-xs font-black leading-tight">⭐ {summary.interested}</div>
                    <div className="text-[10px] font-bold mt-0.5 opacity-90">
                      {t('Interesa', 'Interested')}
                    </div>
                  </button>
                  <button
                    type="button"
                    onClick={() => setInterestFilter('all')}
                    className="py-2 px-1.5 rounded-2xl bg-rose-500/15 border border-rose-500/30 text-rose-400 transition"
                  >
                    <div className="text-xs font-black leading-tight">✕ {summary.skip}</div>
                    <div className="text-[10px] font-bold mt-0.5 opacity-90">
                      {t('Paso', 'Skip')}
                    </div>
                  </button>
                </div>

                {/* Compact Filter + Collapse/Expand All Sections Bar */}
                <div className="flex flex-wrap items-center justify-between gap-1.5 pt-1 border-t border-zinc-200/70">
                  <div className="flex items-center gap-1 flex-wrap">
                    <button
                      type="button"
                      onClick={() => setInterestFilter('all')}
                      className={`px-2.5 py-1 rounded-full text-[10.5px] font-extrabold border transition ${
                        interestFilter === 'all'
                          ? 'segmented-active border-transparent'
                          : 'bg-zinc-100 border-zinc-200 text-zinc-600'
                      }`}
                    >
                      {t('Todos', 'All')}
                    </button>
                    <button
                      type="button"
                      onClick={() => setInterestFilter('wanted')}
                      className={`px-2.5 py-1 rounded-full text-[10.5px] font-extrabold border transition ${
                        interestFilter === 'wanted'
                          ? 'team-pill-active'
                          : 'bg-zinc-100 border-zinc-200 text-zinc-600'
                      }`}
                    >
                      {t(
                        `Interesa / Prioridad (${summary.priority + summary.interested})`,
                        `Interested / Priority (${summary.priority + summary.interested})`
                      )}
                    </button>
                    <button
                      type="button"
                      onClick={() => setInterestFilter('priority')}
                      className={`px-2.5 py-1 rounded-full text-[10.5px] font-extrabold border transition ${
                        interestFilter === 'priority'
                          ? 'bg-amber-500/20 border-amber-500/45 text-amber-400'
                          : 'bg-zinc-100 border-zinc-200 text-zinc-600'
                      }`}
                    >
                      {t(`Solo Prioridad (${summary.priority})`, `Priority only (${summary.priority})`)}
                    </button>
                  </div>

                  {activeEvent.sections.length > 1 && (() => {
                    const allCollapsed = activeEvent.sections.every((s) =>
                      Boolean(collapsedSections[s.id])
                    );
                    return (
                      <button
                        type="button"
                        onClick={() => {
                          const next: Record<string, boolean> = {};
                          for (const s of activeEvent.sections) {
                            next[s.id] = !allCollapsed;
                          }
                          setCollapsedSections(next);
                        }}
                        className="px-2.5 py-1 rounded-full bg-zinc-200/80 text-zinc-700 text-[10.5px] font-bold inline-flex items-center gap-1 shrink-0"
                      >
                        {allCollapsed ? (
                          <>
                            <ChevronDown className="w-3 h-3" />
                            {t('Desplegar todo', 'Expand all')}
                          </>
                        ) : (
                          <>
                            <ChevronUp className="w-3 h-3" />
                            {t('Plegar todo', 'Collapse all')}
                          </>
                        )}
                      </button>
                    );
                  })()}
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
                  {t(
                    `Guardar «${activeEvent.name}» en historial`,
                    `Save "${localizeEventCopy(activeEvent.name, lang)}" to history`
                  )}
                </div>
                <button
                  type="button"
                  onClick={() => setSavingPlayed(false)}
                  aria-label={t('Cerrar', 'Close')}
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
                placeholder={t(
                  'Notas del día (ej: parque, amigos, capturas destacadas...)',
                  'Notes from the day (e.g. park, friends, top catches...)'
                )}
                className="w-full px-3 py-2 rounded-xl bg-zinc-100 text-xs text-zinc-900"
              />
              <button
                type="submit"
                className="w-full py-2 rounded-full team-btn text-xs font-extrabold"
              >
                {t('Guardar en historial de eventos', 'Save to event history')}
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
                {strings.events.officialWaitBadge}
              </div>
              <p className="text-xs text-zinc-500 leading-relaxed max-w-sm mx-auto">
                {activeEvent.officialStatusNote
                  ? localizeEventCopy(activeEvent.officialStatusNote, lang)
                  : strings.events.officialWaitHint}
              </p>
            </div>
          )}

          {/* Sections (collapsible cards + interest filtering) */}
          {(() => {
            const matchesInterestFilter = (markKey: string, dexId: number): boolean => {
              if (interestFilter === 'all') return true;
              const interest = (marks[markKey] ?? { dexId, interest: 'skip' as const }).interest;
              if (interestFilter === 'priority') return interest === 'priority';
              return interest === 'priority' || interest === 'interested';
            };

            const renderedSections = activeEvent.sections.map((section) => {
              const sectionRequiresTicket = section.access === 'ticket';
              const unownLetters = section.unownLetters;
              const { groups: rawMissionGroups, nonMissionCustomEntries: rawNonMissionCustom } =
                groupSectionMissions(section);
              const hasMissions = rawMissionGroups.length > 0;

              const totalInSection =
                unownLetters && unownLetters.length > 0
                  ? unownLetters.length
                  : rawMissionGroups.reduce((acc, g) => acc + Math.max(g.entries.length, g.itemRewards.length > 0 ? 1 : 0), 0) +
                    rawNonMissionCustom.length +
                    section.dexIds.length;

              const visibleUnownLetters = unownLetters
                ? unownLetters.filter((letter) =>
                    matchesInterestFilter(getUnownMarkKey(letter), 201)
                  )
                : undefined;

              const visibleMissionGroups = rawMissionGroups
                .map((g) => ({
                  ...g,
                  entries: g.entries.filter((c) => matchesInterestFilter(c.markKey, c.dexId)),
                }))
                .filter((g) =>
                  interestFilter === 'all'
                    ? g.entries.length > 0 || g.itemRewards.length > 0
                    : g.entries.length > 0
                );

              const visibleNonMissionCustom = rawNonMissionCustom.filter((c) =>
                matchesInterestFilter(c.markKey, c.dexId)
              );

              const visibleDexIds = section.dexIds.filter((dexId) =>
                matchesInterestFilter(String(dexId), dexId)
              );

              const visibleInSection =
                visibleUnownLetters && visibleUnownLetters.length > 0
                  ? visibleUnownLetters.length
                  : visibleMissionGroups.reduce(
                      (acc, g) => acc + Math.max(g.entries.length, g.itemRewards.length > 0 ? 1 : 0),
                      0
                    ) +
                    visibleNonMissionCustom.length +
                    visibleDexIds.length;

              if (interestFilter !== 'all' && visibleInSection === 0) {
                return null;
              }

              const isCollapsed = Boolean(collapsedSections[section.id]);

              return (
                <div
                  key={section.id}
                  className={`soft-card rounded-3xl p-4 ${isCollapsed ? '' : 'space-y-2.5'} ${
                    sectionRequiresTicket && !hasTicket ? 'opacity-80' : ''
                  }`}
                >
                  <button
                    type="button"
                    aria-expanded={!isCollapsed}
                    onClick={() =>
                      setCollapsedSections((prev) => ({
                        ...prev,
                        [section.id]: !prev[section.id],
                      }))
                    }
                    className="w-full text-left flex items-start justify-between gap-2"
                  >
                    <div className="min-w-0 flex-1">
                      <div className="text-xs font-extrabold uppercase tracking-wider text-zinc-700 flex items-center gap-1.5">
                        {hasMissions ? (
                          <ClipboardList className="w-3.5 h-3.5 team-text shrink-0" />
                        ) : (
                          <Sparkles className="w-3.5 h-3.5 team-text shrink-0" />
                        )}
                        <span className="truncate">{localizeEventCopy(section.title, lang)}</span>
                      </div>
                      {section.subtitle && (
                        <div className="text-[11px] text-zinc-500 mt-0.5 leading-snug">
                          {localizeEventCopy(section.subtitle, lang)}
                        </div>
                      )}
                    </div>
                    <div className="flex items-center gap-1.5 shrink-0 pt-0.5">
                      {sectionRequiresTicket && (
                        <span className="px-2 py-0.5 rounded-full bg-violet-500/20 text-violet-400 text-[10px] font-extrabold">
                          {strings.events.tagTicket}
                        </span>
                      )}
                      <span className="px-2 py-0.5 rounded-full bg-zinc-200/80 text-zinc-700 text-[10px] font-mono font-extrabold">
                        {interestFilter === 'all'
                          ? totalInSection
                          : `${visibleInSection}/${totalInSection}`}
                      </span>
                      <span className="p-1 rounded-full bg-zinc-200/70 text-zinc-600">
                        {isCollapsed ? (
                          <ChevronDown className="w-3.5 h-3.5" />
                        ) : (
                          <ChevronUp className="w-3.5 h-3.5" />
                        )}
                      </span>
                    </div>
                  </button>

                  {!isCollapsed && (
                    <div className="space-y-2.5 pt-1">
                      {visibleUnownLetters && visibleUnownLetters.length > 0 ? (
                        visibleUnownLetters.map((letter) => {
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
                              ? t('Ya obtenido (100% y Shiny)', 'Already obtained (100% & Shiny)')
                              : has100
                                ? t('Tienes 100% · Falta Shiny', 'Have 100% · Need Shiny')
                                : hasShiny
                                  ? t('Tienes Shiny · Falta 100%', 'Have Shiny · Need 100%')
                                  : t('Falta en tus listas de Unown', 'Missing in your Unown lists');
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
                          {visibleMissionGroups.map((group, gIdx) => (
                            <div
                              key={`${section.id}-mission-${gIdx}`}
                              className="rounded-2xl bg-zinc-100/80 border border-zinc-200/80 p-2.5 space-y-2"
                            >
                              <div className="flex items-start justify-between gap-2 px-0.5">
                                <div className="flex items-start gap-1.5 min-w-0">
                                  <ClipboardList className="w-3.5 h-3.5 team-text shrink-0 mt-0.5" />
                                  <div className="text-[11.5px] font-black text-zinc-900 leading-snug">
                                    {localizeEventCopy(group.task, lang)}
                                  </div>
                                </div>
                                <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-700 text-[9.5px] font-extrabold shrink-0">
                                  {group.entries.length > 0
                                    ? `${group.entries.length} Pokémon`
                                    : strings.events.missionItemOnly}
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
                                      displayName: localizeCustomEntryDisplayName(
                                        custom.dexId,
                                        custom.displayName,
                                        lang
                                      ),
                                      subtitle: `#${formatDexNumber(custom.dexId)}${custom.subtitle ? ` · ${localizeEventCopy(custom.subtitle, lang)}` : ''}`,
                                      access,
                                      boostedShiny: custom.boostedShiny,
                                      shinyRateLabel: custom.shinyRateLabel,
                                      maxCp100: custom.maxCp100,
                                      customIconFile: custom.iconFile,
                                      customIconUrl: isV4SpritesEnabled() ? undefined : custom.iconUrl,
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
                                        {strings.events.missionAlsoRewards}:{' '}
                                      </strong>
                                    )}
                                    {group.itemRewards
                                      .map((item) => localizeEventCopy(item, lang))
                                      .join(' · ')}
                                  </span>
                                </div>
                              )}
                            </div>
                          ))}

                          {visibleNonMissionCustom.map((custom) => {
                            const access = custom.access ?? section.access ?? 'free';
                            const showRaidCp = isRaidSection(section);
                            const showEggCp =
                              !showRaidCp &&
                              (isEggSection(section) || isEggHint(custom.subtitle));
                            return renderEntryCard({
                              keyId: `${section.id}-custom-${custom.markKey}`,
                              markKey: custom.markKey,
                              dexId: custom.dexId,
                              displayName: localizeCustomEntryDisplayName(
                                custom.dexId,
                                custom.displayName,
                                lang
                              ),
                              subtitle: `#${formatDexNumber(custom.dexId)}${custom.subtitle ? ` · ${localizeEventCopy(custom.subtitle, lang)}` : ''}`,
                              access,
                              boostedShiny: custom.boostedShiny,
                              shinyRateLabel: custom.shinyRateLabel,
                              maxCp100: custom.maxCp100,
                              raidCp100: showRaidCp
                                ? getRaidHundoCpPair(custom.dexId, custom.displayName, custom.markKey)
                                : null,
                              eggCp100: showEggCp
                                ? (getRaidHundoCpPair(custom.dexId, custom.displayName, custom.markKey)?.lv20 ?? null)
                                : null,
                              customIconFile: custom.iconFile,
                              customIconUrl: isV4SpritesEnabled() ? undefined : custom.iconUrl,
                              isBaseDexEntry: !custom.defaultInterested,
                            });
                          })}
                          {visibleDexIds.map((dexId) => {
                            const sp = POKEDEX_BY_ID.get(dexId);
                            const meta = section.pokemonMeta?.[dexId];
                            const access = meta?.access ?? section.access ?? 'free';
                            const showRaidCp = isRaidSection(section);
                            const showEggCp =
                              !showRaidCp &&
                              (isEggSection(section) || isEggHint(meta?.note));
                            return renderEntryCard({
                              keyId: `${section.id}-${dexId}`,
                              markKey: String(dexId),
                              dexId,
                              displayName: getLocalizedSpeciesNameById(dexId, lang, sp?.name),
                              subtitle: `#${formatDexNumber(dexId)}${meta?.note ? ` · ${localizeEventCopy(meta.note, lang)}` : ''}`,
                              access,
                              boostedShiny: meta?.boostedShiny,
                              shinyRateLabel: meta?.shinyRateLabel,
                              raidCp100: showRaidCp ? getRaidHundoCpPair(dexId, sp?.name) : null,
                              eggCp100: showEggCp ? (getRaidHundoCpPair(dexId, sp?.name)?.lv20 ?? null) : null,
                            });
                          })}
                        </>
                      )}
                    </div>
                  )}
                </div>
              );
            }).filter(Boolean);

            if (renderedSections.length === 0 && !activeEvent.awaitingOfficialInfo) {
              return (
                <div className="soft-card rounded-3xl p-6 text-center space-y-2.5">
                  <div className="text-xs font-extrabold text-zinc-900">
                    {interestFilter === 'priority'
                      ? t(
                          'No tienes ningún Pokémon marcado como Prioridad en este evento',
                          'You have no Pokémon marked as Priority in this event'
                        )
                      : t(
                          'No hay Pokémon marcados como Interesa o Prioridad en este evento',
                          'No Pokémon marked as Interested or Priority in this event'
                        )}
                  </div>
                  <button
                    type="button"
                    onClick={() => setInterestFilter('all')}
                    className="px-4 py-1.5 rounded-full team-btn text-xs font-extrabold"
                  >
                    {t('Mostrar todos', 'Show all')}
                  </button>
                </div>
              );
            }

            return renderedSections;
          })()}
        </>
      )}
    </div>
  );
};
