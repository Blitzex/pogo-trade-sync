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
  latestReleaseUrl: string;
  directApkDownloadUrl: string;
  iosPwaUrl: string;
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
  versionName: '3.5.5',
  versionCode: 40,
  releaseDate: '2026-12-23',
  repoSlug: 'Blitzex/pogo-trade-sync',
  releasesUrl: 'https://github.com/Blitzex/pogo-trade-sync/releases',
  latestReleaseUrl: 'https://github.com/Blitzex/pogo-trade-sync/releases/latest',
  directApkDownloadUrl:
    'https://github.com/Blitzex/pogo-trade-sync/releases/latest/download/PoGO-Trade-Sync.apk',
  iosPwaUrl: 'https://blitzex.github.io/pogo-trade-sync/',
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
    'Cuenta privada y bóveda cifrada: tu perfil y copia en la nube se vinculan a tu usuario y contraseña y se cifran de extremo a extremo con AES-256-GCM en tu dispositivo antes de guardarse en el servidor privado de TradeSync PG.',
    ES_STRINGS.legal.telemetryPrivacy,
    'Buscador de Amigos por Vivillon sin ubicación: si activas aparecer en el buscador, solo se publica tu nick, motivo de Vivillon, código de amigo y resumen de intercambios. Nunca se solicita ni publica ubicación ni país.',
    'Sin rastreadores ni publicidad: la app no incluye SDKs de analítica comercial ni venta de datos. Puedes exportar o borrar todos tus datos locales en cualquier momento desde Ajustes.',
  ],
};
