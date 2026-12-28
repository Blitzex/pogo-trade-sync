import { afterEach, describe, expect, it } from 'vitest';
import {
  GIGA_DEX_CATALOG,
  MEGA_DEX_CATALOG,
  getGigaSpriteUrl,
  getMegaLevelLabel,
  getMegaSpriteUrl,
} from '../src/data/megaGigaDex';
import { getPokemonSpriteUrl } from '../src/data/pokedex';
import {
  V4_SPRITES_CDN_BASE,
  isV4SpritesEnabled,
  setV4SpritesEnabled,
} from '../src/services/v4SpritesFlagService';

describe('MegaDex & GigaDex catalogs', () => {
  it('contains all 99 official Mega/Primal entries with Mega Mewtwo active and Lv.4 Super support', () => {
    expect(MEGA_DEX_CATALOG.length).toBe(99);
    const ids = new Set(MEGA_DEX_CATALOG.map((m) => m.id));
    expect(ids.size).toBe(99);

    const mewtwoX = MEGA_DEX_CATALOG.find((m) => m.id === 'm-150-mega-x');
    const mewtwoY = MEGA_DEX_CATALOG.find((m) => m.id === 'm-150-mega-y');
    expect(mewtwoX?.releasedInPogo).toBe(true);
    expect(mewtwoY?.releasedInPogo).toBe(true);

    expect(getMegaLevelLabel(4, 'es')).toContain('4');
    expect(getMegaLevelLabel(4, 'en')).toContain('4');
    expect(getMegaLevelLabel(4, 'ja')).toContain('4');
  });

  it('contains all 34 official Gigantamax + Eternamax entries with unique IDs', () => {
    expect(GIGA_DEX_CATALOG.length).toBe(34);
    const ids = new Set(GIGA_DEX_CATALOG.map((g) => g.id));
    expect(ids.size).toBe(34);
  });
});

describe('v4SpritesFlagService temporary preview switch', () => {
  afterEach(() => {
    setV4SpritesEnabled(false);
  });

  it('defaults to OFF and serves standard official sprites until explicitly enabled', () => {
    setV4SpritesEnabled(false);
    expect(isV4SpritesEnabled()).toBe(false);
    expect(getPokemonSpriteUrl(25, false)).toContain('raw.githubusercontent.com/PokeAPI');
    expect(getMegaSpriteUrl(MEGA_DEX_CATALOG[0], false)).toContain('raw.githubusercontent.com/PokeAPI');
    expect(getGigaSpriteUrl(GIGA_DEX_CATALOG[0], false)).toContain('raw.githubusercontent.com/PokeAPI');
  });

  it('switches base, Mega, and Gigamax sprite URLs to hosted v4 SVGs when enabled and reverts cleanly', () => {
    setV4SpritesEnabled(true);
    expect(isV4SpritesEnabled()).toBe(true);
    expect(getPokemonSpriteUrl(25, false)).toBe(`${V4_SPRITES_CDN_BASE}/svg/0025-normal.svg`);
    expect(getPokemonSpriteUrl(25, true)).toBe(`${V4_SPRITES_CDN_BASE}/svg/0025-shiny.svg`);
    expect(getMegaSpriteUrl(MEGA_DEX_CATALOG[0], false)).toBe(
      `${V4_SPRITES_CDN_BASE}/megas/${MEGA_DEX_CATALOG[0].id}-normal.svg`
    );
    expect(getGigaSpriteUrl(GIGA_DEX_CATALOG[0], true)).toBe(
      `${V4_SPRITES_CDN_BASE}/gigamax/${GIGA_DEX_CATALOG[0].id}-shiny.svg`
    );

    setV4SpritesEnabled(false);
    expect(getPokemonSpriteUrl(25, false)).toContain('raw.githubusercontent.com/PokeAPI');
  });
});
