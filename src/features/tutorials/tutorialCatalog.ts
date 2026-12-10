export type TutorialIconId =
  | 'home'
  | 'pokedex'
  | 'forms'
  | 'shundos'
  | 'trades'
  | 'vivillon'
  | 'events'
  | 'xxl'
  | 'scanner'
  | 'competition'
  | 'profile';

export type TutorialDemoKind =
  | 'pokedex-raichu-alola'
  | 'profile-vivillon-tip'
  | 'xxl-top5-demo'
  | 'events-ticket-demo'
  | 'friends-rooms-demo';

export interface TutorialStepDef {
  id: string;
  sinceVersion: string;
  title: string;
  body: string;
  icon: TutorialIconId;
  demoKind?: TutorialDemoKind;
}

export interface SectionTutorialDef {
  sectionId: string;
  title: string;
  version: string;
  steps: TutorialStepDef[];
}

export const SECTION_TUTORIALS: readonly SectionTutorialDef[] = [
  {
    sectionId: 'home',
    title: 'Inicio y Navegación',
    version: '3.1.0',
    steps: [
      {
        id: 'home-friends-rooms',
        sinceVersion: '3.1.0',
        title: 'Tus listas + Amigos y Salas arriba',
        body: 'Tus listas siguen siempre en el centro. Arriba puedes tocar directamente a tus Amigos conectados o desplegar tus Salas/Grupos para cambiar de sala o renombrarla.',
        icon: 'home',
        demoKind: 'friends-rooms-demo',
      },
      {
        id: 'home-pinned-shortcuts',
        sinceVersion: '3.1.0',
        title: 'Fija hasta 3 accesos favoritos',
        body: 'Usa el icono de chincheta en las tarjetas de Inicio para fijar tus 3 funciones más usadas en la parte superior.',
        icon: 'home',
      },
      {
        id: 'home-profile-setup',
        sinceVersion: '3.1.0',
        title: 'Completa tu Perfil de entrenador',
        body: 'Configura tu motivo de Vivillon, tu código de amigo y si quieres aparecer en el Buscador de Amigos tocando tu @usuario arriba.',
        icon: 'profile',
        demoKind: 'profile-vivillon-tip',
      },
    ],
  },
  {
    sectionId: 'pokedex',
    title: 'Pokédex y Código',
    version: '3.1.0',
    steps: [
      {
        id: 'pokedex-toggle',
        sinceVersion: '3.1.0',
        title: 'Toca un Pokémon para marcarlo',
        body: 'Los Pokémon iluminados son los que todavía te faltan y salen en tu código de búsqueda de Pokémon GO. Al tocar uno lo marcas como obtenido y desaparece del código.',
        icon: 'pokedex',
        demoKind: 'pokedex-raichu-alola',
      },
      {
        id: 'pokedex-forms-pill',
        sinceVersion: '3.1.0',
        title: 'Botón + Forma sincronizado',
        body: 'Toca la pastilla «+ Forma» (o las etiquetas //alola, //galar...) debajo del nombre para elegir formas regionales, género o notas sin tapar el sprite. Se sincroniza al instante con Formas.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'forms',
    title: 'Formas y Regionales',
    version: '3.1.0',
    steps: [
      {
        id: 'forms-bidirectional',
        sinceVersion: '3.1.0',
        title: 'Sincronización bidireccional',
        body: 'Cualquier forma que marques o desmarques aquí actualiza tu Pokédex y tu código de búsqueda al instante, y viceversa.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'shundos',
    title: 'Vitrina de Shundos (100% ★)',
    version: '3.1.0',
    steps: [
      {
        id: 'shundos-showcase',
        sinceVersion: '3.1.0',
        title: 'Tu colección de 100% variocolor',
        body: 'Esta vitrina visual es totalmente opcional e independiente de tus códigos de búsqueda. Marca tus Shundos para enseñarlos en tu perfil o sala.',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'trades',
    title: 'Intercambios y Sesión diaria',
    version: '3.1.0',
    steps: [
      {
        id: 'trades-auto-match',
        sinceVersion: '3.1.0',
        title: 'Matches automáticos y búsqueda en GO',
        body: 'Lo que buscas sale automáticamente de tus códigos (100% y Shinies). En cada amigo pulsa «Copiar búsqueda en GO» para filtrar en el juego exactamente lo que busca.',
        icon: 'trades',
      },
      {
        id: 'trades-session',
        sinceVersion: '3.1.0',
        title: 'Control de sesión diaria',
        body: 'Lleva el recuento de tus intercambios especiales del día (adaptado a Viernes de Amistad), el límite diario y los ★ Con Suerte conseguidos hoy.',
        icon: 'trades',
      },
    ],
  },
  {
    sectionId: 'vivillon_finder',
    title: 'Buscador de Amigos por Vivillon',
    version: '3.1.0',
    steps: [
      {
        id: 'vivillon-finder-privacy',
        sinceVersion: '3.1.0',
        title: 'Solo motivo de Vivillon (cero ubicación)',
        body: 'Filtra entrenadores por el motivo de Vivillon que necesites, copia su código en 1 toque y consulta vuestra compatibilidad de intercambios sin compartir ubicación ni país.',
        icon: 'vivillon',
        demoKind: 'profile-vivillon-tip',
      },
    ],
  },
  {
    sectionId: 'events',
    title: 'Planificador de Eventos',
    version: '3.1.0',
    steps: [
      {
        id: 'events-ticket-cross',
        sinceVersion: '3.1.0',
        title: 'Cruce automático y modo Gratis vs. Entrada',
        body: 'Los eventos se cruzan por defecto con tus faltantes 100% y Shiny. Activa «Tengo entrada» para actualizar bonus, spawns exclusivos y probabilidad shiny al instante.',
        icon: 'events',
        demoKind: 'events-ticket-demo',
      },
    ],
  },
  {
    sectionId: 'showcase',
    title: 'Exhibiciones XXL y Top 5',
    version: '3.1.0',
    steps: [
      {
        id: 'xxl-top5',
        sinceVersion: '3.1.0',
        title: 'Top 5 local + escaneo en 1 toque',
        body: 'Guarda tus 5 mejores puntuaciones por especie (límite de los Martes de Exhibiciones). Al escanear sabrás al instante si entra en tu Top 5 o si es transferible.',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
    ],
  },
  {
    sectionId: 'scanner',
    title: 'Escáner Flotante (IV, XXL y Captura β)',
    version: '3.1.0',
    steps: [
      {
        id: 'scanner-compact',
        sinceVersion: '3.1.0',
        title: 'Ventana flotante ligera y Captura β',
        body: 'El panel se ancla abajo sin tapar el juego, copia automáticamente el mote y en Captura β puedes alternar Nv. 15 / 20 / 25 para detectar un ¡100% Master Ball! al vuelo.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'competition',
    title: 'Competición 8 horas',
    version: '3.1.0',
    steps: [
      {
        id: 'comp-guests',
        sinceVersion: '3.1.0',
        title: 'Sala rápida e invitados sin la app',
        body: 'Crea una sala de competición en 1 toque y añade participantes invitados en local al mismo marcador aunque no tengan la app instalada.',
        icon: 'competition',
      },
    ],
  },
];

export const TUTORIAL_BY_SECTION = new Map<string, SectionTutorialDef>(
  SECTION_TUTORIALS.map((t) => [t.sectionId, t])
);
