import { DEFAULT_BOX_ITEMS, getBoxItemShortLabel, type BoxItemDefinition } from './boxCatalog';
import { getAppLanguage, tr } from '../../i18n/es';

export type BoxValuePreset = 'all' | 'passes_only' | 'incubators_only' | 'custom';
export type BoxVerdict = 'chollo' | 'buena' | 'justa' | 'timo';

export interface BoxEvaluationInput {
  boxPriceCoins: number;
  counts: Record<string, number>;
  preset: BoxValuePreset;
  ignoreFarmableFiller: boolean;
  /** Optional custom item market price overrides (coins per unit) */
  customPrices?: Record<string, number>;
  /** For preset === 'custom', which item IDs count toward personal value */
  valuedItemIds?: Record<string, boolean>;
}

export interface BoxEvaluationResult {
  boxPriceCoins: number;
  officialValueCoins: number;
  realMarketValueCoins: number;
  officialSavingsPct: number;
  realSavingsPct: number;
  verdict: BoxVerdict;
  verdictLabel: string;
  costPerKeyItem: { id: string; label: string; count: number; effectiveCoins: number }[];
  totalItems: number;
}

function isItemValued(
  item: BoxItemDefinition,
  preset: BoxValuePreset,
  ignoreFarmableFiller: boolean,
  valuedItemIds?: Record<string, boolean>
): boolean {
  if (ignoreFarmableFiller && item.isFarmableFiller) return false;
  if (preset === 'passes_only') {
    return item.id === 'premium_pass' || item.id === 'remote_pass';
  }
  if (preset === 'incubators_only') {
    return item.id === 'incubator' || item.id === 'super_incubator';
  }
  if (preset === 'custom' && valuedItemIds) {
    return valuedItemIds[item.id] !== false;
  }
  return true;
}

export function evaluateShopBox(input: BoxEvaluationInput): BoxEvaluationResult {
  const price = Math.max(0, Math.round(input.boxPriceCoins));
  let officialValue = 0;
  let realValue = 0;
  let totalItems = 0;
  const keyItems: { id: string; label: string; count: number; effectiveCoins: number }[] = [];

  for (const item of DEFAULT_BOX_ITEMS) {
    const qty = Math.max(0, Math.floor(input.counts[item.id] ?? 0));
    if (qty <= 0) continue;
    totalItems += qty;

    const unitMarket =
      input.customPrices && typeof input.customPrices[item.id] === 'number'
        ? Math.max(0, input.customPrices[item.id])
        : item.marketCoins;

    officialValue += qty * item.officialCoins;

    if (isItemValued(item, input.preset, input.ignoreFarmableFiller, input.valuedItemIds)) {
      realValue += qty * unitMarket;
    }

    if (item.category === 'key') {
      keyItems.push({
        id: item.id,
        label: getBoxItemShortLabel(item, getAppLanguage()),
        count: qty,
        effectiveCoins: price > 0 ? Number((price / qty).toFixed(1)) : 0,
      });
    }
  }

  const officialSavingsPct =
    price > 0 && officialValue > 0
      ? Number((((officialValue - price) / officialValue) * 100).toFixed(1))
      : 0;
  const realSavingsPct =
    price === 0 || totalItems === 0
      ? 0
      : realValue > 0
        ? Number((((realValue - price) / realValue) * 100).toFixed(1))
        : -100;

  let verdict: BoxVerdict = 'justa';
  let verdictLabel = tr('Oferta justa', 'Fair deal');
  if (price === 0 || totalItems === 0) {
    verdict = 'justa';
    verdictLabel = tr('Añade objetos y precio', 'Add items & price');
  } else if (realSavingsPct >= 15) {
    verdict = 'chollo';
    verdictLabel = tr('🔥 Chollo real', '🔥 Great bargain');
  } else if (realSavingsPct >= 0) {
    verdict = 'buena';
    verdictLabel = tr('✅ Buena oferta', '✅ Good deal');
  } else if (realSavingsPct >= -15) {
    verdict = 'justa';
    verdictLabel = tr('⚖️ Justa / normal', '⚖️ Fair / average');
  } else {
    verdict = 'timo';
    verdictLabel = tr('❌ Mala oferta (Timo)', '❌ Bad deal (Overpriced)');
  }

  return {
    boxPriceCoins: price,
    officialValueCoins: Math.round(officialValue),
    realMarketValueCoins: Math.round(realValue),
    officialSavingsPct,
    realSavingsPct,
    verdict,
    verdictLabel,
    costPerKeyItem: keyItems,
    totalItems,
  };
}

/**
 * Helper to parse pasted shop box text (Spanish or English) into item counts and coin price.
 * Example: "5425 monedas: 99 pases premium, 2 superincubadoras, 5 huevos suerte"
 */
export function parseBoxTextHelper(rawText: string): {
  priceCoins?: number;
  counts: Record<string, number>;
} {
  const text = rawText.toLowerCase();
  const counts: Record<string, number> = {};
  let priceCoins: number | undefined;

  const priceMatch = text.match(/(\d{2,5})\s*(?:pok[eé]?monedas|monedas|coins|pc)/i);
  if (priceMatch) {
    priceCoins = parseInt(priceMatch[1], 10);
  }

  const patterns: [string, RegExp][] = [
    ['premium_pass', /(\d+)\s*(?:x\s*)?(?:pases?\s*(?:de\s*combate\s*)?premium|premium\s*(?:battle\s*)?pass)/i],
    ['remote_pass', /(\d+)\s*(?:x\s*)?(?:pases?\s*(?:de\s*incursi[oó]n\s*)?remotos?|remote\s*raid\s*pass)/i],
    ['super_incubator', /(\d+)\s*(?:x\s*)?(?:s[uú]per\s*incubadoras?|super\s*incubators?)/i],
    ['incubator', /(\d+)\s*(?:x\s*)?(?:(?<!s[uú]per\s*)incubadoras?|(?<!super\s*)incubators?)/i],
    ['max_particles', /(\d+)\s*(?:x\s*)?(?:part[ií]culas?\s*max|max\s*particles?)/i],
    ['elite_tm', /(\d+)\s*(?:x\s*)?(?:mt\s*[eé]lite|elite\s*tm)/i],
    ['star_piece', /(\d+)\s*(?:x\s*)?(?:trozos?\s*estrella|star\s*pieces?)/i],
    ['lucky_egg', /(\d+)\s*(?:x\s*)?(?:huevos?\s*suerte|lucky\s*eggs?)/i],
    ['poffin', /(\d+)\s*(?:x\s*)?(?:pokochos?|poffins?)/i],
    ['rocket_radar', /(\d+)\s*(?:x\s*)?(?:radares?\s*rocket|rocket\s*radars?)/i],
  ];

  for (const [id, regex] of patterns) {
    const m = text.match(regex);
    if (m) {
      counts[id] = parseInt(m[1], 10);
    }
  }

  return { priceCoins, counts };
}
