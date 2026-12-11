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
    title: 'Inicio, Amigos y Navegación',
    subtitle: 'Barra de 5 iconos, Amigos en línea y tarjetas',
  },
  {
    id: 'codigo',
    title: 'Pokédex y Código',
    subtitle: 'Pokédex, Formas, Unown, Vivillon, Disfraces, Shundos, 0% e Inventario',
  },
  {
    id: 'valoracion',
    title: 'Valoración y Combate',
    subtitle: 'Escáner IV/Captura β, Exhibiciones XXL, PvP y Raids',
  },
  {
    id: 'intercambios',
    title: 'Intercambios y Amigos',
    subtitle: 'Matches automáticos, Disfraces sin registrar y Buscador Vivillon',
  },
  {
    id: 'eventos',
    title: 'Eventos y Competición',
    subtitle: 'Tour de Alola, Unown por letra, historial jugado y Competición 8h',
  },
  {
    id: 'utilidades',
    title: 'Utilidades, Perfil y Ajustes',
    subtitle: 'Valor de Cajas, Perfil, Grupos, temas Lujo/Honor y avisos',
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
    version: '3.1.2',
    steps: [
      {
        id: 'home-friends-rooms',
        sinceVersion: '3.1.2',
        title: 'Tus listas + Amigos con estado real',
        body: 'Agrega amigos y cambia entre tu lista y la suya al instante. Solo se muestra «En línea» cuando tu amigo tiene la app abierta de verdad; si no, verás cuándo se sincronizó su lista. Los Grupos quedan reservados para eventos en grupo.',
        icon: 'home',
        demoKind: 'friends-rooms-demo',
      },
      {
        id: 'home-bottom-5icons',
        sinceVersion: '3.1.2',
        title: 'Barra inferior de 5 iconos (Casa fija en el centro)',
        body: 'El icono de Casa siempre queda fijo en el centro. Puedes fijar hasta 4 accesos solo-icono (2 a cada lado, por defecto IV a la izquierda y XXL a la derecha) usando la chincheta en cualquier tarjeta de Inicio o submenú.',
        icon: 'home',
      },
      {
        id: 'home-custom-stats',
        sinceVersion: '3.1.1',
        title: 'Tarjetas de Inicio personalizables (máx. 3)',
        body: 'Por defecto ves Cienes y Shinies. Pulsa «Personalizar» para añadir o intercambiar Shundos y Nundos 0% (máximo 3 a la vez).',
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
    version: '3.1.2',
    steps: [
      {
        id: 'dex-hub-overview',
        sinceVersion: '3.1.2',
        title: 'Todas tus colecciones en un solo sitio',
        body: 'Accede a Pokédex, Formas, Vivillon, Unown, Disfraces, Limpiar Inventario, Filtros y las colecciones opcionales de Shundos (100% ★) y Nundos (0%). Puedes fijar cualquiera en la barra inferior con su chincheta.',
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
    version: '3.1.2',
    steps: [
      {
        id: 'costumes-manage',
        sinceVersion: '3.1.2',
        title: 'Marca los que tienes y los «Sin registrar»',
        body: 'Toca cualquier disfraz para alternar entre Falta y Tengo (como en la Pokédex). Usa el botón «Sin reg.» en los que ni siquiera tienes registrados aún para localizarlos rápido en Intercambios.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'shundos',
    menuGroup: 'codigo',
    title: 'Vitrina de Shundos (100% ★)',
    version: '3.1.2',
    steps: [
      {
        id: 'shundos-showcase',
        sinceVersion: '3.1.0',
        title: 'Tu colección de 100% variocolor',
        body: 'Esta vitrina visual es totalmente opcional e independiente de tus códigos de búsqueda. Marca tus Shundos para enseñarlos en tu perfil o a tus amigos.',
        icon: 'shundos',
      },
      {
        id: 'shundos-unified-dex',
        sinceVersion: '3.1.2',
        title: 'Vista Nacional + Tengo, Generaciones y Formas',
        body: 'Abre directamente en Nacional y Tengo para ver tus Shundos al instante, con desplegables por generación con colores y el botón «+ Forma» para marcar formas regionales o notas.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'nundos',
    menuGroup: 'codigo',
    title: 'Colección 0% (Nundos)',
    version: '3.1.2',
    steps: [
      {
        id: 'nundos-overview',
        sinceVersion: '3.1.2',
        title: 'Colección visual opcional de 0/0/0',
        body: 'Abre en Nacional y Tengo con la misma interfaz de Pokédex (generaciones por color y formas). Incluye botón «0% GO» para copiar el filtro 0ataque&0defensa&0salud.',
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
    version: '3.1.2',
    steps: [
      {
        id: 'scanner-compact',
        sinceVersion: '3.1.0',
        title: 'Ventana flotante ligera y Captura β',
        body: 'El panel se ancla abajo sin tapar el juego, copia automáticamente el mote y en Captura β puedes alternar Nv. 15 / 20 / 25 para detectar un ¡100% Master Ball! al vuelo.',
        icon: 'scanner',
      },
      {
        id: 'scanner-nicknamed-family',
        sinceVersion: '3.1.2',
        title: 'Detección mejorada en Pokémon con mote',
        body: 'Si un Pokémon evolucionado tiene mote (ej. Lycanroc Nocturno con «XXL 1080»), el escáner usa altura, peso y tipo para distinguir la evolución y forma exactas sin confundirlo con su preevolución.',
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
    version: '3.1.2',
    steps: [
      {
        id: 'trades-auto-match',
        sinceVersion: '3.1.0',
        title: 'Matches automáticos y búsqueda en GO',
        body: 'Lo que buscas sale automáticamente de tus códigos (100% y Shinies). En cada amigo pulsa «Copiar búsqueda en GO» para filtrar en el juego exactamente lo que busca.',
        icon: 'trades',
      },
      {
        id: 'trades-unregistered-costumes',
        sinceVersion: '3.1.2',
        title: 'Disfraces sin registrar en Busco',
        body: 'Los disfraces marcados como «Sin registrar» aparecen destacados en la pestaña Busco para acordarte de pedirlos en intercambios.',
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
        body: 'Marca varios motivos de Vivillon a la vez o pulsa «Los que me faltan» para filtrar todos los patrones pendientes de golpe.',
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
    sectionId: 'profile',
    menuGroup: 'utilidades',
    title: 'Perfil de Entrenador y QR',
    version: '3.1.2',
    steps: [
      {
        id: 'profile-guide',
        sinceVersion: '3.1.2',
        title: 'Tu motivo Vivillon, código y QR',
        body: 'Guarda tu código de amigo con QR escaneable, elige tu motivo de Vivillon y decide si quieres ser visible en el Buscador de Amigos (sin ubicación ni país).',
        icon: 'profile',
      },
    ],
  },
  {
    sectionId: 'rooms',
    menuGroup: 'utilidades',
    title: 'Amigos y Grupos de Eventos',
    version: '3.1.2',
    steps: [
      {
        id: 'rooms-guide',
        sinceVersion: '3.1.2',
        title: 'Sincronización cifrada con amigos y grupos',
        body: 'Conecta con amigos para compartir vuestras listas de forma cifrada, o crea un grupo con nombre propio para eventos como Competición 8h.',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'settings',
    menuGroup: 'utilidades',
    title: 'Temas Lujo/Honor, Avisos y Copias',
    version: '3.1.2',
    steps: [
      {
        id: 'settings-theme-updater',
        sinceVersion: '3.1.2',
        title: 'Temas Lujo / Honor y avisos automáticos',
        body: 'Alterna entre los temas «Lujo» (oscuro suave) y «Honor» (claro suave), comprueba el estado de avisos de actualización en segundo plano y exporta copias de seguridad.',
        icon: 'profile',
      },
    ],
  },
];

export const TUTORIAL_BY_SECTION = new Map<string, SectionTutorialDef>(
  SECTION_TUTORIALS.map((t) => [t.sectionId, t])
);
