import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.pogotradesync.app',
  appName: 'TradeSync PG',
  webDir: 'dist',
  server: {
    androidScheme: 'https',
    cleartext: false,
  },
  android: {
    allowMixedContent: false,
    backgroundColor: '#15171e',
  },
  ios: {
    contentInset: 'automatic',
    backgroundColor: '#15171e',
    preferredContentMode: 'mobile',
    scheme: 'TradeSync PG',
  },
};

export default config;
