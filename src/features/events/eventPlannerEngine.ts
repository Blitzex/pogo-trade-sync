import type { CategoryState, EventInterestLevel, EventTargetMark } from '../../types/appTypes';
import type { EventTemplate } from './eventsCatalog';

export type EventMarkTag = '100%' | 'Shiny' | 'Shundo' | 'PvP' | 'XXL';

export function getUnownMarkKey(letter: string): string {
  return `201-${letter.toUpperCase()}`;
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
export function autoMatchEventWithLists(
  event: EventTemplate,
  myHundo: CategoryState,
  myShiny: CategoryState,
  existingMarks: Record<string, EventTargetMark> = {}
): Record<string, EventTargetMark> {
  const hundoWanted = new Set(myHundo.filter.dexEntries.map((e) => e.dexId));
  const shinyWanted = new Set(myShiny.filter.dexEntries.map((e) => e.dexId));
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

    for (const dexId of sec.dexIds) {
      const key = String(dexId);
      const wantsHundo = hundoWanted.has(dexId);
      const wantsShiny = shinyWanted.has(dexId);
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
        dexId,
        interest,
        tags,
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
