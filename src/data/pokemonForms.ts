// Auto-generated catalog of all 28 Unown letters + Regional & Multi-Form Pokémon with official PoGO & PokéAPI sprites
import { getPokemonSpriteUrl, type RegionName } from './pokedex';
import { getV4FormSpriteUrl, isV4SpritesEnabled } from '../services/v4SpritesFlagService';
import { normalizeToken } from './vivillon';
import { translateFormVariantLabel } from '../i18n/dynamicTranslator';
import type { AppLanguage } from '../types/appTypes';

export interface UnownLetterDef {
  id: string;
  label: string;
  iconFile: string | null;
  shinyIconFile: string | null;
}

export type FormGroupKind = 'regional' | 'form';

export interface PokemonFormVariant {
  id: string;
  label: string;
  /** Region keyword (kanto, alola, galar, hisui, paldea, johto...) for regional forms */
  regionTag?: string;
  iconFile: string | null;
  shinyIconFile: string | null;
}

export interface PokemonFormGroup {
  dexId: number;
  pokemonName: string;
  kind: FormGroupKind;
  variants: PokemonFormVariant[];
}

const POGO_ASSETS_BASE =
  'https://raw.githubusercontent.com/PokeMiners/pogo_assets/master/Images/Pokemon%20-%20256x256/Addressable%20Assets/';

const POKEAPI_SPRITE_BASE =
  'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/';

/**
 * Verified PokéAPI sprite paths for all 57 regional forms (Alola, Galar, Hisui, Paldea)
 * plus gender/alternate forms that lack standalone PokeMiners icons (Darmanitan, Minior, etc.).
 * Every path below has been verified to return HTTP 200 for both normal and shiny variants.
 */
export const POKEAPI_FORM_SPRITE_PATH: Record<string, string> = {
  // Regional forms — Alola (18)
  'f-19-alola': '10091',
  'f-20-alola': '10092',
  'f-26-alola': '10100',
  'f-27-alola': '10101',
  'f-28-alola': '10102',
  'f-37-alola': '10103',
  'f-38-alola': '10104',
  'f-50-alola': '10105',
  'f-51-alola': '10106',
  'f-52-alola': '10107',
  'f-53-alola': '10108',
  'f-74-alola': '10109',
  'f-75-alola': '10110',
  'f-76-alola': '10111',
  'f-88-alola': '10112',
  'f-89-alola': '10113',
  'f-103-alola': '10114',
  'f-105-alola': '10115',
  // Regional forms — Galar (19)
  'f-52-galar': '10161',
  'f-77-galar': '10162',
  'f-78-galar': '10163',
  'f-79-galar': '10164',
  'f-80-galar': '10165',
  'f-83-galar': '10166',
  'f-110-galar': '10167',
  'f-122-galar': '10168',
  'f-144-galar': '10169',
  'f-145-galar': '10170',
  'f-146-galar': '10171',
  'f-199-galar': '10172',
  'f-222-galar': '10173',
  'f-263-galar': '10174',
  'f-264-galar': '10175',
  'f-554-galar': '10176',
  'f-555-teselia': '555',
  'f-555-galar': '10177',
  'f-562-galar': '10179',
  'f-618-galar': '10180',
  // Regional forms — Hisui (16)
  'f-58-hisui': '10229',
  'f-59-hisui': '10230',
  'f-100-hisui': '10231',
  'f-101-hisui': '10232',
  'f-157-hisui': '10233',
  'f-211-hisui': '10234',
  'f-215-hisui': '10235',
  'f-503-hisui': '10236',
  'f-549-hisui': '10237',
  'f-570-hisui': '10238',
  'f-571-hisui': '10239',
  'f-628-hisui': '10240',
  'f-705-hisui': '10241',
  'f-706-hisui': '10242',
  'f-713-hisui': '10243',
  'f-724-hisui': '10244',
  // Regional forms — Paldea (4)
  'f-128-paldea-combat': '10250',
  'f-128-paldea-blaze': '10251',
  'f-128-paldea-aqua': '10252',
  'f-194-paldea': '10253',
  // Gender & alternate forms missing PokeMiners standalone icons
  'f-449-macho': '449',
  'f-449-hembra': 'female/449',
  'f-450-macho': '450',
  'f-450-hembra': 'female/450',
  'f-521-macho': '521',
  'f-521-hembra': 'female/521',
  'f-592-hembra': 'female/592',
  'f-593-hembra': 'female/593',
  'f-646-normal': '646',
  'f-647-habitual': '647',
  'f-647-brio': '10024',
  'f-649-normal': '649',
  'f-668-hembra': 'female/668',
  'f-678-hembra': '10025',
  'f-718-10': '10181',
  'f-718-50': '718',
  'f-718-completo': '10120',
  'f-774-rojo': '10136',
  'f-774-naranja': '10137',
  'f-774-amarillo': '10138',
  'f-774-verde': '10139',
  'f-774-azul': '10140',
  'f-774-anil': '10141',
  'f-774-violeta': '10142',
  'f-800-ultra': '10157',
  'f-801-normal': '801',
  'f-801-vetusto': '10147',
  'f-876-macho': '876',
  'f-876-hembra': '10186',
  'f-902-macho': '902',
  'f-902-hembra': '10248',
  'f-916-hembra': '10254',
  'f-982-dos': '982',
  'f-982-tres': '10255',
  'f-999-cofre': '999',
};

export function getFormAssetUrl(iconFile: string | null, shinyIconFile: string | null, shiny = false): string | null {
  const file = shiny ? (shinyIconFile ?? iconFile) : iconFile;
  return file ? `${POGO_ASSETS_BASE}${encodeURIComponent(file)}` : null;
}

export function getPokeApiFormSpriteUrl(variantId: string, shiny = false): string | null {
  const path = POKEAPI_FORM_SPRITE_PATH[variantId];
  if (!path) return null;
  return shiny ? `${POKEAPI_SPRITE_BASE}shiny/${path}.png` : `${POKEAPI_SPRITE_BASE}${path}.png`;
}

/**
 * Resolves the best sprite URL for a specific form variant.
 * Uses official PoGO icon when present, falling back to verified PokéAPI regional/form sprites
 * and finally the base species sprite.
 */
export function getFormVariantSpriteUrl(
  variant: PokemonFormVariant,
  dexId: number,
  shiny = false
): string {
  if (isV4SpritesEnabled()) {
    return getV4FormSpriteUrl(variant.id, shiny);
  }
  const pogoUrl = getFormAssetUrl(variant.iconFile, variant.shinyIconFile, shiny);
  if (pogoUrl) return pogoUrl;
  return getPokeApiFormSpriteUrl(variant.id, shiny) ?? getPokemonSpriteUrl(dexId, shiny);
}

/** Secondary fallback URL for onError handlers (prefers PokéAPI form sprite over base dex sprite). */
export function getFormVariantFallbackUrl(
  variant: PokemonFormVariant,
  dexId: number,
  shiny = false
): string {
  if (isV4SpritesEnabled()) {
    return getPokemonSpriteUrl(dexId, shiny);
  }
  return getPokeApiFormSpriteUrl(variant.id, shiny) ?? getPokemonSpriteUrl(dexId, shiny);
}

const RAW_UNOWN = [{"id":"A","label":"A","icon":"pm201.fUNOWN_A.icon.png","shiny":"pm201.fUNOWN_A.s.icon.png"},{"id":"B","label":"B","icon":"pm201.fUNOWN_B.icon.png","shiny":"pm201.fUNOWN_B.s.icon.png"},{"id":"C","label":"C","icon":"pm201.fUNOWN_C.icon.png","shiny":"pm201.fUNOWN_C.s.icon.png"},{"id":"D","label":"D","icon":"pm201.fUNOWN_D.icon.png","shiny":"pm201.fUNOWN_D.s.icon.png"},{"id":"E","label":"E","icon":"pm201.fUNOWN_E.icon.png","shiny":"pm201.fUNOWN_E.s.icon.png"},{"id":"F","label":"F","icon":"pm201.fUNOWN_F.icon.png","shiny":"pm201.fUNOWN_F.s.icon.png"},{"id":"G","label":"G","icon":"pm201.fUNOWN_G.icon.png","shiny":"pm201.fUNOWN_G.s.icon.png"},{"id":"H","label":"H","icon":"pm201.fUNOWN_H.icon.png","shiny":"pm201.fUNOWN_H.s.icon.png"},{"id":"I","label":"I","icon":"pm201.fUNOWN_I.icon.png","shiny":"pm201.fUNOWN_I.s.icon.png"},{"id":"J","label":"J","icon":"pm201.fUNOWN_J.icon.png","shiny":"pm201.fUNOWN_J.s.icon.png"},{"id":"K","label":"K","icon":"pm201.fUNOWN_K.icon.png","shiny":"pm201.fUNOWN_K.s.icon.png"},{"id":"L","label":"L","icon":"pm201.fUNOWN_L.icon.png","shiny":"pm201.fUNOWN_L.s.icon.png"},{"id":"M","label":"M","icon":"pm201.fUNOWN_M.icon.png","shiny":"pm201.fUNOWN_M.s.icon.png"},{"id":"N","label":"N","icon":"pm201.fUNOWN_N.icon.png","shiny":"pm201.fUNOWN_N.s.icon.png"},{"id":"O","label":"O","icon":"pm201.fUNOWN_O.icon.png","shiny":"pm201.fUNOWN_O.s.icon.png"},{"id":"P","label":"P","icon":"pm201.fUNOWN_P.icon.png","shiny":"pm201.fUNOWN_P.s.icon.png"},{"id":"Q","label":"Q","icon":"pm201.fUNOWN_Q.icon.png","shiny":"pm201.fUNOWN_Q.s.icon.png"},{"id":"R","label":"R","icon":"pm201.fUNOWN_R.icon.png","shiny":"pm201.fUNOWN_R.s.icon.png"},{"id":"S","label":"S","icon":"pm201.fUNOWN_S.icon.png","shiny":"pm201.fUNOWN_S.s.icon.png"},{"id":"T","label":"T","icon":"pm201.fUNOWN_T.icon.png","shiny":"pm201.fUNOWN_T.s.icon.png"},{"id":"U","label":"U","icon":"pm201.fUNOWN_U.icon.png","shiny":"pm201.fUNOWN_U.s.icon.png"},{"id":"V","label":"V","icon":"pm201.fUNOWN_V.icon.png","shiny":"pm201.fUNOWN_V.s.icon.png"},{"id":"W","label":"W","icon":"pm201.fUNOWN_W.icon.png","shiny":"pm201.fUNOWN_W.s.icon.png"},{"id":"X","label":"X","icon":"pm201.fUNOWN_X.icon.png","shiny":"pm201.fUNOWN_X.s.icon.png"},{"id":"Y","label":"Y","icon":"pm201.fUNOWN_Y.icon.png","shiny":"pm201.fUNOWN_Y.s.icon.png"},{"id":"Z","label":"Z","icon":"pm201.fUNOWN_Z.icon.png","shiny":"pm201.fUNOWN_Z.s.icon.png"},{"id":"EXCLAMATION","label":"!","icon":"pm201.fUNOWN_EXCLAMATION_POINT.icon.png","shiny":"pm201.fUNOWN_EXCLAMATION_POINT.s.icon.png"},{"id":"QUESTION","label":"?","icon":"pm201.fUNOWN_QUESTION_MARK.icon.png","shiny":"pm201.fUNOWN_QUESTION_MARK.s.icon.png"}];

export const UNOWN_ALPHABET: UnownLetterDef[] = RAW_UNOWN.map((u) => ({
  id: u.id,
  label: u.label,
  iconFile: u.icon,
  shinyIconFile: u.shiny,
}));

interface RawFormVariant {
  id: string;
  l: string;
  r?: string;
  i: string | null;
  s: string | null;
}

interface RawFormGroup {
  d: number;
  p: string;
  k: FormGroupKind;
  v: RawFormVariant[];
}

const RAW_FORM_GROUPS: RawFormGroup[] = [{"d":19,"p":"Rattata","k":"regional","v":[{"id":"f-19-kanto","l":"Kanto","r":"kanto","i":"pm19.icon.png","s":"pm19.s.icon.png"},{"id":"f-19-alola","l":"Alola","r":"alola","i":"pm19.fALOLA.icon.png","s":"pm19.fALOLA.s.icon.png"}]},{"d":20,"p":"Raticate","k":"regional","v":[{"id":"f-20-kanto","l":"Kanto","r":"kanto","i":"pm20.icon.png","s":"pm20.s.icon.png"},{"id":"f-20-alola","l":"Alola","r":"alola","i":"pm20.fALOLA.icon.png","s":"pm20.fALOLA.s.icon.png"}]},{"d":26,"p":"Raichu","k":"regional","v":[{"id":"f-26-kanto","l":"Kanto","r":"kanto","i":"pm26.icon.png","s":"pm26.s.icon.png"},{"id":"f-26-alola","l":"Alola","r":"alola","i":"pm26.fALOLA.icon.png","s":"pm26.fALOLA.s.icon.png"}]},{"d":27,"p":"Sandshrew","k":"regional","v":[{"id":"f-27-kanto","l":"Kanto","r":"kanto","i":"pm27.icon.png","s":"pm27.s.icon.png"},{"id":"f-27-alola","l":"Alola","r":"alola","i":"pm27.fALOLA.icon.png","s":"pm27.fALOLA.s.icon.png"}]},{"d":28,"p":"Sandslash","k":"regional","v":[{"id":"f-28-kanto","l":"Kanto","r":"kanto","i":"pm28.icon.png","s":"pm28.s.icon.png"},{"id":"f-28-alola","l":"Alola","r":"alola","i":"pm28.fALOLA.icon.png","s":"pm28.fALOLA.s.icon.png"}]},{"d":37,"p":"Vulpix","k":"regional","v":[{"id":"f-37-kanto","l":"Kanto","r":"kanto","i":"pm37.icon.png","s":"pm37.s.icon.png"},{"id":"f-37-alola","l":"Alola","r":"alola","i":"pm37.fALOLA.icon.png","s":"pm37.fALOLA.s.icon.png"}]},{"d":38,"p":"Ninetales","k":"regional","v":[{"id":"f-38-kanto","l":"Kanto","r":"kanto","i":"pm38.icon.png","s":"pm38.s.icon.png"},{"id":"f-38-alola","l":"Alola","r":"alola","i":"pm38.fALOLA.icon.png","s":"pm38.fALOLA.s.icon.png"}]},{"d":50,"p":"Diglett","k":"regional","v":[{"id":"f-50-kanto","l":"Kanto","r":"kanto","i":"pm50.icon.png","s":"pm50.s.icon.png"},{"id":"f-50-alola","l":"Alola","r":"alola","i":"pm50.fALOLA.icon.png","s":"pm50.fALOLA.s.icon.png"}]},{"d":51,"p":"Dugtrio","k":"regional","v":[{"id":"f-51-kanto","l":"Kanto","r":"kanto","i":"pm51.icon.png","s":"pm51.s.icon.png"},{"id":"f-51-alola","l":"Alola","r":"alola","i":"pm51.fALOLA.icon.png","s":"pm51.fALOLA.s.icon.png"}]},{"d":52,"p":"Meowth","k":"regional","v":[{"id":"f-52-kanto","l":"Kanto","r":"kanto","i":"pm52.icon.png","s":"pm52.s.icon.png"},{"id":"f-52-alola","l":"Alola","r":"alola","i":"pm52.fALOLA.icon.png","s":"pm52.fALOLA.s.icon.png"},{"id":"f-52-galar","l":"Galar","r":"galar","i":"pm52.fGALARIAN.icon.png","s":"pm52.fGALARIAN.s.icon.png"}]},{"d":53,"p":"Persian","k":"regional","v":[{"id":"f-53-kanto","l":"Kanto","r":"kanto","i":"pm53.icon.png","s":"pm53.s.icon.png"},{"id":"f-53-alola","l":"Alola","r":"alola","i":"pm53.fALOLA.icon.png","s":"pm53.fALOLA.s.icon.png"}]},{"d":58,"p":"Growlithe","k":"regional","v":[{"id":"f-58-kanto","l":"Kanto","r":"kanto","i":"pm58.icon.png","s":"pm58.s.icon.png"},{"id":"f-58-hisui","l":"Hisui","r":"hisui","i":"pm58.fHISUIAN.icon.png","s":"pm58.fHISUIAN.s.icon.png"}]},{"d":59,"p":"Arcanine","k":"regional","v":[{"id":"f-59-kanto","l":"Kanto","r":"kanto","i":"pm59.icon.png","s":"pm59.s.icon.png"},{"id":"f-59-hisui","l":"Hisui","r":"hisui","i":"pm59.fHISUIAN.icon.png","s":"pm59.fHISUIAN.s.icon.png"}]},{"d":74,"p":"Geodude","k":"regional","v":[{"id":"f-74-kanto","l":"Kanto","r":"kanto","i":"pm74.icon.png","s":"pm74.s.icon.png"},{"id":"f-74-alola","l":"Alola","r":"alola","i":"pm74.fALOLA.icon.png","s":"pm74.fALOLA.s.icon.png"}]},{"d":75,"p":"Graveler","k":"regional","v":[{"id":"f-75-kanto","l":"Kanto","r":"kanto","i":"pm75.icon.png","s":"pm75.s.icon.png"},{"id":"f-75-alola","l":"Alola","r":"alola","i":"pm75.fALOLA.icon.png","s":"pm75.fALOLA.s.icon.png"}]},{"d":76,"p":"Golem","k":"regional","v":[{"id":"f-76-kanto","l":"Kanto","r":"kanto","i":"pm76.icon.png","s":"pm76.s.icon.png"},{"id":"f-76-alola","l":"Alola","r":"alola","i":"pm76.fALOLA.icon.png","s":"pm76.fALOLA.s.icon.png"}]},{"d":77,"p":"Ponyta","k":"regional","v":[{"id":"f-77-kanto","l":"Kanto","r":"kanto","i":"pm77.icon.png","s":"pm77.s.icon.png"},{"id":"f-77-galar","l":"Galar","r":"galar","i":"pm77.fGALARIAN.icon.png","s":"pm77.fGALARIAN.s.icon.png"}]},{"d":78,"p":"Rapidash","k":"regional","v":[{"id":"f-78-kanto","l":"Kanto","r":"kanto","i":"pm78.icon.png","s":"pm78.s.icon.png"},{"id":"f-78-galar","l":"Galar","r":"galar","i":"pm78.fGALARIAN.icon.png","s":"pm78.fGALARIAN.s.icon.png"}]},{"d":79,"p":"Slowpoke","k":"regional","v":[{"id":"f-79-kanto","l":"Kanto","r":"kanto","i":"pm79.icon.png","s":"pm79.s.icon.png"},{"id":"f-79-galar","l":"Galar","r":"galar","i":"pm79.fGALARIAN.icon.png","s":"pm79.fGALARIAN.s.icon.png"}]},{"d":80,"p":"Slowbro","k":"regional","v":[{"id":"f-80-kanto","l":"Kanto","r":"kanto","i":"pm80.icon.png","s":"pm80.s.icon.png"},{"id":"f-80-galar","l":"Galar","r":"galar","i":"pm80.fGALARIAN.icon.png","s":"pm80.fGALARIAN.s.icon.png"}]},{"d":83,"p":"Farfetch’d","k":"regional","v":[{"id":"f-83-kanto","l":"Kanto","r":"kanto","i":"pm83.icon.png","s":"pm83.s.icon.png"},{"id":"f-83-galar","l":"Galar","r":"galar","i":"pm83.fGALARIAN.icon.png","s":"pm83.fGALARIAN.s.icon.png"}]},{"d":88,"p":"Grimer","k":"regional","v":[{"id":"f-88-kanto","l":"Kanto","r":"kanto","i":"pm88.icon.png","s":"pm88.s.icon.png"},{"id":"f-88-alola","l":"Alola","r":"alola","i":"pm88.fALOLA.icon.png","s":"pm88.fALOLA.s.icon.png"}]},{"d":89,"p":"Muk","k":"regional","v":[{"id":"f-89-kanto","l":"Kanto","r":"kanto","i":"pm89.icon.png","s":"pm89.s.icon.png"},{"id":"f-89-alola","l":"Alola","r":"alola","i":"pm89.fALOLA.icon.png","s":"pm89.fALOLA.s.icon.png"}]},{"d":100,"p":"Voltorb","k":"regional","v":[{"id":"f-100-kanto","l":"Kanto","r":"kanto","i":"pm100.icon.png","s":"pm100.s.icon.png"},{"id":"f-100-hisui","l":"Hisui","r":"hisui","i":"pm100.fHISUIAN.icon.png","s":"pm100.fHISUIAN.s.icon.png"}]},{"d":101,"p":"Electrode","k":"regional","v":[{"id":"f-101-kanto","l":"Kanto","r":"kanto","i":"pm101.icon.png","s":"pm101.s.icon.png"},{"id":"f-101-hisui","l":"Hisui","r":"hisui","i":"pm101.fHISUIAN.icon.png","s":"pm101.fHISUIAN.s.icon.png"}]},{"d":103,"p":"Exeggutor","k":"regional","v":[{"id":"f-103-kanto","l":"Kanto","r":"kanto","i":"pm103.icon.png","s":"pm103.s.icon.png"},{"id":"f-103-alola","l":"Alola","r":"alola","i":"pm103.fALOLA.icon.png","s":"pm103.fALOLA.s.icon.png"}]},{"d":105,"p":"Marowak","k":"regional","v":[{"id":"f-105-kanto","l":"Kanto","r":"kanto","i":"pm105.icon.png","s":"pm105.s.icon.png"},{"id":"f-105-alola","l":"Alola","r":"alola","i":"pm105.fALOLA.icon.png","s":"pm105.fALOLA.s.icon.png"}]},{"d":110,"p":"Weezing","k":"regional","v":[{"id":"f-110-kanto","l":"Kanto","r":"kanto","i":"pm110.icon.png","s":"pm110.s.icon.png"},{"id":"f-110-galar","l":"Galar","r":"galar","i":"pm110.fGALARIAN.icon.png","s":"pm110.fGALARIAN.s.icon.png"}]},{"d":122,"p":"Mr. Mime","k":"regional","v":[{"id":"f-122-kanto","l":"Kanto","r":"kanto","i":"pm122.icon.png","s":"pm122.s.icon.png"},{"id":"f-122-galar","l":"Galar","r":"galar","i":"pm122.fGALARIAN.icon.png","s":"pm122.fGALARIAN.s.icon.png"}]},{"d":128,"p":"Tauros","k":"regional","v":[{"id":"f-128-kanto","l":"Kanto","r":"kanto","i":"pm128.icon.png","s":"pm128.s.icon.png"},{"id":"f-128-paldea-combat","l":"Paldea (Combate)","r":"paldea","i":"pm128.fPALDEA_COMBAT.icon.png","s":"pm128.fPALDEA_COMBAT.s.icon.png"},{"id":"f-128-paldea-blaze","l":"Paldea (Ardiente)","r":"paldea","i":"pm128.fPALDEA_BLAZE.icon.png","s":"pm128.fPALDEA_BLAZE.s.icon.png"},{"id":"f-128-paldea-aqua","l":"Paldea (Acuática)","r":"paldea","i":"pm128.fPALDEA_AQUA.icon.png","s":"pm128.fPALDEA_AQUA.s.icon.png"}]},{"d":144,"p":"Articuno","k":"regional","v":[{"id":"f-144-kanto","l":"Kanto","r":"kanto","i":"pm144.icon.png","s":"pm144.s.icon.png"},{"id":"f-144-galar","l":"Galar","r":"galar","i":"pm144.fGALARIAN.icon.png","s":"pm144.fGALARIAN.s.icon.png"}]},{"d":145,"p":"Zapdos","k":"regional","v":[{"id":"f-145-kanto","l":"Kanto","r":"kanto","i":"pm145.icon.png","s":"pm145.s.icon.png"},{"id":"f-145-galar","l":"Galar","r":"galar","i":"pm145.fGALARIAN.icon.png","s":"pm145.fGALARIAN.s.icon.png"}]},{"d":146,"p":"Moltres","k":"regional","v":[{"id":"f-146-kanto","l":"Kanto","r":"kanto","i":"pm146.icon.png","s":"pm146.s.icon.png"},{"id":"f-146-galar","l":"Galar","r":"galar","i":"pm146.fGALARIAN.icon.png","s":"pm146.fGALARIAN.s.icon.png"}]},{"d":157,"p":"Typhlosion","k":"regional","v":[{"id":"f-157-johto","l":"Johto","r":"johto","i":"pm157.icon.png","s":"pm157.s.icon.png"},{"id":"f-157-hisui","l":"Hisui","r":"hisui","i":"pm157.fHISUIAN.icon.png","s":"pm157.fHISUIAN.s.icon.png"}]},{"d":194,"p":"Wooper","k":"regional","v":[{"id":"f-194-johto","l":"Johto","r":"johto","i":"pm194.icon.png","s":"pm194.s.icon.png"},{"id":"f-194-paldea","l":"Paldea","r":"paldea","i":"pm194.fPALDEA.icon.png","s":"pm194.fPALDEA.s.icon.png"}]},{"d":199,"p":"Slowking","k":"regional","v":[{"id":"f-199-johto","l":"Johto","r":"johto","i":"pm199.icon.png","s":"pm199.s.icon.png"},{"id":"f-199-galar","l":"Galar","r":"galar","i":"pm199.fGALARIAN.icon.png","s":"pm199.fGALARIAN.s.icon.png"}]},{"d":211,"p":"Qwilfish","k":"regional","v":[{"id":"f-211-johto","l":"Johto","r":"johto","i":"pm211.icon.png","s":"pm211.s.icon.png"},{"id":"f-211-hisui","l":"Hisui","r":"hisui","i":"pm211.fHISUIAN.icon.png","s":"pm211.fHISUIAN.s.icon.png"}]},{"d":215,"p":"Sneasel","k":"regional","v":[{"id":"f-215-johto","l":"Johto","r":"johto","i":"pm215.icon.png","s":"pm215.s.icon.png"},{"id":"f-215-hisui","l":"Hisui","r":"hisui","i":"pm215.fHISUIAN.icon.png","s":"pm215.fHISUIAN.s.icon.png"}]},{"d":222,"p":"Corsola","k":"regional","v":[{"id":"f-222-johto","l":"Johto","r":"johto","i":"pm222.icon.png","s":"pm222.s.icon.png"},{"id":"f-222-galar","l":"Galar","r":"galar","i":"pm222.fGALARIAN.icon.png","s":"pm222.fGALARIAN.s.icon.png"}]},{"d":263,"p":"Zigzagoon","k":"regional","v":[{"id":"f-263-hoenn","l":"Hoenn","r":"hoenn","i":"pm263.icon.png","s":"pm263.s.icon.png"},{"id":"f-263-galar","l":"Galar","r":"galar","i":"pm263.fGALARIAN.icon.png","s":"pm263.fGALARIAN.s.icon.png"}]},{"d":264,"p":"Linoone","k":"regional","v":[{"id":"f-264-hoenn","l":"Hoenn","r":"hoenn","i":"pm264.icon.png","s":"pm264.s.icon.png"},{"id":"f-264-galar","l":"Galar","r":"galar","i":"pm264.fGALARIAN.icon.png","s":"pm264.fGALARIAN.s.icon.png"}]},{"d":503,"p":"Samurott","k":"regional","v":[{"id":"f-503-teselia","l":"Teselia","r":"teselia","i":"pm503.icon.png","s":"pm503.s.icon.png"},{"id":"f-503-hisui","l":"Hisui","r":"hisui","i":"pm503.fHISUIAN.icon.png","s":"pm503.fHISUIAN.s.icon.png"}]},{"d":549,"p":"Lilligant","k":"regional","v":[{"id":"f-549-teselia","l":"Teselia","r":"teselia","i":"pm549.icon.png","s":"pm549.s.icon.png"},{"id":"f-549-hisui","l":"Hisui","r":"hisui","i":"pm549.fHISUIAN.icon.png","s":"pm549.fHISUIAN.s.icon.png"}]},{"d":554,"p":"Darumaka","k":"regional","v":[{"id":"f-554-teselia","l":"Teselia","r":"teselia","i":"pm554.icon.png","s":"pm554.s.icon.png"},{"id":"f-554-galar","l":"Galar","r":"galar","i":"pm554.fGALARIAN.icon.png","s":"pm554.fGALARIAN.s.icon.png"}]},{"d":555,"p":"Darmanitan","k":"regional","v":[{"id":"f-555-teselia","l":"Teselia","r":"teselia","i":null,"s":null},{"id":"f-555-galar","l":"Galar","r":"galar","i":null,"s":null}]},{"d":562,"p":"Yamask","k":"regional","v":[{"id":"f-562-teselia","l":"Teselia","r":"teselia","i":"pm562.icon.png","s":"pm562.s.icon.png"},{"id":"f-562-galar","l":"Galar","r":"galar","i":"pm562.fGALARIAN.icon.png","s":"pm562.fGALARIAN.s.icon.png"}]},{"d":570,"p":"Zorua","k":"regional","v":[{"id":"f-570-teselia","l":"Teselia","r":"teselia","i":"pm570.icon.png","s":"pm570.s.icon.png"},{"id":"f-570-hisui","l":"Hisui","r":"hisui","i":"pm570.fHISUIAN.icon.png","s":"pm570.fHISUIAN.s.icon.png"}]},{"d":571,"p":"Zoroark","k":"regional","v":[{"id":"f-571-teselia","l":"Teselia","r":"teselia","i":"pm571.icon.png","s":"pm571.s.icon.png"},{"id":"f-571-hisui","l":"Hisui","r":"hisui","i":"pm571.fHISUIAN.icon.png","s":"pm571.fHISUIAN.s.icon.png"}]},{"d":618,"p":"Stunfisk","k":"regional","v":[{"id":"f-618-teselia","l":"Teselia","r":"teselia","i":"pm618.icon.png","s":"pm618.s.icon.png"},{"id":"f-618-galar","l":"Galar","r":"galar","i":"pm618.fGALARIAN.icon.png","s":"pm618.fGALARIAN.s.icon.png"}]},{"d":628,"p":"Braviary","k":"regional","v":[{"id":"f-628-teselia","l":"Teselia","r":"teselia","i":"pm628.icon.png","s":"pm628.s.icon.png"},{"id":"f-628-hisui","l":"Hisui","r":"hisui","i":"pm628.fHISUIAN.icon.png","s":"pm628.fHISUIAN.s.icon.png"}]},{"d":705,"p":"Sliggoo","k":"regional","v":[{"id":"f-705-kalos","l":"Kalos","r":"kalos","i":"pm705.icon.png","s":"pm705.s.icon.png"},{"id":"f-705-hisui","l":"Hisui","r":"hisui","i":"pm705.fHISUIAN.icon.png","s":"pm705.fHISUIAN.s.icon.png"}]},{"d":706,"p":"Goodra","k":"regional","v":[{"id":"f-706-kalos","l":"Kalos","r":"kalos","i":"pm706.icon.png","s":"pm706.s.icon.png"},{"id":"f-706-hisui","l":"Hisui","r":"hisui","i":"pm706.fHISUIAN.icon.png","s":"pm706.fHISUIAN.s.icon.png"}]},{"d":713,"p":"Avalugg","k":"regional","v":[{"id":"f-713-kalos","l":"Kalos","r":"kalos","i":"pm713.icon.png","s":"pm713.s.icon.png"},{"id":"f-713-hisui","l":"Hisui","r":"hisui","i":"pm713.fHISUIAN.icon.png","s":"pm713.fHISUIAN.s.icon.png"}]},{"d":724,"p":"Decidueye","k":"regional","v":[{"id":"f-724-alola","l":"Alola","r":"alola","i":"pm724.icon.png","s":"pm724.s.icon.png"},{"id":"f-724-hisui","l":"Hisui","r":"hisui","i":"pm724.fHISUIAN.icon.png","s":"pm724.fHISUIAN.s.icon.png"}]},{"d":327,"p":"Spinda","k":"form","v":[{"id":"f-327-p1","l":"Motivo #1","i":"pm327.f00.icon.png","s":"pm327.f00.s.icon.png"},{"id":"f-327-p2","l":"Motivo #2","i":"pm327.f01.icon.png","s":"pm327.f01.s.icon.png"},{"id":"f-327-p3","l":"Motivo #3","i":"pm327.f02.icon.png","s":"pm327.f02.s.icon.png"},{"id":"f-327-p4","l":"Motivo #4","i":"pm327.f03.icon.png","s":"pm327.f03.s.icon.png"},{"id":"f-327-p5","l":"Motivo #5","i":"pm327.f04.icon.png","s":"pm327.f04.s.icon.png"},{"id":"f-327-p6","l":"Motivo #6","i":"pm327.f05.icon.png","s":"pm327.f05.s.icon.png"},{"id":"f-327-p7","l":"Motivo #7","i":"pm327.f06.icon.png","s":"pm327.f06.s.icon.png"},{"id":"f-327-p8","l":"Motivo #8","i":"pm327.f07.icon.png","s":"pm327.f07.s.icon.png"},{"id":"f-327-p9","l":"Motivo #9","i":"pm327.f08.icon.png","s":"pm327.f08.s.icon.png"}]},{"d":351,"p":"Castform","k":"form","v":[{"id":"f-351-normal","l":"Normal","i":"pm351.icon.png","s":"pm351.s.icon.png"},{"id":"f-351-sol","l":"Sol","i":"pm351.fSUNNY.icon.png","s":"pm351.fSUNNY.s.icon.png"},{"id":"f-351-lluvia","l":"Lluvia","i":"pm351.fRAINY.icon.png","s":"pm351.fRAINY.s.icon.png"},{"id":"f-351-hielo","l":"Hielo","i":"pm351.fSNOWY.icon.png","s":"pm351.fSNOWY.s.icon.png"}]},{"d":386,"p":"Deoxys","k":"form","v":[{"id":"f-386-normal","l":"Normal","i":"pm386.icon.png","s":"pm386.s.icon.png"},{"id":"f-386-ataque","l":"Ataque","i":"pm386.fATTACK.icon.png","s":"pm386.fATTACK.s.icon.png"},{"id":"f-386-defensa","l":"Defensa","i":"pm386.fDEFENSE.icon.png","s":"pm386.fDEFENSE.s.icon.png"},{"id":"f-386-velocidad","l":"Velocidad","i":"pm386.fSPEED.icon.png","s":"pm386.fSPEED.s.icon.png"}]},{"d":412,"p":"Burmy","k":"form","v":[{"id":"f-412-planta","l":"Tronco Planta","i":"pm412.fBURMY_PLANT.icon.png","s":"pm412.fBURMY_PLANT.s.icon.png"},{"id":"f-412-arena","l":"Tronco Arena","i":"pm412.fBURMY_SANDY.icon.png","s":"pm412.fBURMY_SANDY.s.icon.png"},{"id":"f-412-basura","l":"Tronco Basura","i":"pm412.fBURMY_TRASH.icon.png","s":"pm412.fBURMY_TRASH.s.icon.png"}]},{"d":413,"p":"Wormadam","k":"form","v":[{"id":"f-413-planta","l":"Tronco Planta","i":"pm413.fWORMADAM_PLANT.icon.png","s":"pm413.fWORMADAM_PLANT.s.icon.png"},{"id":"f-413-arena","l":"Tronco Arena","i":"pm413.fWORMADAM_SANDY.icon.png","s":"pm413.fWORMADAM_SANDY.s.icon.png"},{"id":"f-413-basura","l":"Tronco Basura","i":"pm413.fWORMADAM_TRASH.icon.png","s":"pm413.fWORMADAM_TRASH.s.icon.png"}]},{"d":421,"p":"Cherrim","k":"form","v":[{"id":"f-421-encapuchado","l":"Encapuchado","i":"pm421.fOVERCAST.icon.png","s":"pm421.fOVERCAST.s.icon.png"},{"id":"f-421-soleado","l":"Soleado","i":"pm421.fSUNNY.icon.png","s":"pm421.fSUNNY.s.icon.png"}]},{"d":422,"p":"Shellos","k":"form","v":[{"id":"f-422-oeste","l":"Mar Oeste (Rosa)","i":"pm422.fWEST_SEA.icon.png","s":"pm422.fWEST_SEA.s.icon.png"},{"id":"f-422-este","l":"Mar Este (Azul)","i":"pm422.fEAST_SEA.icon.png","s":"pm422.fEAST_SEA.s.icon.png"}]},{"d":423,"p":"Gastrodon","k":"form","v":[{"id":"f-423-oeste","l":"Mar Oeste (Rosa)","i":"pm423.fWEST_SEA.icon.png","s":"pm423.fWEST_SEA.s.icon.png"},{"id":"f-423-este","l":"Mar Este (Azul)","i":"pm423.fEAST_SEA.icon.png","s":"pm423.fEAST_SEA.s.icon.png"}]},{"d":449,"p":"Hippopotas","k":"form","v":[{"id":"f-449-macho","l":"Macho","i":null,"s":null},{"id":"f-449-hembra","l":"Hembra","i":null,"s":null}]},{"d":450,"p":"Hippowdon","k":"form","v":[{"id":"f-450-macho","l":"Macho","i":null,"s":null},{"id":"f-450-hembra","l":"Hembra","i":null,"s":null}]},{"d":479,"p":"Rotom","k":"form","v":[{"id":"f-479-normal","l":"Normal","i":"pm479.icon.png","s":"pm479.s.icon.png"},{"id":"f-479-calor","l":"Calor","i":"pm479.fHEAT.icon.png","s":"pm479.fHEAT.s.icon.png"},{"id":"f-479-lavado","l":"Lavado","i":"pm479.fWASH.icon.png","s":"pm479.fWASH.s.icon.png"},{"id":"f-479-frio","l":"Frío","i":"pm479.fFROST.icon.png","s":"pm479.fFROST.s.icon.png"},{"id":"f-479-ventilador","l":"Ventilador","i":"pm479.fFAN.icon.png","s":"pm479.fFAN.s.icon.png"},{"id":"f-479-corte","l":"Corte","i":"pm479.fMOW.icon.png","s":"pm479.fMOW.s.icon.png"}]},{"d":483,"p":"Dialga","k":"form","v":[{"id":"f-483-normal","l":"Forma Normal","i":"pm483.icon.png","s":"pm483.s.icon.png"},{"id":"f-483-origen","l":"Forma Origen","i":"pm483.fORIGIN.icon.png","s":"pm483.fORIGIN.s.icon.png"}]},{"d":484,"p":"Palkia","k":"form","v":[{"id":"f-484-normal","l":"Forma Normal","i":"pm484.icon.png","s":"pm484.s.icon.png"},{"id":"f-484-origen","l":"Forma Origen","i":"pm484.fORIGIN.icon.png","s":"pm484.fORIGIN.s.icon.png"}]},{"d":487,"p":"Giratina","k":"form","v":[{"id":"f-487-modificada","l":"Forma Modificada","i":"pm487.fALTERED.icon.png","s":"pm487.fALTERED.s.icon.png"},{"id":"f-487-origen","l":"Forma Origen","i":"pm487.fORIGIN.icon.png","s":"pm487.fORIGIN.s.icon.png"}]},{"d":492,"p":"Shaymin","k":"form","v":[{"id":"f-492-tierra","l":"Forma Tierra","i":"pm492.fLAND.icon.png","s":"pm492.fLAND.s.icon.png"},{"id":"f-492-cielo","l":"Forma Cielo","i":"pm492.fSKY.icon.png","s":"pm492.fSKY.s.icon.png"}]},{"d":521,"p":"Unfezant","k":"form","v":[{"id":"f-521-macho","l":"Macho","i":null,"s":null},{"id":"f-521-hembra","l":"Hembra","i":null,"s":null}]},{"d":550,"p":"Basculin","k":"form","v":[{"id":"f-550-roja","l":"Raya Roja","i":"pm550.fRED_STRIPED.icon.png","s":"pm550.fRED_STRIPED.s.icon.png"},{"id":"f-550-azul","l":"Raya Azul","i":"pm550.fBLUE_STRIPED.icon.png","s":"pm550.fBLUE_STRIPED.s.icon.png"},{"id":"f-550-blanca","l":"Raya Blanca","i":"pm550.fWHITE_STRIPED.icon.png","s":"pm550.fWHITE_STRIPED.s.icon.png"}]},{"d":585,"p":"Deerling","k":"form","v":[{"id":"f-585-primavera","l":"Primavera","i":"pm585.fSPRING.icon.png","s":"pm585.fSPRING.s.icon.png"},{"id":"f-585-verano","l":"Verano","i":"pm585.fSUMMER.icon.png","s":"pm585.fSUMMER.s.icon.png"},{"id":"f-585-otono","l":"Otoño","i":"pm585.fAUTUMN.icon.png","s":"pm585.fAUTUMN.s.icon.png"},{"id":"f-585-invierno","l":"Invierno","i":"pm585.fWINTER.icon.png","s":"pm585.fWINTER.s.icon.png"}]},{"d":586,"p":"Sawsbuck","k":"form","v":[{"id":"f-586-primavera","l":"Primavera","i":"pm586.fSPRING.icon.png","s":"pm586.fSPRING.s.icon.png"},{"id":"f-586-verano","l":"Verano","i":"pm586.fSUMMER.icon.png","s":"pm586.fSUMMER.s.icon.png"},{"id":"f-586-otono","l":"Otoño","i":"pm586.fAUTUMN.icon.png","s":"pm586.fAUTUMN.s.icon.png"},{"id":"f-586-invierno","l":"Invierno","i":"pm586.fWINTER.icon.png","s":"pm586.fWINTER.s.icon.png"}]},{"d":592,"p":"Frillish","k":"form","v":[{"id":"f-592-macho","l":"Macho (Azul)","i":"pm592.icon.png","s":"pm592.s.icon.png"},{"id":"f-592-hembra","l":"Hembra (Rosa)","i":null,"s":null}]},{"d":593,"p":"Jellicent","k":"form","v":[{"id":"f-593-macho","l":"Macho (Azul)","i":"pm593.icon.png","s":"pm593.s.icon.png"},{"id":"f-593-hembra","l":"Hembra (Rosa)","i":null,"s":null}]},{"d":641,"p":"Tornadus","k":"form","v":[{"id":"f-641-avatar","l":"Forma Avatar","i":"pm641.fINCARNATE.icon.png","s":"pm641.fINCARNATE.s.icon.png"},{"id":"f-641-totem","l":"Forma Tótem","i":"pm641.fTHERIAN.icon.png","s":"pm641.fTHERIAN.s.icon.png"}]},{"d":642,"p":"Thundurus","k":"form","v":[{"id":"f-642-avatar","l":"Forma Avatar","i":"pm642.fINCARNATE.icon.png","s":"pm642.fINCARNATE.s.icon.png"},{"id":"f-642-totem","l":"Forma Tótem","i":"pm642.fTHERIAN.icon.png","s":"pm642.fTHERIAN.s.icon.png"}]},{"d":645,"p":"Landorus","k":"form","v":[{"id":"f-645-avatar","l":"Forma Avatar","i":"pm645.fINCARNATE.icon.png","s":"pm645.fINCARNATE.s.icon.png"},{"id":"f-645-totem","l":"Forma Tótem","i":"pm645.fTHERIAN.icon.png","s":"pm645.fTHERIAN.s.icon.png"}]},{"d":646,"p":"Kyurem","k":"form","v":[{"id":"f-646-normal","l":"Forma Normal","i":null,"s":null},{"id":"f-646-negro","l":"Kyurem Negro","i":"pm646.fBLACK.icon.png","s":"pm646.fBLACK.s.icon.png"},{"id":"f-646-blanco","l":"Kyurem Blanco","i":"pm646.fWHITE.icon.png","s":"pm646.fWHITE.s.icon.png"}]},{"d":647,"p":"Keldeo","k":"form","v":[{"id":"f-647-habitual","l":"Forma Habitual","i":"pm647.fORDINARY.icon.png","s":"pm647.fORDINARY.s.icon.png"},{"id":"f-647-brio","l":"Forma Brío","i":"pm647.fRESOLUTE.icon.png","s":"pm647.fRESOLUTE.s.icon.png"}]},{"d":649,"p":"Genesect","k":"form","v":[{"id":"f-649-normal","l":"Normal","i":null,"s":null},{"id":"f-649-piro","l":"PiroROM","i":"pm649.fBURN.icon.png","s":"pm649.fBURN.s.icon.png"},{"id":"f-649-hidro","l":"HidroROM","i":"pm649.fDOUSE.icon.png","s":"pm649.fDOUSE.s.icon.png"},{"id":"f-649-electro","l":"FulgoROM","i":"pm649.fSHOCK.icon.png","s":"pm649.fSHOCK.s.icon.png"},{"id":"f-649-crio","l":"CrioROM","i":"pm649.fCHILL.icon.png","s":"pm649.fCHILL.s.icon.png"}]},{"d":668,"p":"Pyroar","k":"form","v":[{"id":"f-668-macho","l":"Macho","i":"pm668.icon.png","s":"pm668.s.icon.png"},{"id":"f-668-hembra","l":"Hembra","i":null,"s":null}]},{"d":669,"p":"Flabébé","k":"form","v":[{"id":"f-669-roja","l":"Flor Roja","i":"pm669.fRED.icon.png","s":"pm669.fRED.s.icon.png"},{"id":"f-669-amarilla","l":"Flor Amarilla","i":"pm669.fYELLOW.icon.png","s":"pm669.fYELLOW.s.icon.png"},{"id":"f-669-naranja","l":"Flor Naranja","i":"pm669.fORANGE.icon.png","s":"pm669.fORANGE.s.icon.png"},{"id":"f-669-azul","l":"Flor Azul","i":"pm669.fBLUE.icon.png","s":"pm669.fBLUE.s.icon.png"},{"id":"f-669-blanca","l":"Flor Blanca","i":"pm669.fWHITE.icon.png","s":"pm669.fWHITE.s.icon.png"}]},{"d":670,"p":"Floette","k":"form","v":[{"id":"f-670-roja","l":"Flor Roja","i":"pm670.fRED.icon.png","s":"pm670.fRED.s.icon.png"},{"id":"f-670-amarilla","l":"Flor Amarilla","i":"pm670.fYELLOW.icon.png","s":"pm670.fYELLOW.s.icon.png"},{"id":"f-670-naranja","l":"Flor Naranja","i":"pm670.fORANGE.icon.png","s":"pm670.fORANGE.s.icon.png"},{"id":"f-670-azul","l":"Flor Azul","i":"pm670.fBLUE.icon.png","s":"pm670.fBLUE.s.icon.png"},{"id":"f-670-blanca","l":"Flor Blanca","i":"pm670.fWHITE.icon.png","s":"pm670.fWHITE.s.icon.png"}]},{"d":671,"p":"Florges","k":"form","v":[{"id":"f-671-roja","l":"Flor Roja","i":"pm671.fRED.icon.png","s":"pm671.fRED.s.icon.png"},{"id":"f-671-amarilla","l":"Flor Amarilla","i":"pm671.fYELLOW.icon.png","s":"pm671.fYELLOW.s.icon.png"},{"id":"f-671-naranja","l":"Flor Naranja","i":"pm671.fORANGE.icon.png","s":"pm671.fORANGE.s.icon.png"},{"id":"f-671-azul","l":"Flor Azul","i":"pm671.fBLUE.icon.png","s":"pm671.fBLUE.s.icon.png"},{"id":"f-671-blanca","l":"Flor Blanca","i":"pm671.fWHITE.icon.png","s":"pm671.fWHITE.s.icon.png"}]},{"d":676,"p":"Furfrou","k":"form","v":[{"id":"f-676-salvaje","l":"Forma Salvaje","i":"pm676.fNATURAL.icon.png","s":"pm676.fNATURAL.s.icon.png"},{"id":"f-676-corazon","l":"Corte Corazón","i":"pm676.fHEART.icon.png","s":"pm676.fHEART.s.icon.png"},{"id":"f-676-estrella","l":"Corte Estrella","i":"pm676.fSTAR.icon.png","s":"pm676.fSTAR.s.icon.png"},{"id":"f-676-rombo","l":"Corte Rombo","i":"pm676.fDIAMOND.icon.png","s":"pm676.fDIAMOND.s.icon.png"},{"id":"f-676-senorita","l":"Corte Señorita","i":"pm676.fDEBUTANTE.icon.png","s":"pm676.fDEBUTANTE.s.icon.png"},{"id":"f-676-dama","l":"Corte Dama","i":"pm676.fMATRON.icon.png","s":"pm676.fMATRON.s.icon.png"},{"id":"f-676-caballero","l":"Corte Caballero","i":"pm676.fDANDY.icon.png","s":"pm676.fDANDY.s.icon.png"},{"id":"f-676-aristocrata","l":"Corte Aristócrata","i":"pm676.fLA_REINE.icon.png","s":"pm676.fLA_REINE.s.icon.png"},{"id":"f-676-kabuki","l":"Corte Kabuki","i":"pm676.fKABUKI.icon.png","s":"pm676.fKABUKI.s.icon.png"},{"id":"f-676-faraon","l":"Corte Faraón","i":"pm676.fPHARAOH.icon.png","s":"pm676.fPHARAOH.s.icon.png"}]},{"d":678,"p":"Meowstic","k":"form","v":[{"id":"f-678-macho","l":"Macho","i":"pm678.icon.png","s":"pm678.s.icon.png"},{"id":"f-678-hembra","l":"Hembra","i":null,"s":null}]},{"d":710,"p":"Pumpkaboo","k":"form","v":[{"id":"f-710-pequeno","l":"Pequeño","i":"pm710.fSMALL.icon.png","s":"pm710.fSMALL.s.icon.png"},{"id":"f-710-normal","l":"Normal","i":"pm710.fAVERAGE.icon.png","s":"pm710.fAVERAGE.s.icon.png"},{"id":"f-710-grande","l":"Grande","i":"pm710.fLARGE.icon.png","s":"pm710.fLARGE.s.icon.png"},{"id":"f-710-extragrande","l":"Extragrande","i":"pm710.fSUPER.icon.png","s":"pm710.fSUPER.s.icon.png"}]},{"d":711,"p":"Gourgeist","k":"form","v":[{"id":"f-711-pequeno","l":"Pequeño","i":"pm711.fSMALL.icon.png","s":"pm711.fSMALL.s.icon.png"},{"id":"f-711-normal","l":"Normal","i":"pm711.fAVERAGE.icon.png","s":"pm711.fAVERAGE.s.icon.png"},{"id":"f-711-grande","l":"Grande","i":"pm711.fLARGE.icon.png","s":"pm711.fLARGE.s.icon.png"},{"id":"f-711-extragrande","l":"Extragrande","i":"pm711.fSUPER.icon.png","s":"pm711.fSUPER.s.icon.png"}]},{"d":718,"p":"Zygarde","k":"form","v":[{"id":"f-718-10","l":"Forma al 10 %","i":"pm718.fTEN_PERCENT.icon.png","s":"pm718.fTEN_PERCENT.s.icon.png"},{"id":"f-718-50","l":"Forma al 50 %","i":"pm718.fFIFTY_PERCENT.icon.png","s":"pm718.fFIFTY_PERCENT.s.icon.png"},{"id":"f-718-completo","l":"Forma Completa (100 %)","i":"pm718.fCOMPLETE.icon.png","s":"pm718.fCOMPLETE.s.icon.png"}]},{"d":720,"p":"Hoopa","k":"form","v":[{"id":"f-720-contenido","l":"Hoopa Contenido","i":"pm720.fCONFINED.icon.png","s":null},{"id":"f-720-desatado","l":"Hoopa Desatado","i":"pm720.fUNBOUND.icon.png","s":null}]},{"d":741,"p":"Oricorio","k":"form","v":[{"id":"f-741-apasionado","l":"Estilo Apasionado","i":"pm741.fBAILE.icon.png","s":"pm741.fBAILE.s.icon.png"},{"id":"f-741-animado","l":"Estilo Animado","i":"pm741.fPOMPOM.icon.png","s":"pm741.fPOMPOM.s.icon.png"},{"id":"f-741-placido","l":"Estilo Plácido","i":"pm741.fPAU.icon.png","s":"pm741.fPAU.s.icon.png"},{"id":"f-741-refinado","l":"Estilo Refinado","i":"pm741.fSENSU.icon.png","s":"pm741.fSENSU.s.icon.png"}]},{"d":744,"p":"Rockruff","k":"form","v":[{"id":"f-744-normal","l":"Forma Normal","i":"pm744.icon.png","s":"pm744.s.icon.png"},{"id":"f-744-crepuscular","l":"Crepuscular (Dusk)","i":"pm744.fDUSK.icon.png","s":"pm744.fDUSK.s.icon.png"}]},{"d":745,"p":"Lycanroc","k":"form","v":[{"id":"f-745-diurno","l":"Forma Diurna","i":"pm745.fMIDDAY.icon.png","s":"pm745.fMIDDAY.s.icon.png"},{"id":"f-745-nocturno","l":"Forma Nocturna","i":"pm745.fMIDNIGHT.icon.png","s":"pm745.fMIDNIGHT.s.icon.png"},{"id":"f-745-crepuscular","l":"Forma Crepuscular","i":"pm745.fDUSK.icon.png","s":"pm745.fDUSK.s.icon.png"}]},{"d":774,"p":"Minior","k":"form","v":[{"id":"f-774-rojo","l":"Núcleo Rojo","i":null,"s":null},{"id":"f-774-naranja","l":"Núcleo Naranja","i":null,"s":null},{"id":"f-774-amarillo","l":"Núcleo Amarillo","i":null,"s":null},{"id":"f-774-verde","l":"Núcleo Verde","i":null,"s":null},{"id":"f-774-azul","l":"Núcleo Azul","i":null,"s":null},{"id":"f-774-anil","l":"Núcleo Añil","i":null,"s":null},{"id":"f-774-violeta","l":"Núcleo Violeta","i":null,"s":null}]},{"d":800,"p":"Necrozma","k":"form","v":[{"id":"f-800-normal","l":"Forma Normal","i":"pm800.icon.png","s":"pm800.s.icon.png"},{"id":"f-800-melena","l":"Melena Crepuscular","i":"pm800.fDUSK_MANE.icon.png","s":"pm800.fDUSK_MANE.s.icon.png"},{"id":"f-800-alas","l":"Alas del Alba","i":"pm800.fDAWN_WINGS.icon.png","s":"pm800.fDAWN_WINGS.s.icon.png"},{"id":"f-800-ultra","l":"Ultra Necrozma","i":null,"s":null}]},{"d":849,"p":"Toxtricity","k":"form","v":[{"id":"f-849-aguda","l":"Forma Aguda","i":"pm849.fAMPED.icon.png","s":"pm849.fAMPED.s.icon.png"},{"id":"f-849-grave","l":"Forma Grave","i":"pm849.fLOW_KEY.icon.png","s":"pm849.fLOW_KEY.s.icon.png"}]},{"d":854,"p":"Sinistea","k":"form","v":[{"id":"f-854-falsificada","l":"Forma Falsificada","i":"pm854.fPHONY.icon.png","s":"pm854.fPHONY.s.icon.png"},{"id":"f-854-genuina","l":"Forma Genuina","i":"pm854.fANTIQUE.icon.png","s":"pm854.fANTIQUE.s.icon.png"}]},{"d":855,"p":"Polteageist","k":"form","v":[{"id":"f-855-falsificada","l":"Forma Falsificada","i":"pm855.fPHONY.icon.png","s":"pm855.fPHONY.s.icon.png"},{"id":"f-855-genuina","l":"Forma Genuina","i":"pm855.fANTIQUE.icon.png","s":"pm855.fANTIQUE.s.icon.png"}]},{"d":876,"p":"Indeedee","k":"form","v":[{"id":"f-876-macho","l":"Macho","i":null,"s":null},{"id":"f-876-hembra","l":"Hembra","i":null,"s":null}]},{"d":888,"p":"Zacian","k":"form","v":[{"id":"f-888-guerrero","l":"Guerrero Avezado","i":"pm888.fHERO.icon.png","s":"pm888.fHERO.s.icon.png"},{"id":"f-888-espada","l":"Espada Suprema","i":"pm888.fCROWNED_SWORD.icon.png","s":"pm888.fCROWNED_SWORD.s.icon.png"}]},{"d":889,"p":"Zamazenta","k":"form","v":[{"id":"f-889-guerrero","l":"Guerrero Avezado","i":"pm889.fHERO.icon.png","s":"pm889.fHERO.s.icon.png"},{"id":"f-889-escudo","l":"Escudo Supremo","i":"pm889.fCROWNED_SHIELD.icon.png","s":"pm889.fCROWNED_SHIELD.s.icon.png"}]},{"d":892,"p":"Urshifu","k":"form","v":[{"id":"f-892-brusco","l":"Estilo Brusco","i":"pm892.fSINGLE_STRIKE.icon.png","s":null},{"id":"f-892-fluido","l":"Estilo Fluido","i":"pm892.fRAPID_STRIKE.icon.png","s":null}]},{"d":902,"p":"Basculegion","k":"form","v":[{"id":"f-902-macho","l":"Macho (Rojo)","i":null,"s":null},{"id":"f-902-hembra","l":"Hembra (Blanco)","i":null,"s":null}]},{"d":905,"p":"Enamorus","k":"form","v":[{"id":"f-905-avatar","l":"Forma Avatar","i":"pm905.fINCARNATE.icon.png","s":"pm905.fINCARNATE.s.icon.png"},{"id":"f-905-totem","l":"Forma Tótem","i":"pm905.fTHERIAN.icon.png","s":"pm905.fTHERIAN.s.icon.png"}]},{"d":916,"p":"Oinkologne","k":"form","v":[{"id":"f-916-macho","l":"Macho","i":"pm916.icon.png","s":"pm916.s.icon.png"},{"id":"f-916-hembra","l":"Hembra","i":null,"s":null}]},{"d":925,"p":"Maushold","k":"form","v":[{"id":"f-925-cuatro","l":"Familia de Cuatro","i":"pm925.fFAMILY_OF_FOUR.icon.png","s":"pm925.fFAMILY_OF_FOUR.s.icon.png"},{"id":"f-925-tres","l":"Familia de Tres","i":"pm925.fFAMILY_OF_THREE.icon.png","s":"pm925.fFAMILY_OF_THREE.s.icon.png"}]},{"d":931,"p":"Squawkabilly","k":"form","v":[{"id":"f-931-verde","l":"Plumaje Verde","i":"pm931.fGREEN.icon.png","s":"pm931.fGREEN.s.icon.png"},{"id":"f-931-azul","l":"Plumaje Azul","i":"pm931.fBLUE.icon.png","s":"pm931.fBLUE.s.icon.png"},{"id":"f-931-amarillo","l":"Plumaje Amarillo","i":"pm931.fYELLOW.icon.png","s":"pm931.fYELLOW.s.icon.png"},{"id":"f-931-blanco","l":"Plumaje Blanco","i":"pm931.fWHITE.icon.png","s":"pm931.fWHITE.s.icon.png"}]},{"d":978,"p":"Tatsugiri","k":"form","v":[{"id":"f-978-curvada","l":"Forma Curvada","i":"pm978.fCURLY.icon.png","s":"pm978.fCURLY.s.icon.png"},{"id":"f-978-languida","l":"Forma Lánguida","i":"pm978.fDROOPY.icon.png","s":"pm978.fDROOPY.s.icon.png"},{"id":"f-978-recta","l":"Forma Recta","i":"pm978.fSTRETCHY.icon.png","s":"pm978.fSTRETCHY.s.icon.png"}]},{"d":982,"p":"Dudunsparce","k":"form","v":[{"id":"f-982-dos","l":"Forma Binodular","i":null,"s":null},{"id":"f-982-tres","l":"Forma Trinodular","i":null,"s":null}]},{"d":999,"p":"Gimmighoul","k":"form","v":[{"id":"f-999-andante","l":"Forma Andante","i":"pm999.icon.png","s":"pm999.s.icon.png"},{"id":"f-999-cofre","l":"Forma Cofre","i":null,"s":null}]}];

// All 63 official Alcremie (#869) combinations: 9 Creams × 7 Sweets
const ALCREMIE_CREAMS: readonly [string, string][] = [
  ['vainilla', 'Crema Vainilla'],
  ['rosa', 'Crema Rosa'],
  ['te', 'Crema Té'],
  ['menta', 'Crema Menta'],
  ['limon', 'Crema Limón'],
  ['salada', 'Crema Salada'],
  ['mezcla-rosa', 'Mezcla Rosa'],
  ['mezcla-caramelo', 'Mezcla Caramelo'],
  ['tres-sabores', 'Mezcla Tres Sabores'],
];

const ALCREMIE_SWEETS: readonly [string, string][] = [
  ['fresa', 'Fresa'],
  ['baya', 'Baya'],
  ['corazon', 'Corazón'],
  ['estrella', 'Estrella'],
  ['trebol', 'Trébol'],
  ['flor', 'Flor'],
  ['lazo', 'Lazo'],
];

const ALCREMIE_GROUP: PokemonFormGroup = {
  dexId: 869,
  pokemonName: 'Alcremie',
  kind: 'form',
  variants: ALCREMIE_CREAMS.flatMap(([cSlug, cLabel]) =>
    ALCREMIE_SWEETS.map(([sSlug, sLabel]) => ({
      id: `f-869-${cSlug}-${sSlug}`,
      label: `${cLabel} (${sLabel})`,
      iconFile: null,
      shinyIconFile: null,
    }))
  ),
};

const BASE_FORM_GROUPS: PokemonFormGroup[] = RAW_FORM_GROUPS.map((g) => ({
  dexId: g.d,
  pokemonName: g.p,
  kind: g.k,
  variants: g.v.map((v) => ({
    id: v.id,
    label: v.l,
    regionTag: v.r,
    iconFile: v.i,
    shinyIconFile: v.s,
  })),
}));

const MAGEARNA_GROUP: PokemonFormGroup = {
  dexId: 801,
  pokemonName: 'Magearna',
  kind: 'form',
  variants: [
    {
      id: 'f-801-normal',
      label: 'Forma Normal',
      regionTag: 'normal',
      iconFile: null,
      shinyIconFile: null,
    },
    {
      id: 'f-801-vetusto',
      label: 'Color Vetusto',
      regionTag: 'vetusto',
      iconFile: null,
      shinyIconFile: null,
    },
  ],
};

// Insert Magearna (#801) and Alcremie (#869) in Dex order
const magearnaInsertIdx = BASE_FORM_GROUPS.findIndex(
  (g) => g.kind === 'form' && g.dexId > 801
);
if (magearnaInsertIdx >= 0) {
  BASE_FORM_GROUPS.splice(magearnaInsertIdx, 0, MAGEARNA_GROUP);
} else {
  BASE_FORM_GROUPS.push(MAGEARNA_GROUP);
}

// Insert Alcremie (#869) in Dex order right before Indeedee (#876)
const alcremieInsertIdx = BASE_FORM_GROUPS.findIndex(
  (g) => g.kind === 'form' && g.dexId > 869
);
if (alcremieInsertIdx >= 0) {
  BASE_FORM_GROUPS.splice(alcremieInsertIdx, 0, ALCREMIE_GROUP);
} else {
  BASE_FORM_GROUPS.push(ALCREMIE_GROUP);
}

export const POKEMON_FORM_GROUPS: PokemonFormGroup[] = BASE_FORM_GROUPS;

const FORM_GROUPS_MAP = new Map<number, PokemonFormGroup>(
  POKEMON_FORM_GROUPS.map((g) => [g.dexId, g])
);
export const FORM_GROUPS_BY_DEX: ReadonlyMap<number, PokemonFormGroup> = FORM_GROUPS_MAP;

const FORM_TAG_ALIASES: Readonly<Record<string, string[]>> = {
  combate: ['paldea-combat', 'combat'],
  ardiente: ['paldea-blaze', 'blaze'],
  acuatica: ['paldea-aqua', 'aqua'],
  alolan: ['alola'],
  galarian: ['galar'],
  hisuian: ['hisui'],
  paldean: ['paldea'],
  ordinary: ['habitual'],
  resolute: ['brio'],
  '10%': ['10'],
  '50%': ['50'],
  '100': ['completo'],
  '100%': ['completo'],
  completa: ['completo'],
  complete: ['completo'],
  ultranecrozma: ['ultra'],
  'ultra-necrozma': ['ultra'],
};

function matchVariantForTag(group: PokemonFormGroup, rawTag: string): PokemonFormVariant | null {
  const norm = normalizeToken(rawTag.replace(/^\/+/, ''));
  if (!norm) return null;
  const candidates = [norm, ...(FORM_TAG_ALIASES[norm] ?? [])];

  for (const cand of candidates) {
    // 1. Exact suffix match on variant.id (e.g. f-128-paldea-blaze -> paldea-blaze, f-741-animado -> animado)
    const bySuffix = group.variants.find((v) => {
      const suffix = normalizeToken(v.id.replace(/^f-\d+-/, ''));
      return suffix === cand;
    });
    if (bySuffix) return bySuffix;

    // 2. Exact match on regionTag (e.g. alola, galar, hisui, paldea)
    const byRegion = group.variants.find(
      (v) => v.regionTag && normalizeToken(v.regionTag) === cand
    );
    if (byRegion) return byRegion;

    // 3. Match on normalized variant label (e.g. "Núcleo Rojo" contains "rojo", "Estilo Animado" contains "animado")
    const byLabel = group.variants.find((v) => {
      const lbl = normalizeToken(v.label);
      return lbl === cand || lbl.split(/[\s()-]+/).includes(cand);
    });
    if (byLabel) return byLabel;
  }
  return null;
}

/**
 * Resolves a Pokédex-styled sprite URL for a specific species + single form tag (e.g. //alola, //galar, //hisui, //paldea).
 * Prefers verified PokéAPI form sprites so regional forms blend seamlessly with the Pokédex sprite art style,
 * falling back to official PoGO icons and finally the base species sprite.
 */
export function getSpeciesFormTagSpriteUrl(dexId: number, tag: string, shiny = false): string {
  const group = FORM_GROUPS_BY_DEX.get(dexId);
  if (!group) return getPokemonSpriteUrl(dexId, shiny);
  const variant = matchVariantForTag(group, tag);
  if (!variant) return getPokemonSpriteUrl(dexId, shiny);
  if (isV4SpritesEnabled()) {
    return getV4FormSpriteUrl(variant.id, shiny);
  }
  const pokeApiUrl = getPokeApiFormSpriteUrl(variant.id, shiny);
  if (pokeApiUrl) return pokeApiUrl;
  const pogoUrl = getFormAssetUrl(variant.iconFile, variant.shinyIconFile, shiny);
  if (pogoUrl) return pogoUrl;
  return getPokemonSpriteUrl(dexId, shiny);
}

/**
 * Resolves the best sprite URL for a Pokédex entry given its active //notes.
 * Prioritizes non-base regional/alternate form notes (e.g. //alola, //galar, //hisui, //paldea)
 * so tagged regional Pokémon automatically display their regional form sprite in Pokédex.
 */
export function getSpeciesSpriteForNotes(
  dexId: number,
  notes: readonly string[],
  shiny = false
): string {
  if (!notes || notes.length === 0) return getPokemonSpriteUrl(dexId, shiny);
  const group = FORM_GROUPS_BY_DEX.get(dexId);
  if (!group) return getPokemonSpriteUrl(dexId, shiny);

  // Prefer the first note that resolves to a distinct (non-base) variant sprite
  for (const note of notes) {
    const variant = matchVariantForTag(group, note);
    if (!variant) continue;
    if (isV4SpritesEnabled()) {
      return getV4FormSpriteUrl(variant.id, shiny);
    }
    const pokeApiUrl = getPokeApiFormSpriteUrl(variant.id, shiny);
    if (pokeApiUrl) return pokeApiUrl;
    const pogoUrl = getFormAssetUrl(variant.iconFile, variant.shinyIconFile, shiny);
    if (pogoUrl && variant.id !== group.variants[0]?.id) return pogoUrl;
  }
  return getPokemonSpriteUrl(dexId, shiny);
}

const NOTE_TO_REGION_NAME: Readonly<Record<string, RegionName>> = {
  kanto: 'Kanto',
  johto: 'Johto',
  hoenn: 'Hoenn',
  sinnoh: 'Sinnoh',
  teselia: 'Teselia',
  unova: 'Teselia',
  kalos: 'Kalos',
  alola: 'Alola',
  alolan: 'Alola',
  galar: 'Galar',
  galarian: 'Galar',
  hisui: 'Hisui',
  hisuian: 'Hisui',
  paldea: 'Paldea',
  paldean: 'Paldea',
  combate: 'Paldea',
  ardiente: 'Paldea',
  acuatica: 'Paldea',
  'paldea-combat': 'Paldea',
  'paldea-blaze': 'Paldea',
  'paldea-aqua': 'Paldea',
};

export interface DexRegionalClassification {
  /** True when the species' native/base region form (e.g. Kanto Mr. Mime) is missing */
  missingBaseForm: boolean;
  /** Distinct alternate regions explicitly requested via //notes (e.g. ['Galar'] for 122,//galar) */
  missingAlternateRegions: RegionName[];
}

/**
 * Classifies whether a Pokédex entry is missing its native region form, only alternate regional form(s),
 * or both. Prevents e.g. `122,//galar` (only missing Galarian Mr. Mime) from penalizing Gen 1 · Kanto completion.
 */
export function classifyDexEntryRegionalStatus(
  dexId: number,
  baseRegion: RegionName,
  notes: readonly string[] | undefined
): DexRegionalClassification {
  const group = FORM_GROUPS_BY_DEX.get(dexId);
  if (!group || group.kind !== 'regional' || !notes || notes.length === 0) {
    return { missingBaseForm: true, missingAlternateRegions: [] };
  }

  const validAltRegions = new Set<RegionName>();
  for (const v of group.variants.slice(1)) {
    if (v.regionTag) {
      const mapped = NOTE_TO_REGION_NAME[normalizeToken(v.regionTag)];
      if (mapped && mapped !== baseRegion) validAltRegions.add(mapped);
    }
  }
  if (validAltRegions.size === 0) {
    return { missingBaseForm: true, missingAlternateRegions: [] };
  }

  const baseNorm = normalizeToken(baseRegion);
  let explicitBase = false;
  const altFound: RegionName[] = [];

  for (const raw of notes) {
    const norm = normalizeToken(raw.replace(/^\/+/, ''));
    if (!norm) continue;
    if (norm === baseNorm || norm === 'normal' || norm === 'base' || norm === 'original') {
      explicitBase = true;
      continue;
    }
    const mapped = NOTE_TO_REGION_NAME[norm];
    if (mapped && mapped === baseRegion) {
      explicitBase = true;
    } else if (mapped && validAltRegions.has(mapped) && !altFound.includes(mapped)) {
      altFound.push(mapped);
    }
  }

  if (altFound.length > 0 && !explicitBase) {
    return { missingBaseForm: false, missingAlternateRegions: altFound };
  }
  return { missingBaseForm: true, missingAlternateRegions: altFound };
}

/** Returns all //note tokens on an entry that belong to a given alternate region (for safe single-region toggling). */
export function isNoteForRegion(note: string, targetRegion: RegionName): boolean {
  const norm = normalizeToken(note.replace(/^\/+/, ''));
  return NOTE_TO_REGION_NAME[norm] === targetRegion;
}

export interface LiveRegionalFormAddition {
  dexId: number;
  pokemonName: string;
  baseRegionTag: string;
  regionTag: string;
  label?: string;
  variantId?: string;
  iconFile?: string | null;
  shinyIconFile?: string | null;
  pokeapiSpriteId?: string;
}

/**
 * Merges live-catalog regional & alternate form additions into POKEMON_FORM_GROUPS & FORM_GROUPS_BY_DEX.
 * When Niantic/Scopely launches a new regional form for an existing Pokémon, it automatically appears
 * under Formas -> Regionales and classifies properly under its destination region (+N reg.) in Pokédex!
 */
export function applyLiveFormGroupsPatch(
  groupAdditions?: readonly PokemonFormGroup[],
  regionalAdditions?: readonly LiveRegionalFormAddition[]
): number {
  let changes = 0;

  if (Array.isArray(regionalAdditions)) {
    for (const r of regionalAdditions) {
      if (!r || !Number.isInteger(r.dexId) || r.dexId <= 0 || !r.regionTag?.trim()) continue;
      const cleanTag = r.regionTag.trim().toLowerCase();
      const variantId = r.variantId?.trim() || `f-${r.dexId}-${cleanTag}`;
      const capRegion = cleanTag.charAt(0).toUpperCase() + cleanTag.slice(1);
      const variant: PokemonFormVariant = {
        id: variantId,
        label: r.label?.trim() || `Forma de ${capRegion}`,
        regionTag: cleanTag,
        iconFile: r.iconFile ?? null,
        shinyIconFile: r.shinyIconFile ?? null,
      };
      if (r.pokeapiSpriteId?.trim()) {
        POKEAPI_FORM_SPRITE_PATH[variantId] = r.pokeapiSpriteId.trim();
      }
      const existing = FORM_GROUPS_MAP.get(r.dexId);
      if (existing) {
        if (!existing.variants.some((v) => v.id === variant.id)) {
          existing.variants.push(variant);
          changes++;
        }
      } else {
        const baseTag = (r.baseRegionTag || 'normal').trim().toLowerCase();
        const capBase = baseTag.charAt(0).toUpperCase() + baseTag.slice(1);
        const created: PokemonFormGroup = {
          dexId: r.dexId,
          pokemonName: r.pokemonName?.trim() || `#${r.dexId}`,
          kind: 'regional',
          variants: [
            {
              id: `f-${r.dexId}-${baseTag}`,
              label: `Normal (${capBase})`,
              regionTag: baseTag,
              iconFile: null,
              shinyIconFile: null,
            },
            variant,
          ],
        };
        POKEMON_FORM_GROUPS.push(created);
        FORM_GROUPS_MAP.set(created.dexId, created);
        changes++;
      }
    }
  }

  if (Array.isArray(groupAdditions)) {
    for (const g of groupAdditions) {
      if (!g || !Number.isInteger(g.dexId) || g.dexId <= 0 || !Array.isArray(g.variants)) continue;
      const existing = FORM_GROUPS_MAP.get(g.dexId);
      if (existing) {
        for (const v of g.variants) {
          if (v && v.id && !existing.variants.some((x) => x.id === v.id)) {
            existing.variants.push({ ...v });
            changes++;
          }
        }
      } else {
        const created: PokemonFormGroup = {
          dexId: g.dexId,
          pokemonName: g.pokemonName?.trim() || `#${g.dexId}`,
          kind: g.kind === 'regional' ? 'regional' : 'form',
          variants: g.variants
            .filter((v: PokemonFormVariant) => Boolean(v && v.id))
            .map((v: PokemonFormVariant) => ({ ...v })),
        };
        if (created.variants.length > 0) {
          POKEMON_FORM_GROUPS.push(created);
          FORM_GROUPS_MAP.set(created.dexId, created);
          changes++;
        }
      }
    }
  }

  if (changes > 0) {
    POKEMON_FORM_GROUPS.sort((a, b) => a.dexId - b.dexId);
  }
  return changes;
}

const FORM_LABEL_EN_MAP: Readonly<Record<string, string>> = {
  Teselia: 'Unova',
  'Paldea (Combate)': 'Paldea (Combat)',
  'Paldea (Ardiente)': 'Paldea (Blaze)',
  'Paldea (Acuática)': 'Paldea (Aqua)',
  Sol: 'Sunny',
  Lluvia: 'Rainy',
  Hielo: 'Snowy',
  Ataque: 'Attack',
  Defensa: 'Defense',
  Velocidad: 'Speed',
  'Tronco Planta': 'Plant Cloak',
  'Tronco Arena': 'Sandy Cloak',
  'Tronco Basura': 'Trash Cloak',
  Encapuchado: 'Overcast',
  Soleado: 'Sunshine',
  'Mar Oeste (Rosa)': 'West Sea (Pink)',
  'Mar Este (Azul)': 'East Sea (Blue)',
  Macho: 'Male',
  Hembra: 'Female',
  'Macho (Azul)': 'Male (Blue)',
  'Hembra (Rosa)': 'Female (Pink)',
  'Macho (Rojo)': 'Male (Red)',
  'Hembra (Blanco)': 'Female (White)',
  Calor: 'Heat',
  Lavado: 'Wash',
  'Frío': 'Frost',
  Ventilador: 'Fan',
  Corte: 'Mow',
  'Forma Normal': 'Standard Form',
  'Color Vetusto': 'Original Color',
  'Forma Origen': 'Origin Forme',
  'Forma Modificada': 'Altered Forme',
  'Forma Tierra': 'Land Forme',
  'Forma Cielo': 'Sky Forme',
  'Raya Roja': 'Red-Striped',
  'Raya Azul': 'Blue-Striped',
  'Raya Blanca': 'White-Striped',
  Primavera: 'Spring',
  Verano: 'Summer',
  'Otoño': 'Autumn',
  Invierno: 'Winter',
  'Forma Avatar': 'Incarnate Forme',
  'Forma Tótem': 'Therian Forme',
  'Kyurem Negro': 'Black Kyurem',
  'Kyurem Blanco': 'White Kyurem',
  'Forma Habitual': 'Ordinary Form',
  'Forma Brío': 'Resolute Form',
  PiroROM: 'Burn Drive',
  HidroROM: 'Douse Drive',
  FulgoROM: 'Shock Drive',
  CrioROM: 'Chill Drive',
  'Flor Roja': 'Red Flower',
  'Flor Amarilla': 'Yellow Flower',
  'Flor Naranja': 'Orange Flower',
  'Flor Azul': 'Blue Flower',
  'Flor Blanca': 'White Flower',
  'Forma Salvaje': 'Natural Form',
  'Corte Corazón': 'Heart Trim',
  'Corte Estrella': 'Star Trim',
  'Corte Rombo': 'Diamond Trim',
  'Corte Señorita': 'Debutante Trim',
  'Corte Dama': 'Matron Trim',
  'Corte Caballero': 'Dandy Trim',
  'Corte Aristócrata': 'La Reine Trim',
  'Corte Kabuki': 'Kabuki Trim',
  'Corte Faraón': 'Pharaoh Trim',
  'Pequeño': 'Small',
  Grande: 'Large',
  Extragrande: 'Super',
  'Forma al 10 %': '10% Forme',
  'Forma al 50 %': '50% Forme',
  'Forma Completa (100 %)': 'Complete Forme (100%)',
  'Hoopa Contenido': 'Hoopa Confined',
  'Hoopa Desatado': 'Hoopa Unbound',
  'Estilo Apasionado': 'Baile Style',
  'Estilo Animado': 'Pom-Pom Style',
  'Estilo Plácido': "Pa'u Style",
  'Estilo Refinado': 'Sensu Style',
  'Crepuscular (Dusk)': 'Dusk Form',
  'Forma Diurna': 'Midday Form',
  'Forma Nocturna': 'Midnight Form',
  'Forma Crepuscular': 'Dusk Form',
  'Núcleo Rojo': 'Red Core',
  'Núcleo Naranja': 'Orange Core',
  'Núcleo Amarillo': 'Yellow Core',
  'Núcleo Verde': 'Green Core',
  'Núcleo Azul': 'Blue Core',
  'Núcleo Añil': 'Indigo Core',
  'Núcleo Violeta': 'Violet Core',
  'Melena Crepuscular': 'Dusk Mane',
  'Alas del Alba': 'Dawn Wings',
  'Ultra Necrozma': 'Ultra Necrozma',
  'Forma Aguda': 'Amped Form',
  'Forma Grave': 'Low Key Form',
  'Forma Falsificada': 'Phony Form',
  'Forma Genuina': 'Antique Form',
  'Guerrero Avezado': 'Hero of Many Battles',
  'Espada Suprema': 'Crowned Sword',
  'Escudo Supremo': 'Crowned Shield',
  'Estilo Brusco': 'Single Strike Style',
  'Estilo Fluido': 'Rapid Strike Style',
  'Familia de Cuatro': 'Family of Four',
  'Familia de Tres': 'Family of Three',
  'Plumaje Verde': 'Green Plumage',
  'Plumaje Azul': 'Blue Plumage',
  'Plumaje Amarillo': 'Yellow Plumage',
  'Plumaje Blanco': 'White Plumage',
  'Forma Curvada': 'Curly Form',
  'Forma Lánguida': 'Droopy Form',
  'Forma Recta': 'Stretchy Form',
  'Forma Binodular': 'Two-Segment Form',
  'Forma Trinodular': 'Three-Segment Form',
  'Forma Andante': 'Roaming Form',
  'Forma Cofre': 'Chest Form',
};

const ALCREMIE_CREAM_EN: Readonly<Record<string, string>> = {
  'Crema Vainilla': 'Vanilla Cream',
  'Crema Rosa': 'Ruby Cream',
  'Crema Té': 'Matcha Cream',
  'Crema Menta': 'Mint Cream',
  'Crema Limón': 'Lemon Cream',
  'Crema Salada': 'Salted Cream',
  'Mezcla Rosa': 'Ruby Swirl',
  'Mezcla Caramelo': 'Caramel Swirl',
  'Mezcla Tres Sabores': 'Rainbow Swirl',
};

const ALCREMIE_SWEET_EN: Readonly<Record<string, string>> = {
  Fresa: 'Strawberry',
  Baya: 'Berry',
  'Corazón': 'Love',
  Estrella: 'Star',
  'Trébol': 'Clover',
  Flor: 'Flower',
  Lazo: 'Ribbon',
};

export function getLocalizedFormLabel(label: string, lang: AppLanguage = 'es'): string {
  if (lang === 'ja') return translateFormVariantLabel(label, 'ja');
  if (lang !== 'en') return label;
  const exact = FORM_LABEL_EN_MAP[label];
  if (exact) return exact;
  if (label.startsWith('Motivo #')) {
    return label.replace(/^Motivo #/, 'Pattern #');
  }
  if (label.startsWith('Forma de ')) {
    const region = label.slice('Forma de '.length);
    return `${region === 'Teselia' ? 'Unova' : region} Form`;
  }
  const alcremieMatch = label.match(/^(.+?)\s+\((.+?)\)$/);
  if (alcremieMatch) {
    const cream = ALCREMIE_CREAM_EN[alcremieMatch[1]];
    const sweet = ALCREMIE_SWEET_EN[alcremieMatch[2]];
    if (cream && sweet) return `${cream} (${sweet})`;
  }
  return label.replace(/\bTeselia\b/g, 'Unova');
}
