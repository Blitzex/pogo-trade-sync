import { Capacitor, registerPlugin } from '@capacitor/core';

export interface PlayBillingProduct {
  productId: string;
  title: string;
  description: string;
  formattedPrice?: string;
  priceCurrencyCode?: string;
  priceAmountMicros?: number;
}

interface PlayBillingNativePlugin {
  isAvailable(): Promise<{ available: boolean; channel: string }>;
  queryProducts(options: { productIds: string[] }): Promise<{ products: PlayBillingProduct[] }>;
  purchaseTip(options: {
    productId: string;
  }): Promise<{ ok: boolean; status: string; productId?: string }>;
}

const PlayBillingNative = registerPlugin<PlayBillingNativePlugin>('PlayBilling');

export interface TipTierDef {
  productId: string;
  emoji: string;
  labelEs: string;
  labelEn: string;
  labelJa: string;
  fallbackPrice: string;
}

/**
 * Voluntary Play Store tip tiers (100% Google Play Payments Policy compliant:
 * zero digital perks, zero unlockables, consumable one-time products).
 */
export const PLAY_TIP_TIERS: readonly TipTierDef[] = [
  {
    productId: 'tradesync_tip_soda',
    emoji: '🥤',
    labelEs: 'Invitar a un refresco',
    labelEn: 'Buy a soda',
    labelJa: 'ジュースを1本おごる',
    fallbackPrice: '0,99 €',
  },
  {
    productId: 'tradesync_tip_support',
    emoji: '⭐',
    labelEs: 'Apoyar el proyecto',
    labelEn: 'Support the project',
    labelJa: '開発を応援する',
    fallbackPrice: '3,99 €',
  },
  {
    productId: 'tradesync_tip_super',
    emoji: '🚀',
    labelEs: 'Súper apoyo',
    labelEn: 'Super support',
    labelJa: 'スペシャル応援',
    fallbackPrice: '8,99 €',
  },
];

export async function getPlayBillingStatus(): Promise<{
  available: boolean;
  channel: string;
}> {
  if (!Capacitor.isNativePlatform() || Capacitor.getPlatform() !== 'android') {
    return { available: false, channel: 'web' };
  }
  try {
    return await PlayBillingNative.isAvailable();
  } catch {
    return { available: false, channel: 'sideload' };
  }
}

export async function loadPlayTipProducts(): Promise<PlayBillingProduct[]> {
  const status = await getPlayBillingStatus();
  if (!status.available) return [];
  try {
    const res = await PlayBillingNative.queryProducts({
      productIds: PLAY_TIP_TIERS.map((t) => t.productId),
    });
    return Array.isArray(res?.products) ? res.products : [];
  } catch {
    return [];
  }
}

export async function launchPlayTipPurchase(productId: string): Promise<{
  ok: boolean;
  status: string;
}> {
  const status = await getPlayBillingStatus();
  if (!status.available) {
    return { ok: false, status: 'not_play_store' };
  }
  try {
    const res = await PlayBillingNative.purchaseTip({ productId });
    return { ok: Boolean(res?.ok), status: res?.status || 'error' };
  } catch {
    return { ok: false, status: 'error' };
  }
}
