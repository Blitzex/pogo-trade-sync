import type { CategoryState, EventInterestLevel, EventTargetMark } from '../../types/appTypes';
import type { EventTemplate } from './eventsCatalog';

export type EventMarkTag = '100%' | 'Shiny' | 'Shundo' | 'PvP' | 'XXL';

/**
 * Automatically cross-matches all Pokémon in an event against the user's missing 100%
 * and missing Shiny lists, assigning `priority` when missing in either list (with tags),
 * while preserving manual user targets such as optional `Shundo`.
 */
export function autoMatchEventWithLists(
  event: EventTemplate,
  myHundo: CategoryState,
  myShiny: CategoryState,
  existingMarks: Record<number, EventTargetMark> = {}
): Record<number, EventTargetMark> {
  const hundoWanted = new Set(myHundo.filter.dexEntries.map((e) => e.dexId));
  const shinyWanted = new Set(myShiny.filter.dexEntries.map((e) => e.dexId));
  const next: Record<number, EventTargetMark> = { ...existingMarks };

  for (const sec of event.sections) {
    for (const dexId of sec.dexIds) {
      const wantsHundo = hundoWanted.has(dexId);
      const wantsShiny = shinyWanted.has(dexId);
      const prev = next[dexId];
      const tags = new Set<EventMarkTag>(prev?.tags ?? []);
      if (wantsHundo) tags.add('100%');
      if (wantsShiny) tags.add('Shiny');

      const hasManualShundo = tags.has('Shundo');
      const interest: EventInterestLevel =
        wantsHundo || wantsShiny || hasManualShundo
          ? 'priority'
          : prev?.interest ?? 'skip';

      next[dexId] = {
        dexId,
        interest,
        tags: Array.from(tags),
      };
    }
  }
  return next;
}

export function summarizeEventMarks(
  event: EventTemplate,
  marks: Record<number, EventTargetMark>
): {
  total: number;
  priority: number;
  interested: number;
  skip: number;
  priorityDexIds: number[];
} {
  const uniqueDex = new Set<number>();
  for (const s of event.sections) {
    for (const id of s.dexIds) uniqueDex.add(id);
  }
  let priority = 0;
  let interested = 0;
  let skip = 0;
  const priorityDexIds: number[] = [];

  for (const id of uniqueDex) {
    const level = marks[id]?.interest ?? 'interested';
    if (level === 'priority') {
      priority++;
      priorityDexIds.push(id);
    } else if (level === 'interested') {
      interested++;
    } else {
      skip++;
    }
  }
  return { total: uniqueDex.size, priority, interested, skip, priorityDexIds };
}

export function buildEventSearchString(priorityDexIds: number[]): string {
  return Array.from(new Set(priorityDexIds))
    .sort((a, b) => a - b)
    .map((id) => String(id))
    .join(',');
}
