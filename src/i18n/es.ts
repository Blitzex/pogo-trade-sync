// Central Spanish UI dictionary (i18n-ready for v4.0 multi-language expansion).
// All new v3.1.0+ user-facing copy lives here so future locales can swap dictionaries cleanly.

export const ES_STRINGS = {
  app: {
    name: 'TradeSync PG',
    shareTitle: 'TradeSync PG para Pokémon GO',
    shareText:
      'Organiza tus listas de 100%, Shinies y Shundos, escanea IVs y Exhibiciones XXL al instante y busca amigos de Vivillon con TradeSync PG.',
    shareButton: 'Compartir TradeSync PG',
    shareSuccess: 'Menú de compartir abierto.',
    shareFallbackCopied: 'Enlace de TradeSync PG copiado al portapapeles.',
  },
  legal: {
    notice:
      'TradeSync PG es una herramienta comunitaria independiente creada por aficionados. No está afiliada, respaldada ni patrocinada por Scopely, Inc., Nintendo, Creatures Inc., GAME FREAK Inc. ni The Pokémon Company. Pokémon y los nombres de las criaturas son marcas registradas de sus respectivos propietarios.',
    telemetryPrivacy:
      'Telemetría diagnóstica opcional (solo texto): el escáner puede guardar un registro técnico local (JSONL, máx. 500 entradas / 1 MB) con especie, medidas, resultado y errores OCR —sin capturas de pantalla ni datos personales— para mejorar la precisión. Puedes desactivarla en cualquier momento desde Ajustes.',
  },
  bonuses: {
    sectionTitle: 'Bonus activos hoy',
    dailyDiscovery: 'Descubrimiento Diario',
    seasonTitle: 'Temporada vigente',
    specialTradesCap: (count: number) => `${count} intercambios especiales hoy`,
    showcaseTuesdays: 'Martes de Exhibiciones (Top 5)',
    friendshipFriday: 'Viernes de Amistad',
  },
  navigation: {
    directFriends: 'Mis Amigos',
    roomsAndGroups: 'Grupos / Eventos',
    renameRoom: 'Renombrar grupo',
    renameRoomPlaceholder: 'Nombre del grupo...',
    saveRoomName: 'Guardar',
    shundosTab: 'Shundos (100% ★)',
    pinnedTitle: 'Accesos en barra inferior',
    pinHint: 'Fija hasta 4 iconos (2 a cada lado de Inicio)',
    pinAction: 'Fijar en barra inferior',
    unpinAction: 'Quitar de barra inferior',
    maxPinnedReached: 'Máximo 4 iconos fijados (2 a cada lado). Quita uno para fijar otro.',
  },
  shundos: {
    title: 'Vitrina de Shundos (100% ★)',
    subtitle: 'Colección visual por generaciones y formas, independiente de tus códigos.',
    empty: 'Todavía no has marcado ningún Shundo. Toca cualquier Pokémon para añadirlo a tu vitrina.',
    countLabel: (count: number) => `${count} shundo${count === 1 ? '' : 's'}`,
    searchPlaceholder: 'Buscar Pokémon, nº o forma...',
    onlyOwned: 'Solo mis Shundos',
    showAll: 'Ver todos',
  },
  nundos: {
    title: 'Colección 0% (Nundos)',
    subtitle: 'Colección visual opcional de Pokémon 0/0/0 con formas y generaciones.',
    empty: 'Todavía no has marcado ningún 0%. Toca cualquier Pokémon para añadirlo.',
    countLabel: (count: number) => `${count} nundo${count === 1 ? '' : 's'}`,
    searchPlaceholder: 'Buscar Pokémon 0%, nº o forma...',
  },
  theme: {
    sectionTitle: 'Tema visual',
    darkLabel: 'Lujo',
    lightLabel: 'Honor',
    subtitle: 'Respetando siempre los colores de juego de cada generación en la Pokédex.',
  },
  pokedex: {
    addFormPill: '+ Forma',
    moreTags: (count: number) => `+${count} más`,
    collapseTags: 'Ver menos',
    formsSyncBadge: 'Sincronizado con Formas',
    bagCleanerNeutralHint:
      'Añade tus propias etiquetas protegidas (ej. favoritos, regionales o etiquetas personalizadas) para excluirlas al limpiar tu bolsa.',
  },
  showcase: {
    top5Title: 'Tu Top 5 XXL',
    entersTop5: (rank: number) => `¡Entra en tu Top 5! (#${rank})`,
    transferable: 'Transferible (inferior a tu 5.º)',
    firstRecord: '¡Primer registro guardado! (#1)',
    approxRangeWarning: 'Rango amplio aproximado — comprueba en la Poképarada.',
    formQuickSelect: 'Forma / Talla',
    autoDetectedForm: (label: string) => `Forma detectada: ${label}`,
    oneTapHint: 'Escaneo en 1 toque: lee tamaño y abre valoración',
  },
  catchBeta: {
    raidResearchMode: 'Modo Incursión / Misión (suelo 10/10/10)',
    level15: 'Nv. 15 (Misión)',
    level20: 'Nv. 20 (Incursión)',
    level25: 'Nv. 25 (Clima)',
    weatherBoostDetected: 'Clima potenciado detectado (Nv. 25)',
    hundoAlert: '¡100% IV GARANTIZADO! — Candidato a Master Ball',
    possibleHundoAlert: '¡Posible 100% IV! Comprueba antes de lanzar',
  },
  trades: {
    newOfferCta: 'Ofrecer Pokémon',
    newWantedCta: 'Añadir búsqueda',
    copyGoSearch: 'Copiar búsqueda en GO',
    copiedGoSearch: (name: string) => `Búsqueda de ${name} copiada para pegar en Pokémon GO.`,
    sessionTitle: 'Sesión de intercambios de hoy',
    specialTradesDone: 'Especiales hoy',
    dailyLimitDone: 'Límite diario completado',
    luckySessionCount: 'Con Suerte hoy',
    resetSession: 'Reiniciar hoy',
  },
  vivillonFinder: {
    title: 'Buscador de Amigos por Vivillon',
    subtitle: 'Encuentra entrenadores por motivo de Vivillon sin compartir ubicación ni país.',
    filterAllPatterns: 'Todos los motivos',
    copyFriendCode: 'Copiar código',
    addToFriends: 'Añadir a Amigos',
    alreadyFriend: 'En tus Amigos',
    hideUser: 'Ocultar usuario',
    inactiveBadge: 'Usuario inactivo (>15 días)',
    compatOffers: (n: number) => `Ofrece ${n} que te faltan`,
    compatWants: (n: number) => `Busca ${n} que ofreces`,
    noCompat: 'Sin cruces directos todavía',
    emptyList: 'No hay entrenadores visibles con ese motivo ahora mismo.',
    optInLabel: 'Aparecer en el Buscador de Amigos por Vivillon',
    optInHint:
      'Solo se muestra tu nick, motivo de Vivillon, código de amigo y resumen de intercambios. Nunca se comparte ubicación ni país.',
    publishNow: 'Actualizar mi ficha',
    hiddenCount: (n: number) => `${n} usuario${n === 1 ? '' : 's'} oculto${n === 1 ? '' : 's'}`,
    restoreHidden: 'Restaurar ocultos',
  },
  events: {
    officialWaitBadge: 'Esperando información oficial',
    officialWaitHint:
      'Se actualizará automáticamente desde el catálogo en cuanto se publiquen los detalles oficiales.',
    bonusBlockTitle: 'Bonus del evento',
    freeBonuses: 'Gratis (todos)',
    ticketBonuses: 'Con entrada',
    haveTicketToggle: 'Tengo entrada',
    crossmatchToggle: 'Cruzar con mis listas',
    shinyRateGeneral: 'Prob. Shiny general',
    shinyBoosted: 'Ratio shiny potenciado',
    tagTicket: 'Con entrada',
    tagFree: 'Gratis',
    tagExclusive: 'Exclusivo',
    tagShundoTarget: 'Objetivo Shundo',
    missionLabel: 'Misión',
    missionAlsoRewards: 'También puede dar',
    missionItemOnly: 'Recompensa de objeto',
    missionsCount: (n: number) => `${n} ${n === 1 ? 'misión' : 'misiones'}`,
  },
  competition: {
    quickRoomTitle: 'Crear o unirse en 1 toque',
    guestSectionTitle: 'Participantes invitados (sin la app)',
    addGuestPlaceholder: 'Nombre del invitado...',
    addGuestButton: 'Añadir invitado',
    guestBadge: 'Invitado local',
  },
  tutorials: {
    sectionTitle: 'Tutoriales interactivos',
    settingsSubtitle: 'Guías breves por sección actualizadas a la interfaz vigente.',
    confirmCloseTitle: '¿Ya controlas esta sección?',
    confirmCloseBody: 'Siempre puedes volver a consultar este tutorial en Ajustes → Tutoriales.',
    confirmCloseYes: 'Sí, cerrar',
    confirmCloseContinue: 'Seguir viendo',
    deltaBadge: 'Novedad en esta sección',
    nextStep: 'Siguiente',
    prevStep: 'Anterior',
    finish: 'Entendido',
    resetAll: 'Reiniciar avisos de tutorial',
    resetDone: 'Avisos de tutorial reiniciados. Se mostrarán al entrar en cada sección.',
    openProfileTip: 'Consejo: configura tu motivo de Vivillon, código de amigo y visibilidad en tu Perfil.',
  },
  telemetry: {
    settingsTitle: 'Telemetría diagnóstica del escáner',
    settingsSubtitle:
      'Guarda datos técnicos de texto (especie, medidas, IVs y fallos OCR) para detectar desviaciones. Cero imágenes y cero datos personales.',
    enabledLabel: 'Enviar telemetría técnica anónima',
    queueCount: (n: number) => `${n} registro${n === 1 ? '' : 's'} en cola local`,
    clearQueue: 'Vaciar cola local',
  },
  bgUpdater: {
    title: 'Avisos automáticos en segundo plano',
    notifOk: 'Notificaciones activas',
    notifBlocked: 'Notificaciones bloqueadas',
    channelMuted: 'Canal silenciado',
    batteryOk: 'Batería sin restricciones',
    batteryRestricted: 'Ahorro de batería activo (puede bloquear avisos)',
    hyperOsHint:
      'En Xiaomi/HyperOS, abre Ajustes de la app → Ahorro de batería → «Sin restricciones» y activa «Inicio automático» para recibir avisos sin abrir la app.',
    openBatteryBtn: 'Ajustes de batería / app',
    testNowBtn: 'Probar chequeo',
    testingBtn: 'Comprobando...',
    lastCheckNever: 'Aún no se ha ejecutado en segundo plano (cada 15–20 min).',
    lastCheckPrefix: 'Último chequeo',
  },
} as const;

import type { AppLanguage } from '../types/appTypes';
import { CORE_UI_COPY, EN_STRINGS, type CoreUiCopy } from './en';
import { JA_STRINGS, JA_UI_COPY } from './ja';
import { translateEnToJa } from './jaCatalog';

export type TranslationDictionary = typeof ES_STRINGS | typeof EN_STRINGS | typeof JA_STRINGS;

/**
 * Detects the device/browser default language on first launch:
 * - Japanese (`ja*`) -> 'ja'
 * - Spanish (`es*`) -> 'es'
 * - Non-browser test environments -> 'es' (deterministic test default)
 * - All other locales -> 'en'
 */
export function detectDeviceLanguage(): AppLanguage {
  try {
    if (typeof process !== 'undefined' && process.env?.VITEST) return 'es';
    if (typeof navigator === 'undefined') return 'es';
    const langs = Array.isArray(navigator.languages) && navigator.languages.length > 0
      ? navigator.languages
      : [navigator.language];
    for (const raw of langs) {
      const code = String(raw || '').trim().toLowerCase();
      if (!code) continue;
      if (code.startsWith('ja')) return 'ja';
      if (code.startsWith('es')) return 'es';
      return 'en';
    }
  } catch {
    // ignore environment errors
  }
  return 'es';
}

let currentAppLanguage: AppLanguage = detectDeviceLanguage();
const appLanguageListeners = new Set<() => void>();

export function setAppLanguage(lang: AppLanguage): void {
  const next: AppLanguage = lang === 'ja' ? 'ja' : lang === 'en' ? 'en' : 'es';
  if (typeof document !== 'undefined') {
    document.documentElement.lang = next;
  }
  if (currentAppLanguage === next) return;
  currentAppLanguage = next;
  for (const listener of appLanguageListeners) {
    try {
      listener();
    } catch {
      // ignore subscriber errors
    }
  }
}

export function subscribeAppLanguage(listener: () => void): () => void {
  appLanguageListeners.add(listener);
  return () => {
    appLanguageListeners.delete(listener);
  };
}

export function getAppLanguage(): AppLanguage {
  return currentAppLanguage;
}

export function isEnglish(lang?: AppLanguage): boolean {
  return (lang ?? currentAppLanguage) === 'en';
}

export function isJapanese(lang?: AppLanguage): boolean {
  return (lang ?? currentAppLanguage) === 'ja';
}

export function tr(es: string, en: string, lang?: AppLanguage): string {
  const effective = lang ?? currentAppLanguage;
  if (effective === 'ja') return translateEnToJa(en);
  return effective === 'en' ? en : es;
}

export function getStrings(lang?: AppLanguage): TranslationDictionary {
  const effective = lang ?? currentAppLanguage;
  if (effective === 'ja') return JA_STRINGS;
  return effective === 'en' ? EN_STRINGS : ES_STRINGS;
}

export function getUiCopy(lang?: AppLanguage): CoreUiCopy {
  const effective = lang ?? currentAppLanguage;
  if (effective === 'ja') return JA_UI_COPY;
  return CORE_UI_COPY[effective] ?? CORE_UI_COPY.es;
}
