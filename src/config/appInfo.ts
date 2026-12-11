import { ES_STRINGS } from '../i18n/es';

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
  versionName: '3.1.2',
  versionCode: 28,
  releaseDate: '2026-12-11',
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
  legalNotice: ES_STRINGS.legal.notice,
  privacyPolicy: [
    'Procesamiento 100% local de captura y OCR: cuando activas el escáner flotante, las capturas de pantalla se analizan únicamente en la memoria de tu móvil (ML Kit offline) y se destruyen inmediatamente tras leer los valores. Nunca se suben ni almacenan imágenes en ningún servidor.',
    'Sincronización cifrada de extremo a extremo: los datos que compartes en una sala o con tus amigos directos se cifran con AES-GCM antes de enviarse por los relays.',
    ES_STRINGS.legal.telemetryPrivacy,
    'Buscador de Amigos por Vivillon sin ubicación: si activas aparecer en el buscador, solo se publica tu nick, motivo de Vivillon, código de amigo y resumen de intercambios. Nunca se solicita ni publica ubicación ni país.',
    'Sin rastreadores ni publicidad: la app no incluye SDKs de analítica comercial ni venta de datos. Puedes exportar o borrar todos tus datos locales en cualquier momento desde Ajustes.',
  ],
};
