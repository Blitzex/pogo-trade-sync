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

export type TutorialPlatformFilter = 'all' | 'android' | 'ios';

export interface TutorialStepDef {
  id: string;
  sinceVersion: string;
  title: string;
  body: string;
  icon: TutorialIconId;
  demoKind?: TutorialDemoKind;
  /** Optional platform filter: 'all' (default), 'android' (floating bubble), or 'ios' (iPhone Safari/screenshot flow). */
  platform?: TutorialPlatformFilter;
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
    version: '3.5.3',
    steps: [
      {
        id: 'home-ios-pwa-share',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'TradeSync PG en iPhone (Safari PWA)',
        body: 'Si la abres desde Safari, añádela a tu pantalla de inicio (Compartir → Añadir a pantalla de inicio) para usarla a pantalla completa, offline y con tus amigos sincronizados igual que en Android. Arriba tienes el botón de Compartir para enviar la app a Android o iPhone.',
        icon: 'home',
      },
      {
        id: 'home-live-catalog-v350',
        sinceVersion: '3.5.0',
        title: 'Base de datos auto-actualizable en todos los apartados',
        body: 'Pokédex, nuevas formas regionales, disfraces de evento, incursiones activas, eventos y bonus diarios ahora se actualizan automáticamente en segundo plano sin tener que reinstalar la app. También puedes refrescarlos cuando quieras en Ajustes.',
        icon: 'home',
      },
      {
        id: 'home-friends-only',
        sinceVersion: '3.5.3',
        title: 'Sección de Amigos, solicitudes y favoritos',
        body: 'Todo funciona por Amigos y solicitudes de amistad (aceptar/rechazar). Tu Código de Amigo de la app está en Mi Perfil; en Amigos puedes marcar con ★ a los que quieres destacar en Inicio.',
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
    version: '3.5.1',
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
      {
        id: 'pokedex-geo-regionals',
        sinceVersion: '3.5.1',
        title: 'Regionales del planeta con globo y filtro rápido',
        body: 'Los Pokémon exclusivos de una zona del mundo muestran un icono de globo junto a su número (y su zona exacta al abrirlos). Usa la pastilla «Regionales» o busca por país/hemisferio («europa», «japón», «reino unido»...). El listado se actualiza solo desde la base de datos viva.',
        icon: 'pokedex',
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
    version: '3.1.3',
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
        sinceVersion: '3.1.3',
        title: 'Formas regionales en su generación y tarjetas limpias',
        body: 'Abre en Nacional + Tengo y usa la misma lógica regional que la Pokédex: si marcas un Raticate //alola o Farfetch\'d //galar, aparece y cuenta en Alola o Galar (+N reg.) y no en Kanto.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'nundos',
    menuGroup: 'codigo',
    title: 'Colección 0% (Nundos)',
    version: '3.1.3',
    steps: [
      {
        id: 'nundos-overview',
        sinceVersion: '3.1.3',
        title: 'Colección visual 0/0/0 con lógica regional unificada',
        body: 'Abre en Nacional + Tengo con encabezados limpios y la misma clasificación regional de la Pokédex (Alola, Galar, Hisui y Paldea en su propia generación). Incluye botón «0% GO» para copiar 0ataque&0defensa&0salud.',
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
        body: 'Activa filtros como !4*, !variocolor, !xxl, !#, edad0 y reutiliza automáticamente tus etiquetas personales de Filtros para limpiar la bolsa sin borrar nada importante.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'tags',
    menuGroup: 'codigo',
    title: 'Filtros y Etiquetas del Código',
    version: '3.5.2',
    steps: [
      {
        id: 'tags-editor',
        sinceVersion: '3.1.1',
        title: 'Ajuste fino de tu cadena',
        body: 'Activa o desactiva filtros nativos del juego, añade etiquetas personalizadas y revisa cualquier token no reconocido de códigos pegados.',
        icon: 'pokedex',
      },
      {
        id: 'tags-personal-only',
        sinceVersion: '3.5.2',
        title: 'Etiquetas excluidas solo para tu cuenta',
        body: 'Tus !etiqueta excluidas son personales: se aplican automáticamente cuando copias tu código o el de un amigo, y nunca se envían a los demás. Cada entrenador usa solo las suyas.',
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
    title: 'Escáner de Valoración (IV, XXL y Captura β)',
    version: '3.5.0',
    steps: [
      {
        id: 'scanner-ios-screenshot',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'Escaneo por captura de pantalla en iPhone',
        body: 'Pulsa «Importar captura de valoración» y elige una captura de Pokémon GO desde Fotos. La app lee localmente las 3 barras de Ataque, Defensa y PS (1 a 7+ líneas), rellena tus IVs y te prepara el mote listo para copiar sin subir ninguna imagen.',
        icon: 'scanner',
      },
      {
        id: 'scanner-compact',
        sinceVersion: '3.1.3',
        platform: 'android',
        title: 'Un solo botón Activar / Quitar',
        body: 'Pulsa «Activar» para lanzar la burbuja flotante y conceder el permiso de lectura de pantalla automáticamente si falta (sin botón aparte). En Captura β alterna Nv. 15 / 20 / 25 para alertas de ¡100% Master Ball!.',
        icon: 'scanner',
      },
      {
        id: 'scanner-nicknamed-family',
        sinceVersion: '3.1.2',
        platform: 'android',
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
    version: '3.5.0',
    steps: [
      {
        id: 'xxl-ios-screenshot',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'Lectura rápida de IVs por captura en iPhone',
        body: 'En iOS puedes importar tu captura de valoración para rellenar automáticamente los IVs y calcular al instante los puntos exactos de Exhibición Por Tipo o Mejor Compañero (con selector de forma y Top 5 local).',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-top5',
        sinceVersion: '3.1.3',
        platform: 'android',
        title: 'Activación en 1 botón, 1 toque sin bucles y Top 5',
        body: '«Activar» enciende a la vez la burbuja y el escaneo en pantalla. El aviso de espera de 1 toque ya no tapa el texto del líder (arreglado en Pumpkaboo con mote) y te avisa si entra en tu Top 5.',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-type-buddy-only',
        sinceVersion: '3.1.8',
        title: 'Exhibiciones Por Tipo, Mejor Compañero y formas',
        body: 'Tanto Por Tipo como Mejor Compañero puntúan respecto a cada especie y forma (con selector rápido en Dialga, Palkia, Giratina, Kyurem o Lycanroc). Además, en modo XXL el escáner exige siempre la ficha limpia si empiezas por valoración y ajusta el mote copiado al límite de 12 caracteres.',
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
    version: '3.5.6',
    steps: [
      {
        id: 'events-missions',
        sinceVersion: '3.5.6',
        title: 'Misiones del evento (qué sale y en cuál)',
        body: 'Cada evento muestra ahora sus tareas de Investigación de campo, temporal y especial agrupadas por misión exacta, con cada Pokémon que puede salir, su PC 100% (Nv. 15) y el mismo cruce automático con tus listas.',
        icon: 'events',
      },
      {
        id: 'events-ticket-cross',
        sinceVersion: '3.1.0',
        title: 'Cruce automático y modo Gratis vs. Entrada',
        body: 'Activa «Tengo entrada» y despliega o pliega los bonus del evento cuando quieras para ver spawns exclusivos y probabilidad shiny sin ocupar espacio.',
        icon: 'events',
        demoKind: 'events-ticket-demo',
      },
      {
        id: 'events-priority-vs-interested',
        sinceVersion: '3.5.2',
        title: 'Interesa automático y Prioridad personal',
        body: 'Los Pokémon que te faltan en 100% o Shiny se marcan solos como «Interesa». Reserva «Prioridad» para los que tú quieras priorizar en raids o búsqueda, y cambia libremente cualquier tarjeta entre Prioridad, Interesa o Paso.',
        icon: 'events',
      },
      {
        id: 'events-unown-history',
        sinceVersion: '3.1.3',
        title: 'Actualización oficial automática, Unown e Historial',
        body: 'Los eventos y bonus de temporada se descargan automáticamente en cuanto se publican novedades oficiales, sin reinstalar la app. Incluye Unown por letra e historial de eventos jugados.',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'competition',
    menuGroup: 'eventos',
    title: 'Competición 8 horas',
    version: '3.5.3',
    steps: [
      {
        id: 'comp-guests',
        sinceVersion: '3.5.3',
        title: 'Marcador con amigos e invitados locales',
        body: 'Inicia una competición de 8 horas directamente con tus amigos y añade participantes invitados en local aunque no tengan la app instalada.',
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
    version: '3.5.3',
    steps: [
      {
        id: 'profile-guide',
        sinceVersion: '3.1.2',
        title: 'Tu motivo Vivillon, código y QR',
        body: 'Guarda tu código de Pokémon GO con QR escaneable, elige tu motivo de Vivillon y decide si quieres ser visible en el Buscador de Amigos (sin ubicación ni país).',
        icon: 'profile',
      },
      {
        id: 'profile-private-geo',
        sinceVersion: '3.5.2',
        title: 'Mi zona exacta privada para regionales',
        body: 'Escribe tu ciudad o zona actual (ej. Madrid, París, Tokio...) para ver en Pokédex → Regionales exactamente qué Pokémon y formas salen ahí. Es 100 % privada y nadie más puede verla.',
        icon: 'profile',
      },
      {
        id: 'profile-avatars-and-app-code',
        sinceVersion: '3.5.3',
        title: 'Avatares offline y tu Código de Amigo de la app',
        body: 'Tu icono por defecto usa el Unown de tu inicial (o icono genérico si empieza por número/símbolo) y puedes elegir entre 57 sprites de entrenadores sin gastar datos. Tu Código de Amigo de TradeSync PG (8 dígitos) ahora vive aquí en Mi Perfil.',
        icon: 'profile',
      },
    ],
  },
  {
    sectionId: 'rooms',
    menuGroup: 'utilidades',
    title: 'Sección de Amigos y Solicitudes',
    version: '3.5.3',
    steps: [
      {
        id: 'rooms-guide',
        sinceVersion: '3.5.3',
        title: 'Amigos con solicitudes, favoritos y avisos agrupados',
        body: 'Añade entrenadores por su Código de Amigo de la app o @usuario (aceptando su solicitud), destaca con ★ a tus favoritos para Inicio y recibe avisos exactos sin spam cuando actualicen sus listas.',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'settings',
    menuGroup: 'utilidades',
    title: 'Cuenta privada, Idioma y Temas',
    version: '3.5.3',
    steps: [
      {
        id: 'settings-theme-updater',
        sinceVersion: '3.1.5',
        title: 'Cuenta con contraseña, Temas Lujo/Honor y Diagnóstico',
        body: 'Vincula tu perfil con contraseña para guardar una copia privada en la nube, cambia tu contraseña cuando quieras, alterna entre los temas «Lujo» y «Honor» y gestiona actualizaciones o envíos de diagnóstico.',
        icon: 'profile',
      },
      {
        id: 'settings-en-language',
        sinceVersion: '3.5.3',
        title: 'Español / Inglés con adaptación automática de códigos',
        body: 'Puedes cambiar la app entre Español e Inglés desde Ajustes. Al copiar la lista de un amigo que juegue en otro idioma, los filtros y Vivillon se traducen automáticamente al idioma de tu juego manteniendo siempre tus etiquetas excluidas.',
        icon: 'profile',
      },
    ],
  },
];

export const TUTORIAL_BY_SECTION = new Map<string, SectionTutorialDef>(
  SECTION_TUTORIALS.map((t) => [t.sectionId, t])
);
