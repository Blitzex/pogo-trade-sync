import { useMemo, useSyncExternalStore } from 'react';
import type { AppLanguage } from '../types/appTypes';
import {
  getAppLanguage,
  getStrings,
  getUiCopy,
  subscribeAppLanguage,
  tr,
  type TranslationDictionary,
} from './es';
import type { CoreUiCopy } from './en';
import { translateEnToJa } from './jaCatalog';

/**
 * React hook subscribed to the active app language ('es' | 'en' | 'ja').
 * Triggers an immediate re-render across all mounted components whenever language changes.
 */
export function useAppLanguage(): AppLanguage {
  return useSyncExternalStore(subscribeAppLanguage, getAppLanguage, () => 'es');
}

export function getDateLocale(lang: AppLanguage): string {
  if (lang === 'ja') return 'ja-JP';
  return lang === 'en' ? 'en-US' : 'es-ES';
}

export interface I18nHookValue {
  lang: AppLanguage;
  isEn: boolean;
  isJa: boolean;
  t: (es: string, en: string, ja?: string) => string;
  strings: TranslationDictionary;
  ui: CoreUiCopy;
}

export function useI18n(): I18nHookValue {
  const lang = useAppLanguage();
  return useMemo(() => {
    const isEn = lang === 'en';
    const isJa = lang === 'ja';
    return {
      lang,
      isEn,
      isJa,
      t: (es: string, en: string, ja?: string) =>
        isJa ? (ja ?? translateEnToJa(en)) : isEn ? en : es,
      strings: getStrings(lang),
      ui: getUiCopy(lang),
    };
  }, [lang]);
}

export { tr };
