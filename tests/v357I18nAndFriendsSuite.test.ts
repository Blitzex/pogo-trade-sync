import { afterEach, describe, expect, it } from 'vitest';
import { getAppLanguage, setAppLanguage, subscribeAppLanguage, tr } from '../src/i18n/es';
import {
  translateDateRangeText,
  translateEventText,
  translatePokemonTypeName,
  translateRegionalLocationText,
} from '../src/i18n/dynamicTranslator';
import { getLocalizedRegionName, getLocalizedSpeciesName, POKEDEX_BY_ID } from '../src/data/pokedex';
import { getLocalizedFormLabel } from '../src/data/pokemonForms';
import { getFriendshipLabel } from '../src/features/tradeMatch/TradeMatchEngine';
import { getCompetitionGroupLabel, getCompetitionRuleLabel } from '../src/data/competitionTemplates';
import { DEFAULT_BOX_ITEMS, getBoxItemLabel } from '../src/features/boxValue/boxCatalog';
import { evaluateShopBox } from '../src/features/boxValue/boxValueEngine';
import { TRAINER_AVATARS, getTrainerAvatarLabel } from '../src/data/trainerAvatars';
import { getClientDeviceMetadata } from '../src/services/friendsSyncService';
import { getLocalizedSectionTutorial, TUTORIAL_BY_SECTION } from '../src/features/tutorials/tutorialCatalog';

describe('v3.5.7 Full Bilingual i18n & Friends/Device Fixes', () => {
  afterEach(() => {
    setAppLanguage('es');
  });

  it('notifies subscribers reactively and switches tr() between Spanish and English', () => {
    let calls = 0;
    const unsub = subscribeAppLanguage(() => {
      calls++;
    });
    expect(getAppLanguage()).toBe('es');
    expect(tr('Amigos', 'Friends')).toBe('Amigos');

    setAppLanguage('en');
    expect(calls).toBe(1);
    expect(getAppLanguage()).toBe('en');
    expect(tr('Amigos', 'Friends')).toBe('Friends');

    setAppLanguage('es');
    expect(calls).toBe(2);
    unsub();
  });

  it('localizes Teselia -> Unova, Desconocida -> Unknown, and Código Cero -> Type: Null', () => {
    expect(getLocalizedRegionName('Teselia', 'es')).toBe('Teselia');
    expect(getLocalizedRegionName('Teselia', 'en')).toBe('Unova');
    expect(getLocalizedRegionName('Desconocida', 'en')).toBe('Unknown');

    const typeNull = POKEDEX_BY_ID.get(772)!;
    expect(getLocalizedSpeciesName(typeNull, 'es')).toBe('Código Cero');
    expect(getLocalizedSpeciesName(typeNull, 'en')).toBe('Type: Null');
  });

  it('localizes forms, types, regional locations, events, missions, trades, competition, box items, avatars, and tutorials', () => {
    expect(getLocalizedFormLabel('Teselia', 'en')).toBe('Unova');
    expect(getLocalizedFormLabel('Forma Origen', 'en')).toBe('Origin Forme');
    expect(getLocalizedFormLabel('Corte Faraón', 'en')).toBe('Pharaoh Trim');
    expect(getLocalizedFormLabel('Crema Vainilla (Fresa)', 'en')).toBe('Vanilla Cream (Strawberry)');

    expect(translatePokemonTypeName('Hielo', 'en')).toBe('Ice');
    expect(translateDateRangeText('23 dic – 29 dic', 'en')).toBe('23 Dec – 29 Dec');
    expect(translateRegionalLocationText('Europa, Oriente Medio y África', 'en')).toBe(
      'Europe, Middle East & Africa'
    );
    expect(
      translateEventText('Captura 10 Pokémon de tipo Hielo', 'en')
    ).toBe('Catch 10 Ice-type Pokémon');
    expect(translateEventText('Darumaka de Galar', 'en')).toBe('Galarian Darumaka');
    expect(translateEventText('GO Tour Teselia 2025', 'en')).toBe('GO Tour Unova 2025');

    expect(getFriendshipLabel('best', 'en')).toBe('Best Friends (4★)');
    expect(getCompetitionGroupLabel('mighty', 'en')).toBe('Mighty Pokémon (Wild Area)');
    expect(getCompetitionRuleLabel({ id: 'cd_shiny', label: 'Shiny de Día de la Comunidad' }, 'en')).toBe(
      'Community Day Shiny'
    );

    const passItem = DEFAULT_BOX_ITEMS.find((i) => i.id === 'premium_pass')!;
    expect(getBoxItemLabel(passItem, 'en')).toBe('Premium Battle Pass');
    setAppLanguage('en');
    const boxRes = evaluateShopBox({
      boxPriceCoins: 5425,
      counts: { premium_pass: 99 },
      preset: 'all',
      ignoreFarmableFiller: true,
    });
    expect(boxRes.verdictLabel).toContain('Fair');

    const cynthia = TRAINER_AVATARS.find((a) => a.id === 'trainer:cynthia')!;
    expect(getTrainerAvatarLabel(cynthia, 'en')).toBe('Cynthia');

    const eventsTut = TUTORIAL_BY_SECTION.get('events')!;
    const enTut = getLocalizedSectionTutorial(eventsTut, 'en');
    expect(enTut.title).toBe('Event Planner');
    expect(enTut.steps.some((s) => s.id === 'events-collapsible-filter')).toBe(true);
  });

  it('produces pure ASCII device metadata labels without non-ASCII separator corruption', () => {
    const meta = getClientDeviceMetadata('3.5.7');
    expect(meta.appVersion).toBe('3.5.7');
    expect(meta.deviceLabel).not.toContain('·');
    expect(meta.deviceLabel).not.toContain('\uFFFD');
  });
});
