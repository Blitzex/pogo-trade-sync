import { ES_STRINGS } from '../i18n/es';
import { EN_STRINGS } from '../i18n/en';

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
  privacyPolicyUrl: string;
  deleteAccountUrl: string;
  /** Controlled by Developer Mode Feature Flags — stays hidden by default in v3.0 */
  showDeveloperCredits: boolean;
  developer: {
    name: string;
    role: string;
    enRole?: string;
    socials: SocialLink[];
  };
  legalNotice: string;
  privacyPolicy: string[];
  privacyPolicyEn: string[];
}

export const APP_INFO: AppInfoConfig = {
  appName: 'TradeSync PG',
  shortName: 'TradeSync PG',
  versionName: '3.7.3',
  versionCode: 53,
  releaseDate: '2026-12-29',
  repoSlug: 'Blitzex/pogo-trade-sync',
  releasesUrl: 'https://github.com/Blitzex/pogo-trade-sync/releases',
  latestReleaseUrl: 'https://github.com/Blitzex/pogo-trade-sync/releases/latest',
  directApkDownloadUrl:
    'https://github.com/Blitzex/pogo-trade-sync/releases/latest/download/PoGO-Trade-Sync.apk',
  iosPwaUrl: 'https://blitzex.github.io/pogo-trade-sync/',
  privacyPolicyUrl: 'https://blitzex.github.io/pogo-trade-sync/privacy.html',
  deleteAccountUrl: 'https://blitzex.github.io/pogo-trade-sync/delete-account.html',
  showDeveloperCredits: false,
  developer: {
    name: 'Blitzex',
    role: 'Creador y desarrollador principal',
    enRole: 'Creator & lead developer',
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
  privacyPolicyEn: [
    '100% local screen & OCR processing: when you enable the floating scanner, screenshots are analyzed strictly in device memory (offline ML Kit) and discarded immediately after reading values. Images are never uploaded or stored on any server.',
    'Private account & encrypted cloud vault: your profile and cloud backup are linked to your username and password and end-to-end encrypted with AES-256-GCM on your device before being saved on TradeSync PG’s private server.',
    EN_STRINGS.legal.telemetryPrivacy,
    'Location-free Vivillon Friend Finder: if you opt in, only your username, Vivillon pattern, friend code, and trade summary are shown. Your location or country is never requested or shared.',
    'Zero trackers & zero ads: the app contains no ad SDKs, commercial analytics, or data brokers. You can export or delete all local data anytime in Settings.',
  ],
};
