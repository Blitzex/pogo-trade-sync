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
  jaTitle?: string;
  subtitle: string;
  enSubtitle?: string;
  jaSubtitle?: string;
}

export const TUTORIAL_MENU_GROUPS: readonly TutorialMenuGroupDef[] = [
  {
    id: 'inicio',
    title: 'Inicio, Amigos y Navegación',
    enTitle: 'Home, Friends & Navigation',
    jaTitle: 'ホーム・フレンド・操作',
    subtitle: 'Barra de 5 iconos, Amigos en línea y tarjetas',
    enSubtitle: '5-icon bar, online Friends, and summary cards',
    jaSubtitle: '5アイコンバー、オンラインのフレンド、概要カード',
  },
  {
    id: 'codigo',
    title: 'Código de búsqueda y Colecciones',
    enTitle: 'Search Code & Collections',
    jaTitle: '検索コード＆コレクション',
    subtitle: 'Pokédex, Vivillon, Disfraces, Unown, Inventario, MegaDex, GigaDex, Shundos y 0%',
    enSubtitle: 'Pokédex, Vivillon, Costumes, Unown, Storage, MegaDex, GigaDex, Shundos & 0%',
    jaSubtitle: '図鑑・ビビヨン・衣装・アンノーン・ボックス整理・メガ・キョダイ・色100%・0%',
  },
  {
    id: 'valoracion',
    title: 'Valoración y Combate',
    enTitle: 'Appraisal & Battle',
    jaTitle: '個体値評価＆バトル',
    subtitle: 'Escáner IV/Captura β, Exhibiciones XXL, PvP y Raids',
    enSubtitle: 'IV / Catch β Scanner, XXL Showcases, PvP, and Raids',
    jaSubtitle: '個体値/捕獲βスキャナー、おひろめXXL、PvP、レイド',
  },
  {
    id: 'intercambios',
    title: 'Amistad e Intercambios',
    enTitle: 'Friends & Trades',
    jaTitle: 'フレンド＆交換',
    subtitle: 'XP y Huevo Suerte, Intercambios, Buscador Vivillon, Postales y Descubrir',
    enSubtitle: 'XP & Lucky Egg, Trades, Vivillon Finder, Postcards & Discover',
    jaSubtitle: 'XP＆しあわせタマゴ、交換、ビビヨン検索、ポストカード、トレーナー発見',
  },
  {
    id: 'eventos',
    title: 'Eventos y Competición',
    enTitle: 'Events & Competition',
    jaTitle: 'イベント＆対戦',
    subtitle: 'Tour de Alola, Unown por letra, historial jugado y Competición 8h',
    enSubtitle: 'Alola Tour, Unown by letter, play history, and 8h Competition',
    jaSubtitle: 'アローラツアー、アンノーン文字別、プレイ履歴、8時間対戦',
  },
  {
    id: 'utilidades',
    title: 'Utilidades, Perfil y Ajustes',
    enTitle: 'Utilities, Profile & Settings',
    jaTitle: 'ツール・プロフィール・設定',
    subtitle: 'Valor de Cajas, Perfil, Grupos, temas Lujo/Honor y avisos',
    enSubtitle: 'Box Value, Profile, Friends, Luxury/Premier themes, and alerts',
    jaSubtitle: 'ショップボックス計算、プロフィール、フレンド、テーマ、通知',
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
  jaTitle?: string;
  body: string;
  enBody?: string;
  jaBody?: string;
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
  jaTitle?: string;
  version: string;
  steps: TutorialStepDef[];
}

export const SECTION_TUTORIALS: readonly SectionTutorialDef[] = [
  {
    sectionId: 'home',
    menuGroup: 'inicio',
    title: 'Inicio y Navegación',
    enTitle: 'Home & Navigation',
    jaTitle: 'ホームとナビゲーション',
    version: '3.7.3',
    steps: [
      {
        id: 'home-custom-icons-playstore',
        sinceVersion: '3.7.3',
        title: 'Nuevos iconos propios de cara a Google Play Store',
        enTitle: 'Custom icons ahead of Google Play Store',
        jaTitle: 'Google Play公開に向けた独自アイコンについて',
        body: 'Estamos preparando la llegada oficial de TradeSync PG a Google Play Store. Por normativa de derechos de imagen de la tienda, la versión de Google Play usará nuestros iconos propios ilustrados (pg-sprites), comprimidos dentro de la app para cargar al instante y 100 % sin conexión. También hemos añadido protección al editar si tu código tiene elementos pendientes de adaptar.',
        enBody:
          'We are preparing TradeSync PG for its official Google Play Store launch. To comply with store intellectual property policies, the Google Play version will use our own bespoke illustrated icons (pg-sprites), bundled locally inside the app for instant 100% offline loading. Editing is also now safeguarded whenever your code has unadapted items pending review.',
        jaBody:
          'TradeSync PGのGoogle Playストア公式公開に向けて準備を進めています。ストアの知的財産ポリシーに準拠するため、Google Play版ではアプリ内に圧縮同梱された独自イラストアイコン（pg-sprites）を採用し、オフラインでも高速表示されます。また、未調整コードがある場合の編集ロック保護も追加しました。',
        icon: 'home',
      },
      {
        id: 'home-ios-pwa-share',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'TradeSync PG en iPhone (Safari PWA)',
        enTitle: 'TradeSync PG on iPhone (Safari PWA)',
        jaTitle: 'iPhoneでのTradeSync PG（Safari PWA）',
        body: 'Si la abres desde Safari, añádela a tu pantalla de inicio (Compartir → Añadir a pantalla de inicio) para usarla a pantalla completa, offline y con tus amigos sincronizados igual que en Android. Arriba tienes el botón de Compartir para enviar la app a Android o iPhone.',
        enBody:
          'If you open it from Safari, add it to your Home Screen (Share → Add to Home Screen) to use it full-screen, offline, and synced with your friends just like on Android. Tap the Share button at the top to send the app to Android or iPhone.',
        jaBody:
          'Safariから開いた場合は「共有 → ホーム画面に追加」すると、全画面・オフラインで使え、Androidと同じようにフレンドと同期できます。上部の共有ボタンからAndroidやiPhoneへアプリを送ることもできます。',
        icon: 'home',
      },
      {
        id: 'home-live-catalog-v350',
        sinceVersion: '3.5.0',
        title: 'Base de datos auto-actualizable en todos los apartados',
        enTitle: 'Auto-updating database across all sections',
        jaTitle: '全セクション対応の自動更新データベース',
        body: 'Pokédex, nuevas formas regionales, disfraces de evento, incursiones activas, eventos y bonus diarios ahora se actualizan automáticamente en segundo plano sin tener que reinstalar la app. También puedes refrescarlos cuando quieras en Ajustes.',
        enBody:
          'Pokédex, new regional forms, event costumes, active raids, events, and daily bonuses now update automatically in the background without reinstalling the app. You can also refresh them anytime in Settings.',
        jaBody:
          'ポケモン図鑑、新しいリージョンフォーム、イベント衣装、開催中のレイド、イベント、デイリーボーナスは、アプリを再インストールせずにバックグラウンドで自動更新されます。設定からいつでも手動更新も可能です。',
        icon: 'home',
      },
      {
        id: 'home-friends-only',
        sinceVersion: '3.5.3',
        title: 'Sección de Amigos, solicitudes y favoritos',
        enTitle: 'Friends section, requests, and favorites',
        jaTitle: 'フレンド一覧・申請・お気に入り',
        body: 'Todo funciona por Amigos y solicitudes de amistad (aceptar/rechazar). Tu Código de Amigo de la app está en Mi Perfil; en Amigos puedes marcar con ★ a los que quieres destacar en Inicio.',
        enBody:
          'Everything works through Friends and friend requests (accept/decline). Your app Friend Code lives in My Profile; in Friends you can star (★) the ones you want highlighted on Home.',
        jaBody:
          'フレンドと申請（承認・拒否）で管理します。自分のアプリフレンドコードは「マイプロフィール」にあり、フレンド一覧で★を付けるとホーム画面に優先表示できます。',
        icon: 'home',
        demoKind: 'friends-rooms-demo',
      },
      {
        id: 'home-bottom-5icons',
        sinceVersion: '3.1.2',
        title: 'Barra inferior de 5 iconos (Casa fija en el centro)',
        enTitle: '5-icon bottom bar (Home fixed in the center)',
        jaTitle: '下部5アイコンバー（中央にホーム固定）',
        body: 'El icono de Casa siempre queda fijo en el centro. Puedes fijar hasta 4 accesos solo-icono (2 a cada lado, por defecto IV a la izquierda y XXL a la derecha) usando la chincheta en cualquier tarjeta de Inicio o submenú.',
        enBody:
          'The Home icon always stays fixed in the center. You can pin up to 4 icon-only shortcuts (2 on each side — IV on the left and XXL on the right by default) using the pin icon on any Home card or submenu.',
        jaBody:
          'ホームアイコンは常に中央に固定されます。ホームの各カードやサブメニューのピン留めボタンで、左右に2個ずつ最大4個（初期設定は左にIV、右にXXL）のショートカットを固定できます。',
        icon: 'home',
      },
      {
        id: 'home-custom-stats',
        sinceVersion: '3.1.1',
        title: 'Tarjetas de Inicio personalizables (máx. 3)',
        enTitle: 'Customizable Home cards (max 3)',
        jaTitle: 'ホームの概要カード編集（最大3枚）',
        body: 'Por defecto ves Cienes y Shinies. Pulsa «Personalizar» para añadir o intercambiar Shundos y Nundos 0% (máximo 3 a la vez).',
        enBody:
          'By default you see Hundos and Shinies. Tap "Customize" to add or swap Shundos and 0% Nundos (up to 3 at once).',
        jaBody:
          '初期状態では「100%」と「色違い」が表示されます。「編集」をタップすると、色違い100%や個体値0%を追加・入れ替えできます（同時表示は最大3枚）。',
        icon: 'shundos',
      },
      {
        id: 'home-profile-setup',
        sinceVersion: '3.1.0',
        title: 'Completa tu Perfil de entrenador',
        enTitle: 'Complete your Trainer Profile',
        jaTitle: 'トレーナープロフィールを設定しよう',
        body: 'Configura tu motivo de Vivillon, tu código de amigo y si quieres aparecer en el Buscador de Amigos tocando tu @usuario arriba.',
        enBody:
          'Set your Vivillon pattern, your friend code, and whether you want to appear in the Vivillon Friend Finder by tapping your @username at the top.',
        jaBody:
          '上部の @ユーザー名 をタップして、ビビヨンの模様、フレンドコード、ビビヨンフレンド検索への掲載設定を登録しましょう。',
        icon: 'profile',
        demoKind: 'profile-vivillon-tip',
      },
    ],
  },
  {
    sectionId: 'dex_hub',
    menuGroup: 'codigo',
    title: 'Códigos de búsqueda',
    enTitle: 'Search Codes',
    jaTitle: '検索コードメニュー',
    version: '3.7.1',
    steps: [
      {
        id: 'dex-hub-overview',
        sinceVersion: '3.7.1',
        title: 'Todo lo que afecta a tu código de búsqueda',
        enTitle: 'Everything that shapes your search string',
        jaTitle: '検索コードに直結する全メニュー',
        body: 'Accede en 2 columnas a Pokédex, Vivillon, Disfraces, Unown, Limpiar Inventario y Filtros. Las formas regionales se marcan directamente desde cada Pokémon en Pokédex, y MegaDex, GigaDex, Shundos y Nundos tienen ahora su propio menú «Colecciones».',
        enBody:
          'Access Pokédex, Vivillon, Costumes, Unown, Storage Cleaner, and Filters in a 2-column grid. Regional forms are toggled right inside each Pokémon in Pokédex, while MegaDex, GigaDex, Shundos, and Nundos live in their own "Collections" menu.',
        jaBody:
          'ポケモン図鑑・ビビヨン・衣装・アンノーン・ボックス整理・フィルターの6機能に2列でアクセスできます。リージョンフォームは図鑑の各ポケモンから直接登録でき、メガ図鑑・キョダイ図鑑・色違い100%・0%は「コレクション」にまとまりました。',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'collections_hub',
    menuGroup: 'codigo',
    title: 'Colecciones',
    enTitle: 'Collections',
    jaTitle: 'コレクション',
    version: '3.7.1',
    steps: [
      {
        id: 'collections-hub-overview',
        sinceVersion: '3.7.1',
        title: 'MegaDex, GigaDex, Shundos y Nundos en un solo lugar',
        enTitle: 'MegaDex, GigaDex, Shundos & Nundos in one place',
        jaTitle: 'メガ図鑑・キョダイ図鑑・色100%・0%を一括管理',
        body: 'Lleva el seguimiento visual de tus Megaevoluciones (con Nivel Mega 0–4 Super), Gigamax, vitrina de Shundos (100% ★) y Nundos (0%), sincronizado con tus amigos y copias de seguridad sin alterar tu código de búsqueda.',
        enBody:
          'Track your Mega Evolutions (with Mega Level 0–4 Super), Gigantamax forms, Shundo (100% ★) showcase, and Nundo (0%) collection, synced with friends and backups without affecting your search string.',
        jaBody:
          'メガシンカ（メガレベル0〜4スーパー対応）、キョダイマックス、色違い100% (★)、個体値0%を検索コードとは独立して管理でき、フレンドやバックアップとも自動同期されます。',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'mega_dex',
    menuGroup: 'codigo',
    title: 'MegaDex y Nivel Mega 4',
    enTitle: 'MegaDex & Mega Level 4',
    jaTitle: 'メガ図鑑＆メガレベル4',
    version: '3.7.1',
    steps: [
      {
        id: 'megadex-levels-forms',
        sinceVersion: '3.7.1',
        title: 'Todas las Megas, Nivel Mega 0–4 y + Forma',
        enTitle: 'All Megas, Mega Level 0–4 & + Form',
        jaTitle: '全メガシンカ・メガレベル0〜4・+ フォルム',
        body: 'Marca las Megaevoluciones y Primigenios que ya tienes (en 100% o Shiny), pulsa la pastilla inferior para subir su Nivel Mega hasta Nv.4 Super y usa «+ Forma» en los que tienen variantes (Meowstic ♂/♀, Magearna y Tatsugiri). Las aún no disponibles en Pokémon GO aparecen en gris.',
        enBody:
          'Mark the Mega Evolutions and Primals you own (100% or Shiny), tap the bottom pill to cycle Mega Level up to Lv.4 Super, and use "+ Form" on multi-form Megas (Meowstic ♂/♀, Magearna, Tatsugiri). Unreleased ones appear in grayscale.',
        jaBody:
          '所持しているメガシンカ・ゲンシカイキ（100%／色違い）を登録し、下部ボタンでメガレベル（Lv.4スーパーまで）を切り替えられます。複数フォルム（ニャオニクス♂/♀・マギアナ・シャリタツ）は「+ フォルム」から個別に管理できます。',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'giga_dex',
    menuGroup: 'codigo',
    title: 'GigaDex (Gigamax y Eternamax)',
    enTitle: 'GigaDex (Gigantamax & Eternamax)',
    jaTitle: 'キョダイ図鑑（キョダイマックス）',
    version: '3.7.1',
    steps: [
      {
        id: 'gigadex-overview',
        sinceVersion: '3.7.1',
        title: 'Colección Gigamax con + Forma y filtro Activos GO',
        enTitle: 'Gigantamax collection with + Form & Active in GO filter',
        jaTitle: 'キョダイマックス一覧・+ フォルム・GO実装済絞り込み',
        body: 'Registra tus formas Gigamax en 100% o Shiny, usa «+ Forma» en Urshifu (Brusco / Fluido) y filtra por «Activos GO» para ver solo los que ya se pueden conseguir en Combates Max.',
        enBody:
          'Track your 100% or Shiny Gigantamax forms, use "+ Form" on Urshifu (Single / Rapid Strike), and filter by "Active in GO" to view only the ones currently obtainable in Max Battles.',
        jaBody:
          'キョダイマックスを100%・色違い別に記録できます。ウーラオス（いちげき／れんげき）は「+ フォルム」で管理でき、「GO実装済」フィルターで現在マックスバトルで入手可能な種だけを絞り込めます。',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'pokedex',
    menuGroup: 'codigo',
    title: 'Código de búsqueda',
    enTitle: 'Search Code',
    jaTitle: '検索コード',
    version: '3.5.1',
    steps: [
      {
        id: 'pokedex-toggle',
        sinceVersion: '3.1.0',
        title: 'Toca un Pokémon para marcarlo',
        enTitle: 'Tap a Pokémon to mark it',
        jaTitle: 'ポケモンをタップして取得済みに',
        body: 'Los Pokémon iluminados son los que todavía te faltan y salen en tu código de búsqueda de Pokémon GO. Al tocar uno lo marcas como obtenido y desaparece del código.',
        enBody:
          'Lit Pokémon are the ones you still need and appear in your Pokémon GO search string. Tapping one marks it as caught and removes it from your code.',
        jaBody:
          '明るく表示されているポケモンが未所持で、ポケモンGOの検索コードに含まれます。タップすると取得済みになり、検索コードから自動で除外されます。',
        icon: 'pokedex',
        demoKind: 'pokedex-raichu-alola',
      },
      {
        id: 'pokedex-forms-pill',
        sinceVersion: '3.1.0',
        title: 'Botón + Forma sincronizado',
        enTitle: 'Synced + Form button',
        jaTitle: '同期対応の「+ フォルム」ボタン',
        body: 'Toca la pastilla «+ Forma» (o las etiquetas //alola, //galar...) debajo del nombre para elegir formas regionales, género o notas sin tapar el sprite. Se sincroniza al instante con Formas.',
        enBody:
          'Tap the "+ Form" pill (or tags like //alola, //galar...) below the name to pick regional forms, gender, or notes without covering the sprite. Syncs instantly with Forms.',
        jaBody:
          '名前の下の「+ フォルム」（または //alola や //galar などのタグ）をタップすると、画像を隠さずにリージョンフォーム・性別・メモを登録できます。「フォルム」画面とも即時同期されます。',
        icon: 'forms',
      },
      {
        id: 'pokedex-geo-regionals',
        sinceVersion: '3.5.1',
        title: 'Regionales del planeta con globo y filtro rápido',
        enTitle: 'World regionals with globe icon & quick filter',
        jaTitle: '世界の地域限定ポケモン＆クイック絞り込み',
        body: 'Los Pokémon exclusivos de una zona del mundo muestran un icono de globo junto a su número (y su zona exacta al abrirlos). Usa la pastilla «Regionales» o busca por país/hemisferio («europa», «japón», «reino unido»...). El listado se actualiza solo desde la base de datos viva.',
        enBody:
          'Pokémon exclusive to specific regions show a globe icon next to their number (and their exact region when opened). Use the "Regionals" pill or search by country/hemisphere ("europe", "japan", "united kingdom"...). The list auto-updates from the live database.',
        jaBody:
          '地域限定ポケモンには図鑑番号の横に地球アイコンが表示され、開くと出現エリアを確認できます。「地域限定」ボタンや国・地域名（例：「日本」「ヨーロッパ」など）で絞り込め、一覧は自動更新されます。',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'forms',
    menuGroup: 'codigo',
    title: 'Formas y Regionales',
    enTitle: 'Forms & Regionals',
    jaTitle: 'フォルム＆リージョン',
    version: '3.1.0',
    steps: [
      {
        id: 'forms-bidirectional',
        sinceVersion: '3.1.0',
        title: 'Sincronización bidireccional',
        enTitle: 'Two-way sync',
        jaTitle: '双方向リアルタイム同期',
        body: 'Cualquier forma que marques o desmarques aquí actualiza tu Pokédex y tu código de búsqueda al instante, y viceversa.',
        enBody:
          'Any form you check or uncheck here updates your Pokédex and search code instantly, and vice versa.',
        jaBody:
          'ここでフォルムをオン・オフすると、ポケモン図鑑と検索コードが即座に更新されます。図鑑側での変更も同様に反映されます。',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'vivillon',
    menuGroup: 'codigo',
    title: 'Colección de Vivillon',
    enTitle: 'Vivillon Collection',
    jaTitle: 'ビビヨンコレクション',
    version: '3.1.1',
    steps: [
      {
        id: 'vivillon-checklist',
        sinceVersion: '3.1.1',
        title: 'Control de los 20 motivos',
        enTitle: 'Track all 20 patterns',
        jaTitle: '全20種類の模様を管理',
        body: 'Los motivos que aún te faltan aparecen primero. Al marcar uno como obtenido se añade su exclusión automática en tu código de búsqueda.',
        enBody:
          'Patterns you still need appear first. Marking one as caught automatically adds its exclusion to your search string.',
        jaBody:
          '未所持の模様が先頭に表示されます。取得済みにすると、ポケモンGOの検索コードへ自動的に除外タグが追加されます。',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'unown',
    menuGroup: 'codigo',
    title: 'Colección de Unown',
    enTitle: 'Unown Collection',
    jaTitle: 'アンノーンコレクション',
    version: '3.1.1',
    steps: [
      {
        id: 'unown-letters',
        sinceVersion: '3.1.1',
        title: 'Letras A–Z, ! y ? sincronizadas',
        enTitle: 'Synced A–Z, !, and ? letters',
        jaTitle: 'A〜Z・!・? の全28文字を同期管理',
        body: 'Marca las letras que ya tienes en 100% o Shiny. Las que te faltan aparecen primero y se cruzan automáticamente con eventos como el Tour de Alola.',
        enBody:
          'Mark the letters you already own as 100% or Shiny. Missing letters appear first and automatically cross-match with events like Alola Tour.',
        jaBody:
          '100%や色違いで所持している文字をマークできます。未所持の文字が先に表示され、アローラツアーなどのイベントと自動で照合されます。',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'costumes',
    menuGroup: 'codigo',
    title: 'Disfraces y Clones',
    enTitle: 'Costumes & Clones',
    jaTitle: '衣装＆コピーポケモン',
    version: '3.1.2',
    steps: [
      {
        id: 'costumes-manage',
        sinceVersion: '3.1.2',
        title: 'Marca los que tienes y los «Sin registrar»',
        enTitle: 'Mark Owned and "Unregistered"',
        jaTitle: '所持済みと「未登録」を分けて管理',
        body: 'Toca cualquier disfraz para alternar entre Falta y Tengo (como en la Pokédex). Usa el botón «Sin reg.» en los que ni siquiera tienes registrados aún para localizarlos rápido en Intercambios.',
        enBody:
          'Tap any costume to toggle between Needed and Owned (just like the Pokédex). Use the "Unreg." button on ones you have not registered yet to find them quickly in Trades.',
        jaBody:
          '衣装をタップすると図鑑と同様に「未所持／所持」を切り替えられます。図鑑未登録の衣装に「未登録」を付けておくと、交換画面ですぐに見つけられます。',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'shundos',
    menuGroup: 'codigo',
    title: 'Vitrina de Shundos (100% ★)',
    enTitle: 'Shundo Showcase (100% ★)',
    jaTitle: '色違い100%コレクション (★)',
    version: '3.1.3',
    steps: [
      {
        id: 'shundos-showcase',
        sinceVersion: '3.1.0',
        title: 'Tu colección de 100% variocolor',
        enTitle: 'Your 100% shiny collection',
        jaTitle: '色違い100%を一覧で管理',
        body: 'Esta vitrina visual es totalmente opcional e independiente de tus códigos de búsqueda. Marca tus Shundos para enseñarlos en tu perfil o a tus amigos.',
        enBody:
          'This visual showcase is completely optional and independent from your search strings. Mark your Shundos to display them on your profile or to friends.',
        jaBody:
          '検索コードとは完全に独立した任意コレクションです。持っている色違い100%を登録して、プロフィールやフレンドに披露できます。',
        icon: 'shundos',
      },
      {
        id: 'shundos-unified-dex',
        sinceVersion: '3.1.3',
        title: 'Formas regionales en su generación y tarjetas limpias',
        enTitle: 'Regional forms in their own generation & clean cards',
        jaTitle: 'リージョンフォームを登場世代に自動分類',
        body: 'Abre en Nacional + Tengo y usa la misma lógica regional que la Pokédex: si marcas un Raticate //alola o Farfetch\'d //galar, aparece y cuenta en Alola o Galar (+N reg.) y no en Kanto.',
        enBody:
          'Opens in National + Owned using the same regional logic as the Pokédex: marking an Alolan Raticate (//alola) or Galarian Farfetch\'d (//galar) shows and counts it under Alola or Galar (+N reg.) instead of Kanto.',
        jaBody:
          '初期表示は「全国＋所持」で、図鑑と同じリージョン分類を採用しています。ラッタ //alola やカモネギ //galar を登録すると、カントーではなくアローラやガラル（+N 地域）に集計されます。',
        icon: 'forms',
      },
    ],
  },
  {
    sectionId: 'nundos',
    menuGroup: 'codigo',
    title: 'Colección 0% (Nundos)',
    enTitle: '0% Collection (Nundos)',
    jaTitle: '個体値0%コレクション',
    version: '3.1.3',
    steps: [
      {
        id: 'nundos-overview',
        sinceVersion: '3.1.3',
        title: 'Colección visual 0/0/0 con lógica regional unificada',
        enTitle: 'Visual 0/0/0 collection with unified regional logic',
        jaTitle: 'リージョン分類対応の個体値0/0/0管理',
        body: 'Abre en Nacional + Tengo con encabezados limpios y la misma clasificación regional de la Pokédex (Alola, Galar, Hisui y Paldea en su propia generación). Incluye botón «0% GO» para copiar 0ataque&0defensa&0salud.',
        enBody:
          'Opens in National + Owned with clean headers and the same regional classification as the Pokédex (Alola, Galar, Hisui, and Paldea in their own generation). Includes a "0% GO" button to copy 0attack&0defense&0hp.',
        jaBody:
          '初期表示は「全国＋所持」で、図鑑と同じリージョン分類（アローラ・ガラル・ヒスイ・パルデアは各世代に分類）を採用。「0% GO」ボタンで個体値0%検索コードをワンタップでコピーできます。',
        icon: 'shundos',
      },
    ],
  },
  {
    sectionId: 'bag_cleaner',
    menuGroup: 'codigo',
    title: 'Limpiar Inventario Pokémon',
    enTitle: 'Pokémon Storage Cleaner',
    jaTitle: 'ポケモンボックス整理',
    version: '3.1.1',
    steps: [
      {
        id: 'bag-cleaner-safe',
        sinceVersion: '3.1.1',
        title: 'Cadena segura para transferir',
        enTitle: 'Safe string for transferring',
        jaTitle: '安全な博士送り用検索コード',
        body: 'Activa filtros como !4*, !variocolor, !xxl, !#, edad0 y reutiliza automáticamente tus etiquetas personales de Filtros para limpiar la bolsa sin borrar nada importante.',
        enBody:
          'Toggle filters like !4*, !shiny, !xxl, !#, age0 and automatically reuse your personal tags from Filters to clean your storage without transferring anything important.',
        jaBody:
          '!4*、!色違い、!xxl、!#、経過日数0 などの条件や「フィルター」で設定した個人タグを自動反映し、大切なポケモンを保護しながら安全にボックス整理できます。',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'tags',
    menuGroup: 'codigo',
    title: 'Filtros y Etiquetas del Código',
    enTitle: 'Search Code Filters & Tags',
    jaTitle: '検索コードのフィルター＆タグ',
    version: '3.5.2',
    steps: [
      {
        id: 'tags-editor',
        sinceVersion: '3.1.1',
        title: 'Ajuste fino de tu cadena',
        enTitle: 'Fine-tune your search string',
        jaTitle: '検索コードを細かくカスタマイズ',
        body: 'Activa o desactiva filtros nativos del juego, añade etiquetas personalizadas y revisa cualquier token no reconocido de códigos pegados.',
        enBody:
          'Toggle native in-game filters, add custom tags, and inspect any unrecognized tokens from pasted search codes.',
        jaBody:
          'ポケモンGO公式フィルターの切り替えや自作タグの追加、貼り付けたコード内の未認識トークンの確認・整理ができます。',
        icon: 'pokedex',
      },
      {
        id: 'tags-personal-only',
        sinceVersion: '3.5.2',
        title: 'Etiquetas excluidas solo para tu cuenta',
        enTitle: 'Excluded tags stay private to your account',
        jaTitle: '除外タグは自分のアカウント専用',
        body: 'Tus !etiqueta excluidas son personales: se aplican automáticamente cuando copias tu código o el de un amigo, y nunca se envían a los demás. Cada entrenador usa solo las suyas.',
        enBody:
          'Your excluded !tags are personal: they are applied automatically whenever you copy your own code or a friend\'s code, and are never sent to others. Every trainer only uses their own.',
        jaBody:
          '除外用の !タグ はあなた専用です。自分やフレンドのコードをコピーする際に自動で付与され、他のトレーナーには送信されません。',
        icon: 'pokedex',
      },
    ],
  },
  {
    sectionId: 'eval_hub',
    menuGroup: 'valoracion',
    title: 'Valoración y Combate',
    enTitle: 'Appraisal & Battle',
    jaTitle: '個体値評価＆バトル',
    version: '3.1.1',
    steps: [
      {
        id: 'eval-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Escáner IV, PvP y Raids',
        enTitle: 'IV Scanner, PvP, and Raids',
        jaTitle: '個体値スキャナー・PvP・レイド',
        body: 'Accede al Evaluador IV con botón flotante sobre el juego, calcula rangos de Liga Super/Ultra/Máster y consulta la Chuleta de PC 100% de Raids.',
        enBody:
          'Open the IV Evaluator with a floating overlay over the game, calculate Great/Ultra/Master League ranks, and check the 100% Raid CP cheat sheet.',
        jaBody:
          'ポケモンGO上に重ねて使える個体値スキャナー、スーパー／ハイパー／マスターリーグの順位計算、レイドの100% CP早見表に素早くアクセスできます。',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'scanner',
    menuGroup: 'valoracion',
    title: 'Escáner de Valoración (IV, XXL y Captura β)',
    enTitle: 'Appraisal Scanner (IV, XXL & Catch β)',
    jaTitle: '個体値スキャナー（IV・XXL・捕獲β）',
    version: '3.5.0',
    steps: [
      {
        id: 'scanner-ios-screenshot',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'Escaneo por captura de pantalla en iPhone',
        enTitle: 'Screenshot appraisal scanning on iPhone',
        jaTitle: 'iPhoneでのスクショ個体値読取',
        body: 'Pulsa «Importar captura de valoración» y elige una captura de Pokémon GO desde Fotos. La app lee localmente las 3 barras de Ataque, Defensa y PS (1 a 7+ líneas), rellena tus IVs y te prepara el mote listo para copiar sin subir ninguna imagen.',
        enBody:
          'Tap "Import appraisal screenshot" and pick a Pokémon GO screenshot from Photos. The app locally reads all 3 Attack, Defense, and HP bars (1 to 7+ lines), fills in your IVs, and prepares the nickname ready to copy without uploading any image.',
        jaBody:
          '「評価スクショをインポート」から「写真」内のポケモンGOスクリーンショットを選ぶと、攻撃・防御・HPの3本のバーを端末内で直接読み取り、画像を送信せずに個体値入力とニックネーム生成を行います。',
        icon: 'scanner',
      },
      {
        id: 'scanner-compact',
        sinceVersion: '3.1.3',
        platform: 'android',
        title: 'Un solo botón Activar / Quitar',
        enTitle: 'Single Enable / Disable button',
        jaTitle: 'ワンボタンで起動・停止',
        body: 'Pulsa «Activar» para lanzar la burbuja flotante y conceder el permiso de lectura de pantalla automáticamente si falta (sin botón aparte). En Captura β alterna Nv. 15 / 20 / 25 para alertas de ¡100% Master Ball!.',
        enBody:
          'Tap "Enable" to launch the floating bubble and grant screen-reading permission automatically if needed (no separate button). In Catch β switch between Lv. 15 / 20 / 25 for 100% Master Ball! alerts.',
        jaBody:
          '「有効化」を押すだけでフローティングバブルが起動し、画面読取権限も必要に応じて自動で案内されます。捕獲βではLv.15／20／25を切り替えて100%マスターボール候補アラートを使えます。',
        icon: 'scanner',
      },
      {
        id: 'scanner-nicknamed-family',
        sinceVersion: '3.1.2',
        platform: 'android',
        title: 'Detección mejorada en Pokémon con mote',
        enTitle: 'Improved detection on nicknamed Pokémon',
        jaTitle: 'ニックネーム付きポケモンの判定精度向上',
        body: 'Si un Pokémon evolucionado tiene mote (ej. Lycanroc Nocturno con «XXL 1080»), el escáner usa altura, peso y tipo para distinguir la evolución y forma exactas sin confundirlo con su preevolución.',
        enBody:
          'If an evolved Pokémon has a nickname (e.g. Midnight Lycanroc named "XXL 1080"), the scanner uses height, weight, and typing to identify the exact evolution and form without confusing it with its pre-evolution.',
        jaBody:
          '進化後のポケモンにニックネーム（「XXL 1080」など）が付いていても、高さ・重さ・タイプから正確な進化段階とフォルムを判別します。',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'showcase',
    menuGroup: 'valoracion',
    title: 'Exhibiciones XXL y Top 5',
    enTitle: 'XXL Showcases & Top 5',
    jaTitle: 'おひろめXXL＆Top 5',
    version: '3.7.1',
    steps: [
      {
        id: 'xxl-regional-dual-ui',
        sinceVersion: '3.7.1',
        title: 'Formas regionales con vista previa y doble interfaz GO',
        enTitle: 'Regional forms preview & classic/new GO UI support',
        jaTitle: 'リージョンフォーム切替表示＆新旧GO画面両対応',
        body: 'Al elegir una forma regional (Alola, Galar, Hisui, Paldea) ahora ves su sprite real, sus tipos activos y si es apta para la exhibición elegida (tanto en la app como en el flotante Android). El escáner OCR funciona a la vez en la interfaz clásica de Pokémon GO y en la nueva con ubicación arriba.',
        enBody:
          'Picking a regional form (Alola, Galar, Hisui, Paldea) now updates its real sprite, active types, and showcase type eligibility (both in-app and in the Android floating overlay). The OCR scanner supports both the classic Pokémon GO UI and the new UI with catch location above.',
        jaBody:
          'リージョンフォーム（アローラ・ガラル・ヒスイ・パルデア）を選ぶと、専用画像・タイプ・選択タイプへの適合表示が即時更新されます（Androidフローティング対応）。OCRスキャナーも従来の画面と捕獲場所が上部に表示される新UIの両方に対応しています。',
        icon: 'xxl',
      },
      {
        id: 'xxl-ios-screenshot',
        sinceVersion: '3.5.0',
        platform: 'ios',
        title: 'Lectura rápida de IVs por captura en iPhone',
        enTitle: 'Fast screenshot IV reading on iPhone',
        jaTitle: 'iPhoneでのスクショ個体値自動入力',
        body: 'En iOS puedes importar tu captura de valoración para rellenar automáticamente los IVs y calcular al instante los puntos exactos de Exhibición Por Tipo o Mejor Compañero (con selector de forma y Top 5 local).',
        enBody:
          'On iOS you can import your appraisal screenshot to auto-fill IVs and instantly compute exact By Type or Best Buddy Showcase points (with form picker and local Top 5).',
        jaBody:
          'iOSでは評価スクショを取り込むだけで個体値が自動入力され、タイプ別おひろめや最高の相棒おひろめの精密スコア（フォルム選択・ローカルTop 5対応）を即計算できます。',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-top5',
        sinceVersion: '3.1.3',
        platform: 'android',
        title: 'Activación en 1 botón, 1 toque sin bucles y Top 5',
        enTitle: '1-button activation, loop-free 1-tap & Top 5',
        jaTitle: '1ボタン起動・1タップ読取＆Top 5判定',
        body: '«Activar» enciende a la vez la burbuja y el escaneo en pantalla. El aviso de espera de 1 toque ya no tapa el texto del líder (arreglado en Pumpkaboo con mote) y te avisa si entra en tu Top 5.',
        enBody:
          '"Enable" turns on both the bubble and screen capture together. The 1-tap waiting banner no longer covers the team leader text (fixed on nicknamed Pumpkaboo) and tells you if it enters your Top 5.',
        jaBody:
          '「有効化」でバブルと画面読取が同時に起動します。待機バナーはチームリーダーのセリフを隠さず、計測結果がTop 5に入るかも自動で通知します。',
        icon: 'xxl',
        demoKind: 'xxl-top5-demo',
      },
      {
        id: 'xxl-type-buddy-only',
        sinceVersion: '3.1.8',
        title: 'Exhibiciones Por Tipo, Mejor Compañero y formas',
        enTitle: 'By Type, Best Buddy Showcases & forms',
        jaTitle: 'タイプ別・最高の相棒おひろめ＆フォルム切替',
        body: 'Tanto Por Tipo como Mejor Compañero puntúan respecto a cada especie y forma (con selector rápido en Dialga, Palkia, Giratina, Kyurem o Lycanroc). Además, en modo XXL el escáner exige siempre la ficha limpia si empiezas por valoración y ajusta el mote copiado al límite de 12 caracteres.',
        enBody:
          'Both By Type and Best Buddy score relative to each species and form (with a quick form picker for Dialga, Palkia, Giratina, Kyurem, or Lycanroc). In XXL mode the scanner also asks for the clean summary screen if you start from appraisal and trims copied nicknames to the 12-character limit.',
        jaBody:
          'タイプ別・最高の相棒おひろめとも種族・フォルム基準で正確に算出します（ディアルガ、パルキア、ギラティナ、キュレム、ルガルガン等のフォルム切替対応）。コピー用ニックネームも12文字上限に自動調整されます。',
        icon: 'xxl',
      },
    ],
  },
  {
    sectionId: 'pvp',
    menuGroup: 'valoracion',
    title: 'Evaluador de Rangos PvP',
    enTitle: 'PvP Rank Evaluator',
    jaTitle: 'PvP順位チェッカー',
    version: '3.5.10',
    steps: [
      {
        id: 'pvp-smart-viability',
        sinceVersion: '3.5.8',
        title: 'Viabilidad global en meta (PvPoke) y mejor liga',
        enTitle: 'Global meta viability (PvPoke) & best league',
        jaTitle: '環境評価（PvPoke）と最適リーグ判定',
        body: 'Además del rango IV de esa especie (#1–#4096), la app comprueba su ranking global en Liga Súper, Ultra y Máster y te dice automáticamente si es Top Meta, Viable o Fuera de meta y en qué liga te conviene subirlo.',
        enBody:
          'Beyond species IV rank (#1–#4096), the app checks global rankings across Great, Ultra, and Master League and tells you automatically whether it is Top Meta, Viable, or Off-meta and which league fits best.',
        jaBody:
          '種族内の個体値順位（#1〜#4096）に加え、スーパー／ハイパー／マスターリーグの環境ランキングを照合し、最上位・実用・環境外の判定とおすすめリーグを自動表示します。',
        icon: 'scanner',
      },
      {
        id: 'pvp-ocr-nickname',
        sinceVersion: '3.5.10',
        title: 'Escáner flotante PvP y mote automático',
        enTitle: 'Floating PvP scanner & auto nickname',
        jaTitle: 'PvPフローティングスキャナー＆自動ニックネーム',
        body: 'Activa la burbuja flotante en modo PvP sobre Pokémon GO: al escanear la valoración detecta la mejor liga y copia al portapapeles un mote compacto listo para pegar (ej. «PvP #1 Ultra» o «PvP #12 Sup»).',
        enBody:
          'Enable the floating bubble in PvP mode over Pokémon GO: scanning an appraisal detects the best league and auto-copies a compact nickname (e.g. "PvP #1 Ultra" or "PvP #12 Sup") ready to paste.',
        jaBody:
          'ポケモンGO上でPvPモードのフローティングバブルを起動して評価画面をスキャンすると、最適リーグを判定し、そのまま貼り付けられる短いニックネームを自動コピーします。',
        icon: 'scanner',
        platform: 'android',
      },
      {
        id: 'pvp-ranks',
        sinceVersion: '3.1.1',
        title: 'Cálculo manual de Top 5, PC y coste de Polvo',
        enTitle: 'Manual Top 5, CP & Stardust cost',
        jaTitle: 'Top 5・最大CP・ほしのすな必要量を手動計算',
        body: 'Introduce la especie y sus IVs (con suelo de amistad o intercambio) para ver su puesto exacto (Rank #1–#4096), Top 5, PC máximo y coste en Polvo Estelar y Caramelos/XL.',
        enBody:
          'Enter the species and IVs (with friendship or trade IV floor) to see its exact rank (Rank #1–#4096), Top 5, max CP, and Stardust / Candy XL upgrade cost.',
        jaBody:
          'ポケモンと個体値（交換やフレンド下限にも対応）を入力すると、正確な順位（#1〜#4096）、理想個体Top 5、最大CP、必要なほしのすなとアメ・アメXLを確認できます。',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'raids',
    menuGroup: 'valoracion',
    title: 'Chuleta de Raids',
    enTitle: 'Raid Cheat Sheet',
    jaTitle: 'レイド100% CP早見表',
    version: '3.1.1',
    steps: [
      {
        id: 'raids-cp',
        sinceVersion: '3.1.1',
        title: 'PC 100% (Nv. 20 / 25) y debilidades',
        enTitle: '100% CP (Lv. 20 / 25) and weaknesses',
        jaTitle: '100% CP（Lv.20／25）と弱点タイプ',
        body: 'Consulta de un vistazo el PC perfecto normal y con clima potenciado de los jefes de Incursión junto a sus debilidades.',
        enBody:
          'Check normal and weather-boosted perfect CP for Raid bosses alongside their weaknesses at a glance.',
        jaBody:
          '開催中のレイドボスの通常時（Lv.20）・天候ブースト時（Lv.25）の100% CPと弱点タイプをひと目で確認できます。',
        icon: 'scanner',
      },
    ],
  },
  {
    sectionId: 'friends_hub',
    menuGroup: 'intercambios',
    title: 'Amistad e Intercambios',
    enTitle: 'Friends & Trades',
    jaTitle: 'フレンド＆交換',
    version: '3.5.10',
    steps: [
      {
        id: 'friends-hub-overview',
        sinceVersion: '3.5.10',
        title: 'Todo lo social reunido en 5 submenús',
        enTitle: 'All social tools in 5 submenus',
        jaTitle: 'フレンド機能を5つのサブメニューに集約',
        body: 'Desde aquí accedes a XP y Huevo Suerte, Intercambios con nivel automático, Buscador Vivillon, Escáner de Postales y Descubrir Entrenadores. Cada apartado tiene su propia guía paso a paso al entrar.',
        enBody:
          'Access XP & Lucky Egg, Auto-level Trades, Vivillon Finder, Postcard Scanner, and Discover Trainers from here. Each section has its own step-by-step guide when you open it.',
        jaBody:
          'ここからXP＆しあわせタマゴ、仲良し度自動連携の交換、ビビヨンフレンド検索、ポストカードスキャナー、トレーナー発見へ移動できます。各画面に専用ガイドがあります。',
        icon: 'trades',
      },
    ],
  },
  {
    sectionId: 'trades',
    menuGroup: 'intercambios',
    title: 'Intercambios y Sesión diaria',
    enTitle: 'Trades & Daily Session',
    jaTitle: '交換＆本日のセッション',
    version: '3.5.10',
    steps: [
      {
        id: 'trades-auto-friendship',
        sinceVersion: '3.5.10',
        title: 'Nivel de amistad automático y Suerte',
        enTitle: 'Auto friendship level & Lucky Friends',
        jaTitle: '仲良し度の自動反映＆キラフレンド表示',
        body: 'Selecciona cualquier amigo arriba y la app aplica automáticamente su nivel de amistad real (hasta Amistad Inquebrantable 5★) desde tus datos de XP y Huevo Suerte, mostrando si tiene Remoto disponible y tus amigos ★ Con Suerte listos para pactar.',
        enBody:
          'Select any friend at the top and the app automatically sets their real friendship level (up to Forever Friend 5★) from your XP tracker, showing Remote Trade status and your ★ Lucky Friends ready to schedule.',
        jaBody:
          '上部でフレンドを選ぶと、XP管理データから現在の仲良し度（永遠のフレンド5★まで）を自動反映します。リモート交換の可否や★キラフレンドもひと目で確認できます。',
        icon: 'trades',
      },
      {
        id: 'trades-auto-match',
        sinceVersion: '3.1.0',
        title: 'Matches automáticos y búsqueda en GO',
        enTitle: 'Auto-matches & GO search',
        jaTitle: '自動マッチング＆GO検索コード生成',
        body: 'Lo que buscas sale automáticamente de tus códigos (100% y Shinies). En cada amigo pulsa «Copiar búsqueda en GO» para filtrar en el juego exactamente lo que busca.',
        enBody:
          'What you want is pulled automatically from your codes (100% and Shinies). On any friend, tap "Copy GO search" to filter in-game for the exact Pokémon they are looking for.',
        jaBody:
          '欲しいポケモンは自分の検索コード（100%・色違い）から自動連携されます。各フレンドの「GO検索コードをコピー」を押すと、相手が欲しいポケモンだけをゲーム内で絞り込めます。',
        icon: 'trades',
      },
      {
        id: 'trades-unregistered-costumes',
        sinceVersion: '3.1.2',
        title: 'Disfraces sin registrar en Busco',
        enTitle: 'Unregistered costumes in Wanted',
        jaTitle: '未登録衣装を「欲しい」で強調表示',
        body: 'Los disfraces marcados como «Sin registrar» aparecen destacados en la pestaña Busco para acordarte de pedirlos en intercambios.',
        enBody:
          'Costumes marked as "Unregistered" are highlighted in the Wanted tab so you remember to ask for them in trades.',
        jaBody:
          '「未登録」にマークした衣装は「欲しい」タブで強調表示されるため、交換時に忘れずリクエストできます。',
        icon: 'trades',
      },
      {
        id: 'trades-session',
        sinceVersion: '3.1.0',
        title: 'Control de sesión diaria',
        enTitle: 'Daily session tracker',
        jaTitle: '本日の交換カウント管理',
        body: 'Lleva el recuento de tus intercambios especiales del día (adaptado a Viernes de Amistad), el límite diario y los ★ Con Suerte conseguidos hoy.',
        enBody:
          'Track your daily special trades (adapted for Friendship Friday), daily trade limit, and ★ Lucky trades earned today.',
        jaBody:
          '本日の特別な交換回数（フレンドフライデー対応）、1日の交換上限、本日発生した★キラ交換の回数をまとめて記録できます。',
        icon: 'trades',
      },
    ],
  },
  {
    sectionId: 'friendship_xp',
    menuGroup: 'intercambios',
    title: 'XP y Huevo Suerte',
    enTitle: 'XP & Lucky Egg',
    jaTitle: 'XP＆しあわせタマゴ管理',
    version: '3.5.10',
    steps: [
      {
        id: 'fxp-ocr-scan',
        sinceVersion: '3.5.10',
        title: 'Escáner OCR en vivo o por capturas',
        enTitle: 'Live or batch OCR scanner',
        jaTitle: 'ライブOCR・スクショ一括読取',
        body: 'Abre los corazones de cualquier amigo en Pokémon GO y escanea con la burbuja flotante o importa varias capturas a la vez: la app lee nick, nivel (hasta Amistad Inquebrantable +150.000 XP y barra repetible de 90 pts), puntos restantes y ✨ Suerte.',
        enBody:
          'Open any friend hearts screen in Pokémon GO and scan with the floating bubble or import multiple screenshots at once: the app reads nickname, tier (up to Forever Friend +150k XP & 90-pt repeat bar), points remaining, and ✨ Lucky status.',
        jaBody:
          'ポケモンGOでフレンドの仲良し度画面を開き、フローティングバブルまたは複数スクショの一括読取を使うと、名前・仲良し度（永遠のフレンド +150,000 XP＆90pt反復バー対応）・残り日数・✨キラ状態を自動取得します。',
        icon: 'vivillon',
      },
      {
        id: 'fxp-lucky-egg-groups',
        sinceVersion: '3.5.10',
        title: 'Previsión de Huevo Suerte y listas plegables',
        enTitle: 'Lucky Egg forecast & collapsible groups',
        jaTitle: 'しあわせタマゴXP予測＆折りたたみ一覧',
        body: 'Arriba ves cuánta XP ganas con los amigos a 1 punto (normal y ×2 con Huevo Suerte). Abajo puedes ordenar por Nivel de amistad o por Puntos con menús plegables y los botones «Interactuado hoy (-1)» o «Subir nivel».',
        enBody:
          'At the top you see exact XP from friends 1 point away (base and ×2 Lucky Egg). Below, switch between By Level or By Points in collapsible sections, and tap "Interacted today (-1)" or "Next level".',
        jaBody:
          '上部にあと1日で仲良し度アップの獲得XP（通常／しあわせタマゴ2倍）が表示されます。下部では仲良し度別・残りpt別に折りたたんで整理し、「今日交流 (-1)」や「ランクアップ」をワンタップ更新できます。',
        icon: 'vivillon',
      },
      {
        id: 'fxp-remote-lucky-sync',
        sinceVersion: '3.5.10',
        title: 'Remoto, Suerte y cuentas vinculadas',
        enTitle: 'Remote Trade, Lucky & linked accounts',
        jaTitle: 'リモート交換・キラ・相互アカウント連携',
        body: 'El botón «Remoto ✓ / Remoto usado» aparece al alcanzar el nivel 5 por primera vez (barra de 90 pts) para marcar si ya lo gastaste en esta iteración. También puedes alternar ✨ Suerte en 1 toque y vincular amigos con cuenta en TradeSync PG para sincronizar puntos entre los dos.',
        enBody:
          'The "Remote ✓ / Remote used" toggle appears once Level 5 is reached (90-pt bar) so you can mark whether this iteration Remote Trade is still available. You can also toggle ✨ Lucky in 1 tap and link TradeSync PG friends to sync points mutually.',
        jaBody:
          '仲良し度5（90ptバー）に到達すると「リモート ✓／使用済み」ボタンが表示され、今回のリモート交換枠を管理できます。✨キラ切替やTradeSync PGフレンドとの相互ポイント同期にも対応しています。',
        icon: 'vivillon',
      },
      {
        id: 'fxp-inactivity-alert',
        sinceVersion: '3.5.10',
        title: 'Aviso automático de inactividad (+1 semana)',
        enTitle: 'Automatic 1+ week inactivity alert',
        jaTitle: '1週間以上変化なしの自動アラート',
        body: 'Cada vez que actualices tus amistades, si la app detecta que llevas 1 semana o más en el mismo punto sin subir con alguien, te avisa al momento y lo agrupa en la tarjeta «Sin avance (+1 semana)».',
        enBody:
          'Whenever you re-scan your friendships, if the app sees zero progress for 1+ week with someone, it alerts you right away and highlights them in the "No progress (1+ week)" card.',
        jaBody:
          'フレンド情報を再スキャンした際、1週間以上同じptのまま変化がない相手を自動検出し、その場で通知して「1週間以上変化なし」カードにまとめます。',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'postcard_vivillon',
    menuGroup: 'intercambios',
    title: 'Escáner de Postales Vivillon',
    enTitle: 'Vivillon Postcard Scanner',
    jaTitle: 'ビビヨンポストカードスキャナー',
    version: '3.5.10',
    steps: [
      {
        id: 'postcard-ocr-live',
        sinceVersion: '3.5.10',
        title: 'Escáner flotante o captura de regalo',
        enTitle: 'Floating scanner or gift screenshot',
        jaTitle: 'フローティング読取またはギフトスクショ',
        body: 'Abre un regalo en Pokémon GO (donde aparece «Saludos desde...») y toca la burbuja flotante en modo Postal o sube una captura: la app lee la ciudad/país y el nick del remitente automáticamente.',
        enBody:
          'Open a gift in Pokémon GO (where "Greetings from..." appears) and tap the floating bubble in Postcard mode or import a screenshot: the app reads city/country and sender nickname automatically.',
        jaBody:
          'ポケモンGOでギフト画面を開き、ポストカードモードのフローティングバブルをタップ（またはスクショをインポート）すると、都市・国名と送り主のトレーナー名を自動で読み取ります。',
        icon: 'vivillon',
      },
      {
        id: 'postcard-border-learn',
        sinceVersion: '3.5.10',
        title: 'Exacto vs zonas fronterizas y aprendizaje',
        enTitle: 'Exact vs border zones & learning',
        jaTitle: '確定地域・境界エリアの判定と学習機能',
        body: 'Te indica si el motivo de Vivillon es exacto o cuáles son las posibilidades si está cerca de una frontera. Si confirmas o corriges qué motivo dio, la app lo aprende para futuras lecturas.',
        enBody:
          'Shows whether the Vivillon pattern is exact or lists border possibilities. Confirming or correcting the pattern teaches the app for future scans.',
        jaBody:
          'ビビヨンの模様が1つに確定するか、境界付近で複数候補があるかを判定します。実際の模様を確定・修正するとアプリが学習し、次回から自動で反映されます。',
        icon: 'vivillon',
      },
      {
        id: 'postcard-xp-sync',
        sinceVersion: '3.5.10',
        title: 'Sincronización con la ficha de XP del amigo',
        enTitle: 'Syncs to friend XP entry',
        jaTitle: 'フレンドのXPカードへ自動保存',
        body: 'Cuando el motivo es exacto (o lo confirmas), se guarda automáticamente en la ficha interna de XP de ese remitente. Si ese amigo tiene cuenta vinculada en TradeSync PG, siempre manda el motivo puesto en su perfil.',
        enBody:
          'When the pattern is exact (or confirmed), it saves automatically to that sender XP entry. If linked to a TradeSync PG account, their own profile Vivillon pattern always takes precedence.',
        jaBody:
          '模様が確定（または選択）すると、送り主のXPカードに自動保存されます。TradeSync PGアカウントと連携済みのフレンドは、相手のプロフィール設定が常に優先されます。',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'discover_trainers',
    menuGroup: 'intercambios',
    title: 'Descubrir Entrenadores',
    enTitle: 'Discover Trainers',
    jaTitle: 'トレーナーを探す',
    version: '3.5.10',
    steps: [
      {
        id: 'discover-mutuals',
        sinceVersion: '3.5.10',
        title: 'Amigos de amigos',
        enTitle: 'Friends of friends',
        jaTitle: 'フレンドのフレンド',
        body: 'Encuentra entrenadores que ya tienen amigos en común contigo en TradeSync PG, revisa su nivel y motivo de Vivillon y envía solicitud en 1 toque.',
        enBody:
          'Find trainers who share mutual friends with you in TradeSync PG, view their level and Vivillon pattern, and send a friend request in 1 tap.',
        jaBody:
          'TradeSync PG上で共通のフレンドがいるトレーナーを見つけ、レベルやビビヨンの模様を確認してワンタップでフレンド申請できます。',
        icon: 'vivillon',
      },
      {
        id: 'discover-active',
        sinceVersion: '3.5.10',
        title: 'Entrenadores más activos',
        enTitle: 'Most active trainers',
        jaTitle: 'アクティブなトレーナー',
        body: 'Explora los jugadores activos recientemente para ampliar tu lista de regalos diarios, intercambios y XP.',
        enBody:
          'Browse recently active trainers to grow your daily gift, trade, and XP circle.',
        jaBody:
          '最近活動しているトレーナーを探して、毎日のギフト交換・ポケモン交換・XP稼ぎの仲間を増やせます。',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'vivillon_finder',
    menuGroup: 'intercambios',
    title: 'Buscador Vivillon',
    enTitle: 'Vivillon Finder',
    jaTitle: 'ビビヨンフレンド検索',
    version: '3.5.10',
    steps: [
      {
        id: 'vivillon-finder-privacy',
        sinceVersion: '3.1.0',
        title: 'Solo motivo de Vivillon (cero ubicación)',
        enTitle: 'Vivillon pattern only (zero location)',
        jaTitle: 'ビビヨン模様のみで検索（位置情報ゼロ）',
        body: 'Filtra entrenadores por el motivo de Vivillon que necesites, copia su código en 1 toque y consulta vuestra compatibilidad de intercambios sin compartir ubicación ni país.',
        enBody:
          'Filter trainers by the Vivillon pattern you need, copy their friend code in 1 tap, and view trade compatibility without sharing location or country.',
        jaBody:
          '欲しいビビヨンの模様でトレーナーを絞り込み、ワンタップでコードをコピーしたり交換相性を確認できます。位置情報や国は一切共有されません。',
        icon: 'vivillon',
        demoKind: 'profile-vivillon-tip',
      },
      {
        id: 'vivillon-finder-multiselect',
        sinceVersion: '3.1.1',
        title: 'Selección múltiple de motivos plegable',
        enTitle: 'Collapsible multi-select patterns',
        jaTitle: '模様の複数選択＆未所持一括絞り込み',
        body: 'Despliega los motivos cuando los necesites, marca varios a la vez o pulsa «Los que me faltan» para filtrar todos tus patrones pendientes de golpe.',
        enBody:
          'Expand patterns whenever needed, pick multiple at once, or tap "Missing patterns" to filter all pending patterns in one tap.',
        jaBody:
          '必要なときだけ模様リストを開いて複数選択でき、「未所持のみ」ボタンでまだ持っていない模様を一括絞り込みできます。',
        icon: 'vivillon',
      },
    ],
  },
  {
    sectionId: 'radar',
    menuGroup: 'eventos',
    title: 'Radar de Avistamientos',
    enTitle: 'Sightings Radar',
    jaTitle: '出現情報レーダー',
    version: '3.5.10',
    steps: [
      {
        id: 'radar-private-radius',
        sinceVersion: '3.5.10',
        title: 'Usa tu ubicación privada del Perfil',
        enTitle: 'Uses your private Profile location',
        jaTitle: 'プロフィールの非公開エリアを使用',
        body: 'El radar usa directamente la ubicación privada que guardaste en tu Perfil (nunca se comparte con otros) y tu radio en km para avisarte solo de Pokémon que te faltan y están cerca de ti.',
        enBody:
          'The radar automatically uses your private Profile location (never shared) and radius in km to alert you only about wanted Pokémon nearby.',
        jaBody:
          'プロフィールに保存した非公開の位置情報（他者には一切非共有）と半径（km）を使い、自分が欲しいポケモンが近くに出たときだけ通知します。',
        icon: 'events',
      },
      {
        id: 'radar-report-friends',
        sinceVersion: '3.5.10',
        title: 'Avisos entre amigos (100% y Misiones)',
        enTitle: 'Friend sightings (100% & Quests)',
        jaTitle: 'フレンドへの共有（野生100%＆タスク）',
        body: 'Si encuentras un 100% salvaje (caduca en 30 min) o una Poképarada con misión buena (dura hasta las 00:00), publícalo para tus amigos: solo les saltará aviso a quienes lo busquen y estén dentro de su radio.',
        enBody:
          'When you spot a wild 100% (30 min TTL) or a great PokéStop quest (until midnight), post it for friends: only friends who want that species within their radius get notified.',
        jaBody:
          '野生の100%（30分間有効）や当たりタスクのポケストップ（当日00:00まで有効）を見つけたらフレンドに共有できます。欲しい設定かつ範囲内のフレンドにだけ通知が届きます。',
        icon: 'events',
      },
      {
        id: 'radar-paste-coords',
        sinceVersion: '3.5.10',
        title: 'Comprobar coordenadas de WhatsApp o Telegram',
        enTitle: 'Check pasted WhatsApp/Telegram coords',
        jaTitle: '座標メッセージの貼り付けチェック',
        body: 'Pega cualquier mensaje con coordenadas y especie para ver al instante si te falta (100% o Shiny), a qué distancia está de ti y abrirlo directamente en Google Maps.',
        enBody:
          'Paste any coordinates and species to immediately check whether you need it (100% or Shiny), its distance from you, and open it directly in Google Maps.',
        jaBody:
          'SNSなどで共有された座標とポケモン名を貼り付けると、未所持（100%・色違い）かどうかと現在地からの距離を即判定し、そのままGoogleマップで開けます。',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'events_hub',
    menuGroup: 'eventos',
    title: 'Eventos y Competición',
    enTitle: 'Events & Competition',
    jaTitle: 'イベント＆対戦',
    version: '3.5.8',
    steps: [
      {
        id: 'events-hub-radar',
        sinceVersion: '3.5.8',
        title: 'Nuevo Radar de Avistamientos entre amigos',
        enTitle: 'New Friend Sightings Radar',
        jaTitle: 'フレンド間の出現情報レーダー',
        body: 'Comparte avisos de 100% salvajes (30 min) o misiones de Poképarada (hasta las 00:00) y recibe alertas solo cuando te falte el Pokémon y esté dentro de tu radio local.',
        enBody:
          'Share wild 100% spawns (30 min) or PokéStop quests (until midnight) and get alerted only for Pokémon you still need within your local radius.',
        jaBody:
          '野生の100%（30分間）やポケストップのタスク（当日00:00まで）をフレンドと共有でき、自分が未所持かつ設定半径内の情報だけ通知を受け取れます。',
        icon: 'events',
      },
      {
        id: 'events-hub-overview',
        sinceVersion: '3.1.1',
        title: 'Planifica y compite con tu grupo',
        enTitle: 'Plan and compete with your group',
        jaTitle: 'イベント計画＆グループ対戦',
        body: 'Entra al Planificador de Eventos para preparar hábitats, Unown y prioridades, o abre Competición 8h para llevar el marcador en directo con tus amigos.',
        enBody:
          'Open the Event Planner to prepare habitats, Unown, and priorities, or start an 8h Competition to track live scores with your friends.',
        jaBody:
          'イベントプランナーで生息地・アンノーン・優先対象を事前準備したり、8時間対戦でフレンドとリアルタイムにスコアを競ったりできます。',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'events',
    menuGroup: 'eventos',
    title: 'Planificador de Eventos',
    enTitle: 'Event Planner',
    jaTitle: 'イベントプランナー',
    version: '3.7.1',
    steps: [
      {
        id: 'events-unified-i18n',
        sinceVersion: '3.7.1',
        title: 'Tarjetas por generación y traducción automática',
        enTitle: 'Generation-styled cards & automatic translation',
        jaTitle: '世代カラーカード＆イベント名の自動翻訳',
        body: 'Las fichas de cada evento usan ahora el mismo estilo por generación del resto de la app con etiquetas alineadas arriba y traducen automáticamente al español/japonés los disfraces, bonus y tareas de eventos en vivo.',
        enBody:
          'Event encounter cards now share the app-wide generation-tinted header with top-aligned badges and automatically localize live event costumes, bonuses, and tasks.',
        jaBody:
          '各イベントの出現カードに全画面共通の世代カラーデザインを採用し、ライブイベントの衣装名・ボーナス・タスクも自動翻訳されるようになりました。',
        icon: 'events',
      },
      {
        id: 'events-raid-egg-cp',
        sinceVersion: '3.5.10',
        title: 'PC 100% en Incursiones (Nv. 20/25) y Huevos (Nv. 20)',
        enTitle: '100% CP in Raids (Lv. 20/25) & Eggs (Lv. 20)',
        jaTitle: 'レイド（Lv.20/25）＆タマゴ（Lv.20）の100% CP表示',
        body: 'En las fichas de Incursiones y Huevos de cada evento ves directamente el PC perfecto (100% IV) tanto normal como con clima potenciado (Nv. 25 en raids) para identificar un cien al instante.',
        enBody:
          'In Raid and Egg sections of every event you immediately see the exact 100% IV CP (normal Lv. 20 and weather-boosted Lv. 25 for raids) to spot a hundo instantly.',
        jaBody:
          '各イベントのレイド・タマゴ欄で、通常（Lv.20）および天候ブースト（レイドLv.25）の個体値100% CPをそのまま確認でき、100%を即座に見分けられます。',
        icon: 'events',
      },
      {
        id: 'events-collapsible-filter',
        sinceVersion: '3.5.7',
        title: 'Secciones plegables y filtro de interés',
        enTitle: 'Collapsible sections & interest filter',
        jaTitle: 'セクション折りたたみ＆絞り込みフィルター',
        body: 'Toca cualquier cabecera (Salvajes, Misiones, Incursiones…) para plegar o desplegar esa ficha, o filtra en 1 toque por «Interesa / Prioridad» o «Solo Prioridad» para ver solo lo que buscas.',
        enBody:
          'Tap any section header (Wild, Research, Raids…) to collapse or expand it, or filter in 1 tap by "Interested / Priority" or "Priority only" to focus on what you want.',
        jaBody:
          '野生・タスク・レイドなどの見出しをタップして開閉でき、「気になる・優先」や「優先のみ」のワンタップ絞り込みで狙いのポケモンだけを表示できます。',
        icon: 'events',
      },
      {
        id: 'events-missions',
        sinceVersion: '3.5.6',
        title: 'Misiones del evento (qué sale y en cuál)',
        enTitle: 'Event tasks (what spawns & where)',
        jaTitle: 'イベントタスク別リワード一覧',
        body: 'Cada evento muestra ahora sus tareas de Investigación de campo, temporal y especial agrupadas por misión exacta, con cada Pokémon que puede salir, su PC 100% (Nv. 15) y el mismo cruce automático con tus listas.',
        enBody:
          'Each event now shows Field, Timed, and Special Research tasks grouped by exact mission, with every possible encounter, its 100% CP (Lv. 15), and automatic cross-matching with your lists.',
        jaBody:
          'フィールドリサーチ・タイムチャレンジ・スペシャルリサーチのタスクごとに、出現ポケモン・100% CP（Lv.15）・マイリストとの自動照合結果を確認できます。',
        icon: 'events',
      },
      {
        id: 'events-ticket-cross',
        sinceVersion: '3.1.0',
        title: 'Cruce automático y modo Gratis vs. Entrada',
        enTitle: 'Auto-matching & Free vs. Ticket mode',
        jaTitle: '自動照合＆無料／有料チケット切替',
        body: 'Activa «Tengo entrada» y despliega o pliega los bonus del evento cuando quieras para ver spawns exclusivos y probabilidad shiny sin ocupar espacio.',
        enBody:
          'Toggle "I have a ticket" and expand or collapse event bonuses anytime to view exclusive spawns and shiny odds without clutter.',
        jaBody:
          '「チケット購入済み」を切り替えたり、イベントボーナス欄を開閉することで、チケット限定の出現ポケモンや色違い確率アップをすっきり確認できます。',
        icon: 'events',
        demoKind: 'events-ticket-demo',
      },
      {
        id: 'events-priority-vs-interested',
        sinceVersion: '3.5.2',
        title: 'Interesa automático y Prioridad personal',
        enTitle: 'Auto Interested & personal Priority',
        jaTitle: '自動「気になる」＆手動「優先」設定',
        body: 'Los Pokémon que te faltan en 100% o Shiny se marcan solos como «Interesa». Reserva «Prioridad» para los que tú quieras priorizar en raids o búsqueda, y cambia libremente cualquier tarjeta entre Prioridad, Interesa o Paso.',
        enBody:
          'Pokémon you still need as 100% or Shiny are automatically marked "Interested". Save "Priority" for the ones you want to focus on in raids or hunting, and freely switch any card between Priority, Interested, or Skip.',
        jaBody:
          '100%や色違いが未所持のポケモンは自動で「気になる」になります。特に狙いたい対象に「優先」を付け、各カードを「優先／気になる／スキップ」で自由に切り替えられます。',
        icon: 'events',
      },
      {
        id: 'events-unown-history',
        sinceVersion: '3.1.3',
        title: 'Actualización oficial automática, Unown e Historial',
        enTitle: 'Auto official updates, Unown & History',
        jaTitle: '公式データの自動更新・アンノーン・履歴',
        body: 'Los eventos y bonus de temporada se descargan automáticamente en cuanto se publican novedades oficiales, sin reinstalar la app. Incluye Unown por letra e historial de eventos jugados.',
        enBody:
          'Events and season bonuses download automatically as soon as official news drops, without reinstalling the app. Includes Unown by letter and played event history.',
        jaBody:
          '公式発表に合わせてイベントやシーズンボーナスが自動取得されるため、アプリ再インストールは不要です。アンノーン文字別照合やプレイ履歴の保存にも対応しています。',
        icon: 'events',
      },
    ],
  },
  {
    sectionId: 'competition',
    menuGroup: 'eventos',
    title: 'Competición 8 horas',
    enTitle: '8-Hour Competition',
    jaTitle: '8時間対戦',
    version: '3.5.3',
    steps: [
      {
        id: 'comp-guests',
        sinceVersion: '3.5.3',
        title: 'Marcador con amigos e invitados locales',
        enTitle: 'Live scoreboard with friends & local guests',
        jaTitle: 'フレンド＆ローカルゲストとのライブスコア対戦',
        body: 'Inicia una competición de 8 horas directamente con tus amigos y añade participantes invitados en local aunque no tengan la app instalada.',
        enBody:
          'Start an 8-hour competition directly with your friends and add local guest players even if they do not have the app installed.',
        jaBody:
          'フレンドと8時間のスコア対戦をすぐ開始でき、アプリを入れていない仲間もローカルゲストとして追加して一緒に競えます。',
        icon: 'competition',
      },
    ],
  },
  {
    sectionId: 'box_value',
    menuGroup: 'utilidades',
    title: 'Calculadora de Cajas',
    enTitle: 'Shop Box Calculator',
    jaTitle: 'ショップボックス計算機',
    version: '3.1.1',
    steps: [
      {
        id: 'box-value-usage',
        sinceVersion: '3.1.1',
        title: 'Comprueba si una caja merece la pena',
        enTitle: 'Check if a box is worth buying',
        jaTitle: 'ボックスが本当にお得か即チェック',
        body: 'Introduce el precio en Pokémonedas y los objetos incluidos (pases, incubadoras, partículas) para calcular el ahorro real respecto a la tienda.',
        enBody:
          'Enter the PokéCoin price and included items (raid passes, incubators, Max Particles) to calculate real savings versus standard shop prices.',
        jaBody:
          'ポケコイン価格と内容物（レイドパス・ふかそうち・マックス粒子など）を入力すると、通常価格と比べてどれだけお得かを即計算できます。',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'profile',
    menuGroup: 'utilidades',
    title: 'Perfil de Entrenador y QR',
    enTitle: 'Trainer Profile & QR',
    jaTitle: 'トレーナープロフィール＆QR',
    version: '3.5.3',
    steps: [
      {
        id: 'profile-guide',
        sinceVersion: '3.1.2',
        title: 'Tu motivo Vivillon, código y QR',
        enTitle: 'Your Vivillon pattern, code, and QR',
        jaTitle: 'ビビヨン模様・フレンドコード・QR管理',
        body: 'Guarda tu código de Pokémon GO con QR escaneable, elige tu motivo de Vivillon y decide si quieres ser visible en el Buscador de Amigos (sin ubicación ni país).',
        enBody:
          'Save your Pokémon GO code with a scannable QR, choose your Vivillon pattern, and decide whether to appear in the Vivillon Friend Finder (no location or country).',
        jaBody:
          '読み取り可能なQR付きでポケモンGOフレンドコードを保存し、ビビヨンの模様やビビヨンフレンド検索への掲載可否（位置情報・国名は非公開）を設定できます。',
        icon: 'profile',
      },
      {
        id: 'profile-private-geo',
        sinceVersion: '3.5.2',
        title: 'Mi zona exacta privada para regionales',
        enTitle: 'Private exact area for regionals',
        jaTitle: '地域限定用の非公開エリア設定',
        body: 'Escribe tu ciudad o zona actual (ej. Madrid, París, Tokio...) para ver en Pokédex → Regionales exactamente qué Pokémon y formas salen ahí. Es 100 % privada y nadie más puede verla.',
        enBody:
          'Enter your current city or area (e.g. Madrid, Paris, Tokyo...) to see in Pokédex → Regionals exactly which Pokémon and forms spawn there. It is 100% private and nobody else can see it.',
        jaBody:
          '現在の都市・地域（例：東京、大阪、パリなど）を入力すると、「ポケモン図鑑 → 地域限定」でその場所に出現するポケモンとフォルムを確認できます。完全に非公開で他者には見えません。',
        icon: 'profile',
      },
      {
        id: 'profile-avatars-and-app-code',
        sinceVersion: '3.5.3',
        title: 'Avatares offline y tu Código de Amigo de la app',
        enTitle: 'Offline avatars & your app Friend Code',
        jaTitle: 'オフラインアバター＆アプリフレンドコード',
        body: 'Tu icono por defecto usa el Unown de tu inicial (o icono genérico si empieza por número/símbolo) y puedes elegir entre 57 sprites de entrenadores sin gastar datos. Tu Código de Amigo de TradeSync PG (8 dígitos) ahora vive aquí en Mi Perfil.',
        enBody:
          'Your default icon uses the Unown matching your initial (or a generic icon if it starts with a number/symbol), and you can pick from 57 trainer sprites offline. Your 8-digit TradeSync PG Friend Code now lives here in My Profile.',
        jaBody:
          '初期アイコンは名前の頭文字のアンノーン（数字・記号の場合は汎用アイコン）で、通信不要のトレーナーアバター57種から選べます。8桁のTradeSync PGフレンドコードもこのプロフィールで確認できます。',
        icon: 'profile',
      },
    ],
  },
  {
    sectionId: 'rooms',
    menuGroup: 'utilidades',
    title: 'Sección de Amigos y Solicitudes',
    enTitle: 'Friends & Requests',
    jaTitle: 'フレンド＆申請管理',
    version: '3.5.3',
    steps: [
      {
        id: 'rooms-guide',
        sinceVersion: '3.5.3',
        title: 'Amigos con solicitudes, favoritos y avisos agrupados',
        enTitle: 'Friends with requests, favorites & grouped alerts',
        jaTitle: 'フレンド申請・お気に入り・まとめ通知',
        body: 'Añade entrenadores por su Código de Amigo de la app o @usuario (aceptando su solicitud), destaca con ★ a tus favoritos para Inicio y recibe avisos exactos sin spam cuando actualicen sus listas.',
        enBody:
          'Add trainers by their app Friend Code or @username (once they accept), star (★) your favorites for Home, and get clean grouped notifications without spam when they update their lists.',
        jaBody:
          'アプリのフレンドコードや @ユーザー名 でフレンド申請でき、★お気に入りはホームに優先表示されます。リスト更新通知も自動でまとまるため通知過多になりません。',
        icon: 'home',
      },
    ],
  },
  {
    sectionId: 'settings',
    menuGroup: 'utilidades',
    title: 'Cuenta privada, Idioma y Temas',
    enTitle: 'Private Account, Language & Themes',
    jaTitle: 'アカウント保護・言語・テーマ',
    version: '3.5.3',
    steps: [
      {
        id: 'settings-theme-updater',
        sinceVersion: '3.1.5',
        title: 'Cuenta con contraseña, Temas Lujo/Honor y Diagnóstico',
        enTitle: 'Password account, Luxury/Premier themes & Diagnostics',
        jaTitle: 'パスワード保護・テーマ切替・診断設定',
        body: 'Vincula tu perfil con contraseña para guardar una copia privada en la nube, cambia tu contraseña cuando quieras, alterna entre los temas «Lujo» y «Honor» y gestiona actualizaciones o envíos de diagnóstico.',
        enBody:
          'Link your profile with a password to keep a private cloud backup, change your password anytime, switch between "Luxury" and "Premier" themes, and manage updates or diagnostic telemetry.',
        jaBody:
          'パスワードを設定してクラウドに暗号化バックアップを保存でき、パスワード変更や「ゴージャス／プレミア」テーマの切替、アップデート確認や診断ログ管理も行えます。',
        icon: 'profile',
      },
      {
        id: 'settings-en-language',
        sinceVersion: '3.5.3',
        title: 'Español / Inglés con adaptación automática de códigos',
        enTitle: 'Spanish / English with automatic search code translation',
        jaTitle: '日本語／英語／スペイン語＆検索コード自動変換',
        body: 'Puedes cambiar la app entre Español e Inglés desde Ajustes. Al copiar la lista de un amigo que juegue en otro idioma, los filtros y Vivillon se traducen automáticamente al idioma de tu juego manteniendo siempre tus etiquetas excluidas.',
        enBody:
          'You can switch the app between Spanish and English in Settings. When copying a friend\'s list who plays in another language, search filters and Vivillon tags automatically adapt to your game language while keeping your own excluded tags.',
        jaBody:
          '設定からアプリの表示言語を切り替えられます。別言語でプレイしているフレンドのリストをコピーしても、検索フィルターとビビヨンタグが自分のゲーム言語に自動変換され、自分の除外タグもそのまま維持されます。',
        icon: 'profile',
      },
    ],
  },
];

export const TUTORIAL_BY_SECTION = new Map<string, SectionTutorialDef>(
  SECTION_TUTORIALS.map((t) => [t.sectionId, t])
);

export function getLocalizedTutorialGroups(lang?: AppLanguage): TutorialMenuGroupDef[] {
  const effective = lang ?? getAppLanguage();
  if (effective === 'ja') {
    return TUTORIAL_MENU_GROUPS.map((g) => ({
      ...g,
      title: g.jaTitle ?? g.enTitle ?? g.title,
      subtitle: g.jaSubtitle ?? g.enSubtitle ?? g.subtitle,
    }));
  }
  if (effective === 'en') {
    return TUTORIAL_MENU_GROUPS.map((g) => ({
      ...g,
      title: g.enTitle ?? g.title,
      subtitle: g.enSubtitle ?? g.subtitle,
    }));
  }
  return [...TUTORIAL_MENU_GROUPS];
}

export function getLocalizedTutorialStep(
  step: TutorialStepDef,
  lang?: AppLanguage
): TutorialStepDef {
  const effective = lang ?? getAppLanguage();
  if (effective === 'ja') {
    return {
      ...step,
      title: step.jaTitle ?? step.enTitle ?? step.title,
      body: step.jaBody ?? step.enBody ?? step.body,
    };
  }
  if (effective === 'en') {
    return {
      ...step,
      title: step.enTitle ?? step.title,
      body: step.enBody ?? step.body,
    };
  }
  return step;
}

export function getLocalizedSectionTutorial(
  def: SectionTutorialDef,
  lang?: AppLanguage
): SectionTutorialDef {
  const effective = lang ?? getAppLanguage();
  if (effective === 'ja') {
    return {
      ...def,
      title: def.jaTitle ?? def.enTitle ?? def.title,
      steps: def.steps.map((s) => getLocalizedTutorialStep(s, 'ja')),
    };
  }
  if (effective === 'en') {
    return {
      ...def,
      title: def.enTitle ?? def.title,
      steps: def.steps.map((s) => getLocalizedTutorialStep(s, 'en')),
    };
  }
  return def;
}
