import type { AppLanguage } from '../types/appTypes';
import { getAppLanguage } from './es';

const TYPE_ES_TO_EN: Record<string, string> = {
  bicho: 'Bug',
  siniestro: 'Dark',
  dragón: 'Dragon',
  dragon: 'Dragon',
  eléctrico: 'Electric',
  electrico: 'Electric',
  hada: 'Fairy',
  lucha: 'Fighting',
  fuego: 'Fire',
  volador: 'Flying',
  fantasma: 'Ghost',
  planta: 'Grass',
  tierra: 'Ground',
  hielo: 'Ice',
  normal: 'Normal',
  veneno: 'Poison',
  psíquico: 'Psychic',
  psiquico: 'Psychic',
  roca: 'Rock',
  acero: 'Steel',
  agua: 'Water',
};

const MONTH_ES_TO_EN: Record<string, string> = {
  ene: 'Jan',
  feb: 'Feb',
  mar: 'Mar',
  abr: 'Apr',
  may: 'May',
  jun: 'Jun',
  jul: 'Jul',
  ago: 'Aug',
  sep: 'Sep',
  oct: 'Oct',
  nov: 'Nov',
  dic: 'Dec',
};

const TYPE_ES_TO_JA: Record<string, string> = {
  bicho: 'むし',
  siniestro: 'あく',
  dragón: 'ドラゴン',
  dragon: 'ドラゴン',
  eléctrico: 'でんき',
  electrico: 'でんき',
  hada: 'フェアリー',
  lucha: 'かくとう',
  fuego: 'ほのお',
  volador: 'ひこう',
  fantasma: 'ゴースト',
  planta: 'くさ',
  tierra: 'じめん',
  hielo: 'こおり',
  normal: 'ノーマル',
  veneno: 'どく',
  psíquico: 'エスパー',
  psiquico: 'エスパー',
  roca: 'いわ',
  acero: 'はがね',
  agua: 'みず',
};

const MONTH_ES_TO_JA: Record<string, string> = {
  ene: '1月',
  feb: '2月',
  mar: '3月',
  abr: '4月',
  may: '5月',
  jun: '6月',
  jul: '7月',
  ago: '8月',
  sep: '9月',
  oct: '10月',
  nov: '11月',
  dic: '12月',
};

export function translatePokemonTypeName(typeEs: string, lang?: AppLanguage): string {
  const effective = lang ?? getAppLanguage();
  const key = typeEs.trim().toLowerCase();
  if (effective === 'ja') return TYPE_ES_TO_JA[key] ?? typeEs;
  if (effective !== 'en') return typeEs;
  return TYPE_ES_TO_EN[key] ?? typeEs;
}

export function translateDateRangeText(raw: string, lang?: AppLanguage): string {
  const effective = lang ?? getAppLanguage();
  if (!raw || effective === 'es') return raw;
  if (effective === 'ja') {
    return raw
      .replace(/\bPróxima edición\b/gi, '次回開催予定')
      .replace(/\bFecha por confirmar\b/gi, '日程未定')
      .replace(/\bEvento temporal\b/gi, '期間限定イベント')
      .replace(/\bEvento personalizado\b/gi, 'カスタムイベント')
      .replace(/\bEn curso\b/gi, '開催中')
      .replace(/\b(\d+)\s+rotaciones agrupadas\b/gi, '$1件のローテーション')
      .replace(/\b(ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic)\b/gi, (m) => MONTH_ES_TO_JA[m.toLowerCase()] ?? m);
  }
  return raw
    .replace(/\bPróxima edición\b/gi, 'Next edition')
    .replace(/\bFecha por confirmar\b/gi, 'Date TBA')
    .replace(/\bEvento temporal\b/gi, 'Temporary event')
    .replace(/\bEvento personalizado\b/gi, 'Custom event')
    .replace(/\bEn curso\b/gi, 'Live now')
    .replace(/\b(\d+)\s+rotaciones agrupadas\b/gi, '$1 grouped rotations')
    .replace(/\b(ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic)\b/gi, (m) => MONTH_ES_TO_EN[m.toLowerCase()] ?? m);
}

/**
 * Translates Spanish dynamic regional location hints (from static catalog or live D1 manifest)
 * into clean, natural English when the app is set to English.
 */
export function translateRegionalLocationText(raw: string, lang?: AppLanguage): string {
  const effective = lang ?? getAppLanguage();
  if (!raw || effective === 'es') return raw;
  if (effective === 'ja') {
    return raw
      .replace(/\bIncursiones\s*·\s*salvaje muy raro\b/gi, 'レイド・野生（超レア）')
      .replace(/\bIncursiones\b/gi, 'レイド')
      .replace(/\bHuevos de (\d+\s*km)\b/gi, '$1タマゴ')
      .replace(/\bHuevos (\d+\s*km) de Mateo \(Rutas\)/gi, 'マテオの$1タマゴ（ルート）')
      .replace(/\bHuevos (\d+\s*km)\b/gi, '$1タマゴ')
      .replace(/\bHuevos\b/gi, 'タマゴ')
      .replace(/\bRutas Mateo\b/gi, 'マテオルート')
      .replace(/\bRutas\b/gi, 'ルート')
      .replace(/\bInvestigación\b/gi, 'リサーチ')
      .replace(/\bEventos\b/gi, 'イベント')
      .replace(/\bHemisferio Occidental\b/gi, '西半球')
      .replace(/\bHemisferio Oriental\b/gi, '東半球')
      .replace(/\bHemisferio Norte\b/gi, '北半球')
      .replace(/\bHemisferio Sur\b/gi, '南半球')
      .replace(/\bPenínsula Ibérica \(España y Portugal\)/gi, 'イベリア半島（スペイン・ポルトガル）')
      .replace(/\bPenínsula Ibérica\b/gi, 'イベリア半島')
      .replace(/\bAsia Oriental\b/gi, '東アジア')
      .replace(/\bSur de Asia\b/gi, '南アジア')
      .replace(/\bAsia-Pacífico\b/gi, 'アジア太平洋')
      .replace(/\bOriente Medio\b/gi, '中東')
      .replace(/\bEuropa\b/gi, 'ヨーロッパ')
      .replace(/Sudáfrica/gi, '南アフリカ')
      .replace(/África/gi, 'アフリカ')
      .replace(/\bAmérica del Norte|Norteamérica\b/gi, '北米')
      .replace(/\bAmérica del Sur|Sudamérica\b/gi, '南米')
      .replace(/\bCentroamérica\b/gi, '中米')
      .replace(/\bAmérica\b/gi, 'アメリカ大陸')
      .replace(/\bNueva Zelanda\b/gi, 'ニュージーランド')
      .replace(/\bReino Unido\b/gi, 'イギリス')
      .replace(/\bEstados Unidos|EE\.\s*UU\./gi, 'アメリカ')
      .replace(/\bEspaña\b/gi, 'スペイン')
      .replace(/\bFrancia\b/gi, 'フランス')
      .replace(/\bAlemania\b/gi, 'ドイツ')
      .replace(/\bItalia\b/gi, 'イタリア')
      .replace(/\bGrecia\b/gi, 'ギリシャ')
      .replace(/\bEgipto\b/gi, 'エジプト')
      .replace(/Japón/gi, '日本')
      .replace(/\bCorea del Sur\b/gi, '韓国')
      .replace(/Taiwán/gi, '台湾')
      .replace(/\bMéxico\b/gi, 'メキシコ')
      .replace(/Canadá/gi, 'カナダ')
      .replace(/\bBrasil\b/gi, 'ブラジル')
      .replace(/\bAustralia\b/gi, 'オーストラリア')
      .replace(/\bCaribe\b/gi, 'カリブ海')
      .replace(/\bIslas Canarias|Canarias\b/gi, 'カナリア諸島')
      .replace(/Hawái/gi, 'ハワイ')
      .replace(/\bGroenlandia\b/gi, 'グリーンランド')
      .replace(/\bGlobales:/gi, '全世界:')
      .replace(/\bExclusivos:/gi, '地域限定:')
      .replace(/\bOeste \(Rosa\)/gi, 'にしのうみ（ピンク）')
      .replace(/\bEste \(Azul\)/gi, 'ひがしのうみ（青）')
      .replace(/\bEstilo Apasionado\b/gi, 'めらめらスタイル')
      .replace(/\bEstilo Animado\b/gi, 'ぱちぱちスタイル')
      .replace(/\bEstilo Plácido\b/gi, 'ふらふらスタイル')
      .replace(/\bEstilo Refinado\b/gi, 'まいまいスタイル')
      .replace(/\bTeselia\b/gi, 'イッシュ')
      .replace(/\bForma Normal\b/gi, '通常フォルム')
      .replace(/\bForma Alterna\b/gi, '別フォルム')
      .replace(/\s+y\s+|\s+e\s+/g, '・');
  }
  return raw
    .replace(/\bIncursiones\s*·\s*salvaje muy raro\b/gi, 'Raids · very rare wild')
    .replace(/\bIncursiones\b/gi, 'Raids')
    .replace(/\bHuevos de (\d+\s*km)\b/gi, '$1 Eggs')
    .replace(/\bHuevos (\d+\s*km) de Mateo \(Rutas\)/gi, 'Mateo $1 Eggs (Routes)')
    .replace(/\bHuevos (\d+\s*km)\b/gi, '$1 Eggs')
    .replace(/\bHuevos\b/gi, 'Eggs')
    .replace(/\bRutas Mateo\b/gi, 'Mateo Routes')
    .replace(/\bRutas\b/gi, 'Routes')
    .replace(/\bInvestigación\b/gi, 'Research')
    .replace(/\bEventos\b/gi, 'Events')
    .replace(/\btras rotación\b/gi, 'after rotation')
    .replace(/\bEste meridiano Greenwich\b/gi, 'east of Prime Meridian')
    .replace(/\bOeste meridiano Greenwich\b/gi, 'west of Prime Meridian')
    .replace(/\bEste meridiano\b/gi, 'east of Prime Meridian')
    .replace(/\bOeste meridiano\b/gi, 'west of Prime Meridian')
    .replace(/solo evento San Valentín/gi, "Valentine's Day event only")
    .replace(/San Valentín/gi, "Valentine's Day")
    .replace(/\bevolución de\b/gi, 'evolves from')
    .replace(/\by zonas fronterizas\b/gi, '& border areas')
    .replace(/\bNueva York y alrededores\b/gi, 'New York & surrounding area')
    .replace(/\bZonas tropicales\b/gi, 'Tropical regions')
    .replace(/\bislas del Pacífico Sur\b/gi, 'South Pacific islands')
    .replace(/\bIslas de África, Asia, Pacífico, Caribe y Canarias\b/gi, 'African, Asian, Pacific, Caribbean & Canary Islands')
    .replace(/\bAsia Oriental\b/gi, 'East Asia')
    .replace(/\bSur de Asia\b/gi, 'South Asia')
    .replace(/\bSureste de EE\.\s*UU\./gi, 'Southeastern USA')
    .replace(/\bsur de España \(Andalucía\)/gi, 'southern Spain (Andalusia)')
    .replace(/\bsur de Texas\/Florida\b/gi, 'southern Texas/Florida')
    .replace(/\bGlobales:/gi, 'Global:')
    .replace(/\bExclusivos:/gi, 'Exclusive:')
    .replace(/\bOeste \(Rosa\)/gi, 'West Sea (Pink)')
    .replace(/\bEste \(Azul\)/gi, 'East Sea (Blue)')
    .replace(/\bHemisferio Occidental \(oeste del Meridiano\)/gi, 'Western Hemisphere (west of Prime Meridian)')
    .replace(/\bHemisferio Oriental \(este del Meridiano\)/gi, 'Eastern Hemisphere (east of Prime Meridian)')
    .replace(/\bHemisferio Occidental\b/gi, 'Western Hemisphere')
    .replace(/\bHemisferio Oriental\b/gi, 'Eastern Hemisphere')
    .replace(/\bHemisferio Norte\b/gi, 'Northern Hemisphere')
    .replace(/\bHemisferio Sur\b/gi, 'Southern Hemisphere')
    .replace(/\bPenínsula Ibérica \(España y Portugal\)/gi, 'Iberian Peninsula (Spain & Portugal)')
    .replace(/\bPenínsula Ibérica\b/gi, 'Iberian Peninsula')
    .replace(/Europa, Oriente Medio, África e India/gi, 'Europe, Middle East, Africa & India')
    .replace(/Europa, Oriente Medio y África/gi, 'Europe, Middle East & Africa')
    .replace(/Europa\/África\/O\. Medio/gi, 'Europe/Africa/Middle East')
    .replace(/Europa y África/gi, 'Europe & Africa')
    .replace(/\bOriente Medio\b/gi, 'Middle East')
    .replace(/\bEuropa\b/gi, 'Europe')
    .replace(/Sudáfrica/gi, 'South Africa')
    .replace(/África/gi, 'Africa')
    .replace(/\bAmérica del Norte\b/gi, 'North America')
    .replace(/\bNorteamérica\b/gi, 'North America')
    .replace(/\bAmérica del Sur\b/gi, 'South America')
    .replace(/\bSudamérica\b/gi, 'South America')
    .replace(/\bCentroamérica\b/gi, 'Central America')
    .replace(/\bAmérica y Groenlandia\b/gi, 'Americas & Greenland')
    .replace(/\bAmérica\b/gi, 'Americas')
    .replace(/\bAsia-Pacífico\b/gi, 'Asia-Pacific')
    .replace(/\bSudeste Asiático\b/gi, 'Southeast Asia')
    .replace(/\bNueva Zelanda\b/gi, 'New Zealand')
    .replace(/\bReino Unido\b/gi, 'United Kingdom')
    .replace(/\bEstados Unidos\b/gi, 'United States')
    .replace(/\bEE\.\s*UU\./gi, 'USA')
    .replace(/\bSur de EE\.\s*UU\./gi, 'Southern USA')
    .replace(/\bEspaña\b/gi, 'Spain')
    .replace(/\bFrancia\b/gi, 'France')
    .replace(/\bAlemania\b/gi, 'Germany')
    .replace(/\bItalia\b/gi, 'Italy')
    .replace(/\bGrecia\b/gi, 'Greece')
    .replace(/\bEgipto\b/gi, 'Egypt')
    .replace(/Japón/gi, 'Japan')
    .replace(/\bCorea del Sur\b/gi, 'South Korea')
    .replace(/Taiwán/gi, 'Taiwan')
    .replace(/\bMéxico\b/gi, 'Mexico')
    .replace(/Canadá/gi, 'Canada')
    .replace(/\bBrasil\b/gi, 'Brazil')
    .replace(/\bCaribe\b/gi, 'Caribbean')
    .replace(/\bIslas Canarias\b/gi, 'Canary Islands')
    .replace(/\bCanarias\b/gi, 'Canary Islands')
    .replace(/Hawái/gi, 'Hawaii')
    .replace(/\bGroenlandia\b/gi, 'Greenland')
    .replace(/\bPolonia\b/gi, 'Poland')
    .replace(/\bRusia\b/gi, 'Russia')
    .replace(/\bNoruega\b/gi, 'Norway')
    .replace(/\bSuecia\b/gi, 'Sweden')
    .replace(/\bFinlandia\b/gi, 'Finland')
    .replace(/\bIslandia\b/gi, 'Iceland')
    .replace(/\bIrlanda\b/gi, 'Ireland')
    .replace(/\bBélgica\b/gi, 'Belgium')
    .replace(/\bRepública Checa\b/gi, 'Czech Republic')
    .replace(/\bR\.\s*Dominicana\b/gi, 'Dominican Rep.')
    .replace(/\bEmiratos Árabes Unidos\b/gi, 'United Arab Emirates')
    .replace(/\bSingapur\b/gi, 'Singapore')
    .replace(/\bMalasia\b/gi, 'Malaysia')
    .replace(/Panamá/gi, 'Panama')
    .replace(/Perú/gi, 'Peru')
    .replace(/Isla Reunión/gi, 'Réunion Island')
    .replace(/Santa Lucía/gi, 'Saint Lucia')
    .replace(/\bexcepto\b/gi, 'except')
    .replace(/\bSalvaje, Dama, Caballero\b/gi, 'Natural, Matron, Dandy')
    .replace(/\bRombo\b/g, 'Diamond')
    .replace(/\bEstrella\b/g, 'Star')
    .replace(/\bSeñorita\b/g, 'Debutante')
    .replace(/\bFaraón\b/g, 'Pharaoh')
    .replace(/\bAristócrata\b/g, 'La Reine')
    .replace(/\bPluma Verde y Azul\b/gi, 'Green & Blue Plumage')
    .replace(/\bAmarilla\b/g, 'Yellow')
    .replace(/\bBlanca\b/g, 'White')
    .replace(/\bCombate:/g, 'Combat:')
    .replace(/\bArdiente:/g, 'Blaze:')
    .replace(/\bAcuática:/g, 'Aqua:')
    .replace(/\bRoja\b/g, 'Red')
    .replace(/\bAzul\b/g, 'Blue')
    .replace(/\bNaranja\b/g, 'Orange')
    .replace(/\bRaya Roja\b/gi, 'Red-Striped')
    .replace(/\bRaya Azul\b/gi, 'Blue-Striped')
    .replace(/\bEstilo Apasionado\b/gi, 'Baile Style')
    .replace(/\bEstilo Animado\b/gi, 'Pom-Pom Style')
    .replace(/\bEstilo Plácido\b/gi, "Pa'u Style")
    .replace(/\bEstilo Refinado\b/gi, 'Sensu Style')
    .replace(/\bTeselia\b/gi, 'Unova')
    .replace(/\bForma Normal\b/gi, 'Standard Form')
    .replace(/\bForma Alterna\b/gi, 'Alternate Form')
    .replace(/(?:^|\s)\(raras?\)/gi, ' (rare)')
    .replace(/\s+y\s+/g, ' & ')
    .replace(/\s+e\s+/g, ' & ');
}

/**
 * Translates dynamic Spanish event names, section titles, mission tasks, item rewards,
 * bonuses, and form/costume display names to natural English when `lang === 'en'`.
 */
export function translateEventText(raw: string, lang?: AppLanguage): string {
  const effective = lang ?? getAppLanguage();
  if (!raw || effective === 'es') return raw;
  if (effective === 'ja') {
    let outJa = raw
      .replace(/^Tour de Pokémon GO:\s*Alola \(Global\)$/i, 'Pokémon GO Tour：アローラ（グローバル）')
      .replace(/^Área Silvestre \(Formidables \/ Exclusivos\)$/i, 'ワイルドエリア（つよいポケモン / 限定）')
      .replace(/^Rotación activa \(Incursiones, Max y Misiones\)$/i, '開催中のローテーション（レイド・マックス・リサーチ）')
      .replace(/^Rotación activa \(Incursiones y Max\)$/i, '開催中のローテーション（レイド・マックス）')
      .replace(/^Misiones de temporada(?:\s*\(Poképaradas\))?$/i, 'シーズンリサーチ（ポケストップ）')
      .replace(/^Fiestas de Invierno\b/i, 'ウィンターイベント')
      .replace(/^Año Nuevo\b/i, 'お正月イベント')
      .replace(/^Día de la Comunidad Clásico:\s*/i, '復刻コミュニティ・デイ：')
      .replace(/^Día de la Comunidad:\s*/i, 'コミュニティ・デイ：')
      .replace(/^Hora Destacada:\s*/i, 'スポットライトアワー：')
      .replace(/^Hora de Incursiones:\s*/i, 'レイドアワー：')
      .replace(/^Día de Eclosión:\s*/i, 'ふかの日：')
      .replace(/^Día de Incursiones:\s*/i, 'レイド・デイ：')
      .replace(/^Día de Combates Max:\s*/i, 'マックスバトル・デイ：')
      .replace(/^Lunes Max:\s*/i, 'マックスマンデー：')
      .replace(/^Incursiones 5★:\s*/i, '伝説レイド（5★）：')
      .replace(/^Incursiones Oscuras:\s*/i, 'シャドウレイド：')
      .replace(/^Megaincursiones:\s*/i, 'メガレイド：')
      .replace(/\bFormas Tótem\b/gi, 'れいじゅうフォルム')
      .replace(/\bForma Tótem\b/gi, 'れいじゅうフォルム')
      .replace(/\bForma Origen\b/gi, 'オリジンフォルム')
      .replace(/\bFormas Avatar\b/gi, 'けしんフォルム')
      .replace(/\bForma Avatar\b/gi, 'けしんフォルム')
      .replace(/\bDinamax\b/gi, 'ダイマックス')
      .replace(/\bGigamax\b/gi, 'キョダイマックス')
      .replace(/^Estrenos y Disfraces del evento$/i, '初登場・コスチューム')
      .replace(/^Salvaje \(Día de la Comunidad\)$/i, '野生出現（コミュニティ・デイ）')
      .replace(/^Salvaje \(Hora Destacada\)$/i, '野生出現（スポットライトアワー）')
      .replace(/^Salvaje$/i, '野生出現')
      .replace(/^Incursiones destacadas$/i, '注目レイド')
      .replace(/^Incursiones$/i, 'レイドバトル')
      .replace(/^Megaincursiones$/i, 'メガレイド')
      .replace(/^Huevos$/i, 'タマゴ')
      .replace(/^Investigación de campo$/i, 'フィールドリサーチ')
      .replace(/^Investigación temporal$/i, 'タイムチャレンジ')
      .replace(/^Investigación especial$/i, 'スペシャルリサーチ')
      .replace(/^Combates Max$/i, 'マックスバトル')
      .replace(/^Pokémon destacados$/i, '注目ポケモン')
      .replace(/^Encuentro de misión$/i, 'リサーチリワード')
      .replace(/^Misión de temporada \(Poképarada\)$/i, 'シーズンリサーチ（ポケストップ）')
      .replace(/^Disfraz en misión(?: de temporada)?$/i, 'コスチューム（リサーチ）')
      .replace(/^Forma regional en misión$/i, 'リージョンフォーム（リサーチ）')
      .replace(/^Forma regional del evento$/i, 'イベント限定リージョンフォーム')
      .replace(/^Disfraz o estreno del evento$/i, 'イベント衣装 / 初登場')
      .replace(/^(.+?)\s+de Galar$/i, 'ガラル$1')
      .replace(/^(.+?)\s+de Alola$/i, 'アローラ$1')
      .replace(/^(.+?)\s+de Hisui$/i, 'ヒスイ$1')
      .replace(/^(.+?)\s+de Paldea$/i, 'パルデア$1')
      .replace(/\bTeselia\b/gi, 'イッシュ')
      .replace(/^Paso (\d+)\s*·\s*/i, 'ステップ$1 · ')
      .replace(
        /(?:^|(?<=· ))Captura (\d+) Pokémon de tipo ([A-Za-zÁÉÍÓÚáéíóú]+)$/i,
        (_m, n, t) => `${translatePokemonTypeName(t, 'ja')}タイプのポケモンを${n}匹捕まえる`
      )
      .replace(/(?:^|(?<=· ))Captura (\d+) Pokémon potenciados por el clima$/i, '天候ブーストのポケモンを$1匹捕まえる')
      .replace(/(?:^|(?<=· ))Captura (\d+) especies distintas de Pokémon$/i, '異なる種類のポケモンを$1匹捕まえる')
      .replace(/(?:^|(?<=· ))Captura un Pokémon$/i, 'ポケモンを1匹捕まえる')
      .replace(/(?:^|(?<=· ))Captura (\d+) Pokémon$/i, 'ポケモンを$1匹捕まえる')
      .replace(/(?:^|(?<=· ))Gira (\d+) Poképaradas o Gimnasios$/i, 'ポケストップ・ジムを$1個回す')
      .replace(/(?:^|(?<=· ))Gira (\d+) Poképaradas?$/i, 'ポケストップを$1個回す')
      .replace(/(?:^|(?<=· ))Envía (\d+) regalos? con pegatina$/i, 'ステッカー付きギフトを$1個贈る')
      .replace(/(?:^|(?<=· ))Envía (\d+) regalos?(?: a amigos)?$/i, 'ギフトを$1個贈る')
      .replace(/(?:^|(?<=· ))Abre (\d+) regalos?$/i, 'ギフトを$1個開ける')
      .replace(/(?:^|(?<=· ))Da más poder a un Pokémon (\d+) (?:vez|veces)$/i, 'ポケモンを$1回強化する')
      .replace(/(?:^|(?<=· ))Gana una incursión de (\d+)★ o superior$/i, '$1つ星以上のレイドで1回勝つ')
      .replace(/(?:^|(?<=· ))Gana una incursión$/i, 'レイドで1回勝つ')
      .replace(/(?:^|(?<=· ))Gana (\d+) incursiones$/i, 'レイドで$1回勝つ')
      .replace(/(?:^|(?<=· ))Eclosiona un Huevo$/i, 'タマゴを1個かえす')
      .replace(/(?:^|(?<=· ))Eclosiona (\d+) Huevos?$/i, 'タマゴを$1個かえす')
      .replace(/(?:^|(?<=· ))Explora (\d+(?:\.\d+)?) km$/i, '$1km探索する')
      .replace(/(?:^|(?<=· ))Evoluciona un Pokémon$/i, 'ポケモンを1匹進化させる')
      .replace(/(?:^|(?<=· ))Intercambia un Pokémon$/i, 'ポケモンを1匹交換する')
      .replace(/(?:^|(?<=· ))Consigue (\d+) caramelos? caminando con tu compañero$/i, '相棒と歩いてアメを$1個もらう')
      .replace(/(?:^|(?<=· ))Saca una instantánea de un Pokémon salvaje$/i, '野生ポケモンのGOスナップショットを撮る')
      .replace(/(?:^|(?<=· ))Derrota a (\d+) Reclutas del Team GO Rocket$/i, 'GOロケット団したっぱに$1回勝つ')
      .replace(/\bPolvos Estelares\b/gi, 'ほしのすな')
      .replace(/\bCaramelo Raro \+\+/gi, 'ふしぎなアメXL')
      .replace(/\bCaramelo Raro\b/gi, 'ふしぎなアメ')
      .replace(/\bPase de combate prémium\b/gi, 'プレミアムバトルパス')
      .replace(/\bPase de incursión remota\b/gi, 'リモートレイドパス')
      .replace(/\bSuperincubadora\b/gi, 'スーパーふかそうち')
      .replace(/\bIncubadora\b/gi, 'ふかそうち')
      .replace(/\bTrozo Estrella\b/gi, 'ほしのかけら')
      .replace(/\bHuevo Suerte\b/gi, 'しあわせタマゴ')
      .replace(/\bBaya Frambu Dorada\b/gi, 'きんのズリのみ')
      .replace(/\bBaya Pinia Plateada\b/gi, 'ぎんのパイルのみ')
      .replace(/\bBaya Pinia\b/gi, 'パイルのみ')
      .replace(/\bBaya Frambu\b/gi, 'ズリのみ')
      .replace(/\bEstándar del evento\b/gi, 'イベント通常確率')
      .replace(/\bIgual que gratis(?:\s*\(sin entrada especial\))?\b/gi, '無料と同じ')
      .replace(/\bPor confirmar\b/gi, '未定')
      .replace(/\bPX\b/g, 'XP');
    return translateDateRangeText(outJa, 'ja');
  }

  let out = raw
    // Event titles & rotations
    .replace(/^Tour de Pokémon GO:\s*Alola \(Global\)$/i, 'Pokémon GO Tour: Alola (Global)')
    .replace(/^Área Silvestre \(Formidables \/ Exclusivos\)$/i, 'Wild Area (Mighty / Exclusives)')
    .replace(/^Rotación activa \(Incursiones y Max\)$/i, 'Active Rotation (Raids & Max)')
    .replace(/^Fiestas de Invierno\b/i, 'Winter Holiday')
    .replace(/^Año Nuevo\b/i, "New Year's")
    .replace(/^Día de la Comunidad Clásico:\s*/i, 'Community Day Classic: ')
    .replace(/^Día de la Comunidad:\s*/i, 'Community Day: ')
    .replace(/^Hora Destacada:\s*/i, 'Spotlight Hour: ')
    .replace(/^Hora de Incursiones:\s*/i, 'Raid Hour: ')
    .replace(/^Día de Eclosión:\s*/i, 'Hatch Day: ')
    .replace(/^Día de Incursiones:\s*/i, 'Raid Day: ')
    .replace(/^Día de Combates Max:\s*/i, 'Max Battle Day: ')
    .replace(/^Lunes Max:\s*/i, 'Max Monday: ')
    .replace(/^Incursiones 5★:\s*/i, '5★ Raids: ')
    .replace(/^Incursiones Oscuras:\s*/i, 'Shadow Raids: ')
    .replace(/^Megaincursiones:\s*/i, 'Mega Raids: ')
    .replace(/\bFormas Tótem\b/gi, 'Therian Formes')
    .replace(/\bForma Tótem\b/gi, 'Therian Forme')
    .replace(/\bFormas Avatar\b/gi, 'Incarnate Formes')
    .replace(/\bForma Avatar\b/gi, 'Incarnate Forme')
    .replace(/\bDinamax\b/gi, 'Dynamax')
    .replace(/\bGigamax\b/gi, 'Gigantamax')

    // Section titles & subtitles
    .replace(/^Estrenos y Disfraces del evento$/i, 'Event Debuts & Costumes')
    .replace(/^Salvaje \(Día de la Comunidad\)$/i, 'Wild Encounters (Community Day)')
    .replace(/^Salvaje \(Hora Destacada\)$/i, 'Wild Encounters (Spotlight Hour)')
    .replace(/^Salvaje$/i, 'Wild Encounters')
    .replace(/^Incursiones destacadas$/i, 'Featured Raids')
    .replace(/^Incursiones 5★ \(Hora de Incursiones\)$/i, '5★ Raids (Raid Hour)')
    .replace(/^Incursiones 5★ \(Tapus, Solgaleo y Lunala\)$/i, '5★ Raids (Tapus, Solgaleo & Lunala)')
    .replace(/^Incursiones$/i, 'Raids')
    .replace(/^Megaincursiones$/i, 'Mega Raids')
    .replace(/^Huevos \(Día de Eclosión\)$/i, 'Eggs (Hatch Day)')
    .replace(/^Huevos 2 \/ 5 \/ 10 km \(Regionales Alola\)$/i, '2 / 5 / 10 km Eggs (Alola Regionals)')
    .replace(/^Huevos$/i, 'Eggs')
    .replace(/^Investigación de campo$/i, 'Field Research')
    .replace(/^Investigación temporal$/i, 'Timed Research')
    .replace(/^Investigación especial$/i, 'Special Research')
    .replace(/^Combates Max$/i, 'Max Battles')
    .replace(/^Pokémon destacados$/i, 'Featured Pokémon')
    .replace(/^Debuts Shiny, 4 Pikachu de Alola e Investigación$/i, 'Shiny Debuts, 4 Alola Pikachu & Research')
    .replace(/^Hábitat (\d+)\s*·\s*Isla (.+)$/i, 'Habitat $1 · $2 Island')
    .replace(/^Incienso · Unown (.+)$/i, 'Incense · Unown $1')
    .replace(/^Qué sale en cada tarea de Poképaradas \(Nv\. 15\)$/i, 'Encounters by PokéStop task (Lv. 15)')
    .replace(/^Recompensas de tareas de Poképaradas$/i, 'PokéStop Field Research rewards')
    .replace(/^Recompensas por tarea de investigación temporal \(con entrada\)$/i, 'Timed Research task rewards (ticketed)')
    .replace(/^Recompensas por tarea de investigación temporal$/i, 'Timed Research task rewards')
    .replace(/^Recompensas por tarea de investigación especial \(con entrada\)$/i, 'Special Research task rewards (ticketed)')
    .replace(/^Recompensas por tarea de investigación especial$/i, 'Special Research task rewards')
    .replace(/^Nuevas formas\/disfraces destacados \(marcados como Interesa por defecto\)$/i, 'New event forms/costumes (marked Interested by default)')
    .replace(/^Encuentros salvajes durante el evento$/i, 'Wild encounters during the event')
    .replace(/^Jefes de incursión destacados del evento$/i, 'Featured event Raid Bosses')
    .replace(/^Eclosiones destacadas durante el evento$/i, 'Featured event Egg hatches')
    .replace(/^Eclosiones con probabilidad variocolor potenciada$/i, 'Boosted Shiny Egg hatches')
    .replace(/^Jefes Dinamax \/ Gigamax destacados$/i, 'Featured Dynamax / Gigantamax bosses')
    .replace(/^Aparición masiva durante 1 hora$/i, 'Mass spawns for 1 hour')
    .replace(/^Ratio variocolor potenciado 1\/25 durante el evento$/i, 'Boosted 1/25 Shiny odds during event')
    .replace(/^Ratio variocolor 1\/20 en todas las incursiones legendarias$/i, '1/20 Shiny odds in all Legendary Raids')
    .replace(/^Ratio variocolor 1\/64 en Megaincursiones$/i, '1/64 Shiny odds in Mega Raids')
    .replace(/^Ratio variocolor 1\/20 en Incursiones 5★$/i, '1/20 Shiny odds in 5★ Raids')
    .replace(/^Ratio variocolor 1\/20 durante 18:00–19:00$/i, '1/20 Shiny odds from 6:00–7:00 PM')
    .replace(/^Cada letra sincronizada con tu lista de Unown \(potenciadas con entrada\)$/i, 'Each letter synced with your Unown list (boosted with ticket)')

    // Entry subtitles & species forms/costumes
    .replace(/^Encuentro de misión$/i, 'Research encounter')
    .replace(/^Disfraz en misión$/i, 'Costume in research')
    .replace(/^Forma regional en misión$/i, 'Regional form in research')
    .replace(/^Forma regional del evento$/i, 'Event regional form')
    .replace(/^Disfraz o estreno del evento$/i, 'Event costume / debut')
    .replace(/^Incursión del evento \(disfraz\/especial\)$/i, 'Event raid (costume/special)')
    .replace(/^Estreno del evento$/i, 'Event debut')
    .replace(/^(.+?)\s+de Paldea\s+\(Atuendo invernal\)$/i, 'Paldean $1 (Winter Attire)')
    .replace(/^(.+?)\s+de Paldea\s+\(Atuendo festivo\)$/i, 'Paldean $1 (Holiday Attire)')
    .replace(/^(.+?)\s+\(Atuendo invernal\)$/i, '$1 (Winter Attire)')
    .replace(/^(.+?)\s+\(Atuendo festivo\)$/i, '$1 (Holiday Attire)')
    .replace(/^(.+?)\s+\(Gorro festivo\)$/i, '$1 (Holiday Hat)')
    .replace(/^(.+?)\s+\(Gorro de fiesta\)$/i, '$1 (Party Hat)')
    .replace(/^(.+?)\s+\(Lazo festivo\)$/i, '$1 (Holiday Ribbon)')
    .replace(/^(.+?)\s+\(Gorra de Elio\)$/i, "$1 (Elio's Cap)")
    .replace(/^(.+?)\s+\(Gorro de Selene\)$/i, "$1 (Selene's Beanie)")
    .replace(/^(.+?)\s+\(Sombrero de Elio\)$/i, "$1 (Elio's Hat)")
    .replace(/^(.+?)\s+\(Sombrero de Selene\)$/i, "$1 (Selene's Hat)")
    .replace(/^(.+?)\s+\(Forma Crepuscular\)$/i, '$1 (Dusk Form)')
    .replace(/^(.+?)\s+de Galar$/i, 'Galarian $1')
    .replace(/^(.+?)\s+de Alola$/i, 'Alolan $1')
    .replace(/^(.+?)\s+de Hisui$/i, 'Hisuian $1')
    .replace(/^(.+?)\s+de Paldea$/i, 'Paldean $1')
    .replace(/\bTeselia\b/gi, 'Unova')

    // Mission tasks (Spanish -> English)
    .replace(/^Misión por confirmar$/i, 'Task TBA')
    .replace(/^Paso (\d+)\s*·\s*/i, 'Step $1 · ')
    .replace(/^Ruta:\s*/i, 'Path: ')
    .replace(
      /(?:^|(?<=· )|(?<=Path: ))Captura (\d+) Pokémon de tipo ([A-Za-zÁÉÍÓÚáéíóú]+) o ([A-Za-zÁÉÍÓÚáéíóú]+)$/i,
      (_m, n, t1, t2) =>
        `Catch ${n} ${translatePokemonTypeName(t1, 'en')}- or ${translatePokemonTypeName(t2, 'en')}-type Pokémon`
    )
    .replace(
      /(?:^|(?<=· )|(?<=Path: ))Captura (\d+) Pokémon de tipo ([A-Za-zÁÉÍÓÚáéíóú]+)$/i,
      (_m, n, t) => `Catch ${n} ${translatePokemonTypeName(t, 'en')}-type Pokémon`
    )
    .replace(/(?:^|(?<=· )|(?<=Path: ))Captura (\d+) Pokémon en equipo$/i, 'Catch $1 Pokémon while in a Party')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Captura (\d+) Pokémon potenciados por el clima$/i, 'Catch $1 Weather Boosted Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Captura (\d+) especies distintas de Pokémon$/i, 'Catch $1 different species of Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Captura un Pokémon$/i, 'Catch a Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Captura (\d+) Pokémon$/i, 'Catch $1 Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Captura (\d+) (.+)$/i, 'Catch $1 $2')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gira una Poképarada o Gimnasio$/i, 'Spin a PokéStop or Gym')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gira (\d+) Poképaradas o Gimnasios$/i, 'Spin $1 PokéStops or Gyms')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gira (\d+) Poképaradas?$/i, 'Spin $1 PokéStops')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gira Poképaradas$/i, 'Spin PokéStops')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Envía (\d+) regalos? con pegatina$/i, 'Send $1 Gifts with a sticker')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Envía (\d+) regalos? a amigos$/i, 'Send $1 Gifts to friends')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Envía (\d+) regalos?$/i, 'Send $1 Gifts')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Abre (\d+) regalos?$/i, 'Open $1 Gifts')
    .replace(
      /(?:^|(?<=· )|(?<=Path: ))Da más poder a Pokémon de tipo ([A-Za-zÁÉÍÓÚáéíóú]+) (\d+) (?:vez|veces)$/i,
      (_m, t, n) => `Power up ${translatePokemonTypeName(t, 'en')}-type Pokémon ${n} times`
    )
    .replace(/(?:^|(?<=· )|(?<=Path: ))Da más poder a un Pokémon (\d+) (?:vez|veces)$/i, 'Power up Pokémon $1 times')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gana una incursión de (\d+)★ o superior$/i, 'Win a $1-star or higher raid')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gana una incursión$/i, 'Win a raid')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gana (\d+) incursiones$/i, 'Win $1 raids')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Combate en una incursión$/i, 'Battle in a raid')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Combate en (\d+) incursiones$/i, 'Battle in $1 raids')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gana un Combate Max$/i, 'Win a Max Battle')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Gana (\d+) Combates? Max$/i, 'Win $1 Max Battles')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Eclosiona un Huevo$/i, 'Hatch an Egg')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Eclosiona (\d+) Huevos?$/i, 'Hatch $1 Eggs')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Explora (\d+(?:\.\d+)?) km$/i, 'Explore $1 km')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Lanza bolas curvas$/i, 'Throw Curveballs')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Usa (\d+) bayas? Pinia para capturar Pokémon$/i, 'Use $1 Pinap Berries to help catch Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Usa (\d+) bayas? Frambu para capturar Pokémon$/i, 'Use $1 Razz Berries to help catch Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Usa (\d+) bayas? para capturar Pokémon$/i, 'Use $1 Berries to help catch Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Usa bayas para capturar Pokémon$/i, 'Use Berries to catch Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Evoluciona un Pokémon$/i, 'Evolve a Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Evoluciona (\d+) Pokémon$/i, 'Evolve $1 Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Intercambia un Pokémon$/i, 'Trade a Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Intercambia (\d+) Pokémon$/i, 'Trade $1 Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Consigue (\d+) caramelos? caminando con tu compañero$/i, 'Earn $1 Candies walking with your buddy')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Consigue (\d+) corazones? con tu compañero$/i, 'Earn $1 Hearts with your buddy')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Saca una instantánea de un Pokémon salvaje$/i, 'Take a snapshot of a wild Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Saca (\d+) instantáneas? de Pokémon salvajes$/i, 'Take $1 snapshots of wild Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Derrota a (\d+) Reclutas del Team GO Rocket$/i, 'Defeat $1 Team GO Rocket Grunts')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Purifica (\d+) Pokémon oscuros$/i, 'Purify $1 Shadow Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Transfiere (\d+) Pokémon$/i, 'Transfer $1 Pokémon')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Consigue ([\d,]+) Polvos Estelares$/i, 'Earn $1 Stardust')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Consigue ([\d,]+) PX$/i, 'Earn $1 XP')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Completa (\d+) tareas de investigación de campo$/i, 'Complete $1 Field Research tasks')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Usa un Incienso$/i, 'Use an Incense')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Haz un nuevo amigo$/i, 'Make a new friend')
    .replace(/(?:^|(?<=· )|(?<=Path: ))Juega con tu compañero$/i, 'Play with your buddy')

    // Item rewards & bonuses
    .replace(/^Megaenergía de (.+?)(\s*×\s*[\d,]+)?$/i, '$1 Mega Energy$2')
    .replace(/\bPolvos Estelares\b/gi, 'Stardust')
    .replace(/\bCaramelo Raro \+\+/gi, 'Rare Candy XL')
    .replace(/\bCaramelo Raro\b/gi, 'Rare Candy')
    .replace(/\bPase de combate prémium\b/gi, 'Premium Battle Pass')
    .replace(/\bPase de incursión remota\b/gi, 'Remote Raid Pass')
    .replace(/\bSuperincubadora\b/gi, 'Super Incubator')
    .replace(/\bIncubadora\b/gi, 'Incubator')
    .replace(/\bTrozo Estrella\b/gi, 'Star Piece')
    .replace(/\bHuevo Suerte\b/gi, 'Lucky Egg')
    .replace(/\bBaya Frambu Dorada\b/gi, 'Golden Razz Berry')
    .replace(/\bBaya Pinia Plateada\b/gi, 'Silver Pinap Berry')
    .replace(/\bBaya Pinia\b/gi, 'Pinap Berry')
    .replace(/\bBaya Frambu\b/gi, 'Razz Berry')
    .replace(/\bBaya Latano\b/gi, 'Nanab Berry')
    .replace(/\bSuper Ball\b/gi, 'Great Ball')
    .replace(/\bMT élite rápido\b/gi, 'Elite Fast TM')
    .replace(/\bMT élite cargado\b/gi, 'Elite Charged TM')
    .replace(/\bMT ataque rápido\b/gi, 'Fast TM')
    .replace(/\bMT ataque cargado\b/gi, 'Charged TM')
    .replace(/\bPX por captura\b/gi, 'Catch XP')
    .replace(/\bPolvos Estelares por captura\b/gi, 'Catch Stardust')
    .replace(/\bCaramelos por captura\b/gi, 'Catch Candy')
    .replace(/\bCaramelos por transferencia\b/gi, 'Transfer Candy')
    .replace(/\bPX por evolución\b/gi, 'Evolution XP')
    .replace(/\bMayor aparición salvaje\b/gi, 'Increased Wild Spawns')
    .replace(/\b1\/2 distancia de eclosión al incubar Huevos durante el evento\b/gi, '1/2 Egg Hatch Distance during the event')
    .replace(/\b1\/2 distancia de eclosión de Huevos\b/gi, '1/2 Egg Hatch Distance')
    .replace(/\b1\/4 distancia de eclosión de Huevos\b/gi, '1/4 Egg Hatch Distance')
    .replace(/\bIncienso de 3 horas\b/gi, '3-hour Incense')
    .replace(/\bMódulos Cebo de 3 horas\b/gi, '3-hour Lure Modules')
    .replace(/\bMódulos Cebo de 1 hora\b/gi, '1-hour Lure Modules')
    .replace(/\b1 intercambio especial adicional al día\b/gi, '1 additional Special Trade per day')
    .replace(/\bEstándar del evento\b/gi, 'Standard event odds')
    .replace(/Igual que gratis \(sin entrada especial\)/gi, 'Same as free (no special ticket)')
    .replace(/\bIgual que gratis\b/gi, 'Same as free')
    .replace(/\bPor confirmar\b/gi, 'TBA')
    .replace(/\b1\/20 en 5★ · 1\/64 en Megas y Oscuras\b/gi, '1/20 in 5★ · 1/64 in Mega & Shadow')
    .replace(/\b1\/20 en 5★ · 1\/64 en Megas\b/gi, '1/20 in 5★ · 1/64 in Megas')
    .replace(/1\/25 \(Día de la Comunidad\)/gi, '1/25 (Community Day)')
    .replace(/\bPX\b/g, 'XP');

  out = translateDateRangeText(out, 'en');
  return out;
}

/**
 * Unified costume name translator (ES / EN / JA) used by CostumesPanel, TradeMatchPanel,
 * and ShundosPanel so Japanese and English never leak raw Spanish costume labels.
 */
export function translateCostumeName(raw: string, lang: AppLanguage): string {
  if (lang === 'es' || !raw) return raw;
  const en = raw
    .replace(/(\d+)\.(?:º|er)(?=\s|$)/gi, '$1th')
    .replace(/\b1th\b/g, '1st')
    .replace(/\b2th\b/g, '2nd')
    .replace(/\b3th\b/g, '3rd')
    .replace(/\bAniversario\b/gi, 'Anniversary')
    .replace(/\bAño Nuevo\b/gi, 'New Year')
    .replace(/\bNavidad\b/gi, 'Holiday')
    .replace(/\bPrimavera\b/gi, 'Spring')
    .replace(/\bVerano\b/gi, 'Summer')
    .replace(/\bInvierno\b/gi, 'Winter')
    .replace(/\bOtoño\b/gi, 'Autumn')
    .replace(/\bGorro de fiesta\b/gi, 'Party Hat')
    .replace(/\bSombrero de fiesta\b/gi, 'Party Hat')
    .replace(/\bSombrero de bruja\b/gi, 'Witch Hat')
    .replace(/\bSombrero de mago\b/gi, 'Wizard Hat')
    .replace(/\bSombrero de copa\b/gi, 'Top Hat')
    .replace(/\bSombrero de paja\b/gi, 'Straw Hat')
    .replace(/\bSombrero de vaquero\b/gi, 'Cowboy Hat')
    .replace(/\bSombrero de detective\b/gi, 'Detective Hat')
    .replace(/\bSombrero de explorador\b/gi, 'Explorer Hat')
    .replace(/\bSombrero de safari\b/gi, 'Safari Hat')
    .replace(/\bSombrero de capitán\b/gi, "Captain's Hat")
    .replace(/\bSombrero de invierno\b/gi, 'Winter Hat')
    .replace(/\bGorro de Papá Noel\b/gi, 'Santa Hat')
    .replace(/\bGorro de Navidad\b/gi, 'Holiday Hat')
    .replace(/\bGorro festivo\b/gi, 'Festive Hat')
    .replace(/\bGorro de dormir\b/gi, 'Nightcap')
    .replace(/\bGorro de invierno\b/gi, 'Winter Beanie')
    .replace(/\bGorra de Ash\b/gi, 'Ash Hat')
    .replace(/\bGorra de entrenador\b/gi, 'Trainer Cap')
    .replace(/\bGorra\b/gi, 'Cap')
    .replace(/\bGorro\b/gi, 'Hat')
    .replace(/\bSombrero\b/gi, 'Hat')
    .replace(/\bCorona de flores\b/gi, 'Flower Crown')
    .replace(/\bCorona solar\b/gi, 'Sun Crown')
    .replace(/\bCorona lunar\b/gi, 'Moon Crown')
    .replace(/\bCorona de cristal\b/gi, 'Crystal Crown')
    .replace(/\bCorona de amatista\b/gi, 'Amethyst Crown')
    .replace(/\bCorona de aguamarina\b/gi, 'Aquamarine Crown')
    .replace(/\bCorona de cuarzo\b/gi, 'Quartz Crown')
    .replace(/\bCorona de pirita\b/gi, 'Pyrite Crown')
    .replace(/\bCorona\b/gi, 'Crown')
    .replace(/\bFlores de cerezo\b/gi, 'Cherry Blossoms')
    .replace(/\bFlor\b/gi, 'Flower')
    .replace(/\bFlores\b/gi, 'Flowers')
    .replace(/\bGafas de sol\b/gi, 'Sunglasses')
    .replace(/\bGafas\b/gi, 'Glasses')
    .replace(/\bLazo\b/gi, 'Bow')
    .replace(/\bPajarita\b/gi, 'Bow Tie')
    .replace(/\bBufanda de Shaymin\b/gi, 'Shaymin Scarf')
    .replace(/\bBufanda\b/gi, 'Scarf')
    .replace(/\bCollar\b/gi, 'Collar')
    .replace(/\bCamisa\b/gi, 'Shirt')
    .replace(/\bCamiseta\b/gi, 'T-Shirt')
    .replace(/\bChaqueta\b/gi, 'Jacket')
    .replace(/\bTraje\b/gi, 'Suit')
    .replace(/\bDisfraz de Halloween\b/gi, 'Halloween Costume')
    .replace(/\bDisfraz de Mimikyu\b/gi, 'Mimikyu Costume')
    .replace(/\bDisfraz\b/gi, 'Costume')
    .replace(/\bArmadura\b/gi, 'Armored')
    .replace(/\bClon\b/gi, 'Clone')
    .replace(/\bVolador\b/gi, 'Flying')
    .replace(/\bGlobo\b/gi, 'Balloon')
    .replace(/\bGlobos\b/gi, 'Balloons')
    .replace(/\bEstrella del rock\b/gi, 'Rock Star')
    .replace(/\bEstrella del pop\b/gi, 'Pop Star')
    .replace(/\bLibre\b/gi, 'Libre')
    .replace(/\bBuzo\b/gi, 'Scuba')
    .replace(/\bDetective\b/gi, 'Detective')
    .replace(/\bSemana de la Moda\b/gi, 'Fashion Week')
    .replace(/\bDía de Muertos\b/gi, 'Día de Muertos')
    .replace(/\bFestival de las Luces\b/gi, 'Festival of Lights')
    .replace(/\bCopa\b/gi, 'Cup')
    .replace(/\bCascabeles\b/gi, 'Bells')
    .replace(/\bVisera\b/gi, 'Visor')
    .replace(/\bPañuelo\b/gi, 'Bandana')
    .replace(/\bCinta\b/gi, 'Ribbon')
    .replace(/\bRojo\b/gi, 'Red')
    .replace(/\bRoja\b/gi, 'Red')
    .replace(/\bAzul\b/gi, 'Blue')
    .replace(/\bVerde\b/gi, 'Green')
    .replace(/\bAmarillo\b/gi, 'Yellow')
    .replace(/\bAmarilla\b/gi, 'Yellow')
    .replace(/\bRosa\b/gi, 'Pink')
    .replace(/\bMorado\b/gi, 'Purple')
    .replace(/\bMorada\b/gi, 'Purple')
    .replace(/\bNegro\b/gi, 'Black')
    .replace(/\bNegra\b/gi, 'Black')
    .replace(/\bBlanco\b/gi, 'White')
    .replace(/\bBlanca\b/gi, 'White')
    .replace(/\bDorado\b/gi, 'Gold')
    .replace(/\bDorada\b/gi, 'Gold')
    .replace(/\bNaranja\b/gi, 'Orange');

  if (lang === 'en') return en;

  // Japanese Pokémon GO costume terminology
  return en
    .replace(/\b(\d+)(?:st|nd|rd|th) Anniversary\b/gi, '$1周年')
    .replace(/\bAnniversary\b/gi, '周年')
    .replace(/\bNew Year\b/gi, 'お正月')
    .replace(/\bHoliday\b/gi, 'ホリデー')
    .replace(/\bHalloween Costume\b/gi, 'ハロウィン衣装')
    .replace(/\bHalloween\b/gi, 'ハロウィン')
    .replace(/\bSpring\b/gi, '春')
    .replace(/\bSummer\b/gi, '夏')
    .replace(/\bWinter\b/gi, '冬')
    .replace(/\bAutumn\b/gi, '秋')
    .replace(/\bParty Hat\b/gi, 'パーティーハット')
    .replace(/\bWitch Hat\b/gi, '魔女帽子')
    .replace(/\bWizard Hat\b/gi, '魔法使い帽子')
    .replace(/\bTop Hat\b/gi, 'シルクハット')
    .replace(/\bStraw Hat\b/gi, '麦わら帽子')
    .replace(/\bCowboy Hat\b/gi, 'カウボーイハット')
    .replace(/\bDetective Hat\b/gi, '探偵帽子')
    .replace(/\bExplorer Hat\b/gi, '探検帽子')
    .replace(/\bSafari Hat\b/gi, 'サファリハット')
    .replace(/\bCaptain's Hat\b/gi, 'キャプテン帽子')
    .replace(/\bSanta Hat\b/gi, 'サンタ帽子')
    .replace(/\bFestive Hat\b/gi, 'ホリデー帽子')
    .replace(/\bNightcap\b/gi, 'ナイトキャップ')
    .replace(/\bWinter Beanie\b/gi, 'ニット帽')
    .replace(/\bAsh Hat\b/gi, 'サトシ帽子')
    .replace(/\bTrainer Cap\b/gi, 'トレーナー帽子')
    .replace(/\bFlower Crown\b/gi, '花飾り')
    .replace(/\bSun Crown\b/gi, '太陽の王冠')
    .replace(/\bMoon Crown\b/gi, '月の王冠')
    .replace(/\bCrystal Crown\b/gi, 'クリスタル王冠')
    .replace(/\bCrown\b/gi, '王冠')
    .replace(/\bCherry Blossoms\b/gi, '桜')
    .replace(/\bSunglasses\b/gi, 'サングラス')
    .replace(/\bGlasses\b/gi, 'メガネ')
    .replace(/\bBow Tie\b/gi, '蝶ネクタイ')
    .replace(/\bBow\b/gi, 'リボン')
    .replace(/\bRibbon\b/gi, 'リボン')
    .replace(/\bShaymin Scarf\b/gi, 'シェイミスカーフ')
    .replace(/\bScarf\b/gi, 'スカーフ')
    .replace(/\bFashion Week\b/gi, 'ファッションウィーク')
    .replace(/\bArmored\b/gi, 'アーマード')
    .replace(/\bClone\b/gi, 'コピー')
    .replace(/\bFlying\b/gi, 'そらをとぶ')
    .replace(/\bBalloons?\b/gi, '風船')
    .replace(/\bRock Star\b/gi, 'ハードロック')
    .replace(/\bPop Star\b/gi, 'アイドル')
    .replace(/\bDetective\b/gi, '名探偵')
    .replace(/\bScuba\b/gi, 'スキューバ')
    .replace(/\bCostume\b/gi, '衣装')
    .replace(/\bHat\b/gi, '帽子')
    .replace(/\bCap\b/gi, 'キャップ')
    .replace(/\bShirt\b/gi, 'シャツ')
    .replace(/\bJacket\b/gi, 'ジャケット')
    .replace(/\bBandana\b/gi, 'バンダナ')
    .replace(/\bVisor\b/gi, 'サンバイザー')
    .replace(/\bBells\b/gi, '鈴')
    .replace(/\bFlowers?\b/gi, '花');
}

/**
 * Unified form / regional variant label translator (ES / EN / JA).
 */
export function translateFormVariantLabel(raw: string, lang: AppLanguage): string {
  if (lang === 'es' || !raw) return raw;
  const en = raw
    .replace(/^Forma Normal$/i, 'Standard Form')
    .replace(/^Forma Origen$/i, 'Origin Forme')
    .replace(/^Forma Modificada$/i, 'Altered Forme')
    .replace(/^Forma Tótem$/i, 'Therian Forme')
    .replace(/^Forma Avatar$/i, 'Incarnate Forme')
    .replace(/^Forma Cielo$/i, 'Sky Forme')
    .replace(/^Forma Tierra$/i, 'Land Forme')
    .replace(/^Forma Ataque$/i, 'Attack Forme')
    .replace(/^Forma Defensa$/i, 'Defense Forme')
    .replace(/^Forma Velocidad$/i, 'Speed Forme')
    .replace(/^Forma Sol$/i, 'Sunny Form')
    .replace(/^Forma Lluvia$/i, 'Rainy Form')
    .replace(/^Forma Nieve$/i, 'Snowy Form')
    .replace(/^Forma Calor$/i, 'Heat Rotom')
    .replace(/^Forma Lavado$/i, 'Wash Rotom')
    .replace(/^Forma Frío$/i, 'Frost Rotom')
    .replace(/^Forma Ventilador$/i, 'Fan Rotom')
    .replace(/^Forma Corte$/i, 'Mow Rotom')
    .replace(/^Forma Crepuscular$/i, 'Dusk Form')
    .replace(/^Forma Diurna$/i, 'Midday Form')
    .replace(/^Forma Nocturna$/i, 'Midnight Form')
    .replace(/^Forma Vetusta$/i, 'Original Color')
    .replace(/^Forma Espada Suprema$/i, 'Crowned Sword')
    .replace(/^Forma Escudo Supremo$/i, 'Crowned Shield')
    .replace(/^Forma Guerrera$/i, 'Hero of Many Battles')
    .replace(/^Crema Té(?=\s|$|\()/i, 'Matcha Cream')
    .replace(/\bde Alola\b/gi, 'Alolan')
    .replace(/\bde Galar\b/gi, 'Galarian')
    .replace(/\bde Hisui\b/gi, 'Hisuian')
    .replace(/\bde Paldea\b/gi, 'Paldean')
    .replace(/\bMacho\b/g, 'Male')
    .replace(/\bHembra\b/g, 'Female')
    .replace(/\bMar Oeste\b/gi, 'West Sea')
    .replace(/\bMar Este\b/gi, 'East Sea')
    .replace(/\bTronco Planta\b/gi, 'Plant Cloak')
    .replace(/\bTronco Arena\b/gi, 'Sandy Cloak')
    .replace(/\bTronco Basura\b/gi, 'Trash Cloak')
    .replace(/\bEstilo Apasionado\b/gi, 'Baile Style')
    .replace(/\bEstilo Animado\b/gi, 'Pom-Pom Style')
    .replace(/\bEstilo Plácido\b/gi, "Pa'u Style")
    .replace(/\bEstilo Refinado\b/gi, 'Sensu Style')
    .replace(/\bForma\b/g, 'Form');

  if (lang === 'en') return en;

  return en
    .replace(/\bStandard Form\b/gi, '通常フォルム')
    .replace(/\bOrigin Forme\b/gi, 'オリジンフォルム')
    .replace(/\bAltered Forme\b/gi, 'アナザーフォルム')
    .replace(/\bTherian Forme\b/gi, 'れいじゅうフォルム')
    .replace(/\bIncarnate Forme\b/gi, 'けしんフォルム')
    .replace(/\bSky Forme\b/gi, 'スカイフォルム')
    .replace(/\bLand Forme\b/gi, 'ランドフォルム')
    .replace(/\bAttack Forme\b/gi, 'アタックフォルム')
    .replace(/\bDefense Forme\b/gi, 'ディフェンスフォルム')
    .replace(/\bSpeed Forme\b/gi, 'スピードフォルム')
    .replace(/\bDusk Form\b/gi, 'たそがれのすがた')
    .replace(/\bMidday Form\b/gi, 'まひるのすがた')
    .replace(/\bMidnight Form\b/gi, 'まよなかのすがた')
    .replace(/\bOriginal Color\b/gi, '500ねんまえのいろ')
    .replace(/\bCrowned Sword\b/gi, 'けんのおう')
    .replace(/\bCrowned Shield\b/gi, 'たてのおう')
    .replace(/\bAlolan\b/gi, 'アローラのすがた')
    .replace(/\bGalarian\b/gi, 'ガラルのすがた')
    .replace(/\bHisuian\b/gi, 'ヒスイのすがた')
    .replace(/\bPaldean\b/gi, 'パルデアのすがた')
    .replace(/\bMale\b/g, 'オス')
    .replace(/\bFemale\b/g, 'メス')
    .replace(/\bWest Sea\b/gi, 'にしのうみ')
    .replace(/\bEast Sea\b/gi, 'ひがしのうみ')
    .replace(/\bPlant Cloak\b/gi, 'くさきのミノ')
    .replace(/\bSandy Cloak\b/gi, 'すなちのミノ')
    .replace(/\bTrash Cloak\b/gi, 'ゴミのミノ')
    .replace(/\bBaile Style\b/gi, 'めらめらスタイル')
    .replace(/\bPom-Pom Style\b/gi, 'ぱちぱちスタイル')
    .replace(/\bPa'u Style\b/gi, 'ふらふらスタイル')
    .replace(/\bSensu Style\b/gi, 'まいまいスタイル')
    .replace(/\bForme?\b/g, 'フォルム');
}
