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
      .replace(/\bGlobal \(solo evento San Valentín\)/gi, '全世界（バレンタインイベント限定）')
      .replace(/\bGlobal \(rara\)/gi, '全世界（レア）')
      .replace(/\bGlobal\b/gi, '全世界')
      .replace(/\bsolo evento San Valentín\b/gi, 'バレンタインイベント限定')
      .replace(/\bSan Valentín\b/gi, 'バレンタイン')
      .replace(/\btras rotación\b/gi, 'ローテーション後')
      .replace(/\bEste meridiano Greenwich\b/gi, 'グリニッジ子午線以東')
      .replace(/\bOeste meridiano Greenwich\b/gi, 'グリニッジ子午線以西')
      .replace(/\bEste meridiano\b/gi, '本初子午線以東')
      .replace(/\bOeste meridiano\b/gi, '本初子午線以西')
      .replace(/\bevolución de Pansage\b/gi, 'ヤナップから進化')
      .replace(/\bevolución de Pansear\b/gi, 'バオップから進化')
      .replace(/\bevolución de Panpour\b/gi, 'ヒヤップから進化')
      .replace(/\bevolución de\b/gi, '進化元：')
      .replace(/\bIslas de África, Asia, Pacífico, Caribe y Canarias\b/gi, 'アフリカ・アジア・太平洋・カリブ海・カナリア諸島の島々')
      .replace(/\bislas del Pacífico Sur\b/gi, '南太平洋の島々')
      .replace(/\bZonas tropicales\b/gi, '熱帯地域')
      .replace(/\bSE Asia\b/gi, '東南アジア')
      .replace(/\bNueva York y alrededores\b/gi, 'ニューヨーク周辺')
      .replace(/\by zonas fronterizas\b/gi, 'および周辺国境地帯')
      .replace(/\bSureste de EE\.\s*UU\./gi, 'アメリカ南東部')
      .replace(/\bSur de EE\.\s*UU\./gi, 'アメリカ南部')
      .replace(/\bsur de Texas\/Florida\b/gi, 'テキサス・フロリダ南部')
      .replace(/\bsur de España \(Andalucía\)/gi, 'スペイン南部（アンダルシア）')
      .replace(/\bHemisferio Occidental\b/gi, '西半球')
      .replace(/\bHemisferio Oriental\b/gi, '東半球')
      .replace(/\bHemisferio Norte\b/gi, '北半球')
      .replace(/\bHemisferio Sur\b/gi, '南半球')
      .replace(/\bPenínsula Ibérica \(España y Portugal\)/gi, 'イベリア半島（スペイン・ポルトガル）')
      .replace(/\bPenínsula Ibérica\b/gi, 'イベリア半島')
      .replace(/\bAsia Oriental\b/gi, '東アジア')
      .replace(/\bSur de Asia\b/gi, '南アジア')
      .replace(/\bAsia-Pacífico\b/gi, 'アジア太平洋')
      .replace(/\bAsia\b/gi, 'アジア')
      .replace(/\bOceanía\b/gi, 'オセアニア')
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
      .replace(/\bIrlanda\b/gi, 'アイルランド')
      .replace(/\bEstados Unidos|EE\.\s*UU\./gi, 'アメリカ')
      .replace(/\bEspaña\b/gi, 'スペイン')
      .replace(/\bFrancia\b/gi, 'フランス')
      .replace(/\bAlemania\b/gi, 'ドイツ')
      .replace(/\bItalia\b/gi, 'イタリア')
      .replace(/\bGrecia\b/gi, 'ギリシャ')
      .replace(/\bEgipto\b/gi, 'エジプト')
      .replace(/\bIsrael\b/gi, 'イスラエル')
      .replace(/\bMalta\b/gi, 'マルタ')
      .replace(/\bFiyi\b/gi, 'フィジー')
      .replace(/\bAlaska\b/gi, 'アラスカ')
      .replace(/\bRusia\b/gi, 'ロシア')
      .replace(/\bBahamas\b/gi, 'バハマ')
      .replace(/\bIndia\b/gi, 'インド')
      .replace(/\bMalasia\b/gi, 'マレーシア')
      .replace(/\bIndonesia\b/gi, 'インドネシア')
      .replace(/\bTailandia\b/gi, 'タイ')
      .replace(/\bEmiratos Árabes\b/gi, 'アラブ首長国連邦')
      .replace(/Japón/gi, '日本')
      .replace(/\bCorea del Sur|Corea\b/gi, '韓国')
      .replace(/Taiwán/gi, '台湾')
      .replace(/\bMéxico\b/gi, 'メキシコ')
      .replace(/Canadá/gi, 'カナダ')
      .replace(/\bBrasil\b/gi, 'ブラジル')
      .replace(/\bAustralia\b/gi, 'オーストラリア')
      .replace(/\bel Caribe|Caribe\b/gi, 'カリブ海')
      .replace(/\bIslas Canarias|Canarias\b/gi, 'カナリア諸島')
      .replace(/Hawái/gi, 'ハワイ')
      .replace(/\bGroenlandia\b/gi, 'グリーンランド')
      .replace(/\bPaldea Combate:/gi, 'パルデア（コンバット種）:')
      .replace(/\bPaldea Ardiente:/gi, 'パルデア（ブレイズ種）:')
      .replace(/\bPaldea Acuática:/gi, 'パルデア（ウォーター種）:')
      .replace(/\bKanto:/gi, 'カントー:')
      .replace(/\bJohto:/gi, 'ジョウト:')
      .replace(/\bGalar:/gi, 'ガラル:')
      .replace(/\bGlobales:/gi, '全世界:')
      .replace(/\bExclusivos:/gi, '地域限定:')
      .replace(/\bOeste \(Rosa\)/gi, 'にしのうみ（ピンク）')
      .replace(/\bEste \(Azul\)/gi, 'ひがしのうみ（青）')
      .replace(/\bRaya Roja:/gi, 'あかすじ:')
      .replace(/\bRaya Azul:/gi, 'あおすじ:')
      .replace(/\bRaya Blanca:/gi, 'しろすじ:')
      .replace(/\bEstilo Apasionado|Apasionado(?=:)/gi, 'めらめらスタイル')
      .replace(/\bEstilo Animado|Animado(?=:)/gi, 'ぱちぱちスタイル')
      .replace(/\bEstilo Plácido|Plácido(?=:)/gi, 'ふらふらスタイル')
      .replace(/\bEstilo Refinado|Refinado(?=:)/gi, 'まいまいスタイル')
      .replace(/\bRombo(?=:)/gi, 'ダイヤカット')
      .replace(/\bEstrella(?=:)/gi, 'スターカット')
      .replace(/\bSeñorita(?=:)/gi, 'レディカット')
      .replace(/\bAristócrata(?=:)/gi, 'クイーンカット')
      .replace(/\bKabuki(?=:)/gi, 'カブキカット')
      .replace(/\bFaraón(?=:)/gi, 'キングダムカット')
      .replace(/\bCorazón(?=:)/gi, 'ハートカット')
      .replace(/\bSalvaje, Dama y Caballero\b/gi, 'やせい・マダム・ジェントル')
      .replace(/\bPlumaje Verde(?=:)/gi, 'グリーンフェザー')
      .replace(/\bPlumaje Azul(?=:)/gi, 'ブルーフェザー')
      .replace(/\bNúcleo Rojo(?=:)/gi, 'あかいろのコア')
      .replace(/\bNúcleo Azul(?=:)/gi, 'みずいろのコア')
      .replace(/\bCurvada(?=:)/gi, 'そったすがた')
      .replace(/\bLánguida(?=:)/gi, 'たれたすがた')
      .replace(/\bRecta(?=:)/gi, 'のびたすがた')
      .replace(/\bRoja(?=:)/gi, 'あかいはな')
      .replace(/\bAmarilla(?=:)/gi, 'きいろのはな')
      .replace(/\bAzul(?=:)/gi, 'あおいはな')
      .replace(/\bBlanca y Naranja \(raras\)/gi, 'しろいはな・オレンジいろのはな（レア）')
      .replace(/\bAmarillo y Blanco\b/gi, 'イエロー・ホワイト')
      .replace(/\bNaranja, Amarillo, Verde, Añil y Violeta\b/gi, 'だいだい・き・みどり・あい・むらさき')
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
 * Translates raw English event text (live LeekDuck bonuses, research tasks, headers,
 * or event titles) into natural Spanish when `lang === 'es'`.
 */
function translateEnglishEventTextToSpanish(raw: string): string {
  return raw
    // Event headers & sections
    .replace(/^Wild Encounters$/i, 'Encuentros salvajes')
    .replace(/^Featured Raids$/i, 'Incursiones destacadas')
    .replace(/^Raid Bosses$/i, 'Jefes de incursión')
    .replace(/^Mega Raids$/i, 'Megaincursiones')
    .replace(/^Shadow Raids$/i, 'Incursiones Oscuras')
    .replace(/^Field Research$/i, 'Investigación de campo')
    .replace(/^Timed Research$/i, 'Investigación temporal')
    .replace(/^Special Research$/i, 'Investigación especial')
    .replace(/^Collection Challenge$/i, 'Desafío de colección')
    .replace(/^Max Battles$/i, 'Combates Max')
    .replace(/^Eggs$/i, 'Huevos')
    .replace(/^Raids$/i, 'Incursiones')
    // Common live LeekDuck bonuses
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*XP from Raid Battles\b/gi, '$1× PX en Incursiones')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*XP for catching Pok[eé]mon\b/gi, '$1× PX por captura')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Stardust from Raid Battles\b/gi, '$1× Polvos Estelares en Incursiones')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Stardust for catching Pok[eé]mon\b/gi, '$1× Polvos Estelares por captura')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Catch Stardust\b/gi, '$1× Polvos Estelares por captura')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Catch XP\b/gi, '$1× PX por captura')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Catch Candy\b/gi, '$1× Caramelos por captura')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Transfer Candy\b/gi, '$1× Caramelos por transferencia')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Hatch Stardust\b/gi, '$1× Polvos Estelares por eclosión')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Hatch XP\b/gi, '$1× PX por eclosión')
    .replace(/\b(\d+(?:\.\d+)?)[×x]\s*Hatch Candy\b/gi, '$1× Caramelos por eclosión')
    .replace(/\b1\/2\s*Hatch Distance(?:\s*when Eggs are placed in Incubators during the event)?\b/gi, '1/2 distancia de eclosión al incubar Huevos')
    .replace(/\b1\/4\s*Hatch Distance(?:\s*when Eggs are placed in Incubators during the event)?\b/gi, '1/4 distancia de eclosión al incubar Huevos')
    .replace(/\bOne additional free Raid Pass per day from spinning Gym Photo Discs\b/gi, '1 pase de incursión gratuito adicional al día en Gimnasios')
    .replace(/\bIncreased chance to encounter Shiny (.+?) from Field Research and Timed Research\b/gi, 'Mayor probabilidad de encontrar a $1 variocolor en Investigaciones de campo y temporales')
    .replace(/\bIncreased chance to encounter Shiny (.+?) in Raid Battles\b/gi, 'Mayor probabilidad de encontrar a $1 variocolor en Incursiones')
    .replace(/\bIncreased chance to encounter Shiny (.+?)\b/gi, 'Mayor probabilidad de encontrar a $1 variocolor')
    .replace(/\b(\d+)-hour Lure Modules?\b/gi, 'Módulos Cebo de $1 horas')
    .replace(/\b(\d+)-hour Incense\b/gi, 'Incienso de $1 horas')
    .replace(/\bAdditional Special Trade\b/gi, 'Intercambio especial adicional')
    .replace(/\bHalf Stardust cost for trades\b/gi, '1/2 coste de Polvos Estelares en intercambios')
    .replace(/\bNew Year'?s\s+(\d{4})\b/gi, 'Año Nuevo $1')
    .replace(/\bWinter Holiday\b/gi, 'Fiestas de Invierno')
    // Common live LeekDuck research tasks
    .replace(/\bCatch (\d+) Pok[eé]mon\b/gi, 'Captura $1 Pokémon')
    .replace(/\bCatch a Pok[eé]mon\b/gi, 'Captura un Pokémon')
    .replace(/\bSpin (\d+) Pok[eé]Stops or Gyms\b/gi, 'Gira $1 Poképaradas o Gimnasios')
    .replace(/\bSpin (\d+) Pok[eé]Stops\b/gi, 'Gira $1 Poképaradas')
    .replace(/\bWin (\d+) raids?\b/gi, 'Gana $1 incursiones')
    .replace(/\bWin a raid\b/gi, 'Gana una incursión')
    .replace(/\bBattle in (\d+) raids?\b/gi, 'Combate en $1 incursiones')
    .replace(/\bBattle in a raid\b/gi, 'Combate en una incursión')
    .replace(/\bPower up Pok[eé]mon (\d+) times?\b/gi, 'Da más poder a un Pokémon $1 veces')
    .replace(/\bHatch (\d+) Eggs?\b/gi, 'Eclosiona $1 Huevos')
    .replace(/\bHatch an Egg\b/gi, 'Eclosiona un Huevo')
    .replace(/\bSend (\d+) Gifts?(?: to friends)?\b/gi, 'Envía $1 regalos')
    .replace(/\bOpen (\d+) Gifts?\b/gi, 'Abre $1 regalos')
    .replace(/\bExplore (\d+(?:\.\d+)?)\s*km\b/gi, 'Explora $1 km')
    .replace(/\bEvolve (\d+) Pok[eé]mon\b/gi, 'Evoluciona $1 Pokémon')
    .replace(/\bEvolve a Pok[eé]mon\b/gi, 'Evoluciona un Pokémon')
    .replace(/\bTrade a Pok[eé]mon\b/gi, 'Intercambia un Pokémon')
    .replace(/\bMake (\d+) Nice Throws?\b/gi, 'Haz $1 lanzamientos buenos')
    .replace(/\bMake (\d+) Great Throws?\b/gi, 'Haz $1 grandes lanzamientos')
    .replace(/\bMake (\d+) Excellent Throws?\b/gi, 'Haz $1 lanzamientos excelentes')
    .replace(/\bMake (\d+) Curveball Throws?\b/gi, 'Haz $1 lanzamientos curvos')
    .replace(/\bEarn (\d+) Cand(?:y|ies) walking with your buddy\b/gi, 'Consigue $1 caramelos caminando con tu compañero')
    .replace(/\bTake a snapshot of a wild Pok[eé]mon\b/gi, 'Saca una instantánea de un Pokémon salvaje')
    .replace(/\bDefeat (\d+) Team GO Rocket Grunts?\b/gi, 'Derrota a $1 Reclutas del Team GO Rocket')
    .replace(/\bStardust\b/gi, 'Polvos Estelares')
    .replace(/\bRare Candy XL\b/gi, 'Caramelo Raro ++')
    .replace(/\bRare Candy\b/gi, 'Caramelo Raro')
    .replace(/\bGolden Razz Berry\b/gi, 'Baya Frambu Dorada')
    .replace(/\bSilver Pinap Berry\b/gi, 'Baya Pinia Plateada')
    .replace(/\bPinap Berry\b/gi, 'Baya Pinia')
    .replace(/\bRazz Berry\b/gi, 'Baya Frambu')
    .replace(/\bSuper Incubator\b/gi, 'Superincubadora')
    .replace(/\bIncubator\b/gi, 'Incubadora')
    .replace(/\bStar Piece\b/gi, 'Trozo Estrella')
    .replace(/\bLucky Egg\b/gi, 'Huevo Suerte')
    .replace(/\bPremium Battle Pass\b/gi, 'Pase de combate prémium')
    .replace(/\bRemote Raid Pass\b/gi, 'Pase de incursión remota')
    .replace(/\bFast TM\b/gi, 'MT de ataque rápido')
    .replace(/\bCharged TM\b/gi, 'MT de ataque cargado');
}

/**
 * Translates dynamic event names, section titles, mission tasks, item rewards,
 * bonuses, and form/costume display names across ES, EN, and JA.
 */
export function translateEventText(raw: string, lang?: AppLanguage): string {
  const effective = lang ?? getAppLanguage();
  if (!raw) return raw;
  if (effective === 'es') return translateEnglishEventTextToSpanish(raw);
  if (effective === 'ja') {
    let outJa = raw
      // Exact event titles & live rotations
      .replace(/^Tour de Pokémon GO:\s*Alola \(Global\)$/i, 'Pokémon GO Tour：アローラ（グローバル）')
      .replace(/^Pokémon GO Fest Global$/i, 'Pokémon GO Fest グローバル')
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
      .replace(/^Incursiones 5★ \(Tapus, Solgaleo y Lunala\)$/i, '5★レイド（カプ系・ソルガレオ・ルナアーラ）')
      .replace(/^Incursiones 5★ \(Hora de Incursiones\)$/i, '5★レイド（レイドアワー）')
      .replace(/^Huevos 2 \/ 5 \/ 10 km \(Regionales Alola\)$/i, '2 / 5 / 10 kmタマゴ（アローラ地域限定）')
      .replace(/^Huevos \(Día de Eclosión\)$/i, 'タマゴ（ふかの日）')
      .replace(/^Debuts Shiny, 4 Pikachu de Alola e Investigación$/i, '色違い初実装・アローラピカチュウ4種・リサーチ')
      .replace(/^Hábitat (\d+)\s*·\s*Isla Melemele$/i, '生息地$1 · メレメレ島')
      .replace(/^Hábitat (\d+)\s*·\s*Isla Akala$/i, '生息地$1 · アーカラ島')
      .replace(/^Hábitat (\d+)\s*·\s*Isla Ula-Ula$/i, '生息地$1 · ウラウラ島')
      .replace(/^Hábitat (\d+)\s*·\s*Isla Poni$/i, '生息地$1 · ポニ島')
      .replace(/^Hábitat (\d+)\s*·\s*Isla (.+)$/i, '生息地$1 · $2島')
      .replace(/^Incienso · Unown (.+)$/i, 'おこう · アンノーン $1')
      .replace(/\bFormas Tótem\b/gi, 'れいじゅうフォルム')
      .replace(/\bForma Tótem\b/gi, 'れいじゅうフォルム')
      .replace(/\bForma Origen\b/gi, 'オリジンフォルム')
      .replace(/\bFormas Avatar\b/gi, 'けしんフォルム')
      .replace(/\bForma Avatar\b/gi, 'けしんフォルム')
      .replace(/\bDinamax\b/gi, 'ダイマックス')
      .replace(/\bGigamax\b/gi, 'キョダイマックス')

      // Section titles & subtitles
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
      .replace(/^Nuevas formas\/disfraces destacados \(marcados como Interesa por defecto\)$/i, '注目の新フォーム・衣装（デフォルトで「気になる」に設定）')
      .replace(/^Encuentros salvajes durante el evento$/i, 'イベント期間中の野生出現')
      .replace(/^Jefes de incursión destacados del evento$/i, 'イベント注目のレイドボス')
      .replace(/^Eclosiones destacadas durante el evento$/i, 'イベント注目のタマゴふか')
      .replace(/^Eclosiones con probabilidad variocolor potenciada$/i, '色違い確率アップのタマゴふか')
      .replace(/^Jefes Dinamax \/ Gigamax destacados$/i, '注目のダイマックス / キョダイマックスボス')
      .replace(/^Aparición masiva durante 1 hora$/i, '1時間限定で大量発生')
      .replace(/^Qué sale en cada tarea de Poképaradas \(Nv\. 15\)$/i, 'ポケストップタスクごとのリワード（PL15）')
      .replace(/^Investigación de campo activa esta temporada · PC 100% \(Nv\. 15\)$/i, '今シーズンのフィールドリサーチ · 個体値100% CP（PL15）')
      .replace(/^Recompensas de tareas de Poképaradas$/i, 'ポケストップのフィールドリサーチリワード')
      .replace(/^Recompensas por tarea de investigación temporal \(con entrada\)$/i, '有料タイムチャレンジのタスク報酬')
      .replace(/^Recompensas por tarea de investigación temporal$/i, 'タイムチャレンジのタスク報酬')
      .replace(/^Recompensas por tarea de investigación especial \(con entrada\)$/i, '有料スペシャルリサーチのタスク報酬')
      .replace(/^Recompensas por tarea de investigación especial$/i, 'スペシャルリサーチのタスク報酬')
      .replace(/^Ratio variocolor potenciado 1\/25 durante el evento$/i, 'イベント期間中の色違い確率アップ（1/25）')
      .replace(/^Ratio variocolor 1\/20 en todas las incursiones legendarias$/i, 'すべての伝説レイドで色違い確率 1/20')
      .replace(/^Ratio variocolor 1\/64 en Megaincursiones$/i, 'メガレイドの色違い確率 1/64')
      .replace(/^Ratio variocolor 1\/20 en Incursiones 5★$/i, '5★レイドの色違い確率 1/20')
      .replace(/^Ratio variocolor 1\/20 durante 18:00–19:00$/i, '18:00〜19:00 色違い確率 1/20')
      .replace(/^Cada letra sincronizada con tu lista de Unown \(potenciadas con entrada\)$/i, '各文字はアンノーンリストと連動（チケットで確率アップ）')
      .replace(/^Probabilidad ~5–10 % de los Rockruff \(salvaje, raids 1★ y tareas\)$/i, 'イワンコの約5〜10%で出現（野生・1★レイド・タスク）')
      .replace(/^Oricorio \(4 estilos\), Comfey, Turtonator, Drampa y Togedemaru$/i, 'オドリドリ（4スタイル）・キュワワー・バクガメス・ジジーロン・トゲデマル')
      .replace(/^Código Cero\/Silvally shiny, 4 disfraces nuevos de Pikachu \(Raids 1★\) y Poipole shiny \(entrada\)$/i, 'タイプ：ヌル/シルヴァディ色違い、新衣装ピカチュウ4種（1★レイド）、色違いベベノム（チケット）')
      .replace(/^4 hábitats rotativos cada hora \(Melemele, Akala, Ula-Ula, Poni\)$/i, '1時間ごとに切り替わる4つの生息地（メレメレ・アーカラ・ウラウラ・ポニ）')
      .replace(/^Debut variocolor de Código Cero \/ Silvally y nuevos disfraces de Pikachu \(Elio y Selene\)$/i, 'タイプ：ヌル / シルヴァディ色違い初登場＆新衣装ピカチュウ（ヨウ・ミヅキ）')
      .replace(/^1\/2 distancia de eclosión en Huevos de 2, 5 y 10 km \(Oricorio y Comfey\)$/i, '2・5・10kmタマゴのふか距離 1/2（オドリドリ・キュワワー）')
      .replace(/^Hasta 6 intercambios especiales por día y 1\/2 coste de Polvos Estelares$/i, '特別な交換が1日最大6回＆ほしのすな消費 1/2')
      .replace(/^Hábitats globales y rotaciones abiertas a todos los entrenadores \(pendiente de anuncio oficial\)$/i, '全トレーナー対象のグローバル生息地・ローテーション（公式発表待ち）')
      .replace(/^Pokémon Formidables \(Mighty\) y Safari Balls en el evento global \(pendiente de anuncio oficial\)$/i, 'つよいポケモン＆サファリボール登場予定（公式発表待ち）')
      .replace(/^Esperando información oficial\. Se actualizará automáticamente en cuanto se anuncien los hábitats, incursiones y exclusivos del próximo GO Fest Global\.$/i, '公式発表待ちです。次期GO Festグローバルの生息地・レイド・限定ポケモンが発表され次第、自動更新されます。')
      .replace(/^Esperando información oficial\. Mantendrá soporte completo para Pokémon Formidables \(Mighty\), exclusivos con entrada y Combates Max en cuanto se publique el anuncio\.$/i, '公式発表待ちです。つよいポケモン・チケット限定・マックスバトルの情報が公開され次第、自動で反映されます。')

      // Entry subtitles & species forms/costumes
      .replace(/^Encuentro de misión$/i, 'リサーチリワード')
      .replace(/^Misión de temporada \(Poképarada\)$/i, 'シーズンリサーチ（ポケストップ）')
      .replace(/^Disfraz en misión(?: de temporada)?$/i, 'コスチューム（リサーチ）')
      .replace(/^Forma regional en misión$/i, 'リージョンフォーム（リサーチ）')
      .replace(/^Forma regional del evento$/i, 'イベント限定リージョンフォーム')
      .replace(/^Disfraz o estreno del evento$/i, 'イベント衣装 / 初登場')
      .replace(/^Incursión del evento \(disfraz\/especial\)$/i, 'イベントレイド（衣装・特別）')
      .replace(/^Incursión 5★ \(Forma especial\)$/i, '5★レイド（特別なすがた）')
      .replace(/^Estreno del evento$/i, 'イベント初登場')
      .replace(/^Disfraz nuevo Tour Alola \(Sol\/Luna\) · Raids 1★$/i, 'アローラツアー新衣装（サン/ムーン）· 1★レイド')
      .replace(/^Disfraz nuevo Tour Alola \(Ultrasol\) · Raids 1★$/i, 'アローラツアー新衣装（ウルトラサン）· 1★レイド')
      .replace(/^Disfraz nuevo Tour Alola \(Ultraluna\) · Raids 1★$/i, 'アローラツアー新衣装（ウルトラムーン）· 1★レイド')
      .replace(/\(Atuendo invernal\)/gi, '（ウィンター衣装）')
      .replace(/\(Atuendo festivo\)/gi, '（ホリデー衣装）')
      .replace(/\(Gorro festivo\)/gi, '（ホリデー帽子）')
      .replace(/\(Gorro de fiesta\)/gi, '（パーティーハット）')
      .replace(/\(Lazo festivo\)/gi, '（ホリデーリボン）')
      .replace(/\(Gorra de Elio\)/gi, '（ヨウのキャップ）')
      .replace(/\(Gorro de Selene\)/gi, '（ミヅキのニット帽）')
      .replace(/\(Sombrero de Elio\)/gi, '（ヨウの帽子）')
      .replace(/\(Sombrero de Selene\)/gi, '（ミヅキの帽子）')
      .replace(/\(Forma Crepuscular\)/gi, '（たそがれのすがた）')
      .replace(/\(Therian\)/gi, '（れいじゅうフォルム）')
      .replace(/^Party Top Hat Pikachu$/i, 'パーティーシルクハットピカチュウ')
      .replace(/^Ribbon Jigglypuff$/i, 'リボンのプリン')
      .replace(/^New Years Hat Hoothoot$/i, 'お正月帽子ホーホー')
      .replace(/^(.+?)\s+de Galar\b/i, 'ガラル$1')
      .replace(/^(.+?)\s+de Alola\b/i, 'アローラ$1')
      .replace(/^(.+?)\s+de Hisui\b/i, 'ヒスイ$1')
      .replace(/^(.+?)\s+de Paldea\b/i, 'パルデア$1')
      .replace(/\bTeselia\b/gi, 'イッシュ')

      // Live bonuses (ES & EN phrases from LeekDuck / official server manifest)
      .replace(/^Pase Deluxe:\s*/i, 'デラックスパス：')
      .replace(/\b1\/2 distancia de eclosión al incubar Huevos durante el evento\b/gi, 'イベント期間中、タマゴふか距離が 1/2')
      .replace(/\b1\/2 distancia de eclosión de Huevos\b/gi, 'タマゴふか距離 1/2')
      .replace(/\b1\/4 distancia de eclosión de Huevos\b/gi, 'タマゴふか距離 1/4')
      .replace(/\b2× Polvos Estelares al abrir regalos\b/gi, 'ギフト開封時のほしのすな 2倍')
      .replace(/\b(\d+(?:\.\d+)?)[×x]\s*XP from Raid Battles\b/gi, 'レイドバトルの獲得XP $1倍')
      .replace(/\bOne additional free Raid Pass per day from spinning Gym Photo Discs\b/gi, 'ジムのフォトディスク回転で無料レイドパス1日+1枚')
      .replace(/\bIncreased chance to encounter Shiny (.+?) from Field Research and Timed Research\b/gi, 'フィールドリサーチ・タイムチャレンジで$1の色違い確率アップ')
      .replace(/\bMayor aparición salvaje\b/gi, '野生出現率アップ')
      .replace(/\b(\d+)[×x]\s*PX por captura\b/gi, 'ポケモン捕獲時の獲得XP $1倍')
      .replace(/\b(\d+)[×x]\s*Polvos Estelares por captura\b/gi, 'ポケモン捕獲時のほしのすな $1倍')
      .replace(/\b(\d+)[×x]\s*Caramelos por captura\b/gi, 'ポケモン捕獲時のアメ $1倍')
      .replace(/\b(\d+)[×x]\s*Caramelos por transferencia\b/gi, 'ポケモンを博士に送った時のアメ $1倍')
      .replace(/\bIncienso de (\d+) horas\b/gi, 'おこうの効果時間 $1時間')
      .replace(/\b(\d+)-hour Lures\b/gi, 'ルアーモジュールの効果時間 $1時間')
      .replace(/\bMódulos Cebo de (\d+) horas?\b/gi, 'ルアーモジュールの効果時間 $1時間')
      .replace(/\b1 intercambio especial adicional al día\b/gi, '特別な交換が1日+1回')

      // Mission tasks
      .replace(/^Paso (\d+)\s*·\s*/i, 'ステップ$1 · ')
      .replace(/^Misión por confirmar$/i, 'タスク未定')
      .replace(
        /(?:^|(?<=· ))Captura (\d+) Pokémon de tipo ([A-Za-zÁÉÍÓÚáéíóú]+) o ([A-Za-zÁÉÍÓÚáéíóú]+)$/i,
        (_m, n, t1, t2) => `${translatePokemonTypeName(t1, 'ja')}・${translatePokemonTypeName(t2, 'ja')}タイプのポケモンを${n}匹捕まえる`
      )
      .replace(
        /(?:^|(?<=· ))Captura (\d+) Pokémon de tipo ([A-Za-zÁÉÍÓÚáéíóú]+)$/i,
        (_m, n, t) => `${translatePokemonTypeName(t, 'ja')}タイプのポケモンを${n}匹捕まえる`
      )
      .replace(/(?:^|(?<=· ))Captura (\d+) Pokémon potenciados por el clima$/i, '天候ブーストのポケモンを$1匹捕まえる')
      .replace(/(?:^|(?<=· ))Captura (\d+) especies distintas de Pokémon$/i, '異なる種類のポケモンを$1匹捕まえる')
      .replace(/(?:^|(?<=· ))Captura un Pokémon$/i, 'ポケモンを1匹捕まえる')
      .replace(/(?:^|(?<=· ))Captura (\d+) Pokémon$/i, 'ポケモンを$1匹捕まえる')
      .replace(/(?:^|(?<=· ))Gira una Poképarada o Gimnasio$/i, 'ポケストップ・ジムを1個回す')
      .replace(/(?:^|(?<=· ))Gira (\d+) Poképaradas o Gimnasios$/i, 'ポケストップ・ジムを$1個回す')
      .replace(/(?:^|(?<=· ))Gira (\d+) Poképaradas?$/i, 'ポケストップを$1個回す')
      .replace(/(?:^|(?<=· ))Envía (\d+) regalos? con pegatina$/i, 'ステッカー付きギフトを$1個贈る')
      .replace(/(?:^|(?<=· ))Envía (\d+) regalos?(?: a amigos)?$/i, 'ギフトを$1個贈る')
      .replace(/(?:^|(?<=· ))Abre (\d+) regalos?$/i, 'ギフトを$1個開ける')
      .replace(/(?:^|(?<=· ))Da más poder a un Pokémon (\d+) (?:vez|veces)$/i, 'ポケモンを$1回強化する')
      .replace(/(?:^|(?<=· ))Gana una incursión de (\d+)★ o superior$/i, '$1つ星以上のレイドで1回勝つ')
      .replace(/(?:^|(?<=· ))Gana una incursión$/i, 'レイドで1回勝つ')
      .replace(/(?:^|(?<=· ))Gana (\d+) incursiones$/i, 'レイドで$1回勝つ')
      .replace(/(?:^|(?<=· ))Combate en una incursión$/i, 'レイドバトルを1回行う')
      .replace(/(?:^|(?<=· ))Combate en (\d+) incursiones$/i, 'レイドバトルを$1回行う')
      .replace(/(?:^|(?<=· ))Gana un Combate Max$/i, 'マックスバトルで1回勝つ')
      .replace(/(?:^|(?<=· ))Gana (\d+) Combates? Max$/i, 'マックスバトルで$1回勝つ')
      .replace(/(?:^|(?<=· ))Eclosiona un Huevo$/i, 'タマゴを1個かえす')
      .replace(/(?:^|(?<=· ))Eclosiona (\d+) Huevos?$/i, 'タマゴを$1個かえす')
      .replace(/(?:^|(?<=· ))Explora (\d+(?:\.\d+)?) km$/i, '$1km探索する')
      .replace(/(?:^|(?<=· ))Evoluciona un Pokémon$/i, 'ポケモンを1匹進化させる')
      .replace(/(?:^|(?<=· ))Intercambia un Pokémon$/i, 'ポケモンを1匹交換する')
      .replace(/(?:^|(?<=· ))Consigue (\d+) caramelos? caminando con tu compañero$/i, '相棒と歩いてアメを$1個もらう')
      .replace(/(?:^|(?<=· ))Saca una instantánea de un Pokémon salvaje$/i, '野生ポケモンのGOスナップショットを撮る')
      .replace(/(?:^|(?<=· ))Derrota a (\d+) Reclutas del Team GO Rocket$/i, 'GOロケット団したっぱに$1回勝つ')
      .replace(/(?:^|(?<=· ))Purifica (\d+) Pokémon oscuros$/i, 'シャドウポケモンを$1匹リトレーンする')
      .replace(/(?:^|(?<=· ))Transfiere (\d+) Pokémon$/i, 'ポケモンを$1匹博士に送る')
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
      .replace(/\b1\/20 en 5★ · 1\/64 en Megas y Oscuras\b/gi, '5★: 1/20 · メガ/シャドウ: 1/64')
      .replace(/\b1\/20 en 5★ · 1\/64 en Megas\b/gi, '5★: 1/20 · メガ: 1/64')
      .replace(/1\/25 \(Día de la Comunidad\)/gi, '1/25（コミュニティ・デイ）')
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

const COSTUME_EXACT_JA: Readonly<Record<string, string>> = {
  'Disfraz de Shedinja': 'ヌケニン仮装',
  'Gorro de fiesta': 'パーティーハット',
  'Gorro de Pikachu / Primavera': 'ピカチュウバイザー（春）',
  'Venusaur Clon (Película)': 'コピーフシギバナ（映画）',
  'Disfraz de Cubone': 'カラカラ仮装',
  'Gafas de aviador (2026)': 'パイロットゴーグル（2026）',
  'Charizard Clon (Película)': 'コピーリザードン（映画）',
  'Disfraz de Yamask': 'デスマス仮装',
  'Gafas de sol': 'サングラス',
  'Blastoise Clon (Película)': 'コピーカメックス（映画）',
  'Disfraz GO Fest 2026': 'GO Fest 2026衣装',
  'Semana de la Moda': 'ファッションウィーク',
  'Sombrero de explorador': '探検帽子',
  'Sombrero tarta (6.º Aniv.)': 'ケーキハット（6周年）',
  'Disfraz 10.º Aniversario': '10周年衣装',
  'Aniversario 2026 (Malasia)': '2026周年（マレーシア）',
  'Aniversario 2026 (Filipinas)': '2026周年（フィリピン）',
  'Aniversario 2026 (Singapur)': '2026周年（シンガポール）',
  'Aniversario 2026 (Taiwán)': '2026周年（台湾）',
  'Aniversario 2026 (Tailandia)': '2026周年（タイ）',
  'Sombrero floral de primavera': '春の花帽子',
  'Uniforme Béisbol (2026)': '野球ユニフォーム（2026）',
  'Pikachu Clon (Película)': 'コピーピカチュウ（映画）',
  'Gorro festivo (Clásico 1)': 'お祝い帽子（クラシック1）',
  'Gorro de fiesta (Clásico 2)': 'パーティーハット（クラシック2）',
  'Volador con globos (4.º Aniv.)': 'そらをとぶピカチュウ（4周年）',
  'Traje Sari (Diwali)': 'サリー衣装（ディワリ）',
  'Pikachu Doctora': 'ドクターピカチュウ',
  'Gorra Fragment': 'フラグメント帽子',
  'Disfraz de Mimikyu': 'ミミッキュ仮装',
  'Disfraz Otoño 2023': '秋衣装 2023',
  'Gorra de flores / Fiesta': '花キャップ / パーティー',
  'Volador globos (Estilo 1)': 'そらをとぶ風船（スタイル1）',
  'Volador globos (Estilo 2)': 'そらをとぶ風船（スタイル2）',
  'Volador globos (Estilo 3)': 'そらをとぶ風船（スタイル3）',
  'Volador globos (Estilo 4)': 'そらをとぶ風船（スタイル4）',
  'Volador globo 5 (5.º Aniv.)': 'そらをとぶ風船（5周年）',
  'Volador globos (Okinawa)': 'そらをとぶ風船（沖縄）',
  'Disfraz Fósil (2026)': '化石衣装（2026）',
  'Casco espacial (2026)': '宇宙ヘルメット（2026）',
  'Gorro Meloetta (GO Fest 2021)': 'メロエッタ帽子（GO Fest 2021）',
  'Disfraz GO Fest 2022': 'GO Fest 2022衣装',
  'Bufanda de Shaymin (GO Fest 2022)': 'シェイミスカーフ（GO Fest 2022）',
  'Corona de Luna': '月の王冠',
  'Corona de Sol': '太陽の王冠',
  'Gafas elegantes (Azul)': 'おしゃれメガネ（青）',
  'Gafas elegantes (Rojo)': 'おしゃれメガネ（赤）',
  'Gafas elegantes (Amarillo)': 'おしゃれメガネ（黄）',
  'Monóculo elegante (Azul)': 'おしゃれモノクル（青）',
  'Monóculo elegante (Rojo)': 'おしゃれモノクル（赤）',
  'Monóculo elegante (Amarillo)': 'おしゃれモノクル（黄）',
  'Gorra GO Fest 2026 (Azul)': 'GO Fest 2026帽子（青）',
  'Gorra GO Fest 2026 (Roja)': 'GO Fest 2026帽子（赤）',
  'Gorra GO Fest 2026 (Amarilla)': 'GO Fest 2026帽子（黄）',
  'Pañuelo de Aura (Hoenn)': 'ハルカのバンダナ（ホウエン）',
  'Gorro de Bruno (Hoenn)': 'ユウキの帽子（ホウエン）',
  'Gorra de León (Sinnoh)': 'コウキの帽子（シンオウ）',
  'Gorra de Maya (Sinnoh)': 'ヒカリの帽子（シンオウ）',
  'Pañuelo de Hisui (Chico)': 'ヒスイのバンダナ（テル）',
  'Pañuelo de Hisui (Chica)': 'ヒスイのバンダナ（ショウ）',
  'Gorra de Lucho (Teselia)': 'トウヤの帽子（イッシュ）',
  'Gorra de Liza (Teselia)': 'トウコの帽子（イッシュ）',
  'Visera de Rizzo (Teselia)': 'キョウヘイのサンバイザー（イッシュ）',
  'Visera de Nanci (Teselia)': 'メイのサンバイザー（イッシュ）',
  'GO Tour 2026 (Estilo A1)': 'GO Tour 2026（スタイルA1）',
  'GO Tour 2026 (Estilo A2)': 'GO Tour 2026（スタイルA2）',
  'GO Tour 2026 (Estilo B1)': 'GO Tour 2026（スタイルB1）',
  'GO Tour 2026 (Estilo B2)': 'GO Tour 2026（スタイルB2）',
  'GO Tour 2026 (Estilo C1)': 'GO Tour 2026（スタイルC1）',
  'GO Tour 2026 (Estilo C2)': 'GO Tour 2026（スタイルC2）',
  'Disfraz de Halloween 2021': 'ハロウィン衣装 2021',
  'Disfraz de Halloween 2026': 'ハロウィン衣装 2026',
  'Gorra de Rayquaza': 'レックウザ帽子',
  'Gorro de Navidad (2016)': 'サンタ帽子（2016）',
  'Traje navideño (2023)': 'ホリデー衣装（2023）',
  'Pikachu Capitán': 'キャプテンピカチュウ',
  'Camisa Batik (Indonesia)': 'バティックシャツ（インドネシア）',
  'Gorro chistera Año Nuevo 2023': 'お正月シルクハット 2023',
  'Camisa de cítricos (Jeju)': 'みかんシャツ（済州島）',
  'Gorra de Umbreon': 'ブラッキー帽子',
  'Disfraz Especial 2026': '特別衣装 2026',
  'Gorra de Charizard': 'リザードン帽子',
  'Camisa Kariyushi (Okinawa)': 'かりゆしウェア（沖縄）',
  'Traje Kurta': 'クルタ衣装',
  'Detective Pikachu': '名探偵ピカチュウ',
  'Corona de flores': '花飾り',
  'Gorro de Pikachu': 'ピカチュウバイザー',
  'Estrella del Pop': 'アイドルピカチュウ',
  'Evento Especial 2026': '特別イベント 2026',
  'Estrella del Rock': 'ハードロックピカチュウ',
  'Gorro Safari': 'サファリハット',
  'Gorra de Lucario': 'ルカリオ帽子',
  'Flores de cerezo': '桜飾り',
  'Sombrero de paja y gafas': '麦わら帽子＆サングラス',
  'Corona de flores (Roja)': '花飾り（赤）',
  'Corona de flores (Verde)': '花飾り（緑）',
  'Corona de flores (Azul)': '花飾り（青）',
  'Corona de flores (Amarilla)': '花飾り（黄）',
  'Corona de flores (Rosa)': '花飾り（ピンク）',
  'Gorra JCC Pokémon': 'ポケカ帽子',
  'Camiseta verde (Safari)': '緑Tシャツ（サファリ）',
  'Camiseta azul (Safari)': '青Tシャツ（サファリ）',
  'Camiseta especial 3': '特別Tシャツ 3',
  'Visera especial (2026)': '特別サンバイザー（2026）',
  'Pikachu Libre': 'マスクド・ピカチュウ',
  'Mundial Pokémon 2022': 'WCS 2022衣装',
  'Mundial Pokémon 2023': 'WCS 2023衣装',
  'Traje de buceo (Mundial 2024)': 'スキューバ衣装（WCS 2024）',
  'Chaqueta Universitaria (Mundial 2025)': 'スタジャン衣装（WCS 2025）',
  'Mundial Pokémon 2026': 'WCS 2026衣装',
  'Gorro navideño (2018)': 'ニット帽（2018）',
  'Traje de invierno (2020)': '冬衣装（2020）',
  'Sombrero de bruja': '魔女帽子',
  'Gorra de Ash': 'サトシ帽子',
  'Gorra especial (2018)': '特別キャップ（2018）',
  'Gorro de Navidad': 'サンタ帽子',
  'Sombrero de verano': '麦わら帽子（夏）',
  'Gorro de invierno (2018)': 'ニット帽（2018）',
  'Corona real': '王冠',
  'Disfraz de Halloween 2022': 'ハロウィン衣装 2022',
  'Lazo Año Nuevo 2024': 'お正月リボン 2024',
  'Disfraz de Halloween 2026 (Var. 1)': 'ハロウィン衣装 2026（別種1）',
  'Flotador de verano': '浮き輪（夏）',
  'Disfraz Wild Area 2026': 'ワイルドエリア 2026衣装',
  'Gorro Meloetta (GO Fest 2021) (Galar)': 'メロエッタ帽子（GO Fest 2021・ガラル）',
  'Collar de Candela (Valor)': 'キャンデラの飾り（ヴァーラー）',
  'Gafas 2020': '2020メガネ',
  'Gafas 2021': '2021メガネ',
  'Sombrero tarta (8.º Aniv.)': 'ケーキハット（8周年）',
  'Disfraz de Banette (Mega/Halloween)': 'ジュペッタ仮装（ハロウィン）',
  'Disfraz Fiesta / Sushi': 'お祭り / 寿司衣装',
  'Disfraz Halloween 2023': 'ハロウィン衣装 2023',
  'Semana de la Moda 2023': 'ファッションウィーク 2023',
  'Atuendo festivo (Invierno 2026)': 'ホリデー衣装（冬 2026）',
  'Brazalete de Spark (Instinto)': 'スパークの飾り（インスティンクト）',
  'Lazo festivo (2020)': 'ホリデーリボン（2020）',
  'Lazo de Blanche (Sabiduría)': 'ブランシェの飾り（ミスティック）',
  'Primavera 2026 (Estilo A)': '春 2026（スタイルA）',
  'Primavera 2026 (Estilo B)': '春 2026（スタイルB）',
  'Gorro navideño (2022)': 'ホリデー帽子（2022）',
  'Disfraz de Verano 2023': '夏衣装 2023',
  'Chaqueta de cuero': 'スタッズジャケット',
  'Sombrero de cowboy': 'カウボーイハット',
  'Gorro de dormir': 'ナイトキャップ',
  'Semana de la Moda (Gafas y pajarita)': 'ファッションウィーク（メガネ＆蝶ネクタイ）',
  'Mewtwo Acorazado (Película)': 'アーマードミュウツー（映画）',
  'Gorro / Gafas Año Nuevo 2022': 'お正月帽子＆メガネ 2022',
  'Corona de flores (Primavera)': '花飾り（春）',
  'Traje festivo (Invierno 2025)': 'ホリデー衣装（冬 2025）',
  'Bufanda solar': '太陽のスカーフ',
  'Bufanda lunar': '月のスカーフ',
  'Gafas 2022': '2022メガネ',
  'Disfraz de Halloween 2025': 'ハロウィン衣装 2025',
  'Disfraz de Primavera 2026': '春衣装 2026',
  'Disfraz de Halloween 2020': 'ハロウィン衣装 2020',
  'Lugia Oscuro Apex': 'シャドウ・ルギアAPEX',
  'Ho-Oh Oscuro Apex': 'シャドウ・ホウオウAPEX',
  'Visera de Verano 2024': '夏のサンバイザー 2024',
  'Disfraz de Litwick': 'ヒトモシ仮装',
  'Traje navideño (2021)': 'ホリデー衣装（2021）',
  'Corona de amatista / Diamante': 'アメジスト / ダイヤ王冠',
  'Corona de perla / Zafiro': 'パール / サファイア王冠',
  'Disfraz de Primavera 2024': '春衣装 2024',
  'Semana de la Moda 2025': 'ファッションウィーク 2025',
  'Disfraz de Halloween': 'ハロウィン衣装',
  'Traje festivo (Invierno 2024)': 'ホリデー衣装（冬 2024）',
  'Disfraz de Halloween 2022 (Normal)': 'ハロウィン衣装 2022（ふつう）',
  'Disfraz de Halloween 2022 (Grande)': 'ハロウィン衣装 2022（おおきい）',
  'Disfraz de Halloween 2022 (Pequeño)': 'ハロウィン衣装 2022（ちいさい）',
  'Disfraz de Halloween 2022 (Extragrande)': 'ハロウィン衣装 2022（とくだい）',
  'Disfraz Wild Area 2025': 'ワイルドエリア 2025衣装',
  'Halloween 2026 (Var. A)': 'ハロウィン 2026（別種A）',
  'Halloween 2026 (Var. P)': 'ハロウィン 2026（別種P）',
  'Disfraz de revisor de tren': '車掌衣装',
  'Sombrero Horizontes (2025)': 'リコとロイの帽子（2025）',
  'Moneda / Tesoro (Var. 1)': 'コイン / 宝（別種1）',
  'Moneda / Tesoro (2026)': 'コイン / 宝（2026）',
};

const FORM_EXACT_JA: Readonly<Record<string, string>> = {
  Kanto: 'カントー',
  Johto: 'ジョウト',
  Hoenn: 'ホウエン',
  Sinnoh: 'シンオウ',
  Teselia: 'イッシュ',
  Unova: 'イッシュ',
  Kalos: 'カロス',
  Alola: 'アローラ',
  Galar: 'ガラル',
  Hisui: 'ヒスイ',
  Paldea: 'パルデア',
  'Paldea (Combate)': 'パルデア（コンバット種）',
  'Paldea (Ardiente)': 'パルデア（ブレイズ種）',
  'Paldea (Acuática)': 'パルデア（ウォーター種）',
  Normal: '通常',
  Sol: 'たいようのすがた',
  Lluvia: 'あまみずのすがた',
  Hielo: 'ゆきぐものすがた',
  Ataque: 'アタックフォルム',
  Defensa: 'ディフェンスフォルム',
  Velocidad: 'スピードフォルム',
  'Tronco Planta': 'くさきのミノ',
  'Tronco Arena': 'すなちのミノ',
  'Tronco Basura': 'ゴミのミノ',
  Encapuchado: 'ネガフォルム',
  Soleado: 'ポジフォルム',
  'Mar Oeste (Rosa)': 'にしのうみ（ピンク）',
  'Mar Este (Azul)': 'ひがしのうみ（青）',
  Macho: 'オス',
  Hembra: 'メス',
  'Macho (Azul)': 'オス（青）',
  'Hembra (Rosa)': 'メス（ピンク）',
  'Macho (Rojo)': 'オス（赤）',
  'Hembra (Blanco)': 'メス（白）',
  Calor: 'ヒートロトム',
  Lavado: 'ウォッシュロトム',
  Frío: 'フロストロトム',
  Ventilador: 'スピンロトム',
  Corte: 'カットロトム',
  'Forma Normal': '通常フォルム',
  'Forma Origen': 'オリジンフォルム',
  'Forma Modificada': 'アナザーフォルム',
  'Forma Tierra': 'ランドフォルム',
  'Forma Cielo': 'スカイフォルム',
  'Raya Roja': 'あかすじのすがた',
  'Raya Azul': 'あおすじのすがた',
  'Raya Blanca': 'しろすじのすがた',
  Primavera: 'はるのすがた',
  Verano: 'なつのすがた',
  Otoño: 'あきのすがた',
  Invierno: 'ふゆのすがた',
  'Forma Avatar': 'けしんフォルム',
  'Forma Tótem': 'れいじゅうフォルム',
  'Kyurem Negro': 'ブラックキュレム',
  'Kyurem Blanco': 'ホワイトキュレム',
  'Forma Habitual': 'いつものすがた',
  'Forma Brío': 'かくごのすがた',
  PiroROM: 'ブレイズカセット',
  HidroROM: 'アクアカセット',
  FulgoROM: 'イナズマカセット',
  CrioROM: 'フリーズカセット',
  'Flor Roja': 'あかいはな',
  'Flor Amarilla': 'きいろのはな',
  'Flor Naranja': 'オレンジいろのはな',
  'Flor Azul': 'あおいはな',
  'Flor Blanca': 'しろいはな',
  'Forma Salvaje': 'やせいのすがた',
  'Corte Corazón': 'ハートカット',
  'Corte Estrella': 'スターカット',
  'Corte Rombo': 'ダイヤカット',
  'Corte Señorita': 'レディカット',
  'Corte Dama': 'マダムカット',
  'Corte Caballero': 'ジェントルカット',
  'Corte Aristócrata': 'クイーンカット',
  'Corte Kabuki': 'カブキカット',
  'Corte Faraón': 'キングダムカット',
  Pequeño: 'ちいさいサイズ',
  Grande: 'おおきいサイズ',
  Extragrande: 'とくだいサイズ',
  'Forma al 10 %': '10%フォルム',
  'Forma al 50 %': '50%フォルム',
  'Forma Completa (100 %)': 'パーフェクトフォルム',
  'Hoopa Contenido': 'いましめられしフーパ',
  'Hoopa Desatado': 'ときはなたれしフーパ',
  'Estilo Apasionado': 'めらめらスタイル',
  'Estilo Animado': 'ぱちぱちスタイル',
  'Estilo Plácido': 'ふらふらスタイル',
  'Estilo Refinado': 'まいまいスタイル',
  'Crepuscular (Dusk)': 'たそがれのすがた',
  'Forma Diurna': 'まひるのすがた',
  'Forma Nocturna': 'まよなかのすがた',
  'Forma Crepuscular': 'たそがれのすがた',
  'Núcleo Rojo': 'あかいろのコア',
  'Núcleo Naranja': 'だいだいいろのコア',
  'Núcleo Amarillo': 'きいろのコア',
  'Núcleo Verde': 'みどりいろのコア',
  'Núcleo Azul': 'みずいろのコア',
  'Núcleo Añil': 'あいいろのコア',
  'Núcleo Violeta': 'むらさきいろのコア',
  'Melena Crepuscular': 'たそがれのたてがみ',
  'Alas del Alba': 'あかつきのつばさ',
  'Ultra Necrozma': 'ウルトラネクロズマ',
  'Color Vetusto': '500ねんまえのいろ',
  'Forma Aguda': 'ハイなすがた',
  'Forma Grave': 'ローなすがた',
  'Forma Falsificada': 'がんさくフォルム',
  'Forma Genuina': 'しんさくフォルム',
  'Guerrero Avezado': 'れきせんのゆうしゃ',
  'Espada Suprema': 'けんのおう',
  'Escudo Supremo': 'たてのおう',
  'Estilo Brusco': 'いちげきのかた',
  'Estilo Fluido': 'れんげきのかた',
  'Familia de Cuatro': '4ひきかぞく',
  'Familia de Tres': '3びきかぞく',
  'Plumaje Verde': 'グリーンフェザー',
  'Plumaje Azul': 'ブルーフェザー',
  'Plumaje Amarillo': 'イエローフェザー',
  'Plumaje Blanco': 'ホワイトフェザー',
  'Forma Curvada': 'そったすがた',
  'Forma Lánguida': 'たれたすがた',
  'Forma Recta': 'のびたすがた',
  'Forma Binodular': 'ふたふしフォルム',
  'Forma Trinodular': 'みつふしフォルム',
  'Forma Andante': 'とほフォルム',
  'Forma Cofre': 'はこフォルム',
};

const ALCREMIE_CREAM_JA: Readonly<Record<string, string>> = {
  'Crema Vainilla': 'ミルキィバニラ',
  'Crema Rosa': 'ミルキィルビー',
  'Crema Té': 'ミルキィまっちゃ',
  'Crema Menta': 'ミルキィミント',
  'Crema Limón': 'ミルキィレモン',
  'Crema Salada': 'ミルキィソルト',
  'Mezcla Rosa': 'ルビーミックス',
  'Mezcla Caramelo': 'キャラメルミックス',
  'Mezcla Tres Sabores': 'トリプルミックス',
};

const ALCREMIE_SWEET_JA: Readonly<Record<string, string>> = {
  Fresa: 'いちご',
  Baya: 'ベリー',
  Corazón: 'ハート',
  Estrella: 'スター',
  Trébol: 'よつば',
  Flor: 'おはな',
  Lazo: 'リボン',
};

/**
 * Unified costume name translator (ES / EN / JA) used by CostumesPanel, TradeMatchPanel,
 * and ShundosPanel so Japanese and English never leak raw Spanish costume labels.
 */
export function translateCostumeName(raw: string, lang: AppLanguage): string {
  if (lang === 'es' || !raw) return raw;
  if (lang === 'ja') {
    const exactJa = COSTUME_EXACT_JA[raw.trim()];
    if (exactJa) return exactJa;
  }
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
  if (lang === 'ja') {
    const trimmed = raw.trim();
    if (FORM_EXACT_JA[trimmed]) return FORM_EXACT_JA[trimmed];
    if (/^Motivo #(\d+)$/i.test(trimmed)) {
      return trimmed.replace(/^Motivo #(\d+)$/i, '模様 #$1');
    }
    const alcremieMatch = trimmed.match(/^(.+?)\s+\((.+?)\)$/);
    if (alcremieMatch) {
      const creamJa = ALCREMIE_CREAM_JA[alcremieMatch[1]];
      const sweetJa = ALCREMIE_SWEET_JA[alcremieMatch[2]];
      if (creamJa && sweetJa) return `${creamJa}（${sweetJa}）`;
    }
  }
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

const EVENT_SPAWN_MODIFIER_MAP: ReadonlyArray<{
  pattern: RegExp;
  es: string;
  en: string;
  ja: string;
}> = [
  // New Year / Party / Holiday / Winter costumes (most specific first)
  { pattern: /\bparty\s+top\s+hat\b/i, es: 'Chistera de fiesta', en: 'Party Top Hat', ja: 'パーティーシルクハット' },
  { pattern: /\bnew\s+year'?s?\s+top\s+hat\b/i, es: 'Chistera de Año Nuevo', en: "New Year's Top Hat", ja: 'お正月シルクハット' },
  { pattern: /\bnew\s+year'?s?\s+hat\b/i, es: 'Gorro de Año Nuevo', en: "New Year's Hat", ja: 'お正月帽子' },
  { pattern: /\bnew\s+year'?s?\s+(?:outfit|attire|costume)\b/i, es: 'Atuendo de Año Nuevo', en: "New Year's Outfit", ja: 'お正月衣装' },
  { pattern: /\bnew\s+year'?s?\s+glasses\b/i, es: 'Gafas de Año Nuevo', en: "New Year's Glasses", ja: 'お正月メガネ' },
  { pattern: /\b(20\d{2})\s+glasses\b/i, es: 'Gafas Año Nuevo', en: 'New Year Glasses', ja: 'お正月メガネ' },
  { pattern: /\bholiday\s+(?:attire|outfit|costume)\b/i, es: 'Atuendo festivo', en: 'Holiday Attire', ja: 'ホリデー衣装' },
  { pattern: /\bwinter\s+(?:attire|outfit|costume|holiday)\b/i, es: 'Atuendo invernal', en: 'Winter Attire', ja: 'ウィンター衣装' },
  { pattern: /\bholiday\s+ribbon\b/i, es: 'Lazo festivo', en: 'Holiday Ribbon', ja: 'ホリデーリボン' },
  { pattern: /\bfestive\s+ribbon\b/i, es: 'Lazo festivo', en: 'Festive Ribbon', ja: 'ホリデーリボン' },
  { pattern: /\bholiday\s+hat\b/i, es: 'Gorro navideño', en: 'Holiday Hat', ja: 'ホリデー帽子' },
  { pattern: /\bfestive\s+hat\b/i, es: 'Gorro festivo', en: 'Festive Hat', ja: 'ホリデー帽子' },
  { pattern: /\bsanta\s+hat\b/i, es: 'Gorro de Papá Noel', en: 'Santa Hat', ja: 'サンタ帽子' },
  { pattern: /\bwinter\s+beanie\b/i, es: 'Gorro de invierno', en: 'Winter Beanie', ja: 'ニット帽' },
  { pattern: /\bparty\s+hat\b/i, es: 'Gorro de fiesta', en: 'Party Hat', ja: 'パーティーハット' },
  { pattern: /\bcake\s+hat\b/i, es: 'Sombrero tarta', en: 'Cake Hat', ja: 'ケーキ帽子' },
  { pattern: /\btop\s+hat\b/i, es: 'Chistera', en: 'Top Hat', ja: 'シルクハット' },
  { pattern: /\bwitch\s+hat\b/i, es: 'Sombrero de bruja', en: 'Witch Hat', ja: '魔女帽子' },
  { pattern: /\bwizard\s+hat\b/i, es: 'Sombrero de mago', en: 'Wizard Hat', ja: '魔法使い帽子' },
  { pattern: /\bhalloween\s+(?:costume|outfit|mischief)\b/i, es: 'Disfraz de Halloween', en: 'Halloween Costume', ja: 'ハロウィン衣装' },
  { pattern: /\bflower\s+crown\b/i, es: 'Corona de flores', en: 'Flower Crown', ja: '花飾り' },
  { pattern: /\bcherry\s+blossoms?\b/i, es: 'Flores de cerezo', en: 'Cherry Blossoms', ja: '桜' },
  { pattern: /\bsun\s+crown\b/i, es: 'Corona de Sol', en: 'Sun Crown', ja: '太陽の王冠' },
  { pattern: /\bmoon\s+crown\b/i, es: 'Corona de Luna', en: 'Moon Crown', ja: '月の王冠' },
  { pattern: /\bcrown\b/i, es: 'Corona', en: 'Crown', ja: '王冠' },
  { pattern: /\bsunglasses\b/i, es: 'Gafas de sol', en: 'Sunglasses', ja: 'サングラス' },
  { pattern: /\b(?:glasses|goggles)\b/i, es: 'Gafas', en: 'Glasses', ja: 'メガネ' },
  { pattern: /\bshaymin\s+scarf\b/i, es: 'Bufanda de Shaymin', en: 'Shaymin Scarf', ja: 'シェイミスカーフ' },
  { pattern: /\bholiday\s+scarf\b/i, es: 'Bufanda festiva', en: 'Holiday Scarf', ja: 'ホリデースカーフ' },
  { pattern: /\bscarf\b/i, es: 'Bufanda', en: 'Scarf', ja: 'スカーフ' },
  { pattern: /\bbow\s+tie\b/i, es: 'Pajarita', en: 'Bow Tie', ja: '蝶ネクタイ' },
  { pattern: /\bribbon\b/i, es: 'Lazo', en: 'Ribbon', ja: 'リボン' },
  { pattern: /\bbow\b/i, es: 'Lazo', en: 'Bow', ja: 'リボン' },
  { pattern: /\bcowboy\s+hat\b/i, es: 'Sombrero vaquero', en: 'Cowboy Hat', ja: 'カウボーイハット' },
  { pattern: /\bexplorer\s+hat\b/i, es: 'Sombrero de explorador', en: 'Explorer Hat', ja: '探検帽子' },
  { pattern: /\bsafari\s+hat\b/i, es: 'Sombrero Safari', en: 'Safari Hat', ja: 'サファリハット' },
  { pattern: /\bdetective(?:\s+hat)?\b/i, es: 'Detective', en: 'Detective', ja: '名探偵' },
  { pattern: /\bcaptain(?:'?s)?(?:\s+hat)?\b/i, es: 'Capitán', en: 'Captain', ja: 'キャプテン' },
  { pattern: /\bstraw\s+hat\b/i, es: 'Sombrero de paja', en: 'Straw Hat', ja: '麦わら帽子' },
  { pattern: /\bnightcap\b/i, es: 'Gorro de dormir', en: 'Nightcap', ja: 'ナイトキャップ' },
  { pattern: /\bfashion(?:able|\s+week)?\b/i, es: 'Semana de la Moda', en: 'Fashion Week', ja: 'ファッションウィーク' },
  { pattern: /\bpop\s+star\b/i, es: 'Estrella del Pop', en: 'Pop Star', ja: 'アイドル' },
  { pattern: /\brock\s+star\b/i, es: 'Estrella del Rock', en: 'Rock Star', ja: 'ハードロック' },
  { pattern: /\bflying\b/i, es: 'Volador', en: 'Flying', ja: 'そらをとぶ' },
  { pattern: /\bscuba\b/i, es: 'Buzo', en: 'Scuba', ja: 'スキューバ' },
  { pattern: /\barmored\b/i, es: 'Acorazado', en: 'Armored', ja: 'アーマード' },
  { pattern: /\bclone\b/i, es: 'Clon', en: 'Clone', ja: 'コピー' },
  { pattern: /\b(?:costumed?|event\s+costume)\b/i, es: 'Disfraz de evento', en: 'Costume', ja: 'イベント衣装' },
  // Alternate battle / form descriptors
  { pattern: /\borigin\s+forme?\b/i, es: 'Forma Origen', en: 'Origin Forme', ja: 'オリジンフォルム' },
  { pattern: /\baltered\s+forme?\b/i, es: 'Forma Modificada', en: 'Altered Forme', ja: 'アナザーフォルム' },
  { pattern: /\btherian\s+forme?\b/i, es: 'Forma Tótem', en: 'Therian Forme', ja: 'れいじゅうフォルム' },
  { pattern: /\bincarnate\s+forme?\b/i, es: 'Forma Avatar', en: 'Incarnate Forme', ja: 'けしんフォルム' },
  { pattern: /\battack\s+forme?\b/i, es: 'Forma Ataque', en: 'Attack Forme', ja: 'アタックフォルム' },
  { pattern: /\bdefense\s+forme?\b/i, es: 'Forma Defensa', en: 'Defense Forme', ja: 'ディフェンスフォルム' },
  { pattern: /\bspeed\s+forme?\b/i, es: 'Forma Velocidad', en: 'Speed Forme', ja: 'スピードフォルム' },
  { pattern: /\bsky\s+forme?\b/i, es: 'Forma Cielo', en: 'Sky Forme', ja: 'スカイフォルム' },
  { pattern: /\bland\s+forme?\b/i, es: 'Forma Tierra', en: 'Land Forme', ja: 'ランドフォルム' },
  { pattern: /\bdusk\s+mane\b/i, es: 'Melena Crepuscular', en: 'Dusk Mane', ja: 'たそがれのたてがみ' },
  { pattern: /\bdawn\s+wings\b/i, es: 'Alas del Alba', en: 'Dawn Wings', ja: 'あかつきのつばさ' },
  { pattern: /\bultra\s+necrozma\b/i, es: 'Ultra Necrozma', en: 'Ultra Necrozma', ja: 'ウルトラネクロズマ' },
  { pattern: /\bresolute\s+forme?\b/i, es: 'Forma Brío', en: 'Resolute Form', ja: 'かくごのすがた' },
  { pattern: /\bordinary\s+forme?\b/i, es: 'Forma Habitual', en: 'Ordinary Form', ja: 'いつものすがた' },
  { pattern: /\b10%\s+forme?\b/i, es: 'Forma al 10 %', en: '10% Forme', ja: '10%フォルム' },
  { pattern: /\b50%\s+forme?\b/i, es: 'Forma al 50 %', en: '50% Forme', ja: '50%フォルム' },
  { pattern: /\bcomplete\s+forme?\b/i, es: 'Forma Completa (100 %)', en: 'Complete Forme', ja: 'パーフェクトフォルム' },
  { pattern: /\bdusk\s+form\b/i, es: 'Forma Crepuscular', en: 'Dusk Form', ja: 'たそがれのすがた' },
  { pattern: /\bcrowned\s+sword\b/i, es: 'Espada Suprema', en: 'Crowned Sword', ja: 'けんのおう' },
  { pattern: /\bcrowned\s+shield\b/i, es: 'Escudo Supremo', en: 'Crowned Shield', ja: 'たてのおう' },
  { pattern: /\bsingle\s+strike\b/i, es: 'Estilo Brusco', en: 'Single Strike', ja: 'いちげきのかた' },
  { pattern: /\brapid\s+strike\b/i, es: 'Estilo Fluido', en: 'Rapid Strike', ja: 'れんげきのかた' },
  { pattern: /\bapex\s+shadow\b/i, es: 'Oscuro Apex', en: 'Apex Shadow', ja: 'シャドウAPEX' },
  { pattern: /\bshadow\b/i, es: 'Oscuro', en: 'Shadow', ja: 'シャドウ' },
  { pattern: /\bdynamax\b/i, es: 'Dinamax', en: 'Dynamax', ja: 'ダイマックス' },
  { pattern: /\bgigantamax\b/i, es: 'Gigamax', en: 'Gigantamax', ja: 'キョダイマックス' },
];

/**
 * Translates live LeekDuck / catalog event spawn labels (e.g. "Party Top Hat Pikachu",
 * "Ribbon Jigglypuff", "New Years Hat Hoothoot", "Alolan Vulpix", "Tangrowth (Atuendo invernal)")
 * into clean, natural Spanish, English, or Japanese.
 */
export function translateEventSpawnName(
  rawName: string,
  lang: AppLanguage,
  baseSpeciesName: string,
  localizedSpeciesName: string
): string {
  const raw = rawName.trim();
  if (!raw) return localizedSpeciesName;
  if (!baseSpeciesName) return translateEventText(raw, lang);

  const esc = baseSpeciesName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const speciesRe = new RegExp(`\\b${esc}\\b`, 'i');

  if (raw.toLowerCase() === baseSpeciesName.toLowerCase()) {
    return localizedSpeciesName;
  }

  const megaMatch = raw.match(new RegExp(`^(Mega|Primal)\\s+${esc}(?:\\s+([XYZ]))?$`, 'i'));
  if (megaMatch) {
    const isPrimal = megaMatch[1].toLowerCase() === 'primal';
    const suf = megaMatch[2] ? ` ${megaMatch[2].toUpperCase()}` : '';
    if (isPrimal) {
      if (lang === 'ja') return `ゲンシ${localizedSpeciesName}`;
      if (lang === 'en') return `Primal ${localizedSpeciesName}`;
      return `${localizedSpeciesName} Primigenio`;
    }
    if (lang === 'ja') return `メガ${localizedSpeciesName}${suf}`;
    return `Mega ${localizedSpeciesName}${suf}`;
  }

  const alreadySpanishRegional = new RegExp(`^${esc}\\s+de\\s+(Alola|Galar|Hisui|Paldea)`, 'i').test(raw);
  const alreadyParentheticalEs =
    new RegExp(`^${esc}\\s*\\(`, 'i').test(raw) &&
    !EVENT_SPAWN_MODIFIER_MAP.some((m) => m.pattern.test(raw));
  if (alreadySpanishRegional || alreadyParentheticalEs) {
    if (lang === 'es') return raw;
    if (lang === 'en') return translateEventText(raw, 'en');
    const regMatch = raw.match(new RegExp(`^${esc}\\s+de\\s+(Alola|Galar|Hisui|Paldea)(.*)$`, 'i'));
    if (regMatch) {
      const regJa: Record<string, string> = {
        alola: 'アローラ',
        galar: 'ガラル',
        hisui: 'ヒスイ',
        paldea: 'パルデア',
      };
      const rest = regMatch[2].trim();
      return rest
        ? `${regJa[regMatch[1].toLowerCase()] ?? ''}${localizedSpeciesName}${translateEventText(rest, 'ja')}`
        : `${regJa[regMatch[1].toLowerCase()] ?? ''}${localizedSpeciesName}`;
    }
    const translated = translateEventText(raw, 'ja');
    return translated.replace(speciesRe, localizedSpeciesName);
  }

  let remainder = raw;
  let regional: 'alola' | 'galar' | 'hisui' | 'paldea' | null = null;
  if (/\balolan\b/i.test(remainder)) {
    regional = 'alola';
    remainder = remainder.replace(/\balolan\b/gi, '');
  } else if (/\bgalarian\b/i.test(remainder)) {
    regional = 'galar';
    remainder = remainder.replace(/\bgalarian\b/gi, '');
  } else if (/\bhisuian\b/i.test(remainder)) {
    regional = 'hisui';
    remainder = remainder.replace(/\bhisuian\b/gi, '');
  } else if (/\bpaldean\b/i.test(remainder)) {
    regional = 'paldea';
    remainder = remainder.replace(/\bpaldean\b/gi, '');
  }

  const hasSpecies = speciesRe.test(remainder);
  if (hasSpecies) {
    remainder = remainder
      .replace(speciesRe, ' ')
      .replace(/\b(?:wearing|with|in)\s+(?:a|an|the)?\b/gi, ' ')
      .replace(/[()[\]]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  const matchedModifiers: { es: string; en: string; ja: string }[] = [];
  if (hasSpecies && remainder) {
    let working = remainder;
    for (const mod of EVENT_SPAWN_MODIFIER_MAP) {
      if (mod.pattern.test(working)) {
        matchedModifiers.push({ es: mod.es, en: mod.en, ja: mod.ja });
        working = working.replace(mod.pattern, ' ').replace(/\s+/g, ' ').trim();
      }
    }
  }

  if (regional || matchedModifiers.length > 0) {
    const regNames = {
      alola: { es: 'de Alola', en: 'Alolan', ja: 'アローラ' },
      galar: { es: 'de Galar', en: 'Galarian', ja: 'ガラル' },
      hisui: { es: 'de Hisui', en: 'Hisuian', ja: 'ヒスイ' },
      paldea: { es: 'de Paldea', en: 'Paldean', ja: 'パルデア' },
    };

    if (lang === 'es') {
      const speciesPart = regional
        ? `${localizedSpeciesName} ${regNames[regional].es}`
        : localizedSpeciesName;
      if (matchedModifiers.length === 0) return speciesPart;
      return `${speciesPart} (${matchedModifiers.map((m) => m.es).join(', ')})`;
    }
    if (lang === 'ja') {
      const speciesPart = regional
        ? `${regNames[regional].ja}${localizedSpeciesName}`
        : localizedSpeciesName;
      if (matchedModifiers.length === 0) return speciesPart;
      return `${speciesPart}（${matchedModifiers.map((m) => m.ja).join('・')}）`;
    }
    const speciesPart = regional
      ? `${regNames[regional].en} ${localizedSpeciesName}`
      : localizedSpeciesName;
    if (matchedModifiers.length === 0) return speciesPart;
    return `${speciesPart} (${matchedModifiers.map((m) => m.en).join(', ')})`;
  }

  const fallback = translateEventText(raw, lang);
  if (lang === 'ja') {
    return fallback.replace(speciesRe, localizedSpeciesName);
  }
  return fallback;
}

/**
 * Unified combat/regional form variant translator (ES / EN / JA) shared by
 * ShowcasePanel, PvpEvaluatorPanel, and RaidCheatsheetPanel.
 * Translates BOTH the species name (when `baseSpeciesName` & `localizedSpeciesName` are supplied)
 * AND the form descriptor so Japanese never leaks Western species names like "Ninetales アローラのすがた".
 */
export function translateCombatFormLabel(
  label: string,
  lang: AppLanguage,
  baseSpeciesName?: string,
  localizedSpeciesName?: string
): string {
  if (!label || lang === 'es') return label;

  if (lang === 'en') {
    return translateEventText(label, 'en')
      .replace(/^(.+?)\s+de Paldea\s*\(Combate\)$/i, 'Paldean $1 (Combat)')
      .replace(/^(.+?)\s+de Paldea\s*\(Ardiente\)$/i, 'Paldean $1 (Blaze)')
      .replace(/^(.+?)\s+de Paldea\s*\(Acuática\)$/i, 'Paldean $1 (Aqua)')
      .replace(/^Mewtwo Acorazado$/i, 'Armored Mewtwo')
      .replace(/^Deoxys Ataque$/i, 'Deoxys Attack')
      .replace(/^Deoxys Defensa$/i, 'Deoxys Defense')
      .replace(/^Deoxys Velocidad$/i, 'Deoxys Speed')
      .replace(/\bOrigen$/i, 'Origin')
      .replace(/^Shaymin Cielo$/i, 'Shaymin Sky')
      .replace(/\bTótem$/i, 'Therian')
      .replace(/^Kyurem Negro$/i, 'Black Kyurem')
      .replace(/^Kyurem Blanco$/i, 'White Kyurem')
      .replace(/^Keldeo Brío$/i, 'Keldeo Resolute')
      .replace(/^Zygarde 10 %$/i, 'Zygarde 10%')
      .replace(/^Zygarde Completo \(100 %\)$/i, 'Zygarde Complete (100%)')
      .replace(/\bExtragrande$/i, 'Super')
      .replace(/\bPequeño$/i, 'Small')
      .replace(/\bGrande$/i, 'Large')
      .replace(/^(Pumpkaboo|Gourgeist)\s+Normal$/i, '$1 Average')
      .replace(/^Hoopa Desatado$/i, 'Hoopa Unbound')
      .replace(/^Lycanroc Diurno$/i, 'Lycanroc Midday')
      .replace(/^Lycanroc Nocturno$/i, 'Lycanroc Midnight')
      .replace(/^Lycanroc Crepuscular$/i, 'Lycanroc Dusk')
      .replace(/^Necrozma Melena Crepuscular$/i, 'Dusk Mane Necrozma')
      .replace(/^Necrozma Alas del Alba$/i, 'Dawn Wings Necrozma')
      .replace(/^Zacian Espada Suprema$/i, 'Crowned Sword Zacian')
      .replace(/^Zamazenta Escudo Supremo$/i, 'Crowned Shield Zamazenta')
      .replace(/^Basculegion Hembra$/i, 'Basculegion Female')
      .replace(/\bOscuro\b/gi, 'Shadow')
      .replace(/\bOscura\b/gi, 'Shadow');
  }

  // Japanese (ja): localize species name + form suffix cleanly
  let out = label;
  if (baseSpeciesName && localizedSpeciesName) {
    const esc = baseSpeciesName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    out = out.replace(new RegExp(`^${esc}(?=\\s|$)`, 'i'), localizedSpeciesName);
  }
  return out
    .replace(/\s+de Paldea\s*\(Combate\)$/i, '（パルデア・コンバット種）')
    .replace(/\s+de Paldea\s*\(Ardiente\)$/i, '（パルデア・ブレイズ種）')
    .replace(/\s+de Paldea\s*\(Acuática\)$/i, '（パルデア・ウォーター種）')
    .replace(/\s+de Alola$/i, '（アローラのすがた）')
    .replace(/\s+de Galar$/i, '（ガラルのすがた）')
    .replace(/\s+de Hisui$/i, '（ヒスイのすがた）')
    .replace(/\s+de Paldea$/i, '（パルデアのすがた）')
    .replace(/\s+Acorazado$/i, '（アーマード）')
    .replace(/\s+Ataque$/i, '（アタックフォルム）')
    .replace(/\s+Defensa$/i, '（ディフェンスフォルム）')
    .replace(/\s+Velocidad$/i, '（スピードフォルム）')
    .replace(/\s+Origen$/i, '（オリジンフォルム）')
    .replace(/\s+Cielo$/i, '（スカイフォルム）')
    .replace(/\s+Tótem$/i, '（れいじゅうフォルム）')
    .replace(/\s+Negro$/i, '（ブラック）')
    .replace(/\s+Blanco$/i, '（ホワイト）')
    .replace(/\s+Extragrande$/i, '（とくだいサイズ）')
    .replace(/\s+Pequeño$/i, '（ちいさいサイズ）')
    .replace(/\s+Grande$/i, '（おおきいサイズ）')
    .replace(/\s+Normal$/i, '（ふつうのサイズ）')
    .replace(/\s+Desatado$/i, '（ときはなたれしすがた）')
    .replace(/\s+Diurno$/i, '（まひるのすがた）')
    .replace(/\s+Nocturno$/i, '（まよなかのすがた）')
    .replace(/\s+Crepuscular$/i, '（たそがれのすがた）')
    .replace(/\s+Melena Crepuscular$/i, '（たそがれのたてがみ）')
    .replace(/\s+Alas del Alba$/i, '（あかつきのつばさ）')
    .replace(/^Ultra\s+Necrozma$/i, 'ウルトラネクロズマ')
    .replace(/\s+Brío$/i, '（かくごのすがた）')
    .replace(/\s+10 %$/i, '（10%フォルム）')
    .replace(/\s+Completo \(100 %\)$/i, '（パーフェクトフォルム）')
    .replace(/\s+Espada Suprema$/i, '（けんのおう）')
    .replace(/\s+Escudo Supremo$/i, '（たてのおう）')
    .replace(/\s+Hembra$/i, '（メスのすがた）')
    .replace(/\bOscur[oa]\b/gi, 'シャドウ');
}
