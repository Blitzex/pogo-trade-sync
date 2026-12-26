import { useSyncExternalStore } from 'react';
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

/**
 * React hook subscribed to the active app language ('es' | 'en').
 * Triggers an immediate re-render across all mounted components whenever language changes.
 */
export function useAppLanguage(): AppLanguage {
  return useSyncExternalStore(subscribeAppLanguage, getAppLanguage, () => 'es');
}

export interface I18nHookValue {
  lang: AppLanguage;
  isEn: boolean;
  t: (es: string, en: string) => string;
  strings: TranslationDictionary;
  ui: CoreUiCopy;
}

export function useI18n(): I18nHookValue {
  const lang = useAppLanguage();
  const isEn = lang === 'en';
  return {
    lang,
    isEn,
    t: (es: string, en: string) => (isEn ? en : es),
    strings: getStrings(lang),
    ui: getUiCopy(lang),
  };
}

export { tr };
