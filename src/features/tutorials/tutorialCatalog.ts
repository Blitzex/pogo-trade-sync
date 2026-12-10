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

export type TutorialMenuGroupId =
  | 'inicio'
  | 'codigo'
  | 'valoracion'
  | 'intercambios'
  | 'eventos'
  | 'utilidades';

export interface TutorialMenuGroupDef {
  id: TutorialMenuGroupId;
  title: string;
  subtitle: string;
}

export const TUTORIAL_MENU_GROUPS: readonly TutorialMenuGroupDef[] = [
  {
    id: 'inicio',
    title: 'Inicio y Navegación',
    subtitle: 'Barra inferior, contadores y salas',
  },
  {
    id: 'codigo',
    title: 'Pokédex y Código',
    subtitle: 'Pokédex, Formas, Unown, Vivillon, Shundos, 0% e Inventario',
  },
  {
    id: 'valoracion',
    title: 'Valoración y Combate',
    subtitle: 'Escáner IV/Captura β, Exhibiciones XXL, PvP y Raids',
  },
  {
    id: 'intercambios',
    title: 'Intercambios y Amigos',
    subtitle: 'Matches automáticos, sesión diaria y Buscador Vivillon',
  },
  {
    id: 'eventos',
    title: 'Eventos y Competición',
    subtitle: 'Tour de Alola, historial jugado y Competición 8h',
  },
  {
    id: 'utilidades',
    title: 'Utilidades y Ajustes',
    subtitle: 'Valor de Cajas, temas Lujo/Pokéball y avisos',
  },
];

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
  menuGroup: TutorialMenuGroupId;
  title: string;
  version: string;
  steps: TutorialStepDef[];
}

export const SECTION_TUTORIALS: readonly SectionTutorialDef[] = [
  {
    sectionId: 'home',
    menuGroup: 'inicio',
    title: 'Inicio y Navegación',
    version: '3.1.1',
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
        sinceVersion: '3.1.1',
        title: '3 accesos rápidos en la barra inferior',
        body: 'Usa el icono de chincheta en las tarjetas de Inicio para personalizar los 3 botones flotantes de abajo (por defecto Inicio, IV y XXL).',
        icon: 'home',
      },
      {
        id: 'home-custom-stats',
        sinceVersion: '3.1.1',
        title: 'Tarjetas de Inicio personalizables (máx. 3)',
        body: 'Por defecto ves Cienes y Shinies. Pulsa el icono de ajustes en las tarjetas para añadir o intercambiar Shundos y 0% (Nundos), hasta 3 a la vez.',
        icon: 'shundos',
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
    sectionId: 'dex_hub',
    menuGroup: 'codigo',
    title: 'Menú de Código y Pokédex',
    version: '3.1.1',
    steps: [
      {
        id: 'dex-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Todo lo que afecta a tus listas en un sitio',
        body: 'Aquí tienes Pokédex, Formas, Vivillon, Unown, Disfraces, Limpiar Inventario y las colecciones visuales opcionales de Shundos (100% ★) y 0% (Nundos).',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'pokedex',
    menuGroup: 'codigo',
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
    menuGroup: 'codigo',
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
    sectionId: 'vivillon',
    menuGroup: 'codigo',
    title: 'Colección de Vivillon',
    version: '3.1.1',
    steps: [
      {
        id: 'vivillon-checklist',
        sinceVersion: '3.1.1',
        title: 'Control de los 20 motivos',
        body: 'Los motivos que aún te faltan aparecen primero. Al marcar uno como obtenido se añade su exclusión automática en tu código de búsqueda.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'unown',
    menuGroup: 'codigo',
    title: 'Colección de Unown',
    version: '3.1.1',
    steps: [
      {
        id: 'unown-letters',
        sinceVersion: '3.1.1',
        title: 'Letras A–Z, ! y ? sincronizadas',
        body: 'Marca las letras que ya tienes en 100% o Shiny. Las que te faltan aparecen primero y se cruzan automáticamente con eventos como el Tour de Alola.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'costumes',
    menuGroup: 'codigo',
    title: 'Disfraces y Clones',
    version: '3.1.1',
    steps: [
      {
        id: 'costumes-manage',
        sinceVersion: '3.1.1',
        title: 'Seguimiento de disfraces de evento',
        body: 'Lleva el control de Pikachu, clones y disfraces especiales indicando si los tienes o los buscas, y añade tus propios disfraces personalizados.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'shundos',
    menuGroup: 'codigo',
    title: 'Vitrina de Shundos (100% ★)',
    version: '3.1.1',
    steps: [
      {
        id: 'shundos-showcase',
        sinceVersion: '3.1.0',
        title: 'Tu colección de 100% variocolor',
        body: 'Esta vitrina visual es totalmente opcional e independiente de tus códigos de búsqueda. Marca tus Shundos para enseñarlos en tu perfil o sala.',
        icon: 'shundos',
      },
      {
        id: 'shundos-unified-dex',
        sinceVersion: '3.1.1',
        title: 'Ahora con Generaciones y Formas',
        body: 'Usa la misma interfaz de Pokédex con generaciones desplegables por color, vista Nacional y el botón «+ Forma» para marcar formas regionales o notas en cada Shundo.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'nundos',
    menuGroup: 'codigo',
    title: 'Colección 0% (Nundos)',
    version: '3.1.1',
    steps: [
      {
        id: 'nundos-overview',
        sinceVersion: '3.1.1',
        title: 'Colección visual opcional de 0/0/0',
        body: 'Marca tus Pokémon 0% por generación y forma igual que en Shundos. Incluye botón rápido para copiar el filtro «0ataque&0defensa&0salud» en Pokémon GO.',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'bag_cleaner',
    menuGroup: 'codigo',
    title: 'Limpiar Inventario Pokémon',
    version: '3.1.1',
    steps: [
      {
        id: 'bag-cleaner-safe',
        sinceVersion: '3.1.1',
        title: 'Cadena segura para transferir',
        body: 'Activa filtros como !4*, !variocolor, !xxl, !#, edad0 y tus propias etiquetas protegidas para generar una cadena limpia sin riesgo de borrar nada importante.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'tags',
    menuGroup: 'codigo',
    title: 'Filtros y Etiquetas del Código',
    version: '3.1.1',
    steps: [
      {
        id: 'tags-editor',
        sinceVersion: '3.1.1',
        title: 'Ajuste fino de tu cadena',
        body: 'Activa o desactiva filtros nativos del juego, añade etiquetas personalizadas y revisa cualquier token no reconocido de códigos pegados.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'eval_hub',
    menuGroup: 'valoracion',
    title: 'Valoración y Combate',
    version: '3.1.1',
    steps: [
      {
        id: 'eval-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Escáner IV, PvP y Raids',
        body: 'Accede al Evaluador IV con botón flotante sobre el juego, calcula rangos de Liga Super/Ultra/Máster y consulta la Chuleta de PC 100% de Raids.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'scanner',
    menuGroup: 'valoracion',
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
    sectionId: 'showcase',
    menuGroup: 'valoracion',
    title: 'Exhibiciones XXL y Top 5',
    version: '3.1.1',
    steps: [
      {
        id: 'xxl-top5',
        sinceVersion: '3.1.0',
        title: 'Top 5 local + escaneo en 1 toque',
        body: 'Guarda tus 5 mejores puntuaciones XXL (límite de los Martes de Exhibiciones). Al escanear sabrás al instante si entra en tu Top 5 o si es transferible.',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-type-buddy-only',
        sinceVersion: '3.1.1',
        title: 'Solo Por Tipo y Mejor Compañero',
        body: 'Adaptado a la mecánica vigente del juego: elige entre exhibiciones Por tipo (puntuación normalizada) o Mejor Compañero.',
        icon: 'xxl',
      },
    ],
  },
  {
    sectionId: 'pvp',
    menuGroup: 'valoracion',
    title: 'Evaluador de Rangos PvP',
    version: '3.1.1',
    steps: [
      {
        id: 'pvp-ranks',
        sinceVersion: '3.1.1',
        title: 'Comprueba el producto de stats al instante',
        body: 'Introduce la especie y sus IVs para ver su puesto exacto (Rank #1–#4096) y PC máximo en Liga Chica, Super, Ultra y Máster.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'raids',
    menuGroup: 'valoracion',
    title: 'Chuleta de Raids',
    version: '3.1.1',
    steps: [
      {
        id: 'raids-cp',
        sinceVersion: '3.1.1',
        title: 'PC 100% (Nv. 20 / 25) y debilidades',
        body: 'Consulta de un vistazo el PC perfecto normal y con clima potenciado de los jefes de Incursión junto a sus debilidades.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'trades',
    menuGroup: 'intercambios',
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
    menuGroup: 'intercambios',
    title: 'Buscador de Amigos por Vivillon',
    version: '3.1.1',
    steps: [
      {
        id: 'vivillon-finder-privacy',
        sinceVersion: '3.1.0',
        title: 'Solo motivo de Vivillon (cero ubicación)',
        body: 'Filtra entrenadores por el motivo de Vivillon que necesites, copia su código en 1 toque y consulta vuestra compatibilidad de intercambios sin compartir ubicación ni país.',
        icon: 'vivillon',
        demoKind: 'profile-vivillon-tip',
      },
      {
        id: 'vivillon-finder-multiselect',
        sinceVersion: '3.1.1',
        title: 'Selección múltiple de motivos',
        body: 'Ahora puedes marcar varios motivos de Vivillon a la vez o pulsar «Los que me faltan» para filtrar todos los patrones pendientes de golpe.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'events_hub',
    menuGroup: 'eventos',
    title: 'Eventos y Competición',
    version: '3.1.1',
    steps: [
      {
        id: 'events-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Planifica y compite con tu grupo',
        body: 'Entra al Planificador de Eventos para preparar hábitats, Unown y prioridades, o abre Competición 8h para llevar el marcador en directo con tus amigos.',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'events',
    menuGroup: 'eventos',
    title: 'Planificador de Eventos',
    version: '3.1.1',
    steps: [
      {
        id: 'events-ticket-cross',
        sinceVersion: '3.1.0',
        title: 'Cruce automático y modo Gratis vs. Entrada',
        body: 'Los eventos se cruzan por defecto con tus faltantes 100% y Shiny. Activa «Tengo entrada» para actualizar bonus, spawns exclusivos y probabilidad shiny al instante.',
        icon: 'events',
        demoKind: 'events-ticket-demo',
      },
      {
        id: 'events-unown-history',
        sinceVersion: '3.1.1',
        title: 'Unown por letra e Historial jugado',
        body: 'Cada letra de Unown del evento se sincroniza por separado con tu lista de Unown, y puedes guardar un historial con tus capturas y notas al terminar el evento.',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'competition',
    menuGroup: 'eventos',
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
  {
    sectionId: 'box_value',
    menuGroup: 'utilidades',
    title: 'Calculadora de Cajas',
    version: '3.1.1',
    steps: [
      {
        id: 'box-value-usage',
        sinceVersion: '3.1.1',
        title: 'Comprueba si una caja merece la pena',
        body: 'Introduce el precio en Pokémonedas y los objetos incluidos (pases, incubadoras, partículas) para calcular el ahorro real respecto a la tienda.',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'settings',
    menuGroup: 'utilidades',
    title: 'Temas, Avisos y Copias de Seguridad',
    version: '3.1.1',
    steps: [
      {
        id: 'settings-theme-updater',
        sinceVersion: '3.1.1',
        title: 'Tema Lujo Ball / Pokéball y avisos automáticos',
        body: 'En Ajustes puedes alternar entre Modo Oscuro (Lujo Ball) y Modo Claro (Pokéball), comprobar el estado de avisos en segundo plano y hacer copias de seguridad.',
        icon: 'profile',
      },
    ],
  },
];

export const TUTORIAL_BY_SECTION = new Map<string, SectionTutorialDef>(
  SECTION_TUTORIALS.map((t) => [t.sectionId, t])
);
