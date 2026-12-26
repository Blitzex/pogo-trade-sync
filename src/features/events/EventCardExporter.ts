import { POKEDEX_BY_ID, formatDexNumber } from '../../data/pokedex';
import { getAppLanguage, tr } from '../../i18n/es';
import { translateDateRangeText, translateEventText } from '../../i18n/dynamicTranslator';
import type { EventTargetMark } from '../../types/appTypes';
import type { EventTemplate } from './eventsCatalog';

export async function generateEventCardPngDataUrl(params: {
  event: EventTemplate;
  username: string;
  marks: Record<string, EventTargetMark>;
  accentHex: string;
}): Promise<string> {
  const lang = getAppLanguage();
  const canvas = document.createElement('canvas');
  canvas.width = 1080;
  canvas.height = 1350;
  const ctx = canvas.getContext('2d');
  if (!ctx) throw new Error(tr('Canvas 2D no disponible', '2D Canvas unavailable', lang));

  // Background
  ctx.fillStyle = '#15171e';
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Accent header strip
  ctx.fillStyle = params.accentHex || '#5865f2';
  ctx.fillRect(0, 0, canvas.width, 18);

  const eventTitle = translateEventText(params.event.name, lang);
  const eventDateRange = translateDateRangeText(params.event.dateRange, lang);

  // Title
  ctx.fillStyle = '#ffffff';
  ctx.font = '900 50px system-ui, -apple-system, sans-serif';
  ctx.fillText(eventTitle.slice(0, 32), 56, 104);

  ctx.fillStyle = '#9aa1b2';
  ctx.font = '600 26px system-ui, -apple-system, sans-serif';
  ctx.fillText(
    tr(
      `Plan de @${params.username} · ${eventDateRange} · TradeSync PG`,
      `@${params.username}'s plan · ${eventDateRange} · TradeSync PG`,
      lang
    ),
    56,
    148
  );

  const uniqueEntries = new Map<string, { dexId: number; label: string }>();
  for (const s of params.event.sections) {
    for (const custom of s.customEntries ?? []) {
      if (!uniqueEntries.has(custom.markKey)) {
        uniqueEntries.set(custom.markKey, {
          dexId: custom.dexId,
          label: translateEventText(custom.displayName, lang),
        });
      }
    }
    for (const id of s.dexIds) {
      const key = String(id);
      if (!uniqueEntries.has(key)) {
        uniqueEntries.set(key, {
          dexId: id,
          label: POKEDEX_BY_ID.get(id)?.name ?? `#${id}`,
        });
      }
    }
  }

  const allEntries = Array.from(uniqueEntries.entries()).map(([markKey, info]) => ({
    markKey,
    dexId: info.dexId,
    label: info.label,
  }));
  const priorities = allEntries.filter((e) => params.marks[e.markKey]?.interest === 'priority');
  const interested = allEntries.filter((e) => params.marks[e.markKey]?.interest === 'interested');

  const drawSection = (
    title: string,
    items: Array<{ markKey: string; dexId: number; label: string }>,
    startY: number,
    badgeColor: string
  ): number => {
    ctx.fillStyle = badgeColor;
    ctx.font = '800 30px system-ui, -apple-system, sans-serif';
    ctx.fillText(`${title} (${items.length})`, 56, startY);

    let y = startY + 26;
    const colWidth = 468;
    const cols = 2;

    if (items.length === 0) {
      ctx.fillStyle = '#6c7385';
      ctx.font = '500 24px system-ui, -apple-system, sans-serif';
      ctx.fillText(tr('Ninguno marcado', 'None marked', lang), 56, y + 32);
      return y + 72;
    }

    items.slice(0, 14).forEach((item, idx) => {
      const col = idx % cols;
      const row = Math.floor(idx / cols);
      const x = 56 + col * (colWidth + 32);
      const cardY = y + row * 68;

      ctx.fillStyle = '#20232d';
      ctx.fillRect(x, cardY, colWidth, 56);
      ctx.fillStyle = badgeColor;
      ctx.fillRect(x, cardY, 8, 56);

      const tags = params.marks[item.markKey]?.tags ?? [];
      ctx.fillStyle = '#f2f3f5';
      ctx.font = '700 22px system-ui, -apple-system, sans-serif';
      ctx.fillText(`#${formatDexNumber(item.dexId)} ${item.label.slice(0, 22)}`, x + 22, cardY + 36);

      if (tags.length > 0) {
        ctx.fillStyle = '#c5cad6';
        ctx.font = '700 18px monospace';
        const tagStr = tags.join(' · ');
        ctx.fillText(tagStr, x + colWidth - tagStr.length * 11 - 16, cardY + 35);
      }
    });

    const rowsUsed = Math.ceil(Math.min(items.length, 14) / cols);
    return y + rowsUsed * 68 + 40;
  };

  const nextY = drawSection(
    tr('🔥 PRIORIDAD / ME FALTA', '🔥 PRIORITY / NEEDED', lang),
    priorities,
    224,
    '#f59e0b'
  );
  drawSection(
    tr('⭐ ME INTERESA', '⭐ INTERESTED', lang),
    interested,
    Math.min(nextY, 820),
    '#38bdf8'
  );

  ctx.fillStyle = '#6c7385';
  ctx.font = '600 22px system-ui, -apple-system, sans-serif';
  ctx.fillText(
    tr('Generado localmente con TradeSync PG', 'Generated locally with TradeSync PG', lang),
    56,
    1304
  );

  return canvas.toDataURL('image/png');
}

export async function downloadEventCardPng(params: {
  event: EventTemplate;
  username: string;
  marks: Record<string, EventTargetMark>;
  accentHex: string;
}): Promise<boolean> {
  try {
    const dataUrl = await generateEventCardPngDataUrl(params);
    const a = document.createElement('a');
    a.href = dataUrl;
    a.download = `plan-${params.event.id}-${params.username.toLowerCase()}.png`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    return true;
  } catch {
    return false;
  }
}
