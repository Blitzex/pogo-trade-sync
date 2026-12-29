/**
 * Pure offline-first Pokémon GO appraisal screenshot IV scanner for iOS / Safari PWA.
 * Mirrors Android's AppraisalScanner.java geometric + color invariants:
 * - Works across Valor, Mystic & Instinct appraisal screens.
 * - Dynamically locates the white IV card across yFrac 0.44..0.96 (1 to 7+ text lines).
 * - Measures Attack, Defense & Stamina bars (0–15) cleanly in-memory with zero network upload.
 */

export interface ScreenshotIvResult {
  found: boolean;
  atk: number;
  def: number;
  sta: number;
  percent: number;
  width: number;
  height: number;
  bandsFound?: number;
  barYFracs?: number[];
  barLeftFrac?: number;
  barRightFrac?: number;
  diagnosticSummary?: string;
}

interface RowRun {
  y: number;
  startX: number;
  endX: number;
}

interface BarBand {
  centerY: number;
  startX: number;
  endX: number;
}

function isWhite(r: number, g: number, b: number): boolean {
  return r >= 235 && g >= 235 && b >= 235;
}

function isLightDivider(r: number, g: number, b: number): boolean {
  return r >= 185 && g >= 145 && b >= 100;
}

function isOrangeBar(r: number, g: number, b: number): boolean {
  return r >= 200 && g >= 100 && g <= 195 && b <= 115 && r - b >= 90;
}

function isFullRedBar(r: number, g: number, b: number): boolean {
  return r >= 185 && g >= 70 && g <= 155 && b >= 75 && b <= 165 && r - g >= 50 && r - b >= 45;
}

function isEmptyTrack(r: number, g: number, b: number): boolean {
  const maxDiff = Math.max(Math.abs(r - g), Math.abs(g - b), Math.abs(r - b));
  return maxDiff <= 18 && r >= 185 && r <= 236;
}

function isBarPixel(r: number, g: number, b: number): boolean {
  return isOrangeBar(r, g, b) || isFullRedBar(r, g, b) || isEmptyTrack(r, g, b);
}

/**
 * Pure pixel-buffer IV bar detector (RGBA Uint8ClampedArray/Uint8Array).
 * Tested directly in Vitest without needing a real browser Canvas.
 */
export function scanAppraisalRgba(
  rgba: Uint8ClampedArray | Uint8Array,
  w: number,
  h: number
): ScreenshotIvResult {
  if (!rgba || w < 200 || h < 400 || rgba.length < w * h * 4) {
    return {
      found: false,
      atk: 15,
      def: 15,
      sta: 15,
      percent: 100,
      width: w,
      height: h,
      bandsFound: 0,
      diagnosticSummary: `img=${w}x${h} invalid_dims`,
    };
  }

  const xMin = Math.floor(w * 0.03);
  const xMax = Math.floor(w * 0.6);
  const yMin = Math.floor(h * 0.4);
  const yMax = Math.floor(h * 0.96);

  const maxGap = Math.max(6, Math.floor(w * 0.025));
  const minSpan = Math.floor(w * 0.24);
  const maxSpan = Math.floor(w * 0.48);
  const margin = Math.max(4, Math.floor(w * 0.015));
  const stepY = h > 1600 ? 2 : 1;

  const candidates: RowRun[] = [];

  for (let y = yMin; y < yMax; y += stepY) {
    const rowOff = y * w * 4;
    let x = xMin;
    while (x < xMax) {
      const i0 = rowOff + x * 4;
      if (!isBarPixel(rgba[i0], rgba[i0 + 1], rgba[i0 + 2])) {
        x++;
        continue;
      }
      const runStart = x;
      let runEnd = x;
      let barPx = 0;
      let gap = 0;
      while (x < xMax) {
        const idx = rowOff + x * 4;
        const r = rgba[idx];
        const g = rgba[idx + 1];
        const b = rgba[idx + 2];
        if (isBarPixel(r, g, b)) {
          barPx++;
          runEnd = x;
          gap = 0;
        } else if (isLightDivider(r, g, b) && gap < maxGap) {
          gap++;
        } else {
          break;
        }
        x++;
      }

      const span = runEnd - runStart + 1;
      if (span >= minSpan && span <= maxSpan && barPx >= span * 0.78) {
        const leftStart = Math.max(0, runStart - margin - 2);
        const leftEnd = Math.max(0, runStart - 2);
        let leftWhite = 0;
        for (let mx = leftStart; mx < leftEnd; mx++) {
          const idx = rowOff + mx * 4;
          if (isWhite(rgba[idx], rgba[idx + 1], rgba[idx + 2])) leftWhite++;
        }

        const rightStart = Math.min(w - 1, runEnd + 3);
        const rightEnd = Math.min(w, runEnd + 3 + margin);
        let rightWhite = 0;
        for (let mx = rightStart; mx < rightEnd; mx++) {
          const idx = rowOff + mx * 4;
          if (isWhite(rgba[idx], rgba[idx + 1], rgba[idx + 2])) rightWhite++;
        }

        if (leftWhite >= margin * 0.6 && rightWhite >= margin * 0.6) {
          candidates.push({ y, startX: runStart, endX: runEnd });
        }
      }
    }
  }

  if (candidates.length === 0) {
    return {
      found: false,
      atk: 15,
      def: 15,
      sta: 15,
      percent: 100,
      width: w,
      height: h,
      bandsFound: 0,
      diagnosticSummary: `img=${w}x${h} ar=${(w / h).toFixed(2)} candidates=0`,
    };
  }

  // Cluster contiguous rows into horizontal bar bands
  const rawBands: RowRun[][] = [];
  const maxRowGap = Math.max(4, stepY * 3);
  for (const r of candidates) {
    const last = rawBands[rawBands.length - 1];
    if (!last || r.y - last[last.length - 1].y > maxRowGap) {
      rawBands.push([r]);
    } else {
      last.push(r);
    }
  }

  const maxBandH = Math.max(20, Math.floor(h * 0.035));
  const padY = Math.max(4, Math.floor(h * 0.006));
  const validBands: BarBand[] = [];

  for (const band of rawBands) {
    const topY = band[0].y;
    const botY = band[band.length - 1].y;
    const bh = botY - topY + 1;
    if (bh < 3 || bh > maxBandH) continue;

    const mid = band[Math.floor(band.length / 2)];
    const yAbove = Math.max(0, topY - padY);
    const yBelow = Math.min(h - 1, botY + padY);
    const s = mid.startX;
    const e = mid.endX;

    let aboveWhite = 0;
    let belowWhite = 0;
    let samples = 0;
    const sampleStep = Math.max(2, Math.floor((e - s) / 40));
    for (let x = s; x <= e; x += sampleStep) {
      samples++;
      const ia = (yAbove * w + x) * 4;
      const ib = (yBelow * w + x) * 4;
      if (isWhite(rgba[ia], rgba[ia + 1], rgba[ia + 2])) aboveWhite++;
      if (isWhite(rgba[ib], rgba[ib + 1], rgba[ib + 2])) belowWhite++;
    }

    if (samples > 0 && aboveWhite >= samples * 0.65 && belowWhite >= samples * 0.65) {
      validBands.push({ centerY: mid.y, startX: s, endX: e });
    }
  }

  const validBandYFracs = validBands.slice(0, 6).map((b) => Number((b.centerY / h).toFixed(3)));
  if (validBands.length < 3) {
    return {
      found: false,
      atk: 15,
      def: 15,
      sta: 15,
      percent: 100,
      width: w,
      height: h,
      bandsFound: validBands.length,
      barYFracs: validBandYFracs,
      diagnosticSummary: `img=${w}x${h} ar=${(w / h).toFixed(2)} bands=${validBands.length} y=[${validBandYFracs.join(',')}]`,
    };
  }

  // Locate 3 vertically equally-spaced aligned bands
  let triple: [BarBand, BarBand, BarBand] | null = null;
  const minDy = Math.floor(h * 0.018);
  const maxDy = Math.floor(h * 0.11);
  const maxEdgeDiff = Math.max(8, Math.floor(w * 0.025));

  outer: for (let i = 0; i < validBands.length; i++) {
    for (let j = i + 1; j < validBands.length; j++) {
      const b1 = validBands[i];
      const b2 = validBands[j];
      const dy1 = b2.centerY - b1.centerY;
      if (dy1 < minDy || dy1 > maxDy) continue;
      if (Math.abs(b1.startX - b2.startX) > maxEdgeDiff) continue;
      if (Math.abs(b1.endX - b2.endX) > maxEdgeDiff) continue;

      for (let k = j + 1; k < validBands.length; k++) {
        const b3 = validBands[k];
        const dy2 = b3.centerY - b2.centerY;
        if (Math.abs(dy1 - dy2) > Math.max(6, Math.floor(dy1 * 0.22))) continue;
        if (Math.abs(b2.startX - b3.startX) > maxEdgeDiff) continue;
        if (Math.abs(b2.endX - b3.endX) > maxEdgeDiff) continue;
        triple = [b1, b2, b3];
        break outer;
      }
    }
  }

  if (!triple) {
    return {
      found: false,
      atk: 15,
      def: 15,
      sta: 15,
      percent: 100,
      width: w,
      height: h,
      bandsFound: validBands.length,
      barYFracs: validBandYFracs,
      diagnosticSummary: `img=${w}x${h} ar=${(w / h).toFixed(2)} bands=${validBands.length} no_aligned_triple y=[${validBandYFracs.join(',')}]`,
    };
  }

  const barLeft = Math.min(triple[0].startX, triple[1].startX, triple[2].startX);
  const barRight = Math.max(triple[0].endX, triple[1].endX, triple[2].endX);
  const ivs: [number, number, number] = [0, 0, 0];

  for (let idx = 0; idx < 3; idx++) {
    const cy = triple[idx].centerY;
    let filledTotal = 0;
    let redTotal = 0;
    let trackTotal = 0;

    for (let dy = -1; dy <= 1; dy++) {
      const ry = Math.max(0, Math.min(h - 1, cy + dy));
      const rowOff = ry * w * 4;
      for (let x = barLeft; x <= barRight; x++) {
        const p = rowOff + x * 4;
        const r = rgba[p];
        const g = rgba[p + 1];
        const b = rgba[p + 2];
        const o = isOrangeBar(r, g, b);
        const rd = isFullRedBar(r, g, b);
        const e = isEmptyTrack(r, g, b);
        if (o || rd || e) {
          trackTotal++;
          if (o || rd) filledTotal++;
          if (rd) redTotal++;
        }
      }
    }

    if (trackTotal === 0) {
      ivs[idx] = 0;
    } else if (redTotal > trackTotal * 0.65) {
      ivs[idx] = 15;
    } else {
      const ratio = filledTotal / trackTotal;
      ivs[idx] = Math.max(0, Math.min(15, Math.round(ratio * 15)));
    }
  }

  const percent = Math.round(((ivs[0] + ivs[1] + ivs[2]) / 45) * 100);
  const tripleYFracs = triple.map((b) => Number((b.centerY / h).toFixed(3)));
  const barLeftFrac = Number((barLeft / w).toFixed(3));
  const barRightFrac = Number((barRight / w).toFixed(3));
  return {
    found: true,
    atk: ivs[0],
    def: ivs[1],
    sta: ivs[2],
    percent,
    width: w,
    height: h,
    bandsFound: validBands.length,
    barYFracs: tripleYFracs,
    barLeftFrac,
    barRightFrac,
    diagnosticSummary: `img=${w}x${h} ar=${(w / h).toFixed(2)} bands=${validBands.length} y=[${tripleYFracs.join(',')}] x=[${barLeftFrac}..${barRightFrac}]`,
  };
}

/**
 * Decodes an uploaded or shared Pokémon GO screenshot File entirely on-device via Canvas,
 * reads the 3 appraisal IV bars, and immediately frees all temporary image/canvas buffers.
 */
export async function analyzeAppraisalScreenshotFile(file: File): Promise<ScreenshotIvResult> {
  if (typeof document === 'undefined' || typeof URL === 'undefined') {
    return { found: false, atk: 15, def: 15, sta: 15, percent: 100, width: 0, height: 0 };
  }

  const objectUrl = URL.createObjectURL(file);
  try {
    const img = await new Promise<HTMLImageElement>((resolve, reject) => {
      const el = new Image();
      el.onload = () => resolve(el);
      el.onerror = () => reject(new Error('No se pudo cargar la captura de pantalla.'));
      el.src = objectUrl;
    });

    // Scale down huge Retina screenshots to <= 1280px height for instant scanning & tiny RAM footprint
    const maxH = 1280;
    const scale = img.naturalHeight > maxH ? maxH / img.naturalHeight : 1;
    const w = Math.max(1, Math.round(img.naturalWidth * scale));
    const h = Math.max(1, Math.round(img.naturalHeight * scale));

    const canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext('2d', { willReadFrequently: true });
    if (!ctx) {
      return { found: false, atk: 15, def: 15, sta: 15, percent: 100, width: w, height: h };
    }
    ctx.drawImage(img, 0, 0, w, h);
    const imgData = ctx.getImageData(0, 0, w, h);
    const result = scanAppraisalRgba(imgData.data, w, h);

    // Release canvas backing store immediately
    canvas.width = 0;
    canvas.height = 0;
    return result;
  } finally {
    URL.revokeObjectURL(objectUrl);
  }
}
