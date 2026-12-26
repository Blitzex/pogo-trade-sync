import type { AppLanguage } from '../types/appTypes';

/**
 * Full English UI dictionary mirroring `ES_STRINGS`, plus shared navigation/home copy for `es` & `en`.
 * Additional locales (FR, DE, IT, PT, JA, etc.) remain scheduled for v4.0.0.
 */
export const EN_STRINGS = {
  app: {
    name: 'TradeSync PG',
    shareTitle: 'TradeSync PG for Pokémon GO',
    shareText:
      'Organize your 100%, Shiny, and Shundo lists, scan IVs and XXL Showcases instantly, and find Vivillon friends with TradeSync PG.',
    shareButton: 'Share TradeSync PG',
    shareSuccess: 'Share menu opened.',
    shareFallbackCopied: 'TradeSync PG link copied to clipboard.',
  },
  legal: {
    notice:
      'TradeSync PG is an independent community-made companion tool. It is not affiliated with, endorsed, or sponsored by Scopely, Inc., Nintendo, Creatures Inc., GAME FREAK Inc., or The Pokémon Company. Pokémon and creature names are trademarks of their respective owners.',
    telemetryPrivacy:
      'Optional diagnostic telemetry (text only): the scanner may keep a local technical log (JSONL, max 500 entries / 1 MB) with species, size, result, and OCR errors — zero screenshots and zero personal data — to improve accuracy. You can disable it anytime in Settings.',
  },
  bonuses: {
    sectionTitle: 'Active bonuses today',
    dailyDiscovery: 'Daily Discovery',
    seasonTitle: 'Current season',
    specialTradesCap: (count: number) => `${count} special trades today`,
    showcaseTuesdays: 'Showcase Tuesdays (Top 5)',
    friendshipFriday: 'Friendship Friday',
  },
  navigation: {
    directFriends: 'My Friends',
    roomsAndGroups: 'Friends',
    renameRoom: 'Rename group',
    renameRoomPlaceholder: 'Group name...',
    saveRoomName: 'Save',
    shundosTab: 'Shundos (100% ★)',
    pinnedTitle: 'Bottom bar shortcuts',
    pinHint: 'Pin up to 4 icons (2 on each side of Home)',
    pinAction: 'Pin to bottom bar',
    unpinAction: 'Unpin from bottom bar',
    maxPinnedReached: 'Maximum 4 pinned icons (2 per side). Unpin one first.',
  },
  shundos: {
    title: 'Shundo Showcase (100% ★)',
    subtitle: 'Visual collection by generation and form, independent of your search codes.',
    empty: 'You have not marked any Shundo yet. Tap any Pokémon to add it to your showcase.',
    countLabel: (count: number) => `${count} shundo${count === 1 ? '' : 's'}`,
    searchPlaceholder: 'Search Pokémon, # or form...',
    onlyOwned: 'Only my Shundos',
    showAll: 'Show all',
  },
  nundos: {
    title: '0% Collection (Nundos)',
    subtitle: 'Optional visual collection of 0/0/0 Pokémon by generation and form.',
    empty: 'You have not marked any 0% yet. Tap any Pokémon to add it.',
    countLabel: (count: number) => `${count} nundo${count === 1 ? '' : 's'}`,
    searchPlaceholder: 'Search 0% Pokémon, # or form...',
  },
  theme: {
    sectionTitle: 'Visual theme',
    darkLabel: 'Luxury',
    lightLabel: 'Premier',
    subtitle: 'Always preserving each generation game colors inside the Pokédex.',
  },
  pokedex: {
    addFormPill: '+ Form',
    moreTags: (count: number) => `+${count} more`,
    collapseTags: 'Show less',
    formsSyncBadge: 'Synced with Forms',
    bagCleanerNeutralHint:
      'Add your own protected tags (e.g. favorites, regionals, or custom tags) to exclude them when cleaning your storage.',
  },
  showcase: {
    top5Title: 'Your Top 5 XXL',
    entersTop5: (rank: number) => `Enters your Top 5! (#${rank})`,
    transferable: 'Transferable (below your 5th)',
    firstRecord: 'First record saved! (#1)',
    approxRangeWarning: 'Approximate wide range — double-check at the PokéStop.',
    formQuickSelect: 'Form / Size',
    autoDetectedForm: (label: string) => `Detected form: ${label}`,
    oneTapHint: '1-tap scan: reads size and opens appraisal',
  },
  catchBeta: {
    raidResearchMode: 'Raid / Research mode (10/10/10 floor)',
    level15: 'Lv. 15 (Research)',
    level20: 'Lv. 20 (Raid)',
    level25: 'Lv. 25 (Weather)',
    weatherBoostDetected: 'Weather boost detected (Lv. 25)',
    hundoAlert: 'GUARANTEED 100% IV! — Master Ball candidate',
    possibleHundoAlert: 'Possible 100% IV! Double-check before throwing',
  },
  trades: {
    newOfferCta: 'Offer Pokémon',
    newWantedCta: 'Add wanted',
    copyGoSearch: 'Copy GO search',
    copiedGoSearch: (name: string) => `Search string for ${name} copied for Pokémon GO.`,
    sessionTitle: "Today's trade session",
    specialTradesDone: 'Special today',
    dailyLimitDone: 'Daily limit reached',
    luckySessionCount: 'Lucky today',
    resetSession: 'Reset today',
  },
  vivillonFinder: {
    title: 'Vivillon Friend Finder',
    subtitle: 'Find trainers by Vivillon pattern without sharing location or country.',
    filterAllPatterns: 'All patterns',
    copyFriendCode: 'Copy code',
    addToFriends: 'Add Friend',
    alreadyFriend: 'In your Friends',
    hideUser: 'Hide user',
    inactiveBadge: 'Inactive user (>15 days)',
    compatOffers: (n: number) => `Offers ${n} you need`,
    compatWants: (n: number) => `Wants ${n} you offer`,
    noCompat: 'No direct matches yet',
    emptyList: 'No visible trainers for this pattern right now.',
    optInLabel: 'Appear in Vivillon Friend Finder',
    optInHint:
      'Only your username, Vivillon pattern, friend code, and trade summary are shown. Location and country are never shared.',
    publishNow: 'Update my card',
    hiddenCount: (n: number) => `${n} hidden user${n === 1 ? '' : 's'}`,
    restoreHidden: 'Restore hidden',
  },
  events: {
    officialWaitBadge: 'Awaiting official info',
    officialWaitHint:
      'Will auto-update from the live catalog as soon as official details are announced.',
    bonusBlockTitle: 'Event bonuses',
    freeBonuses: 'Free (everyone)',
    ticketBonuses: 'Ticketed',
    haveTicketToggle: 'I have a ticket',
    crossmatchToggle: 'Match with my lists',
    shinyRateGeneral: 'General Shiny odds',
    shinyBoosted: 'Boosted shiny odds',
    tagTicket: 'Ticket',
    tagFree: 'Free',
    tagExclusive: 'Exclusive',
    tagShundoTarget: 'Shundo Target',
    missionLabel: 'Task',
    missionAlsoRewards: 'Can also reward',
    missionItemOnly: 'Item reward',
    missionsCount: (n: number) => `${n} task${n === 1 ? '' : 's'}`,
  },
  competition: {
    quickRoomTitle: 'Live with Friends',
    guestSectionTitle: 'Guest players (without the app)',
    addGuestPlaceholder: 'Guest name...',
    addGuestButton: 'Add guest',
    guestBadge: 'Local guest',
  },
  tutorials: {
    sectionTitle: 'Interactive tutorials',
    settingsSubtitle: 'Short section guides updated to the current interface.',
    confirmCloseTitle: 'Got the hang of this section?',
    confirmCloseBody: 'You can always reopen this tutorial in Settings → Tutorials.',
    confirmCloseYes: 'Yes, close',
    confirmCloseContinue: 'Keep viewing',
    deltaBadge: 'New in this section',
    nextStep: 'Next',
    prevStep: 'Previous',
    finish: 'Got it',
    resetAll: 'Reset tutorial tips',
    resetDone: 'Tutorial tips reset. They will appear when opening each section.',
    openProfileTip: 'Tip: set your Vivillon pattern, friend code, and visibility in your Profile.',
  },
  telemetry: {
    settingsTitle: 'Scanner diagnostic telemetry',
    settingsSubtitle:
      'Stores technical text data (species, sizes, IVs, and OCR errors) to improve accuracy. Zero images and zero personal data.',
    enabledLabel: 'Send anonymous technical telemetry',
    queueCount: (n: number) => `${n} record${n === 1 ? '' : 's'} in local queue`,
    clearQueue: 'Clear local queue',
  },
  bgUpdater: {
    title: 'Automatic background update checks',
    notifOk: 'Notifications active',
    notifBlocked: 'Notifications blocked',
    channelMuted: 'Channel muted',
    batteryOk: 'Unrestricted battery',
    batteryRestricted: 'Battery saver active (may delay alerts)',
    hyperOsHint:
      'On Xiaomi/HyperOS, open App Info → Battery saver → "No restrictions" and enable "Autostart" for background alerts.',
    openBatteryBtn: 'Battery / App settings',
    testNowBtn: 'Test check',
    testingBtn: 'Checking...',
    lastCheckNever: 'Has not run in background yet (every 15–20 min).',
    lastCheckPrefix: 'Last check',
  },
} as const;

export interface CoreUiCopy {
  friends: string;
  settings: string;
  myList: string;
  hundos: string;
  shinies: string;
  manage: string;
  allFriends: (n: number) => string;
  summaryTitle: string;
  customize: string;
  done: string;
  mainSections: string;
  pinShortcuts: string;
  quickMenu: string;
  share: string;
  info: string;
  activity: string;
  languageTitle: string;
  languageHint: string;
  viewingReadOnly: (name: string) => string;
  backToMyList: string;
  back: string;
  home: string;
  sections: {
    dexHub: string;
    dexHubSub: (count: number) => string;
    evalHub: string;
    evalHubSub: string;
    xxl: string;
    xxlSub: string;
    tradeMatch: string;
    tradeMatchSub: (offers: number, lucky: number) => string;
    vivillonFinder: string;
    vivillonFinderSub: string;
    eventsHub: string;
    eventsHubSub: (pts: number) => string;
    boxValue: string;
    boxValueSub: string;
  };
}

export const CORE_UI_COPY: Record<AppLanguage, CoreUiCopy> = {
  es: {
    friends: 'Amigos',
    settings: 'Ajustes',
    myList: 'Mi lista',
    hundos: 'Cienes (100%)',
    shinies: 'Shinies',
    manage: 'Gestionar',
    allFriends: (n) => `Todos (${n})`,
    summaryTitle: 'Resumen de colección',
    customize: 'Personalizar',
    done: 'Listo',
    mainSections: 'Secciones principales',
    pinShortcuts: 'Fijar accesos',
    quickMenu: 'Menú rápido',
    share: 'Compartir',
    info: 'Info',
    activity: 'Actividad',
    languageTitle: 'Idioma de la app y códigos GO',
    languageHint: 'Adapta la interfaz y las palabras clave del código de búsqueda de Pokémon GO.',
    viewingReadOnly: (name) => `Viendo lista de ${name} (solo lectura)`,
    backToMyList: 'Volver a mi lista',
    back: 'Volver',
    home: 'Inicio',
    sections: {
      dexHub: 'Pokédex y Código',
      dexHubSub: (count) => `${count} Pokémon · 9 secciones`,
      evalHub: 'Valoración, PvP y XXL',
      evalHubSub: 'Escáner IV, PvP, XXL y Raids',
      xxl: 'Exhibiciones XXL',
      xxlSub: 'Escáner y puntos exactos',
      tradeMatch: 'Intercambios',
      tradeMatchSub: (offers, lucky) => `${offers} ofrezco · ${lucky} suerte`,
      vivillonFinder: 'Amistades y Experiencia',
      vivillonFinderSub: 'OCR XP Huevo Suerte, Vivillon y Descubrir',
      eventsHub: 'Eventos y Competición',
      eventsHubSub: (pts) => `${pts} pts · Planificador`,
      boxValue: 'Cajas Tienda',
      boxValueSub: 'Valor real vs oficial',
    },
  },
  en: {
    friends: 'Friends',
    settings: 'Settings',
    myList: 'My list',
    hundos: 'Hundos (100%)',
    shinies: 'Shinies',
    manage: 'Manage',
    allFriends: (n) => `All (${n})`,
    summaryTitle: 'Collection summary',
    customize: 'Customize',
    done: 'Done',
    mainSections: 'Main sections',
    pinShortcuts: 'Pin shortcuts',
    quickMenu: 'Quick menu',
    share: 'Share',
    info: 'Info',
    activity: 'Activity',
    languageTitle: 'App & GO search language',
    languageHint: 'Switches UI labels and native Pokémon GO search keywords (e.g. !shiny, !legendary).',
    viewingReadOnly: (name) => `Viewing ${name}'s list (read-only)`,
    backToMyList: 'Back to my list',
    back: 'Back',
    home: 'Home',
    sections: {
      dexHub: 'Pokédex & Code',
      dexHubSub: (count) => `${count} Pokémon · 9 sections`,
      evalHub: 'IV, PvP & XXL',
      evalHubSub: 'IV Scanner, PvP, XXL & Raids',
      xxl: 'XXL Showcases',
      xxlSub: 'Scanner & exact score',
      tradeMatch: 'Trades',
      tradeMatchSub: (offers, lucky) => `${offers} offered · ${lucky} lucky`,
      vivillonFinder: 'Friendships & XP',
      vivillonFinderSub: 'Lucky Egg OCR, Vivillon Postcards & Discover',
      eventsHub: 'Events & Competition',
      eventsHubSub: (pts) => `${pts} pts · Planner`,
      boxValue: 'Shop Boxes',
      boxValueSub: 'Real vs official value',
    },
  },
};
