/**
 * TradeSync PG — Pokémon Inventory Cleaner Search String Builder Engine.
 * Generates safe Pokémon GO storage transfer search strings in Spanish.
 */

export interface BagCleanerOptions {
  include0Star: boolean;
  include1Star: boolean;
  include2Star: boolean;
  include3Star: boolean;
  exclude4Star: boolean;
  excludeTagged: boolean; // !# (hides ANY Pokémon that already has any user tag)
  excludeShiny: boolean;
  excludeCostume: boolean;
  excludeLegendary: boolean;
  excludeMythical: boolean;
  excludeUltraBeast: boolean;
  excludeShadow: boolean;
  excludePurified: boolean;
  excludeLucky: boolean;
  excludeXxl: boolean;
  excludeXxs: boolean;
  excludeFavorite: boolean;
  excludeBackground: boolean;
  excludeDynamax: boolean;
  excludeTraded: boolean;
  excludeBuddy: boolean;
  excludeMega: boolean;
  excludeFarDistance: boolean;
  excludeRecentDays: number; // Legacy: 0 = disabled, e.g. 1 -> !edad0
  /** Optional positive age filter, e.g. "edad0" (today), "edad0-1", "edad0-7", "edad0-30" */
  ageFilter: string;
  customProtectedTags: string[];
}

export const DEFAULT_BAG_CLEANER_OPTIONS: BagCleanerOptions = {
  include0Star: true,
  include1Star: true,
  include2Star: true,
  include3Star: false,
  exclude4Star: true,
  excludeTagged: false,
  excludeShiny: true,
  excludeCostume: true,
  excludeLegendary: true,
  excludeMythical: true,
  excludeUltraBeast: true,
  excludeShadow: true,
  excludePurified: false,
  excludeLucky: true,
  excludeXxl: true,
  excludeXxs: false,
  excludeFavorite: true,
  excludeBackground: true,
  excludeDynamax: true,
  excludeTraded: false,
  excludeBuddy: false,
  excludeMega: false,
  excludeFarDistance: false,
  excludeRecentDays: 0,
  ageFilter: '',
  customProtectedTags: [],
};

import type { AppLanguage } from '../../types/appTypes';

function normalizeAgeClause(raw: string, lang: AppLanguage = 'es'): string {
  const clean = raw.trim().toLowerCase().replace(/^&+/, '');
  if (!clean) return '';
  const prefix = lang === 'ja' ? '日数' : lang === 'en' ? 'age' : 'edad';
  if (clean.startsWith('edad') || clean.startsWith('!edad')) {
    return lang === 'es' ? clean : clean.replace(/edad/, prefix);
  }
  if (clean.startsWith('age') || clean.startsWith('!age')) {
    return lang === 'en' ? clean : clean.replace(/age/, prefix);
  }
  if (clean.startsWith('日数') || clean.startsWith('!日数')) {
    return lang === 'ja' ? clean : clean.replace(/日数/, prefix);
  }
  if (/^\d+(-\d*)?$/.test(clean)) return `${prefix}${clean}`;
  return clean;
}

export function buildBagCleanerQuery(opts: BagCleanerOptions, lang: AppLanguage = 'es'): string {
  const isEn = lang === 'en';
  const isJa = lang === 'ja';
  const starParts: string[] = [];
  if (opts.include0Star) starParts.push('0*');
  if (opts.include1Star) starParts.push('1*');
  if (opts.include2Star) starParts.push('2*');
  if (opts.include3Star) starParts.push('3*');

  const clauses: string[] = [];
  if (starParts.length > 0) {
    clauses.push(starParts.join(','));
  }

  if (opts.excludeTagged) clauses.push('!#');
  if (opts.exclude4Star) clauses.push('!4*');
  if (opts.excludeShiny) clauses.push(isJa ? '!色違い' : isEn ? '!shiny' : '!variocolor');
  if (opts.excludeCostume) clauses.push(isJa ? '!とくべつ' : isEn ? '!costume' : '!disfraz');
  if (opts.excludeLegendary) clauses.push(isJa ? '!伝説のポケモン' : isEn ? '!legendary' : '!legendario');
  if (opts.excludeMythical) clauses.push(isJa ? '!まぼろし' : isEn ? '!mythical' : '!singular');
  if (opts.excludeUltraBeast) clauses.push(isJa ? '!ウルトラビースト' : isEn ? '!ultra beasts' : '!ultraente');
  if (opts.excludeShadow) clauses.push(isJa ? '!シャドウ' : isEn ? '!shadow' : '!oscuro');
  if (opts.excludePurified) clauses.push(isJa ? '!リトレーン' : isEn ? '!purified' : '!purificado');
  if (opts.excludeLucky) clauses.push(isJa ? '!キラ' : isEn ? '!lucky' : '!con suerte');
  if (opts.excludeXxl) clauses.push('!xxl');
  if (opts.excludeXxs) clauses.push('!xxs');
  if (opts.excludeFavorite) clauses.push(isJa ? '!おきにいり' : isEn ? '!favorite' : '!favorito');
  if (opts.excludeBackground) clauses.push(isJa ? '!背景' : isEn ? '!background' : '!fondo');
  if (opts.excludeDynamax) {
    clauses.push(
      isJa
        ? '!ダイマックス&!キョダイマックス'
        : isEn
          ? '!dynamax&!gigantamax'
          : '!dinamax&!gigamax'
    );
  }
  if (opts.excludeTraded) clauses.push(isJa ? '!こうかん' : isEn ? '!traded' : '!intercambiado');
  if (opts.excludeBuddy) clauses.push(isJa ? '!相棒1-5' : isEn ? '!buddy1-5' : '!compañero1-5');
  if (opts.excludeMega) clauses.push(isJa ? '!メガ1-3' : isEn ? '!mega1-3' : '!megaevolucion1-3');
  if (opts.excludeFarDistance) clauses.push(isJa ? '!距離100-' : isEn ? '!distance100-' : '!distancia100-');

  if (opts.excludeRecentDays > 0) {
    const agePrefix = isJa ? '日数' : isEn ? 'age' : 'edad';
    clauses.push(`!${agePrefix}0-${Math.max(0, opts.excludeRecentDays - 1)}`);
  }

  const seenTags = new Set<string>();
  for (const tag of opts.customProtectedTags) {
    const clean = tag.trim().replace(/^!+/, '');
    const norm = clean.toLowerCase();
    if (clean && !seenTags.has(norm)) {
      seenTags.add(norm);
      clauses.push(`!${clean}`);
    }
  }

  const ageClause = normalizeAgeClause(opts.ageFilter ?? '', lang);
  if (ageClause) {
    clauses.push(ageClause);
  }

  return clauses.join('&');
}
