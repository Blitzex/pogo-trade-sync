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
import {
  translateCombatFormLabel,
  translateEventSpawnName,
} from '../src/i18n/dynamicTranslator';
import { TRAINER_AVATAR_BY_ID, getTrainerAvatarLabel } from '../src/data/trainerAvatars';

describe('MegaDex & GigaDex catalogs', () => {
  it('contains all 95 distinct Mega/Primal cards (99 total form variants) with accurate GO availability and Lv.4 Super support', () => {
    expect(MEGA_DEX_CATALOG.length).toBe(95);
    const ids = new Set(MEGA_DEX_CATALOG.map((m) => m.id));
    expect(ids.size).toBe(95);

    const totalFormVariants = MEGA_DEX_CATALOG.reduce(
      (sum, m) => sum + (m.forms ? m.forms.length : 1),
      0
    );
    expect(totalFormVariants).toBe(99);

    const mewtwoX = MEGA_DEX_CATALOG.find((m) => m.id === 'm-150-mega-x');
    const mewtwoY = MEGA_DEX_CATALOG.find((m) => m.id === 'm-150-mega-y');
    const clefable = MEGA_DEX_CATALOG.find((m) => m.id === 'm-036-mega');
    const staraptor = MEGA_DEX_CATALOG.find((m) => m.id === 'm-398-mega');
    const froslass = MEGA_DEX_CATALOG.find((m) => m.id === 'm-478-mega');
    const meowstic = MEGA_DEX_CATALOG.find((m) => m.id === 'm-678-mega');
    const magearna = MEGA_DEX_CATALOG.find((m) => m.id === 'm-801-mega');
    const tatsugiri = MEGA_DEX_CATALOG.find((m) => m.id === 'm-978-mega');

    expect(mewtwoX?.releasedInPogo).toBe(true);
    expect(mewtwoY?.releasedInPogo).toBe(true);
    expect(clefable?.releasedInPogo).toBe(true);
    expect(staraptor?.releasedInPogo).toBe(true);
    expect(froslass?.releasedInPogo).toBe(false);
    expect(meowstic?.forms?.length).toBe(2);
    expect(magearna?.forms?.length).toBe(2);
    expect(tatsugiri?.forms?.length).toBe(3);

    expect(getMegaLevelLabel(4, 'es')).toContain('4');
    expect(getMegaLevelLabel(4, 'en')).toContain('4');
    expect(getMegaLevelLabel(4, 'ja')).toContain('4');
  });

  it('contains all 33 distinct Gigantamax/Eternamax cards (34 total forms) with Urshifu styles grouped', () => {
    expect(GIGA_DEX_CATALOG.length).toBe(33);
    const ids = new Set(GIGA_DEX_CATALOG.map((g) => g.id));
    expect(ids.size).toBe(33);
    const urshifu = GIGA_DEX_CATALOG.find((g) => g.id === 'g-892-gmax');
    expect(urshifu?.forms?.length).toBe(2);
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

describe('v3.7.1 Spanish/Japanese localization regressions', () => {
  it('translates English LeekDuck event spawns into natural Spanish and Japanese', () => {
    expect(translateEventSpawnName('Party Top Hat Pikachu', 'es', 'Pikachu', 'Pikachu')).toBe(
      'Pikachu (Chistera de fiesta)'
    );
    expect(translateEventSpawnName('Ribbon Jigglypuff', 'es', 'Jigglypuff', 'Jigglypuff')).toBe(
      'Jigglypuff (Lazo)'
    );
    expect(translateEventSpawnName('New Years Hat Hoothoot', 'es', 'Hoothoot', 'Hoothoot')).toBe(
      'Hoothoot (Gorro de Año Nuevo)'
    );
    expect(translateEventSpawnName('Party Top Hat Pikachu', 'ja', 'Pikachu', 'ピカチュウ')).toBe(
      'ピカチュウ（パーティーシルクハット）'
    );
  });

  it('translates regional combat form labels and all trainer avatars into Japanese', () => {
    expect(translateCombatFormLabel('Ninetales de Alola', 'ja', 'Ninetales', 'キュウコン')).toBe(
      'キュウコン（アローラのすがた）'
    );
    expect(getTrainerAvatarLabel(TRAINER_AVATAR_BY_ID.get('trainer:oak')!, 'ja')).toBe('オーキド博士');
    expect(getTrainerAvatarLabel(TRAINER_AVATAR_BY_ID.get('trainer:kukui')!, 'ja')).toBe('ククイ博士');
    expect(getTrainerAvatarLabel(TRAINER_AVATAR_BY_ID.get('trainer:turo')!, 'ja')).toBe('フトゥー博士');
  });
});
