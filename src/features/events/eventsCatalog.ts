/**
 * Structured Pokémon GO Event Catalog (v3.1.0 — real, clean, auto-updatable via DataCatalogService).
 * All old/filler events have been removed.
 */

export type EventPokemonAccess = 'free' | 'ticket' | 'exclusive';

export interface EventPokemonMeta {
  access?: EventPokemonAccess;
  boostedShiny?: boolean;
  shinyRateLabel?: string;
  note?: string;
  isMighty?: boolean;
}

export interface EventSectionTemplate {
  id: string;
  title: string;
  subtitle?: string;
  access?: EventPokemonAccess;
  dexIds: number[];
  /** Individual Unown letters (e.g. ['A','L','M','N','O','S','U']) synced one-by-one with the user's Unown list */
  unownLetters?: string[];
  pokemonMeta?: Record<number, EventPokemonMeta>;
}

export interface EventBonusBreakdown {
  free: string[];
  ticket: string[];
  freeShinyRate: string;
  ticketShinyRate: string;
}

export interface EventTemplate {
  id: string;
  name: string;
  dateRange: string;
  category: 'gofest' | 'gotour' | 'wildarea' | 'community' | 'custom';
  /** True when the event awaits official announcement details (auto-updates via DataCatalogService) */
  awaitingOfficialInfo?: boolean;
  officialStatusNote?: string;
  bonuses?: EventBonusBreakdown;
  sections: EventSectionTemplate[];
}

export const DEFAULT_EVENTS_CATALOG: readonly EventTemplate[] = [
  {
    id: 'go-tour-alola-2027',
    name: 'Tour de Pokémon GO: Alola (Global)',
    dateRange: '27–28 feb 2027 · 10:00–18:00',
    category: 'gotour',
    bonuses: {
      free: [
        '4 hábitats rotativos cada hora (Melemele, Akala, Ula-Ula, Poni)',
        'Debut variocolor de Código Cero / Silvally y nuevos disfraces de Pikachu (Elio y Selene)',
        '1/2 distancia de eclosión en Huevos de 2, 5 y 10 km (Oricorio y Comfey)',
        'Hasta 6 intercambios especiales por día y 1/2 coste de Polvos Estelares',
      ],
      ticket: [
        'Probabilidad de variocolor potenciada en salvajes, Incienso e Incursiones',
        'Investigación Magistral: Poipole variocolor garantizado',
        'Unown A, L, M, N, O, S, U atraídos por Incienso con ratio variocolor potenciado',
        'Encuentros adicionales exclusivos y bonificación de Caramelos ++ en Incursiones',
      ],
      freeShinyRate: 'Estándar (~1/512 · 1/20 en Incursiones 5★)',
      ticketShinyRate: 'Potenciada (~1/64–1/128 general · 1/20 en 5★)',
    },
    sections: [
      {
        id: 'alola-raids-5',
        title: 'Incursiones 5★ (Tapus, Solgaleo y Lunala)',
        subtitle: 'Ratio variocolor 1/20 en todas las incursiones legendarias',
        access: 'free',
        dexIds: [785, 786, 787, 788, 791, 792],
        pokemonMeta: {
          785: { access: 'free', boostedShiny: true, shinyRateLabel: '1/20' },
          786: { access: 'free', boostedShiny: true, shinyRateLabel: '1/20' },
          787: { access: 'free', boostedShiny: true, shinyRateLabel: '1/20' },
          788: { access: 'free', boostedShiny: true, shinyRateLabel: '1/20' },
          791: { access: 'free', boostedShiny: true, shinyRateLabel: '1/20', note: 'Solgaleo' },
          792: { access: 'free', boostedShiny: true, shinyRateLabel: '1/20', note: 'Lunala' },
        },
      },
      {
        id: 'alola-exclusives-research',
        title: 'Debuts Shiny, Disfraces e Investigación',
        subtitle: 'Código Cero/Silvally shiny, Pikachu Elio/Selene y Poipole shiny (con entrada)',
        access: 'free',
        dexIds: [772, 773, 25, 803],
        pokemonMeta: {
          772: { access: 'free', boostedShiny: true, note: 'Debut Shiny' },
          773: { access: 'free', boostedShiny: true, note: 'Evolución Código Cero' },
          25: { access: 'free', boostedShiny: true, note: 'Disfraz Elio / Selene' },
          803: { access: 'ticket', boostedShiny: true, note: 'Poipole ★ (Con entrada)' },
        },
      },
      {
        id: 'alola-habitat-melemele',
        title: 'Hábitat 1 · Isla Melemele',
        access: 'free',
        dexIds: [722, 19, 52, 731, 734, 736, 742, 744],
        pokemonMeta: {
          744: { access: 'free', boostedShiny: true, shinyRateLabel: '1/64' },
        },
      },
      {
        id: 'alola-habitat-akala',
        title: 'Hábitat 2 · Isla Akala',
        access: 'free',
        dexIds: [725, 37, 50, 747, 749, 751, 753, 755, 757, 759, 761],
        pokemonMeta: {
          37: { access: 'free', boostedShiny: true, shinyRateLabel: '1/64', note: 'Forma Alola' },
        },
      },
      {
        id: 'alola-habitat-ulaula',
        title: 'Hábitat 3 · Isla Ula-Ula',
        access: 'free',
        dexIds: [728, 27, 74, 88, 769, 774, 775, 777, 778],
        pokemonMeta: {
          27: { access: 'free', boostedShiny: true, shinyRateLabel: '1/64', note: 'Forma Alola' },
          778: { access: 'free', boostedShiny: true, note: 'Mimikyu' },
        },
      },
      {
        id: 'alola-habitat-poni',
        title: 'Hábitat 4 · Isla Poni',
        access: 'free',
        dexIds: [103, 105, 767, 771, 779, 781, 782],
        pokemonMeta: {
          103: { access: 'free', boostedShiny: true, shinyRateLabel: '1/64', note: 'Alola' },
          782: { access: 'free', boostedShiny: true, note: 'Jangmo-o' },
        },
      },
      {
        id: 'alola-eggs',
        title: 'Huevos 2 / 5 / 10 km (Regionales Alola)',
        subtitle: 'Oricorio (4 estilos), Comfey, Turtonator, Drampa y Togedemaru',
        access: 'free',
        dexIds: [741, 764, 776, 780, 765, 766],
        pokemonMeta: {
          741: { access: 'exclusive', boostedShiny: true, note: 'Huevos · 4 estilos' },
          764: { access: 'exclusive', boostedShiny: true, note: 'Comfey · Regional' },
          776: { access: 'free', boostedShiny: true, shinyRateLabel: '1/64' },
          780: { access: 'free', boostedShiny: true, shinyRateLabel: '1/64' },
        },
      },
      {
        id: 'alola-incense-unown',
        title: 'Incienso · Unown A-L-M-N-O-S-U',
        subtitle: 'Cada letra sincronizada con tu lista de Unown (potenciadas con entrada)',
        access: 'ticket',
        dexIds: [201],
        unownLetters: ['A', 'L', 'M', 'N', 'O', 'S', 'U'],
        pokemonMeta: {
          201: {
            access: 'ticket',
            boostedShiny: true,
            shinyRateLabel: '1/64 (Entrada)',
            note: 'Incienso · Letra de evento',
          },
        },
      },
    ],
  },
  {
    id: 'go-fest-global-next',
    name: 'Pokémon GO Fest Global',
    dateRange: 'Próxima edición · Fecha por confirmar',
    category: 'gofest',
    awaitingOfficialInfo: true,
    officialStatusNote:
      'Esperando información oficial. Se actualizará automáticamente en cuanto se anuncien los hábitats, incursiones y exclusivos del próximo GO Fest Global.',
    bonuses: {
      free: ['Hábitats globales y rotaciones abiertas a todos los entrenadores (pendiente de anuncio oficial)'],
      ticket: ['Probabilidad de shiny potenciada, Investigación Especial y spawns exclusivos de Incienso (pendiente de anuncio oficial)'],
      freeShinyRate: 'Por confirmar',
      ticketShinyRate: 'Por confirmar (potenciada con entrada)',
    },
    sections: [],
  },
  {
    id: 'wild-area-next',
    name: 'Área Silvestre (Formidables / Exclusivos)',
    dateRange: 'Próxima edición · Fecha por confirmar',
    category: 'wildarea',
    awaitingOfficialInfo: true,
    officialStatusNote:
      'Esperando información oficial. Mantendrá soporte completo para Pokémon Formidables (Mighty), exclusivos con entrada y Combates Max en cuanto se publique el anuncio.',
    bonuses: {
      free: ['Pokémon Formidables (Mighty) y Safari Balls en el evento global (pendiente de anuncio oficial)'],
      ticket: ['Mayor probabilidad variocolor, Formidables adicionales y recompensas exclusivas (pendiente de anuncio oficial)'],
      freeShinyRate: 'Por confirmar',
      ticketShinyRate: 'Por confirmar (potenciada con entrada)',
    },
    sections: [],
  },
];
