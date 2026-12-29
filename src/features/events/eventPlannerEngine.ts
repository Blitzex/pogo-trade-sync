import type { CategoryState, EventInterestLevel, EventTargetMark } from '../../types/appTypes';
import { FORM_GROUPS_BY_DEX } from '../../data/pokemonForms';
import { getSpeciesUnavailableReason } from '../../data/availabilityCatalog';
import { normalizeToken } from '../../data/vivillon';
import type { EventCustomEntry, EventSectionTemplate, EventTemplate } from './eventsCatalog';

export type EventMarkTag = '100%' | 'Shiny' | 'Shundo' | 'PvP' | 'XXL';
export type EventLiveStatus = 'live' | 'soon' | 'upcoming' | 'ended';

export interface EventMissionGroup {
  task: string;
  entries: EventCustomEntry[];
  itemRewards: string[];
}

const ONE_DAY_MS = 24 * 60 * 60 * 1000;
const TWO_HOURS_MS = 2 * 60 * 60 * 1000;

export function getUnownMarkKey(letter: string): string {
  return `201-${letter.toUpperCase()}`;
}

function parseEventTimestampMs(iso?: string): number | null {
  if (!iso) return null;
  const ms = Date.parse(iso);
  return Number.isFinite(ms) ? ms : null;
}

/**
 * Returns the live status of an event relative to `nowMs`:
 * - `'live'` strictly during event hours (`startsAt <= now <= endsAt`)
 * - `'soon'` when starting within the next 24 hours
 * - `'ended'` after `endsAt`
 * - `'upcoming'` otherwise (or when no schedule timestamps are set)
 */
export function getEventLiveStatus(event: EventTemplate, nowMs = Date.now()): EventLiveStatus {
  const start = parseEventTimestampMs(event.startsAt);
  const end = parseEventTimestampMs(event.endsAt);
  if (start === null || end === null) return 'upcoming';
  if (nowMs >= start && nowMs <= end) return 'live';
  if (nowMs > end) return 'ended';
  if (start - nowMs <= ONE_DAY_MS) return 'soon';
  return 'upcoming';
}

/**
 * True strictly during active event hours (used to enable optional "remove from list?" prompts
 * when unchecking 100%/Shiny mid-event; outside event hours this is always false).
 */
export function isEventCurrentlyLive(event: EventTemplate, nowMs = Date.now()): boolean {
  return getEventLiveStatus(event, nowMs) === 'live';
}

/**
 * Temporary events (weekly, Community Day, Raid Day, Spotlight Hour, Hatch Day) automatically
 * appear 24 hours before `startsAt` and disappear 2 hours after `endsAt`.
 * Major annual events (Tour, GO Fest, Wild Area) and custom events remain visible.
 */
export function isEventVisibleInPlanner(event: EventTemplate, nowMs = Date.now()): boolean {
  if (!event.isTemporaryEvent) return true;
  const start = parseEventTimestampMs(event.startsAt);
  const end = parseEventTimestampMs(event.endsAt);
  if (start === null || end === null) return true;
  return nowMs >= start - ONE_DAY_MS && nowMs <= end + TWO_HOURS_MS;
}

const ROUTINE_ROTATION_REGEX =
  /incursiones?\s+(5|osc|mega|de\s+nivel)|megaincursiones|shadow\s+raid|raid\s+battles?|raid\s+hour|hora\s+de\s+incursiones|combates?\s+max|lunes\s+max|max\s+(battles?|mondays?)|hora\s+destacada|spotlight\s+hour|misiones?\s+de\s+temporada|seasonal\s+(field\s+)?research/i;

const MAJOR_THEMED_EVENT_REGEX =
  /día\s+de\s+la\s+comunidad|community\s+day|día\s+de\s+eclosión|hatch\s+day|día\s+de\s+incursiones|raid\s+day|tour\s+de\s+pokémon|go\s+fest|área\s+silvestre|wild\s+area|fiestas|navidad|halloween|año\s+nuevo|primavera|verano|otoño|invierno|festival/i;

/**
 * Classifies whether a temporary event is a routine rotation (5★ raids, Mega raids, Shadow raids,
 * Max battles, Raid Hour, Spotlight Hour) that should be bundled into ONE single active card
 * rather than spawning 5+ separate mini-cards in the Events submenu.
 */
export function isRoutineRotationEvent(event: EventTemplate): boolean {
  if (!event.isTemporaryEvent) return false;
  if (event.category === 'gotour' || event.category === 'gofest' || event.category === 'wildarea' || event.category === 'community' || event.category === 'custom') {
    return false;
  }
  const name = event.name || '';
  if (MAJOR_THEMED_EVENT_REGEX.test(name)) return false;
  if (event.category === 'spotlight') return true;
  return ROUTINE_ROTATION_REGEX.test(name);
}

/**
 * Groups routine currently-active rotations (Shadow Raids, 5★ Raids, Mega Raids, Max Battles,
 * Spotlight/Raid Hours) into a single clean "Rotación activa" event card while keeping every
 * major/themed/holiday event (e.g. Fiestas de Invierno, Community Day, GO Tour, GO Fest) and
 * custom user event as its own dedicated submenu card.
 */
export function groupEventsForPlanner(
  events: EventTemplate[],
  nowMs = Date.now()
): EventTemplate[] {
  const visible = events.filter((ev) => isEventVisibleInPlanner(ev, nowMs));
  const standalone: EventTemplate[] = [];
  const routineRotations: EventTemplate[] = [];

  for (const ev of visible) {
    if (isRoutineRotationEvent(ev)) {
      routineRotations.push(ev);
    } else {
      standalone.push(ev);
    }
  }

  const out: EventTemplate[] = [...standalone];

  if (routineRotations.length === 1) {
    out.push(routineRotations[0]);
  } else if (routineRotations.length > 1) {
    const mergedSections = routineRotations.flatMap((ev) =>
      ev.sections.map((sec) => ({
        ...sec,
        id: `${ev.id}::${sec.id}`,
        title: sec.title.toLowerCase().includes(ev.name.toLowerCase().slice(0, 10))
          ? sec.title
          : `${ev.name} · ${sec.title}`,
        subtitle: sec.subtitle || ev.dateRange,
      }))
    );
    const mergedBonuses = Array.from(
      new Set(routineRotations.flatMap((ev) => ev.bonuses?.free ?? []))
    );
    const startMsList = routineRotations
      .map((ev) => parseEventTimestampMs(ev.startsAt))
      .filter((x): x is number => x !== null);
    const endMsList = routineRotations
      .map((ev) => parseEventTimestampMs(ev.endsAt))
      .filter((x): x is number => x !== null);

    const hasMissionsInBundle = routineRotations.some((ev) =>
      /misiones?\s+de\s+temporada|seasonal/i.test(ev.name)
    );
    out.push({
      id: 'active-rotations-bundle',
      name: hasMissionsInBundle
        ? 'Rotación activa (Incursiones, Max y Misiones)'
        : 'Rotación activa (Incursiones y Max)',
      dateRange: `En curso · ${routineRotations.length} rotaciones agrupadas`,
      category: 'weekly',
      isTemporaryEvent: true,
      startsAt: startMsList.length > 0 ? new Date(Math.min(...startMsList)).toISOString() : undefined,
      endsAt: endMsList.length > 0 ? new Date(Math.max(...endMsList)).toISOString() : undefined,
      ...(mergedBonuses.length > 0
        ? {
            bonuses: {
              free: mergedBonuses.slice(0, 8),
              ticket: [],
              freeShinyRate: '1/20 en 5★ · 1/64 en Megas y Oscuras',
              ticketShinyRate: 'Igual que gratis',
            },
          }
        : {}),
      sections: mergedSections,
    });
  }

  const rank = (ev: EventTemplate): number => {
    const st = getEventLiveStatus(ev, nowMs);
    if (st === 'live' && ev.id !== 'active-rotations-bundle') return 0;
    if (ev.id === 'active-rotations-bundle') return 1;
    if (st === 'soon') return 2;
    if (ev.isTemporaryEvent) return 3;
    if (ev.category === 'gotour') return 4;
    if (ev.category === 'gofest' || ev.category === 'wildarea') return 5;
    return 6;
  };

  return out.sort((a, b) => rank(a) - rank(b));
}

function isUnownLetterObtained(cat: CategoryState, letter: string): boolean {
  const map = cat.unownObtained ?? {};
  const upper = letter.toUpperCase();
  const lower = letter.toLowerCase();
  return Boolean(
    map[upper] ||
      map[lower] ||
      map[`unown-${lower}`] ||
      map[`unown_${lower}`]
  );
}

/**
 * Automatically cross-matches all Pokémon (and individual Unown letters) in an event
 * against the user's missing 100% and missing Shiny lists:
 * - Missing in either list defaults to `'interested'` (Interesa) with `100%` / `Shiny` tags.
 * - Already obtained in both lists defaults to `'skip'` (Paso).
 * - `'priority'` (Prioridad) is reserved for the user's own manual choice.
 * - Any explicit manual choice already saved in `existingMarks` is ALWAYS preserved so the
 *   user can freely switch any Pokémon between Prioridad, Interesa, and Paso at any time.
 */
const BASE_FORM_NOTE_TOKENS = new Set([
  'normal',
  'base',
  'estandar',
  'standard',
  'kanto',
  'johto',
  'hoenn',
  'sinnoh',
  'teselia',
  'unova',
  'kalos',
  'modificada',
  'altered',
  'avatar',
  'incarnate',
  'guerrero',
  'hero',
  'tierra',
  'land',
  'habitual',
  'ordinary',
  '50',
]);

/** Canonical form token aliases so Spanish/English notes & event labels match seamlessly */
const FORM_TOKEN_ALIASES: ReadonlyArray<readonly [string, readonly string[]]> = [
  ['origen', ['origen', 'origin']],
  ['modificada', ['modificada', 'altered']],
  ['alola', ['alola', 'alolan']],
  ['galar', ['galar', 'galarian']],
  ['hisui', ['hisui', 'hisuian']],
  ['paldea', ['paldea', 'paldean']],
  ['totem', ['totem', 'therian']],
  ['avatar', ['avatar', 'incarnate']],
  ['cielo', ['cielo', 'sky']],
  ['tierra', ['tierra', 'land']],
  ['espada', ['espada', 'crowned sword', 'sword']],
  ['escudo', ['escudo', 'crowned shield', 'shield']],
  ['vetusto', ['vetusto', 'original color']],
  ['crepuscular', ['crepuscular', 'dusk']],
  ['diurno', ['diurno', 'midday']],
  ['nocturno', ['nocturno', 'midnight']],
  ['oeste', ['oeste', 'west']],
  ['este', ['este', 'east']],
  ['macho', ['macho', 'male']],
  ['hembra', ['hembra', 'female']],
  ['ataque', ['ataque', 'attack']],
  ['defensa', ['defensa', 'defense']],
  ['velocidad', ['velocidad', 'speed']],
  ['sol', ['sol', 'sunny']],
  ['lluvia', ['lluvia', 'rainy']],
  ['nieve', ['nieve', 'hielo', 'snowy']],
  ['calor', ['calor', 'heat']],
  ['lavado', ['lavado', 'wash']],
  ['frio', ['frio', 'frost']],
  ['ventilador', ['ventilador', 'fan']],
  ['corte', ['corte', 'mow']],
  ['planta', ['planta', 'plant']],
  ['arena', ['arena', 'sandy']],
  ['basura', ['basura', 'trash']],
  ['blanco', ['blanco', 'white']],
  ['negro', ['negro', 'black']],
  ['brusco', ['brusco', 'single strike']],
  ['fluido', ['fluido', 'rapid strike']],
  ['habitual', ['habitual', 'ordinary']],
  ['brio', ['brio', 'resolute']],
  ['10', ['10', '10%', 'ten percent']],
  ['50', ['50', '50%', 'fifty percent']],
  ['completo', ['completo', 'completa', 'complete', '100', '100%']],
  ['melena', ['melena', 'dusk mane']],
  ['alas', ['alas', 'dawn wings']],
  ['ultra', ['ultra', 'ultra necrozma', 'ultranecrozma']],
];

function canonicalizeFormTokens(raw: string): string[] {
  const norm = normalizeToken(raw.replace(/^\/+/, ''));
  if (!norm) return [];
  const padded = ` ${norm.replace(/[^a-z0-9]+/g, ' ').trim()} `;
  const found = new Set<string>();
  for (const [canon, aliases] of FORM_TOKEN_ALIASES) {
    for (const alias of aliases) {
      if (padded.includes(` ${alias} `)) {
        found.add(canon);
        break;
      }
    }
  }
  return Array.from(found);
}

/**
 * Form-aware check: determines whether a specific event encounter (base form OR alternate/regional form)
 * is actually missing in `cat`.
 * - If the user has bare `483` (no form notes), ANY Dialga form matches (`true`).
 * - If the user has `483,//origen` (already obtained normal Dialga, only needs Origin Forme!),
 *   base `Dialga` returns `false` while `Dialga (Forma Origen)` returns `true`!
 * - Conversely, if the user has `483,//normal`, `Dialga (Forma Origen)` returns `false`.
 */
export function isEventEntryWantedInCategory(
  cat: CategoryState,
  dexId: number,
  formHintText = ''
): boolean {
  const entry = cat.filter.dexEntries.find((e) => e.dexId === dexId);
  if (!entry) return false;
  const rawNotes = (entry.notes ?? [])
    .map((n) => normalizeToken(n.replace(/^\/+/, '')))
    .filter(Boolean);
  if (rawNotes.length === 0) return true;

  const group = FORM_GROUPS_BY_DEX.get(dexId);
  const validVariantTokens = new Set<string>();
  if (group) {
    for (const v of group.variants) {
      if (v.regionTag) validVariantTokens.add(normalizeToken(v.regionTag));
      for (const tok of canonicalizeFormTokens(v.label)) validVariantTokens.add(tok);
    }
  }

  // Extract ONLY notes that actually specify a form (ignore unrelated personal notes like //fondo, //disfraz)
  const wantedFormTokens = new Set<string>();
  let explicitlyWantsBase = false;
  for (const note of rawNotes) {
    if (BASE_FORM_NOTE_TOKENS.has(note)) {
      explicitlyWantsBase = true;
      wantedFormTokens.add(note);
      continue;
    }
    const canons = canonicalizeFormTokens(note);
    if (canons.length > 0) {
      for (const c of canons) {
        if (BASE_FORM_NOTE_TOKENS.has(c)) explicitlyWantsBase = true;
        wantedFormTokens.add(c);
      }
    } else if (validVariantTokens.has(note)) {
      wantedFormTokens.add(note);
    }
  }

  // If the user's notes were non-form tags (e.g. //fondo, //intercambio), keep species wanted
  if (wantedFormTokens.size === 0) return true;

  // Determine which form the event entry represents
  const hintClean = normalizeToken(formHintText);
  // Mega raids yield the base non-Mega species when caught
  const isMegaOnly = hintClean.includes('mega');
  const eventForms = isMegaOnly
    ? []
    : canonicalizeFormTokens(formHintText).filter((t) => !BASE_FORM_NOTE_TOKENS.has(t));

  if (eventForms.length === 0) {
    // Base / normal species in event: only wanted if user explicitly wants base/normal form
    return explicitlyWantsBase;
  }

  // Non-base form in event (e.g. Dialga Forma Origen, Darumaka de Galar): match if ANY form token overlaps
  return eventForms.some((ef) => wantedFormTokens.has(ef));
}

const SHINY_LOCKED_EVENT_ENTRY_REGEX =
  /\b(?:armored\s+mewtwo|mewtwo\s+acorazado|clone\s+|clon\b|apex\s+shadow|oscuro\s+apex|pikachu.*ph\.?d|pikachu.*doctor)/i;

/**
 * Determines whether an event encounter can actually be Shiny during this event.
 * - Confirmed shiny-locked special costumes (Clones, Armored Mewtwo, Apex Shadow, Pikachu Ph.D.) return `false`.
 * - If the event explicitly flags `canBeShiny: true`, `boostedShiny`, a shiny rate label, or a
 *   "Debut Shiny" / "Shiny Debut" / "★" note (upcoming shiny debut), returns `true`.
 * - Otherwise defers to the live global shiny availability catalog (`isSpeciesShinyReleasedInPogo`),
 *   so missing sparkle icons on LeekDuck / ScrapedDuck research feeds (`canBeShiny: false`) NEVER
 *   falsely hide active Shinies and force Shiny-only targets into "Paso" (Skip)!
 */
export function isEventEntryShinyPossible(
  dexId: number,
  meta?: {
    canBeShiny?: boolean;
    boostedShiny?: boolean;
    shinyRateLabel?: string;
    note?: string;
    subtitle?: string;
    displayName?: string;
    defaultTags?: readonly string[];
  }
): boolean {
  const text = `${meta?.displayName ?? ''} ${meta?.subtitle ?? ''} ${meta?.note ?? ''}`;
  if (SHINY_LOCKED_EVENT_ENTRY_REGEX.test(text)) return false;
  if (meta?.canBeShiny === true || meta?.boostedShiny === true) return true;
  if (meta?.shinyRateLabel && meta.shinyRateLabel.trim().length > 0) return true;
  if (meta?.defaultTags?.includes('Shiny')) return true;
  if (/debut\s*shiny|shiny\s*debut|★/i.test(text)) return true;
  if (getSpeciesUnavailableReason(dexId, 'shiny') === null) return true;
  if (meta?.canBeShiny === false) return false;
  return false;
}

export function autoMatchEventWithLists(
  event: EventTemplate,
  myHundo: CategoryState,
  myShiny: CategoryState,
  existingMarks: Record<string, EventTargetMark> = {}
): Record<string, EventTargetMark> {
  const next: Record<string, EventTargetMark> = { ...existingMarks };

  for (const sec of event.sections) {
    if (sec.unownLetters && sec.unownLetters.length > 0) {
      for (const letter of sec.unownLetters) {
        const key = getUnownMarkKey(letter);
        const wantsHundo = !isUnownLetterObtained(myHundo, letter);
        const wantsShiny = !isUnownLetterObtained(myShiny, letter);
        const prev = next[key];
        if (prev) {
          // Respect user's saved manual interest & tags completely
          next[key] = prev;
          continue;
        }
        const tags: EventMarkTag[] = [];
        if (wantsHundo) tags.push('100%');
        if (wantsShiny) tags.push('Shiny');

        const interest: EventInterestLevel =
          wantsHundo || wantsShiny ? 'interested' : 'skip';

        next[key] = {
          dexId: 201,
          interest,
          tags,
        };
      }
      continue;
    }

    if (sec.customEntries && sec.customEntries.length > 0) {
      for (const custom of sec.customEntries) {
        const key = custom.markKey;
        if (existingMarks[key]) {
          next[key] = existingMarks[key];
          continue;
        }
        const formHint = `${custom.displayName ?? ''} ${custom.markKey ?? ''} ${custom.subtitle ?? ''}`;
        const wantsHundo = isEventEntryWantedInCategory(myHundo, custom.dexId, formHint);
        const shinyPossible = isEventEntryShinyPossible(custom.dexId, custom);
        const wantsShiny =
          shinyPossible && isEventEntryWantedInCategory(myShiny, custom.dexId, formHint);
        const prevComputed = next[key];
        const tagSet = new Set<EventMarkTag>([
          ...(prevComputed?.tags ?? []),
          ...(custom.defaultTags ?? []),
        ]);
        if (!shinyPossible && !prevComputed?.tags.includes('Shiny')) tagSet.delete('Shiny');
        if (wantsHundo) tagSet.add('100%');
        if (wantsShiny) tagSet.add('Shiny');

        const interest: EventInterestLevel =
          prevComputed?.interest === 'priority'
            ? 'priority'
            : prevComputed?.interest === 'interested' ||
                custom.defaultInterested ||
                wantsHundo ||
                wantsShiny
              ? 'interested'
              : 'skip';

        next[key] = {
          dexId: custom.dexId,
          interest,
          tags: Array.from(tagSet),
        };
      }
    }

    for (const dexId of sec.dexIds) {
      const key = String(dexId);
      if (existingMarks[key]) {
        // Respect user's saved manual interest & tags completely
        next[key] = existingMarks[key];
        continue;
      }
      const meta = sec.pokemonMeta?.[dexId];
      const wantsHundo = isEventEntryWantedInCategory(myHundo, dexId, '');
      const shinyPossible = isEventEntryShinyPossible(dexId, meta);
      const wantsShiny = shinyPossible && isEventEntryWantedInCategory(myShiny, dexId, '');
      const prevComputed = next[key];
      const tagSet = new Set<EventMarkTag>(prevComputed?.tags ?? []);
      if (wantsHundo) tagSet.add('100%');
      if (wantsShiny) tagSet.add('Shiny');

      const interest: EventInterestLevel =
        prevComputed?.interest === 'priority'
          ? 'priority'
          : prevComputed?.interest === 'interested' || wantsHundo || wantsShiny
            ? 'interested'
            : 'skip';

      next[key] = {
        dexId,
        interest,
        tags: Array.from(tagSet),
      };
    }
  }
  return next;
}

export function summarizeEventMarks(
  event: EventTemplate,
  marks: Record<string, EventTargetMark>
): {
  total: number;
  priority: number;
  interested: number;
  skip: number;
  priorityDexIds: number[];
} {
  const uniqueKeys = new Map<string, number>();
  for (const s of event.sections) {
    if (s.unownLetters && s.unownLetters.length > 0) {
      for (const letter of s.unownLetters) {
        uniqueKeys.set(getUnownMarkKey(letter), 201);
      }
    } else {
      if (s.customEntries && s.customEntries.length > 0) {
        for (const custom of s.customEntries) {
          uniqueKeys.set(custom.markKey, custom.dexId);
        }
      }
      for (const id of s.dexIds) uniqueKeys.set(String(id), id);
    }
  }
  let priority = 0;
  let interested = 0;
  let skip = 0;
  const priorityDexIds: number[] = [];

  for (const [key, dexId] of uniqueKeys.entries()) {
    const level = marks[key]?.interest ?? 'interested';
    if (level === 'priority') {
      priority++;
      priorityDexIds.push(dexId);
    } else if (level === 'interested') {
      interested++;
    } else {
      skip++;
    }
  }
  return { total: uniqueKeys.size, priority, interested, skip, priorityDexIds };
}

export function buildEventSearchString(priorityDexIds: number[]): string {
  return Array.from(new Set(priorityDexIds))
    .sort((a, b) => a - b)
    .map((id) => String(id))
    .join(',');
}

/**
 * Groups mission-based Pokémon encounters (`missionTask`) and non-Pokémon item rewards
 * (`missionItemRewards`) inside a section in their original display order.
 */
export function groupSectionMissions(section: EventSectionTemplate): {
  groups: EventMissionGroup[];
  nonMissionCustomEntries: EventCustomEntry[];
} {
  const groupMap = new Map<string, EventMissionGroup>();
  const nonMissionCustomEntries: EventCustomEntry[] = [];

  for (const entry of section.customEntries ?? []) {
    const task = entry.missionTask?.trim();
    if (!task) {
      nonMissionCustomEntries.push(entry);
      continue;
    }
    let grp = groupMap.get(task);
    if (!grp) {
      grp = { task, entries: [], itemRewards: [] };
      groupMap.set(task, grp);
    }
    grp.entries.push(entry);
  }

  for (const item of section.missionItemRewards ?? []) {
    const task = item.task?.trim();
    const validRewards = (item.rewards ?? []).map((r) => r.trim()).filter(Boolean);
    if (!task || validRewards.length === 0) continue;
    let grp = groupMap.get(task);
    if (!grp) {
      grp = { task, entries: [], itemRewards: [] };
      groupMap.set(task, grp);
    }
    for (const rew of validRewards) {
      if (!grp.itemRewards.includes(rew)) {
        grp.itemRewards.push(rew);
      }
    }
  }

  return {
    groups: Array.from(groupMap.values()),
    nonMissionCustomEntries,
  };
}

/** Counts distinct Field/Timed/Special Research tasks across an event. */
export function countEventMissionTasks(event: EventTemplate): number {
  const tasks = new Set<string>();
  for (const sec of event.sections) {
    for (const entry of sec.customEntries ?? []) {
      const t = entry.missionTask?.trim();
      if (t) tasks.add(`${sec.id}::${t}`);
    }
    for (const item of sec.missionItemRewards ?? []) {
      const t = item.task?.trim();
      if (t) tasks.add(`${sec.id}::${t}`);
    }
  }
  return tasks.size;
}
