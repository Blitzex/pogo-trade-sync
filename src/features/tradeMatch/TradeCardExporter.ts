import { POKEDEX_BY_ID, formatDexNumber } from '../../data/pokedex';
import { getAppLanguage, tr } from '../../i18n/es';
import type { TrainerProfile, TradeOfferEntry } from '../../types/appTypes';

export interface TradeCardExportOptions {
  profile: TrainerProfile;
  wantedDexIds: number[];
  wantedShinyDexIds?: number[];
  wantedCategoryLabel: string;
  offers: TradeOfferEntry[];
  teamAccentHex: string;
}

/**
 * Generates a crisp, shareable PNG infographic ("Busco / Ofrezco") via Canvas
 * ready to save or share in WhatsApp / Discord.
 */
export function renderTradeCardCanvas(options: TradeCardExportOptions): HTMLCanvasElement {
  const canvas = document.createElement('canvas');
  canvas.width = 1080;
  canvas.height = 1350;
  const ctx = canvas.getContext('2d');
  if (!ctx) return canvas;

  // Discord-grade dark background
  ctx.fillStyle = '#15171e';
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Team accent header bar
  ctx.fillStyle = options.teamAccentHex;
  ctx.fillRect(0, 0, canvas.width, 16);

  // Header card
  ctx.fillStyle = '#1e2028';
  roundRect(ctx, 48, 52, 984, 170, 28);
  ctx.fill();

  ctx.fillStyle = '#f2f3f5';
  ctx.font = 'bold 48px sans-serif';
  ctx.fillText(options.profile.username, 84, 126);

  ctx.fillStyle = '#b5bac1';
  ctx.font = '600 26px sans-serif';
  const lang = getAppLanguage();
  const primaryCode = options.profile.friendCodes?.[0]?.code;
  const sub = [
    'TradeSync PG',
    options.profile.trainerLevel ? `${tr('Nv.', 'Lv.', lang)} ${options.profile.trainerLevel}` : '',
    primaryCode ? `${tr('Código:', 'Code:', lang)} ${primaryCode}` : '',
  ]
    .filter(Boolean)
    .join('  ·  ');
  ctx.fillText(sub, 84, 178);

  const shinyWanted = options.wantedShinyDexIds ?? [];
  const hasBothWanted = options.wantedDexIds.length > 0 && shinyWanted.length > 0;

  if (hasBothWanted) {
    // Section 1A: BUSCO CIENES (100%)
    drawSection(
      ctx,
      48,
      252,
      984,
      305,
      `${tr('BUSCO · CIENES 100%', 'WANTED · 100% HUNDOS', lang)} (${options.wantedDexIds.length})`,
      '#6366f1',
      options.wantedDexIds.slice(0, 18).map((id) => {
        const sp = POKEDEX_BY_ID.get(id);
        return `#${formatDexNumber(id)} ${sp?.name ?? id}`;
      })
    );

    // Section 1B: BUSCO SHINIES
    drawSection(
      ctx,
      48,
      582,
      984,
      305,
      `${tr('BUSCO · ★ SHINIES', 'WANTED · ★ SHINIES', lang)} (${shinyWanted.length})`,
      '#f59e0b',
      shinyWanted.slice(0, 18).map((id) => {
        const sp = POKEDEX_BY_ID.get(id);
        return `★ #${formatDexNumber(id)} ${sp?.name ?? id}`;
      })
    );

    // Section 2: OFREZCO
    drawSection(
      ctx,
      48,
      912,
      984,
      350,
      `${tr('OFREZCO PARA CAMBIAR', 'OFFERING FOR TRADE', lang)} (${options.offers.length})`,
      '#23a55a',
      options.offers.slice(0, 21).map((o) => {
        const sp = POKEDEX_BY_ID.get(o.dexId);
        const star = o.shiny ? '★ ' : '';
        return `${star}#${formatDexNumber(o.dexId)} ${sp?.name ?? o.dexId}`;
      })
    );
  } else {
    const showingShinyOnly = options.wantedDexIds.length === 0 && shinyWanted.length > 0;
    const activeIds = showingShinyOnly ? shinyWanted : options.wantedDexIds;
    const activeTitle = showingShinyOnly
      ? `${tr('BUSCO · ★ SHINIES', 'WANTED · ★ SHINIES', lang)} (${shinyWanted.length})`
      : `${tr('BUSCO', 'WANTED', lang)} (${options.wantedCategoryLabel} · ${options.wantedDexIds.length})`;
    const activeAccent = showingShinyOnly ? '#f59e0b' : options.teamAccentHex;

    // Section 1: BUSCO
    drawSection(
      ctx,
      48,
      256,
      984,
      480,
      activeTitle,
      activeAccent,
      activeIds.slice(0, 36).map((id) => {
        const sp = POKEDEX_BY_ID.get(id);
        return `${showingShinyOnly ? '★ ' : ''}#${formatDexNumber(id)} ${sp?.name ?? id}`;
      })
    );

    // Section 2: OFREZCO
    drawSection(
      ctx,
      48,
      770,
      984,
      480,
      `${tr('OFREZCO PARA CAMBIAR', 'OFFERING FOR TRADE', lang)} (${options.offers.length})`,
      '#23a55a',
      options.offers.slice(0, 36).map((o) => {
        const sp = POKEDEX_BY_ID.get(o.dexId);
        const star = o.shiny ? '★ ' : '';
        return `${star}#${formatDexNumber(o.dexId)} ${sp?.name ?? o.dexId}`;
      })
    );
  }

  // Footer
  ctx.fillStyle = '#80848e';
  ctx.font = '600 22px sans-serif';
  ctx.fillText(tr('Generado con TradeSync PG', 'Generated with TradeSync PG', lang), 48, 1304);

  return canvas;
}

function drawSection(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  title: string,
  accent: string,
  items: string[]
): void {
  ctx.fillStyle = '#1e2028';
  roundRect(ctx, x, y, w, h, 28);
  ctx.fill();

  ctx.fillStyle = accent;
  ctx.font = 'bold 28px sans-serif';
  ctx.fillText(title, x + 36, y + 54);

  if (items.length === 0) {
    ctx.fillStyle = '#80848e';
    ctx.font = '500 24px sans-serif';
    ctx.fillText(tr('Sin elementos añadidos todavía.', 'No items added yet.'), x + 36, y + 112);
    return;
  }

  const cols = 3;
  const colW = (w - 72) / cols;
  ctx.font = '600 22px sans-serif';
  items.forEach((label, idx) => {
    const col = idx % cols;
    const row = Math.floor(idx / cols);
    const px = x + 36 + col * colW;
    const py = y + 98 + row * 32;
    if (py > y + h - 22) return;
    ctx.fillStyle = '#f2f3f5';
    ctx.fillText(label.slice(0, 22), px, py);
  });
}

function roundRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number
): void {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r);
  ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r);
  ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}

export function downloadTradeCardPng(options: TradeCardExportOptions): string {
  const canvas = renderTradeCardCanvas(options);
  const dataUrl = canvas.toDataURL('image/png');
  try {
    const a = document.createElement('a');
    a.href = dataUrl;
    a.download = `tradesync-${options.profile.username.toLowerCase().replace(/[^a-z0-9]+/g, '-')}.png`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  } catch {
    // Non-DOM test environment fallback
  }
  return dataUrl;
}
