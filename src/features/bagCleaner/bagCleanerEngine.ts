/**
 * TradeSync PG — Bag Cleaner Search String Builder Engine.
 * Generates safe Pokémon GO storage cleanup search strings in Spanish.
 */

export interface BagCleanerOptions {
  include0Star: boolean;
  include1Star: boolean;
  include2Star: boolean;
  include3Star: boolean;
  exclude4Star: boolean;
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
  excludeRecentDays: number; // 0 = disabled, e.g. 1 -> !antigüedad0
  customProtectedTags: string[];
}

export const DEFAULT_BAG_CLEANER_OPTIONS: BagCleanerOptions = {
  include0Star: true,
  include1Star: true,
  include2Star: true,
  include3Star: false,
  exclude4Star: true,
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
  excludeRecentDays: 0,
  customProtectedTags: [],
};

export function buildBagCleanerQuery(opts: BagCleanerOptions): string {
  const starParts: string[] = [];
  if (opts.include0Star) starParts.push('0*');
  if (opts.include1Star) starParts.push('1*');
  if (opts.include2Star) starParts.push('2*');
  if (opts.include3Star) starParts.push('3*');

  const clauses: string[] = [];
  if (starParts.length > 0) {
    clauses.push(starParts.join(','));
  }

  if (opts.exclude4Star) clauses.push('!4*');
  if (opts.excludeShiny) clauses.push('!variocolor');
  if (opts.excludeCostume) clauses.push('!disfraz');
  if (opts.excludeLegendary) clauses.push('!legendario');
  if (opts.excludeMythical) clauses.push('!singular');
  if (opts.excludeUltraBeast) clauses.push('!ultraente');
  if (opts.excludeShadow) clauses.push('!oscuro');
  if (opts.excludePurified) clauses.push('!purificado');
  if (opts.excludeLucky) clauses.push('!con suerte');
  if (opts.excludeXxl) clauses.push('!xxl');
  if (opts.excludeXxs) clauses.push('!xxs');
  if (opts.excludeFavorite) clauses.push('!favorito');
  if (opts.excludeBackground) clauses.push('!fondo');
  if (opts.excludeDynamax) clauses.push('!dinamax&!gigamax');
  if (opts.excludeRecentDays > 0) {
    clauses.push(`!antigüedad0-${Math.max(0, opts.excludeRecentDays - 1)}`);
  }

  for (const tag of opts.customProtectedTags) {
    const clean = tag.trim().replace(/^!+/, '');
    if (clean) clauses.push(`!${clean}`);
  }

  return clauses.join('&');
}
