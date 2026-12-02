export interface SocialLink {
  id: string;
  label: string;
  handle: string;
  url: string;
}

export interface AppInfoConfig {
  appName: string;
  shortName: string;
  versionName: string;
  versionCode: number;
  releaseDate: string;
  repoSlug: string;
  releasesUrl: string;
  /** Controlled by Developer Mode Feature Flags — stays hidden by default in v3.0 */
  showDeveloperCredits: boolean;
  developer: {
    name: string;
    role: string;
    socials: SocialLink[];
  };
  legalNotice: string;
  privacyPolicy: string[];
}

export const APP_INFO: AppInfoConfig = {
  appName: 'TradeSync PG',
  shortName: 'TradeSync PG',
  versionName: '3.0.1',
  versionCode: 19,
  releaseDate: '2026-12-02',
  repoSlug: 'Blitzex/pogo-trade-sync',
  releasesUrl: 'https://github.com/Blitzex/pogo-trade-sync/releases',
  showDeveloperCredits: false,
  developer: {
    name: 'Blitzex',
    role: 'Creador y desarrollador principal',
    socials: [
      {
        id: 'github',
        label: 'GitHub',
        handle: '@Blitzex',
        url: 'https://github.com/Blitzex',
      },
      {
        id: 'x',
        label: 'X / Twitter',
        handle: '@Blitzex',
        url: 'https://x.com',
      },
    ],
  },
  legalNotice:
    'TradeSync PG es una herramienta comunitaria independiente creada por aficionados. No está afiliada, respaldada ni patrocinada por Niantic, Inc., Nintendo, Creatures Inc. ni GAME FREAK Inc. Pokémon y los nombres de las criaturas son marcas registradas de sus respectivos propietarios.',
  privacyPolicy: [
    'Procesamiento 100% local de captura y OCR: cuando activas el escáner flotante, las capturas de pantalla se analizan únicamente en la memoria de tu móvil (ML Kit offline) y se destruyen inmediatamente tras leer los valores. Nunca se suben ni almacenan imágenes en ningún servidor.',
    'Sincronización cifrada de extremo a extremo: los datos que compartes en una sala (listas de intercambio, marcadores de competición y ficha de perfil) se cifran con AES-GCM usando la clave derivada del código de sala antes de enviarse por los relays.',
    'Sin rastreadores ni publicidad: la app no incluye SDKs de analítica comercial ni venta de datos. Puedes exportar o borrar todos tus datos locales en cualquier momento desde Ajustes.',
    'Reportes de errores opcionales: solo cuando envías manualmente un reporte de fallo se transmite tu descripción junto a la versión de la app y registros técnicos cifrados hacia la bandeja de soporte.',
  ],
};
