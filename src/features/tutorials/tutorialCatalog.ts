import type { AppLanguage } from '../../types/appTypes';
import { getAppLanguage } from '../../i18n/es';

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
  enTitle?: string;
  subtitle: string;
  enSubtitle?: string;
}

export const TUTORIAL_MENU_GROUPS: readonly TutorialMenuGroupDef[] = [
  {
    id: 'inicio',
    title: 'Inicio, Amigos y Navegación',
    enTitle: 'Home, Friends & Navigation',
    subtitle: 'Barra de 5 iconos, Amigos en línea y tarjetas',
    enSubtitle: '5-icon bar, online Friends, and summary cards',
  },
  {
    id: 'codigo',
    title: 'Pokédex y Código',
    enTitle: 'Pokédex & Search Code',
    subtitle: 'Pokédex, Formas, Unown, Vivillon, Disfraces, Shundos, 0% e Inventario',
    enSubtitle: 'Pokédex, Forms, Unown, Vivillon, Costumes, Shundos, 0%, and Storage',
  },
  {
    id: 'valoracion',
    title: 'Valoración y Combate',
    enTitle: 'Appraisal & Battle',
    subtitle: 'Escáner IV/Captura β, Exhibiciones XXL, PvP y Raids',
    enSubtitle: 'IV / Catch β Scanner, XXL Showcases, PvP, and Raids',
  },
  {
    id: 'intercambios',
    title: 'Amistad e Intercambios',
    enTitle: 'Friends & Trades',
    subtitle: 'XP y Huevo Suerte, Intercambios, Buscador Vivillon, Postales y Descubrir',
    enSubtitle: 'XP & Lucky Egg, Trades, Vivillon Finder, Postcards & Discover',
  },
  {
    id: 'eventos',
    title: 'Eventos y Competición',
    enTitle: 'Events & Competition',
    subtitle: 'Tour de Alola, Unown por letra, historial jugado y Competición 8h',
    enSubtitle: 'Alola Tour, Unown by letter, play history, and 8h Competition',
  },
  {
    id: 'utilidades',
    title: 'Utilidades, Perfil y Ajustes',
    enTitle: 'Utilities, Profile & Settings',
    subtitle: 'Valor de Cajas, Perfil, Grupos, temas Lujo/Honor y avisos',
    enSubtitle: 'Box Value, Profile, Friends, Luxury/Premier themes, and alerts',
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
  enTitle?: string;
  body: string;
  enBody?: string;
  icon: TutorialIconId;
  demoKind?: TutorialDemoKind;
  /** Optional platform filter: 'all' (default), 'android' (floating bubble), or 'ios' (iPhone Safari/screenshot flow). */
  platform?: TutorialPlatformFilter;
}

export interface SectionTutorialDef {
  sectionId: string;
  menuGroup: TutorialMenuGroupId;
  title: string;
  enTitle?: string;
  version: string;
  steps: TutorialStepDef[];
}

export const SECTION_TUTORIALS: readonly SectionTutorialDef[] = [
  {
    sectionId: 'home',
    menuGroup: 'inicio',
    title: 'Inicio y Navegación',
    enTitle: 'Home & Navigation',
    version: '3.5.3',
    steps: [
      {
        id: 'home-ios-pwa-share',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'TradeSync PG en iPhone (Safari PWA)',
        enTitle: 'TradeSync PG on iPhone (Safari PWA)',
        body: 'Si la abres desde Safari, añádela a tu pantalla de inicio (Compartir → Añadir a pantalla de inicio) para usarla a pantalla completa, offline y con tus amigos sincronizados igual que en Android. Arriba tienes el botón de Compartir para enviar la app a Android o iPhone.',
        enBody:
          'If you open it from Safari, add it to your Home Screen (Share → Add to Home Screen) to use it full-screen, offline, and synced with your friends just like on Android. Tap the Share button at the top to send the app to Android or iPhone.',
        icon: 'home',
      },
      {
        id: 'home-live-catalog-v350',
        sinceVersion: '3.5.0',
        title: 'Base de datos auto-actualizable en todos los apartados',
        enTitle: 'Auto-updating database across all sections',
        body: 'Pokédex, nuevas formas regionales, disfraces de evento, incursiones activas, eventos y bonus diarios ahora se actualizan automáticamente en segundo plano sin tener que reinstalar la app. También puedes refrescarlos cuando quieras en Ajustes.',
        enBody:
          'Pokédex, new regional forms, event costumes, active raids, events, and daily bonuses now update automatically in the background without reinstalling the app. You can also refresh them anytime in Settings.',
        icon: 'home',
      },
      {
        id: 'home-friends-only',
        sinceVersion: '3.5.3',
        title: 'Sección de Amigos, solicitudes y favoritos',
        enTitle: 'Friends section, requests, and favorites',
        body: 'Todo funciona por Amigos y solicitudes de amistad (aceptar/rechazar). Tu Código de Amigo de la app está en Mi Perfil; en Amigos puedes marcar con ★ a los que quieres destacar en Inicio.',
        enBody:
          'Everything works through Friends and friend requests (accept/decline). Your app Friend Code lives in My Profile; in Friends you can star (★) the ones you want highlighted on Home.',
        icon: 'home',
        demoKind: 'friends-rooms-demo',
      },
      {
        id: 'home-bottom-5icons',
        sinceVersion: '3.1.2',
        title: 'Barra inferior de 5 iconos (Casa fija en el centro)',
        enTitle: '5-icon bottom bar (Home fixed in the center)',
        body: 'El icono de Casa siempre queda fijo en el centro. Puedes fijar hasta 4 accesos solo-icono (2 a cada lado, por defecto IV a la izquierda y XXL a la derecha) usando la chincheta en cualquier tarjeta de Inicio o submenú.',
        enBody:
          'The Home icon always stays fixed in the center. You can pin up to 4 icon-only shortcuts (2 on each side — IV on the left and XXL on the right by default) using the pin icon on any Home card or submenu.',
        icon: 'home',
      },
      {
        id: 'home-custom-stats',
        sinceVersion: '3.1.1',
        title: 'Tarjetas de Inicio personalizables (máx. 3)',
        enTitle: 'Customizable Home cards (max 3)',
        body: 'Por defecto ves Cienes y Shinies. Pulsa «Personalizar» para añadir o intercambiar Shundos y Nundos 0% (máximo 3 a la vez).',
        enBody:
          'By default you see Hundos and Shinies. Tap "Customize" to add or swap Shundos and 0% Nundos (up to 3 at once).',
        icon: 'shundos',
      },
      {
        id: 'home-profile-setup',
        sinceVersion: '3.1.0',
        title: 'Completa tu Perfil de entrenador',
        enTitle: 'Complete your Trainer Profile',
        body: 'Configura tu motivo de Vivillon, tu código de amigo y si quieres aparecer en el Buscador de Amigos tocando tu @usuario arriba.',
        enBody:
          'Set your Vivillon pattern, your friend code, and whether you want to appear in the Vivillon Friend Finder by tapping your @username at the top.',
        icon: 'profile',
        demoKind: 'profile-vivillon-tip',
      },
    ],
  },
  {
    sectionId: 'dex_hub',
    menuGroup: 'codigo',
    title: 'Menú de Código y Pokédex',
    enTitle: 'Code & Pokédex Menu',
    version: '3.1.2',
    steps: [
      {
        id: 'dex-hub-overview',
        sinceVersion: '3.1.2',
        title: 'Todas tus colecciones en un solo sitio',
        enTitle: 'All your collections in one place',
        body: 'Accede a Pokédex, Formas, Vivillon, Unown, Disfraces, Limpiar Inventario, Filtros y las colecciones opcionales de Shundos (100% ★) y Nundos (0%). Puedes fijar cualquiera en la barra inferior con su chincheta.',
        enBody:
          'Access Pokédex, Forms, Vivillon, Unown, Costumes, Storage Cleaner, Filters, and the optional Shundos (100% ★) and Nundos (0%) collections. You can pin any of them to the bottom bar using its pin icon.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'pokedex',
    menuGroup: 'codigo',
    title: 'Pokédex y Código',
    enTitle: 'Pokédex & Search Code',
    version: '3.5.1',
    steps: [
      {
        id: 'pokedex-toggle',
        sinceVersion: '3.1.0',
        title: 'Toca un Pokémon para marcarlo',
        enTitle: 'Tap a Pokémon to mark it',
        body: 'Los Pokémon iluminados son los que todavía te faltan y salen en tu código de búsqueda de Pokémon GO. Al tocar uno lo marcas como obtenido y desaparece del código.',
        enBody:
          'Lit Pokémon are the ones you still need and appear in your Pokémon GO search string. Tapping one marks it as caught and removes it from your code.',
        icon: 'pokedex',
        demoKind: 'pokedex-raichu-alola',
      },
      {
        id: 'pokedex-forms-pill',
        sinceVersion: '3.1.0',
        title: 'Botón + Forma sincronizado',
        enTitle: 'Synced + Form button',
        body: 'Toca la pastilla «+ Forma» (o las etiquetas //alola, //galar...) debajo del nombre para elegir formas regionales, género o notas sin tapar el sprite. Se sincroniza al instante con Formas.',
        enBody:
          'Tap the "+ Form" pill (or tags like //alola, //galar...) below the name to pick regional forms, gender, or notes without covering the sprite. Syncs instantly with Forms.',
        icon: 'forms',
      },
      {
        id: 'pokedex-geo-regionals',
        sinceVersion: '3.5.1',
        title: 'Regionales del planeta con globo y filtro rápido',
        enTitle: 'World regionals with globe icon & quick filter',
        body: 'Los Pokémon exclusivos de una zona del mundo muestran un icono de globo junto a su número (y su zona exacta al abrirlos). Usa la pastilla «Regionales» o busca por país/hemisferio («europa», «japón», «reino unido»...). El listado se actualiza solo desde la base de datos viva.',
        enBody:
          'Pokémon exclusive to specific regions show a globe icon next to their number (and their exact region when opened). Use the "Regionals" pill or search by country/hemisphere ("europe", "japan", "united kingdom"...). The list auto-updates from the live database.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'forms',
    menuGroup: 'codigo',
    title: 'Formas y Regionales',
    enTitle: 'Forms & Regionals',
    version: '3.1.0',
    steps: [
      {
        id: 'forms-bidirectional',
        sinceVersion: '3.1.0',
        title: 'Sincronización bidireccional',
        enTitle: 'Two-way sync',
        body: 'Cualquier forma que marques o desmarques aquí actualiza tu Pokédex y tu código de búsqueda al instante, y viceversa.',
        enBody:
          'Any form you check or uncheck here updates your Pokédex and search code instantly, and vice versa.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'vivillon',
    menuGroup: 'codigo',
    title: 'Colección de Vivillon',
    enTitle: 'Vivillon Collection',
    version: '3.1.1',
    steps: [
      {
        id: 'vivillon-checklist',
        sinceVersion: '3.1.1',
        title: 'Control de los 20 motivos',
        enTitle: 'Track all 20 patterns',
        body: 'Los motivos que aún te faltan aparecen primero. Al marcar uno como obtenido se añade su exclusión automática en tu código de búsqueda.',
        enBody:
          'Patterns you still need appear first. Marking one as caught automatically adds its exclusion to your search string.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'unown',
    menuGroup: 'codigo',
    title: 'Colección de Unown',
    enTitle: 'Unown Collection',
    version: '3.1.1',
    steps: [
      {
        id: 'unown-letters',
        sinceVersion: '3.1.1',
        title: 'Letras A–Z, ! y ? sincronizadas',
        enTitle: 'Synced A–Z, !, and ? letters',
        body: 'Marca las letras que ya tienes en 100% o Shiny. Las que te faltan aparecen primero y se cruzan automáticamente con eventos como el Tour de Alola.',
        enBody:
          'Mark the letters you already own as 100% or Shiny. Missing letters appear first and automatically cross-match with events like Alola Tour.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'costumes',
    menuGroup: 'codigo',
    title: 'Disfraces y Clones',
    enTitle: 'Costumes & Clones',
    version: '3.1.2',
    steps: [
      {
        id: 'costumes-manage',
        sinceVersion: '3.1.2',
        title: 'Marca los que tienes y los «Sin registrar»',
        enTitle: 'Mark Owned and "Unregistered"',
        body: 'Toca cualquier disfraz para alternar entre Falta y Tengo (como en la Pokédex). Usa el botón «Sin reg.» en los que ni siquiera tienes registrados aún para localizarlos rápido en Intercambios.',
        enBody:
          'Tap any costume to toggle between Needed and Owned (just like the Pokédex). Use the "Unreg." button on ones you have not registered yet to find them quickly in Trades.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'shundos',
    menuGroup: 'codigo',
    title: 'Vitrina de Shundos (100% ★)',
    enTitle: 'Shundo Showcase (100% ★)',
    version: '3.1.3',
    steps: [
      {
        id: 'shundos-showcase',
        sinceVersion: '3.1.0',
        title: 'Tu colección de 100% variocolor',
        enTitle: 'Your 100% shiny collection',
        body: 'Esta vitrina visual es totalmente opcional e independiente de tus códigos de búsqueda. Marca tus Shundos para enseñarlos en tu perfil o a tus amigos.',
        enBody:
          'This visual showcase is completely optional and independent from your search strings. Mark your Shundos to display them on your profile or to friends.',
        icon: 'shundos',
      },
      {
        id: 'shundos-unified-dex',
        sinceVersion: '3.1.3',
        title: 'Formas regionales en su generación y tarjetas limpias',
        enTitle: 'Regional forms in their own generation & clean cards',
        body: 'Abre en Nacional + Tengo y usa la misma lógica regional que la Pokédex: si marcas un Raticate //alola o Farfetch\'d //galar, aparece y cuenta en Alola o Galar (+N reg.) y no en Kanto.',
        enBody:
          'Opens in National + Owned using the same regional logic as the Pokédex: marking an Alolan Raticate (//alola) or Galarian Farfetch\'d (//galar) shows and counts it under Alola or Galar (+N reg.) instead of Kanto.',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'nundos',
    menuGroup: 'codigo',
    title: 'Colección 0% (Nundos)',
    enTitle: '0% Collection (Nundos)',
    version: '3.1.3',
    steps: [
      {
        id: 'nundos-overview',
        sinceVersion: '3.1.3',
        title: 'Colección visual 0/0/0 con lógica regional unificada',
        enTitle: 'Visual 0/0/0 collection with unified regional logic',
        body: 'Abre en Nacional + Tengo con encabezados limpios y la misma clasificación regional de la Pokédex (Alola, Galar, Hisui y Paldea en su propia generación). Incluye botón «0% GO» para copiar 0ataque&0defensa&0salud.',
        enBody:
          'Opens in National + Owned with clean headers and the same regional classification as the Pokédex (Alola, Galar, Hisui, and Paldea in their own generation). Includes a "0% GO" button to copy 0attack&0defense&0hp.',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'bag_cleaner',
    menuGroup: 'codigo',
    title: 'Limpiar Inventario Pokémon',
    enTitle: 'Pokémon Storage Cleaner',
    version: '3.1.1',
    steps: [
      {
        id: 'bag-cleaner-safe',
        sinceVersion: '3.1.1',
        title: 'Cadena segura para transferir',
        enTitle: 'Safe string for transferring',
        body: 'Activa filtros como !4*, !variocolor, !xxl, !#, edad0 y reutiliza automáticamente tus etiquetas personales de Filtros para limpiar la bolsa sin borrar nada importante.',
        enBody:
          'Toggle filters like !4*, !shiny, !xxl, !#, age0 and automatically reuse your personal tags from Filters to clean your storage without transferring anything important.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'tags',
    menuGroup: 'codigo',
    title: 'Filtros y Etiquetas del Código',
    enTitle: 'Search Code Filters & Tags',
    version: '3.5.2',
    steps: [
      {
        id: 'tags-editor',
        sinceVersion: '3.1.1',
        title: 'Ajuste fino de tu cadena',
        enTitle: 'Fine-tune your search string',
        body: 'Activa o desactiva filtros nativos del juego, añade etiquetas personalizadas y revisa cualquier token no reconocido de códigos pegados.',
        enBody:
          'Toggle native in-game filters, add custom tags, and inspect any unrecognized tokens from pasted search codes.',
        icon: 'pokedex',
      },
      {
        id: 'tags-personal-only',
        sinceVersion: '3.5.2',
        title: 'Etiquetas excluidas solo para tu cuenta',
        enTitle: 'Excluded tags stay private to your account',
        body: 'Tus !etiqueta excluidas son personales: se aplican automáticamente cuando copias tu código o el de un amigo, y nunca se envían a los demás. Cada entrenador usa solo las suyas.',
        enBody:
          'Your excluded !tags are personal: they are applied automatically whenever you copy your own code or a friend\'s code, and are never sent to others. Every trainer only uses their own.',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'eval_hub',
    menuGroup: 'valoracion',
    title: 'Valoración y Combate',
    enTitle: 'Appraisal & Battle',
    version: '3.1.1',
    steps: [
      {
        id: 'eval-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Escáner IV, PvP y Raids',
        enTitle: 'IV Scanner, PvP, and Raids',
        body: 'Accede al Evaluador IV con botón flotante sobre el juego, calcula rangos de Liga Super/Ultra/Máster y consulta la Chuleta de PC 100% de Raids.',
        enBody:
          'Open the IV Evaluator with a floating overlay over the game, calculate Great/Ultra/Master League ranks, and check the 100% Raid CP cheat sheet.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'scanner',
    menuGroup: 'valoracion',
    title: 'Escáner de Valoración (IV, XXL y Captura β)',
    enTitle: 'Appraisal Scanner (IV, XXL & Catch β)',
    version: '3.5.0',
    steps: [
      {
        id: 'scanner-ios-screenshot',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'Escaneo por captura de pantalla en iPhone',
        enTitle: 'Screenshot appraisal scanning on iPhone',
        body: 'Pulsa «Importar captura de valoración» y elige una captura de Pokémon GO desde Fotos. La app lee localmente las 3 barras de Ataque, Defensa y PS (1 a 7+ líneas), rellena tus IVs y te prepara el mote listo para copiar sin subir ninguna imagen.',
        enBody:
          'Tap "Import appraisal screenshot" and pick a Pokémon GO screenshot from Photos. The app locally reads all 3 Attack, Defense, and HP bars (1 to 7+ lines), fills in your IVs, and prepares the nickname ready to copy without uploading any image.',
        icon: 'scanner',
      },
      {
        id: 'scanner-compact',
        sinceVersion: '3.1.3',
        platform: 'android',
        title: 'Un solo botón Activar / Quitar',
        enTitle: 'Single Enable / Disable button',
        body: 'Pulsa «Activar» para lanzar la burbuja flotante y conceder el permiso de lectura de pantalla automáticamente si falta (sin botón aparte). En Captura β alterna Nv. 15 / 20 / 25 para alertas de ¡100% Master Ball!.',
        enBody:
          'Tap "Enable" to launch the floating bubble and grant screen-reading permission automatically if needed (no separate button). In Catch β switch between Lv. 15 / 20 / 25 for 100% Master Ball! alerts.',
        icon: 'scanner',
      },
      {
        id: 'scanner-nicknamed-family',
        sinceVersion: '3.1.2',
        platform: 'android',
        title: 'Detección mejorada en Pokémon con mote',
        enTitle: 'Improved detection on nicknamed Pokémon',
        body: 'Si un Pokémon evolucionado tiene mote (ej. Lycanroc Nocturno con «XXL 1080»), el escáner usa altura, peso y tipo para distinguir la evolución y forma exactas sin confundirlo con su preevolución.',
        enBody:
          'If an evolved Pokémon has a nickname (e.g. Midnight Lycanroc named "XXL 1080"), the scanner uses height, weight, and typing to identify the exact evolution and form without confusing it with its pre-evolution.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'showcase',
    menuGroup: 'valoracion',
    title: 'Exhibiciones XXL y Top 5',
    enTitle: 'XXL Showcases & Top 5',
    version: '3.5.0',
    steps: [
      {
        id: 'xxl-ios-screenshot',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'Lectura rápida de IVs por captura en iPhone',
        enTitle: 'Fast screenshot IV reading on iPhone',
        body: 'En iOS puedes importar tu captura de valoración para rellenar automáticamente los IVs y calcular al instante los puntos exactos de Exhibición Por Tipo o Mejor Compañero (con selector de forma y Top 5 local).',
        enBody:
          'On iOS you can import your appraisal screenshot to auto-fill IVs and instantly compute exact By Type or Best Buddy Showcase points (with form picker and local Top 5).',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-top5',
        sinceVersion: '3.1.3',
        platform: 'android',
        title: 'Activación en 1 botón, 1 toque sin bucles y Top 5',
        enTitle: '1-button activation, loop-free 1-tap & Top 5',
        body: '«Activar» enciende a la vez la burbuja y el escaneo en pantalla. El aviso de espera de 1 toque ya no tapa el texto del líder (arreglado en Pumpkaboo con mote) y te avisa si entra en tu Top 5.',
        enBody:
          '"Enable" turns on both the bubble and screen capture together. The 1-tap waiting banner no longer covers the team leader text (fixed on nicknamed Pumpkaboo) and tells you if it enters your Top 5.',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-type-buddy-only',
        sinceVersion: '3.1.8',
        title: 'Exhibiciones Por Tipo, Mejor Compañero y formas',
        enTitle: 'By Type, Best Buddy Showcases & forms',
        body: 'Tanto Por Tipo como Mejor Compañero puntúan respecto a cada especie y forma (con selector rápido en Dialga, Palkia, Giratina, Kyurem o Lycanroc). Además, en modo XXL el escáner exige siempre la ficha limpia si empiezas por valoración y ajusta el mote copiado al límite de 12 caracteres.',
        enBody:
          'Both By Type and Best Buddy score relative to each species and form (with a quick form picker for Dialga, Palkia, Giratina, Kyurem, or Lycanroc). In XXL mode the scanner also asks for the clean summary screen if you start from appraisal and trims copied nicknames to the 12-character limit.',
        icon: 'xxl',
      },
    ],
  },
  {
    sectionId: 'pvp',
    menuGroup: 'valoracion',
    title: 'Evaluador de Rangos PvP',
    enTitle: 'PvP Rank Evaluator',
    version: '3.5.10',
    steps: [
      {
        id: 'pvp-smart-viability',
        sinceVersion: '3.5.8',
        title: 'Viabilidad global en meta (PvPoke) y mejor liga',
        enTitle: 'Global meta viability (PvPoke) & best league',
        body: 'Además del rango IV de esa especie (#1–#4096), la app comprueba su ranking global en Liga Súper, Ultra y Máster y te dice automáticamente si es Top Meta, Viable o Fuera de meta y en qué liga te conviene subirlo.',
        enBody:
          'Beyond species IV rank (#1–#4096), the app checks global rankings across Great, Ultra, and Master League and tells you automatically whether it is Top Meta, Viable, or Off-meta and which league fits best.',
        icon: 'scanner',
      },
      {
        id: 'pvp-ocr-nickname',
        sinceVersion: '3.5.10',
        title: 'Escáner flotante PvP y mote automático',
        enTitle: 'Floating PvP scanner & auto nickname',
        body: 'Activa la burbuja flotante en modo PvP sobre Pokémon GO: al escanear la valoración detecta la mejor liga y copia al portapapeles un mote compacto listo para pegar (ej. «PvP #1 Ultra» o «PvP #12 Sup»).',
        enBody:
          'Enable the floating bubble in PvP mode over Pokémon GO: scanning an appraisal detects the best league and auto-copies a compact nickname (e.g. "PvP #1 Ultra" or "PvP #12 Sup") ready to paste.',
        icon: 'scanner',
        platform: 'android',
      },
      {
        id: 'pvp-ranks',
        sinceVersion: '3.1.1',
        title: 'Cálculo manual de Top 5, PC y coste de Polvo',
        enTitle: 'Manual Top 5, CP & Stardust cost',
        body: 'Introduce la especie y sus IVs (con suelo de amistad o intercambio) para ver su puesto exacto (Rank #1–#4096), Top 5, PC máximo y coste en Polvo Estelar y Caramelos/XL.',
        enBody:
          'Enter the species and IVs (with friendship or trade IV floor) to see its exact rank (Rank #1–#4096), Top 5, max CP, and Stardust / Candy XL upgrade cost.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'raids',
    menuGroup: 'valoracion',
    title: 'Chuleta de Raids',
    enTitle: 'Raid Cheat Sheet',
    version: '3.1.1',
    steps: [
      {
        id: 'raids-cp',
        sinceVersion: '3.1.1',
        title: 'PC 100% (Nv. 20 / 25) y debilidades',
        enTitle: '100% CP (Lv. 20 / 25) and weaknesses',
        body: 'Consulta de un vistazo el PC perfecto normal y con clima potenciado de los jefes de Incursión junto a sus debilidades.',
        enBody:
          'Check normal and weather-boosted perfect CP for Raid bosses alongside their weaknesses at a glance.',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'friends_hub',
    menuGroup: 'intercambios',
    title: 'Amistad e Intercambios',
    enTitle: 'Friends & Trades',
    version: '3.5.10',
    steps: [
      {
        id: 'friends-hub-overview',
        sinceVersion: '3.5.10',
        title: 'Todo lo social reunido en 5 submenús',
        enTitle: 'All social tools in 5 submenus',
        body: 'Desde aquí accedes a XP y Huevo Suerte, Intercambios con nivel automático, Buscador Vivillon, Escáner de Postales y Descubrir Entrenadores. Cada apartado tiene su propia guía paso a paso al entrar.',
        enBody:
          'Access XP & Lucky Egg, Auto-level Trades, Vivillon Finder, Postcard Scanner, and Discover Trainers from here. Each section has its own step-by-step guide when you open it.',
        icon: 'trades',
      },
    ],
  },
  {
    sectionId: 'trades',
    menuGroup: 'intercambios',
    title: 'Intercambios y Sesión diaria',
    enTitle: 'Trades & Daily Session',
    version: '3.5.10',
    steps: [
      {
        id: 'trades-auto-friendship',
        sinceVersion: '3.5.10',
        title: 'Nivel de amistad automático y Suerte',
        enTitle: 'Auto friendship level & Lucky Friends',
        body: 'Selecciona cualquier amigo arriba y la app aplica automáticamente su nivel de amistad real (hasta Amistad Inquebrantable 5★) desde tus datos de XP y Huevo Suerte, mostrando si tiene Remoto disponible y tus amigos ★ Con Suerte listos para pactar.',
        enBody:
          'Select any friend at the top and the app automatically sets their real friendship level (up to Forever Friend 5★) from your XP tracker, showing Remote Trade status and your ★ Lucky Friends ready to schedule.',
        icon: 'trades',
      },
      {
        id: 'trades-auto-match',
        sinceVersion: '3.1.0',
        title: 'Matches automáticos y búsqueda en GO',
        enTitle: 'Auto-matches & GO search',
        body: 'Lo que buscas sale automáticamente de tus códigos (100% y Shinies). En cada amigo pulsa «Copiar búsqueda en GO» para filtrar en el juego exactamente lo que busca.',
        enBody:
          'What you want is pulled automatically from your codes (100% and Shinies). On any friend, tap "Copy GO search" to filter in-game for the exact Pokémon they are looking for.',
        icon: 'trades',
      },
      {
        id: 'trades-unregistered-costumes',
        sinceVersion: '3.1.2',
        title: 'Disfraces sin registrar en Busco',
        enTitle: 'Unregistered costumes in Wanted',
        body: 'Los disfraces marcados como «Sin registrar» aparecen destacados en la pestaña Busco para acordarte de pedirlos en intercambios.',
        enBody:
          'Costumes marked as "Unregistered" are highlighted in the Wanted tab so you remember to ask for them in trades.',
        icon: 'trades',
      },
      {
        id: 'trades-session',
        sinceVersion: '3.1.0',
        title: 'Control de sesión diaria',
        enTitle: 'Daily session tracker',
        body: 'Lleva el recuento de tus intercambios especiales del día (adaptado a Viernes de Amistad), el límite diario y los ★ Con Suerte conseguidos hoy.',
        enBody:
          'Track your daily special trades (adapted for Friendship Friday), daily trade limit, and ★ Lucky trades earned today.',
        icon: 'trades',
      },
    ],
  },
  {
    sectionId: 'friendship_xp',
    menuGroup: 'intercambios',
    title: 'XP y Huevo Suerte',
    enTitle: 'XP & Lucky Egg',
    version: '3.5.10',
    steps: [
      {
        id: 'fxp-ocr-scan',
        sinceVersion: '3.5.10',
        title: 'Escáner OCR en vivo o por capturas',
        enTitle: 'Live or batch OCR scanner',
        body: 'Abre los corazones de cualquier amigo en Pokémon GO y escanea con la burbuja flotante o importa varias capturas a la vez: la app lee nick, nivel (hasta Amistad Inquebrantable +150.000 XP y barra repetible de 90 pts), puntos restantes y ✨ Suerte.',
        enBody:
          'Open any friend hearts screen in Pokémon GO and scan with the floating bubble or import multiple screenshots at once: the app reads nickname, tier (up to Forever Friend +150k XP & 90-pt repeat bar), points remaining, and ✨ Lucky status.',
        icon: 'vivillon',
      },
      {
        id: 'fxp-lucky-egg-groups',
        sinceVersion: '3.5.10',
        title: 'Previsión de Huevo Suerte y listas plegables',
        enTitle: 'Lucky Egg forecast & collapsible groups',
        body: 'Arriba ves cuánta XP ganas con los amigos a 1 punto (normal y ×2 con Huevo Suerte). Abajo puedes ordenar por Nivel de amistad o por Puntos con menús plegables y los botones «Interactuado hoy (-1)» o «Subir nivel».',
        enBody:
          'At the top you see exact XP from friends 1 point away (base and ×2 Lucky Egg). Below, switch between By Level or By Points in collapsible sections, and tap "Interacted today (-1)" or "Next level".',
        icon: 'vivillon',
      },
      {
        id: 'fxp-remote-lucky-sync',
        sinceVersion: '3.5.10',
        title: 'Remoto, Suerte y cuentas vinculadas',
        enTitle: 'Remote Trade, Lucky & linked accounts',
        body: 'El botón «Remoto ✓ / Remoto usado» aparece al alcanzar el nivel 5 por primera vez (barra de 90 pts) para marcar si ya lo gastaste en esta iteración. También puedes alternar ✨ Suerte en 1 toque y vincular amigos con cuenta en TradeSync PG para sincronizar puntos entre los dos.',
        enBody:
          'The "Remote ✓ / Remote used" toggle appears once Level 5 is reached (90-pt bar) so you can mark whether this iteration Remote Trade is still available. You can also toggle ✨ Lucky in 1 tap and link TradeSync PG friends to sync points mutually.',
        icon: 'vivillon',
      },
      {
        id: 'fxp-inactivity-alert',
        sinceVersion: '3.5.10',
        title: 'Aviso automático de inactividad (+1 semana)',
        enTitle: 'Automatic 1+ week inactivity alert',
        body: 'Cada vez que actualices tus amistades, si la app detecta que llevas 1 semana o más en el mismo punto sin subir con alguien, te avisa al momento y lo agrupa en la tarjeta «Sin avance (+1 semana)».',
        enBody:
          'Whenever you re-scan your friendships, if the app sees zero progress for 1+ week with someone, it alerts you right away and highlights them in the "No progress (1+ week)" card.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'postcard_vivillon',
    menuGroup: 'intercambios',
    title: 'Escáner de Postales Vivillon',
    enTitle: 'Vivillon Postcard Scanner',
    version: '3.5.10',
    steps: [
      {
        id: 'postcard-ocr-live',
        sinceVersion: '3.5.10',
        title: 'Escáner flotante o captura de regalo',
        enTitle: 'Floating scanner or gift screenshot',
        body: 'Abre un regalo en Pokémon GO (donde aparece «Saludos desde...») y toca la burbuja flotante en modo Postal o sube una captura: la app lee la ciudad/país y el nick del remitente automáticamente.',
        enBody:
          'Open a gift in Pokémon GO (where "Greetings from..." appears) and tap the floating bubble in Postcard mode or import a screenshot: the app reads city/country and sender nickname automatically.',
        icon: 'vivillon',
      },
      {
        id: 'postcard-border-learn',
        sinceVersion: '3.5.10',
        title: 'Exacto vs zonas fronterizas y aprendizaje',
        enTitle: 'Exact vs border zones & learning',
        body: 'Te indica si el motivo de Vivillon es exacto o cuáles son las posibilidades si está cerca de una frontera. Si confirmas o corriges qué motivo dio, la app lo aprende para futuras lecturas.',
        enBody:
          'Shows whether the Vivillon pattern is exact or lists border possibilities. Confirming or correcting the pattern teaches the app for future scans.',
        icon: 'vivillon',
      },
      {
        id: 'postcard-xp-sync',
        sinceVersion: '3.5.10',
        title: 'Sincronización con la ficha de XP del amigo',
        enTitle: 'Syncs to friend XP entry',
        body: 'Cuando el motivo es exacto (o lo confirmas), se guarda automáticamente en la ficha interna de XP de ese remitente. Si ese amigo tiene cuenta vinculada en TradeSync PG, siempre manda el motivo puesto en su perfil.',
        enBody:
          'When the pattern is exact (or confirmed), it saves automatically to that sender XP entry. If linked to a TradeSync PG account, their own profile Vivillon pattern always takes precedence.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'discover_trainers',
    menuGroup: 'intercambios',
    title: 'Descubrir Entrenadores',
    enTitle: 'Discover Trainers',
    version: '3.5.10',
    steps: [
      {
        id: 'discover-mutuals',
        sinceVersion: '3.5.10',
        title: 'Amigos de amigos',
        enTitle: 'Friends of friends',
        body: 'Encuentra entrenadores que ya tienen amigos en común contigo en TradeSync PG, revisa su nivel y motivo de Vivillon y envía solicitud en 1 toque.',
        enBody:
          'Find trainers who share mutual friends with you in TradeSync PG, view their level and Vivillon pattern, and send a friend request in 1 tap.',
        icon: 'vivillon',
      },
      {
        id: 'discover-active',
        sinceVersion: '3.5.10',
        title: 'Entrenadores más activos',
        enTitle: 'Most active trainers',
        body: 'Explora los jugadores activos recientemente para ampliar tu lista de regalos diarios, intercambios y XP.',
        enBody:
          'Browse recently active trainers to grow your daily gift, trade, and XP circle.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'vivillon_finder',
    menuGroup: 'intercambios',
    title: 'Buscador Vivillon',
    enTitle: 'Vivillon Finder',
    version: '3.5.10',
    steps: [
      {
        id: 'vivillon-finder-privacy',
        sinceVersion: '3.1.0',
        title: 'Solo motivo de Vivillon (cero ubicación)',
        enTitle: 'Vivillon pattern only (zero location)',
        body: 'Filtra entrenadores por el motivo de Vivillon que necesites, copia su código en 1 toque y consulta vuestra compatibilidad de intercambios sin compartir ubicación ni país.',
        enBody:
          'Filter trainers by the Vivillon pattern you need, copy their friend code in 1 tap, and view trade compatibility without sharing location or country.',
        icon: 'vivillon',
        demoKind: 'profile-vivillon-tip',
      },
      {
        id: 'vivillon-finder-multiselect',
        sinceVersion: '3.1.1',
        title: 'Selección múltiple de motivos plegable',
        enTitle: 'Collapsible multi-select patterns',
        body: 'Despliega los motivos cuando los necesites, marca varios a la vez o pulsa «Los que me faltan» para filtrar todos tus patrones pendientes de golpe.',
        enBody:
          'Expand patterns whenever needed, pick multiple at once, or tap "Missing patterns" to filter all pending patterns in one tap.',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'radar',
    menuGroup: 'eventos',
    title: 'Radar de Avistamientos',
    enTitle: 'Sightings Radar',
    version: '3.5.10',
    steps: [
      {
        id: 'radar-private-radius',
        sinceVersion: '3.5.10',
        title: 'Usa tu ubicación privada del Perfil',
        enTitle: 'Uses your private Profile location',
        body: 'El radar usa directamente la ubicación privada que guardaste en tu Perfil (nunca se comparte con otros) y tu radio en km para avisarte solo de Pokémon que te faltan y están cerca de ti.',
        enBody:
          'The radar automatically uses your private Profile location (never shared) and radius in km to alert you only about wanted Pokémon nearby.',
        icon: 'events',
      },
      {
        id: 'radar-report-friends',
        sinceVersion: '3.5.10',
        title: 'Avisos entre amigos (100% y Misiones)',
        enTitle: 'Friend sightings (100% & Quests)',
        body: 'Si encuentras un 100% salvaje (caduca en 30 min) o una Poképarada con misión buena (dura hasta las 00:00), publícalo para tus amigos: solo les saltará aviso a quienes lo busquen y estén dentro de su radio.',
        enBody:
          'When you spot a wild 100% (30 min TTL) or a great PokéStop quest (until midnight), post it for friends: only friends who want that species within their radius get notified.',
        icon: 'events',
      },
      {
        id: 'radar-paste-coords',
        sinceVersion: '3.5.10',
        title: 'Comprobar coordenadas de WhatsApp o Telegram',
        enTitle: 'Check pasted WhatsApp/Telegram coords',
        body: 'Pega cualquier mensaje con coordenadas y especie para ver al instante si te falta (100% o Shiny), a qué distancia está de ti y abrirlo directamente en Google Maps.',
        enBody:
          'Paste any coordinates and species to immediately check whether you need it (100% or Shiny), its distance from you, and open it directly in Google Maps.',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'events_hub',
    menuGroup: 'eventos',
    title: 'Eventos y Competición',
    enTitle: 'Events & Competition',
    version: '3.5.8',
    steps: [
      {
        id: 'events-hub-radar',
        sinceVersion: '3.5.8',
        title: 'Nuevo Radar de Avistamientos entre amigos',
        enTitle: 'New Friend Sightings Radar',
        body: 'Comparte avisos de 100% salvajes (30 min) o misiones de Poképarada (hasta las 00:00) y recibe alertas solo cuando te falte el Pokémon y esté dentro de tu radio local.',
        enBody:
          'Share wild 100% spawns (30 min) or PokéStop quests (until midnight) and get alerted only for Pokémon you still need within your local radius.',
        icon: 'events',
      },
      {
        id: 'events-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Planifica y compite con tu grupo',
        enTitle: 'Plan and compete with your group',
        body: 'Entra al Planificador de Eventos para preparar hábitats, Unown y prioridades, o abre Competición 8h para llevar el marcador en directo con tus amigos.',
        enBody:
          'Open the Event Planner to prepare habitats, Unown, and priorities, or start an 8h Competition to track live scores with your friends.',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'events',
    menuGroup: 'eventos',
    title: 'Planificador de Eventos',
    enTitle: 'Event Planner',
    version: '3.5.10',
    steps: [
      {
        id: 'events-raid-egg-cp',
        sinceVersion: '3.5.10',
        title: 'PC 100% en Incursiones (Nv. 20/25) y Huevos (Nv. 20)',
        enTitle: '100% CP in Raids (Lv. 20/25) & Eggs (Lv. 20)',
        body: 'En las fichas de Incursiones y Huevos de cada evento ves directamente el PC perfecto (100% IV) tanto normal como con clima potenciado (Nv. 25 en raids) para identificar un cien al instante.',
        enBody:
          'In Raid and Egg sections of every event you immediately see the exact 100% IV CP (normal Lv. 20 and weather-boosted Lv. 25 for raids) to spot a hundo instantly.',
        icon: 'events',
      },
      {
        id: 'events-collapsible-filter',
        sinceVersion: '3.5.7',
        title: 'Secciones plegables y filtro de interés',
        enTitle: 'Collapsible sections & interest filter',
        body: 'Toca cualquier cabecera (Salvajes, Misiones, Incursiones…) para plegar o desplegar esa ficha, o filtra en 1 toque por «Interesa / Prioridad» o «Solo Prioridad» para ver solo lo que buscas.',
        enBody:
          'Tap any section header (Wild, Research, Raids…) to collapse or expand it, or filter in 1 tap by "Interested / Priority" or "Priority only" to focus on what you want.',
        icon: 'events',
      },
      {
        id: 'events-missions',
        sinceVersion: '3.5.6',
        title: 'Misiones del evento (qué sale y en cuál)',
        enTitle: 'Event tasks (what spawns & where)',
        body: 'Cada evento muestra ahora sus tareas de Investigación de campo, temporal y especial agrupadas por misión exacta, con cada Pokémon que puede salir, su PC 100% (Nv. 15) y el mismo cruce automático con tus listas.',
        enBody:
          'Each event now shows Field, Timed, and Special Research tasks grouped by exact mission, with every possible encounter, its 100% CP (Lv. 15), and automatic cross-matching with your lists.',
        icon: 'events',
      },
      {
        id: 'events-ticket-cross',
        sinceVersion: '3.1.0',
        title: 'Cruce automático y modo Gratis vs. Entrada',
        enTitle: 'Auto-matching & Free vs. Ticket mode',
        body: 'Activa «Tengo entrada» y despliega o pliega los bonus del evento cuando quieras para ver spawns exclusivos y probabilidad shiny sin ocupar espacio.',
        enBody:
          'Toggle "I have a ticket" and expand or collapse event bonuses anytime to view exclusive spawns and shiny odds without clutter.',
        icon: 'events',
        demoKind: 'events-ticket-demo',
      },
      {
        id: 'events-priority-vs-interested',
        sinceVersion: '3.5.2',
        title: 'Interesa automático y Prioridad personal',
        enTitle: 'Auto Interested & personal Priority',
        body: 'Los Pokémon que te faltan en 100% o Shiny se marcan solos como «Interesa». Reserva «Prioridad» para los que tú quieras priorizar en raids o búsqueda, y cambia libremente cualquier tarjeta entre Prioridad, Interesa o Paso.',
        enBody:
          'Pokémon you still need as 100% or Shiny are automatically marked "Interested". Save "Priority" for the ones you want to focus on in raids or hunting, and freely switch any card between Priority, Interested, or Skip.',
        icon: 'events',
      },
      {
        id: 'events-unown-history',
        sinceVersion: '3.1.3',
        title: 'Actualización oficial automática, Unown e Historial',
        enTitle: 'Auto official updates, Unown & History',
        body: 'Los eventos y bonus de temporada se descargan automáticamente en cuanto se publican novedades oficiales, sin reinstalar la app. Incluye Unown por letra e historial de eventos jugados.',
        enBody:
          'Events and season bonuses download automatically as soon as official news drops, without reinstalling the app. Includes Unown by letter and played event history.',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'competition',
    menuGroup: 'eventos',
    title: 'Competición 8 horas',
    enTitle: '8-Hour Competition',
    version: '3.5.3',
    steps: [
      {
        id: 'comp-guests',
        sinceVersion: '3.5.3',
        title: 'Marcador con amigos e invitados locales',
        enTitle: 'Live scoreboard with friends & local guests',
        body: 'Inicia una competición de 8 horas directamente con tus amigos y añade participantes invitados en local aunque no tengan la app instalada.',
        enBody:
          'Start an 8-hour competition directly with your friends and add local guest players even if they do not have the app installed.',
        icon: 'competition',
      },
    ],
  },
  {
    sectionId: 'box_value',
    menuGroup: 'utilidades',
    title: 'Calculadora de Cajas',
    enTitle: 'Shop Box Calculator',
    version: '3.1.1',
    steps: [
      {
        id: 'box-value-usage',
        sinceVersion: '3.1.1',
        title: 'Comprueba si una caja merece la pena',
        enTitle: 'Check if a box is worth buying',
        body: 'Introduce el precio en Pokémonedas y los objetos incluidos (pases, incubadoras, partículas) para calcular el ahorro real respecto a la tienda.',
        enBody:
          'Enter the PokéCoin price and included items (raid passes, incubators, Max Particles) to calculate real savings versus standard shop prices.',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'profile',
    menuGroup: 'utilidades',
    title: 'Perfil de Entrenador y QR',
    enTitle: 'Trainer Profile & QR',
    version: '3.5.3',
    steps: [
      {
        id: 'profile-guide',
        sinceVersion: '3.1.2',
        title: 'Tu motivo Vivillon, código y QR',
        enTitle: 'Your Vivillon pattern, code, and QR',
        body: 'Guarda tu código de Pokémon GO con QR escaneable, elige tu motivo de Vivillon y decide si quieres ser visible en el Buscador de Amigos (sin ubicación ni país).',
        enBody:
          'Save your Pokémon GO code with a scannable QR, choose your Vivillon pattern, and decide whether to appear in the Vivillon Friend Finder (no location or country).',
        icon: 'profile',
      },
      {
        id: 'profile-private-geo',
        sinceVersion: '3.5.2',
        title: 'Mi zona exacta privada para regionales',
        enTitle: 'Private exact area for regionals',
        body: 'Escribe tu ciudad o zona actual (ej. Madrid, París, Tokio...) para ver en Pokédex → Regionales exactamente qué Pokémon y formas salen ahí. Es 100 % privada y nadie más puede verla.',
        enBody:
          'Enter your current city or area (e.g. Madrid, Paris, Tokyo...) to see in Pokédex → Regionals exactly which Pokémon and forms spawn there. It is 100% private and nobody else can see it.',
        icon: 'profile',
      },
      {
        id: 'profile-avatars-and-app-code',
        sinceVersion: '3.5.3',
        title: 'Avatares offline y tu Código de Amigo de la app',
        enTitle: 'Offline avatars & your app Friend Code',
        body: 'Tu icono por defecto usa el Unown de tu inicial (o icono genérico si empieza por número/símbolo) y puedes elegir entre 57 sprites de entrenadores sin gastar datos. Tu Código de Amigo de TradeSync PG (8 dígitos) ahora vive aquí en Mi Perfil.',
        enBody:
          'Your default icon uses the Unown matching your initial (or a generic icon if it starts with a number/symbol), and you can pick from 57 trainer sprites offline. Your 8-digit TradeSync PG Friend Code now lives here in My Profile.',
        icon: 'profile',
      },
    ],
  },
  {
    sectionId: 'rooms',
    menuGroup: 'utilidades',
    title: 'Sección de Amigos y Solicitudes',
    enTitle: 'Friends & Requests',
    version: '3.5.3',
    steps: [
      {
        id: 'rooms-guide',
        sinceVersion: '3.5.3',
        title: 'Amigos con solicitudes, favoritos y avisos agrupados',
        enTitle: 'Friends with requests, favorites & grouped alerts',
        body: 'Añade entrenadores por su Código de Amigo de la app o @usuario (aceptando su solicitud), destaca con ★ a tus favoritos para Inicio y recibe avisos exactos sin spam cuando actualicen sus listas.',
        enBody:
          'Add trainers by their app Friend Code or @username (once they accept), star (★) your favorites for Home, and get clean grouped notifications without spam when they update their lists.',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'settings',
    menuGroup: 'utilidades',
    title: 'Cuenta privada, Idioma y Temas',
    enTitle: 'Private Account, Language & Themes',
    version: '3.5.3',
    steps: [
      {
        id: 'settings-theme-updater',
        sinceVersion: '3.1.5',
        title: 'Cuenta con contraseña, Temas Lujo/Honor y Diagnóstico',
        enTitle: 'Password account, Luxury/Premier themes & Diagnostics',
        body: 'Vincula tu perfil con contraseña para guardar una copia privada en la nube, cambia tu contraseña cuando quieras, alterna entre los temas «Lujo» y «Honor» y gestiona actualizaciones o envíos de diagnóstico.',
        enBody:
          'Link your profile with a password to keep a private cloud backup, change your password anytime, switch between "Luxury" and "Premier" themes, and manage updates or diagnostic telemetry.',
        icon: 'profile',
      },
      {
        id: 'settings-en-language',
        sinceVersion: '3.5.3',
        title: 'Español / Inglés con adaptación automática de códigos',
        enTitle: 'Spanish / English with automatic search code translation',
        body: 'Puedes cambiar la app entre Español e Inglés desde Ajustes. Al copiar la lista de un amigo que juegue en otro idioma, los filtros y Vivillon se traducen automáticamente al idioma de tu juego manteniendo siempre tus etiquetas excluidas.',
        enBody:
          'You can switch the app between Spanish and English in Settings. When copying a friend\'s list who plays in another language, search filters and Vivillon tags automatically adapt to your game language while keeping your own excluded tags.',
        icon: 'profile',
      },
    ],
  },
];

export const TUTORIAL_BY_SECTION = new Map<string, SectionTutorialDef>(
  SECTION_TUTORIALS.map((t) => [t.sectionId, t])
);

export function getLocalizedTutorialGroups(lang?: AppLanguage): TutorialMenuGroupDef[] {
  const isEn = (lang ?? getAppLanguage()) === 'en';
  if (!isEn) return [...TUTORIAL_MENU_GROUPS];
  return TUTORIAL_MENU_GROUPS.map((g) => ({
    ...g,
    title: g.enTitle ?? g.title,
    subtitle: g.enSubtitle ?? g.subtitle,
  }));
}

export function getLocalizedTutorialStep(
  step: TutorialStepDef,
  lang?: AppLanguage
): TutorialStepDef {
  const isEn = (lang ?? getAppLanguage()) === 'en';
  if (!isEn) return step;
  return {
    ...step,
    title: step.enTitle ?? step.title,
    body: step.enBody ?? step.body,
  };
}

export function getLocalizedSectionTutorial(
  def: SectionTutorialDef,
  lang?: AppLanguage
): SectionTutorialDef {
  const isEn = (lang ?? getAppLanguage()) === 'en';
  if (!isEn) return def;
  return {
    ...def,
    title: def.enTitle ?? def.title,
    steps: def.steps.map((s) => getLocalizedTutorialStep(s, 'en')),
  };
}
