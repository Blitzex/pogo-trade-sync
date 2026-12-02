/**
 * Structured Pokémon GO Event Templates (offline-first base catalog).
 * Users can also create and customize their own events directly in the app.
 */

export interface EventSectionTemplate {
  id: string;
  title: string;
  dexIds: number[];
}

export interface EventTemplate {
  id: string;
  name: string;
  dateRange: string;
  category: 'gofest' | 'gotour' | 'wildarea' | 'community' | 'custom';
  sections: EventSectionTemplate[];
}

export const DEFAULT_EVENTS_CATALOG: readonly EventTemplate[] = [
  {
    id: 'go-fest-global',
    name: 'Pokémon GO Fest Global',
    dateRange: 'Fin de semana · 10:00–18:00',
    category: 'gofest',
    sections: [
      {
        id: 'raids-5',
        title: 'Incursiones 5★ / Especiales',
        dexIds: [800, 888, 889, 384, 150, 646],
      },
      {
        id: 'habitat-dawn',
        title: 'Hábitat Amanecer / Pradera',
        dexIds: [25, 133, 443, 610, 778, 996],
      },
      {
        id: 'habitat-dusk',
        title: 'Hábitat Ocaso / Ciudad',
        dexIds: [92, 246, 374, 607, 633, 885],
      },
      {
        id: 'eggs-7km',
        title: 'Huevos 7 km / Regionales',
        dexIds: [214, 222, 324, 441, 455, 669],
      },
    ],
  },
  {
    id: 'go-tour-global',
    name: 'Tour de Pokémon GO',
    dateRange: 'Sábado y Domingo · 10:00–18:00',
    category: 'gotour',
    sections: [
      {
        id: 'tour-raids',
        title: 'Incursiones Legendarias',
        dexIds: [483, 484, 487, 643, 644, 646],
      },
      {
        id: 'tour-wild',
        title: 'Salvajes destacados y Disfraces',
        dexIds: [25, 570, 597, 607, 624, 633],
      },
      {
        id: 'tour-eggs',
        title: 'Huevos 10 km (Regionales)',
        dexIds: [556, 561, 626, 636],
      },
    ],
  },
  {
    id: 'wild-area',
    name: 'Área Silvestre (Mighty / Dinamax)',
    dateRange: 'Sábado y Domingo · 10:00–18:00',
    category: 'wildarea',
    sections: [
      {
        id: 'mighty',
        title: 'Pokémon Formidables (Mighty)',
        dexIds: [149, 248, 376, 445, 464, 473, 635, 849],
      },
      {
        id: 'wild-raids',
        title: 'Incursiones / Combates Max',
        dexIds: [483, 484, 849, 884, 901],
      },
    ],
  },
];
