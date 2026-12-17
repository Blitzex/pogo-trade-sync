package com.pogotradesync.app;

import android.graphics.Bitmap;
import java.util.ArrayList;
import java.util.List;

/**
 * Geometric + color scanner for Pokémon GO's Appraisal card (Valor, Mystic & Instinct safe).
 *
 * Uses 4 strict invariants to avoid false positives from Candela's red background / leader coats:
 * 1. Each bar run (24%–48% screen width) must be flanked immediately left & right by pure white card margin.
 * 2. Each bar band (3px–3.5% screen height) must be flanked immediately above & below by pure white card interior.
 * 3. Exactly 3 vertically equally-spaced bands must share the same left & right X edges.
 * 4. Measures each bar across 3 center rows using the consensus [barLeft..barRight] across all 3 bars.
 */
public final class AppraisalScanner {

    public static final class ScanResult {
        public final boolean found;
        public final int atk;
        public final int def;
        public final int sta;

        public ScanResult(boolean found, int atk, int def, int sta) {
            this.found = found;
            this.atk = atk;
            this.def = def;
            this.sta = sta;
        }
    }

    private static final class RowRun {
        final int y;
        final int startX;
        final int endX;

        RowRun(int y, int startX, int endX) {
            this.y = y;
            this.startX = startX;
            this.endX = endX;
        }
    }

    private static final class BarBand {
        final int centerY;
        final int startX;
        final int endX;

        BarBand(int centerY, int startX, int endX) {
            this.centerY = centerY;
            this.startX = startX;
            this.endX = endX;
        }
    }

    private AppraisalScanner() {}

    private static int red(int px) {
        return (px >> 16) & 0xFF;
    }

    private static int green(int px) {
        return (px >> 8) & 0xFF;
    }

    private static int blue(int px) {
        return px & 0xFF;
    }

    private static boolean isWhite(int px) {
        int r = red(px);
        int g = green(px);
        int b = blue(px);
        return r >= 235 && g >= 235 && b >= 235;
    }

    private static boolean isLightDivider(int px) {
        int r = red(px);
        int g = green(px);
        int b = blue(px);
        return r >= 185 && g >= 145 && b >= 100;
    }

    private static boolean isOrangeBar(int px) {
        int r = red(px);
        int g = green(px);
        int b = blue(px);
        return r >= 200 && g >= 100 && g <= 195 && b <= 115 && (r - b) >= 90;
    }

    private static boolean isFullRedBar(int px) {
        int r = red(px);
        int g = green(px);
        int b = blue(px);
        return r >= 185 && g >= 70 && g <= 155 && b >= 75 && b <= 165
            && (r - g) >= 50 && (r - b) >= 45;
    }

    private static boolean isEmptyTrack(int px) {
        int r = red(px);
        int g = green(px);
        int b = blue(px);
        int maxDiff = Math.max(Math.abs(r - g), Math.max(Math.abs(g - b), Math.abs(r - b)));
        return maxDiff <= 18 && r >= 185 && r <= 236;
    }

    private static boolean isBarPixel(int px) {
        return isOrangeBar(px) || isFullRedBar(px) || isEmptyTrack(px);
    }

    public interface PixelSource {
        void getRow(int y, int[] outRow);
        int getPixel(int x, int y);
    }

    public static ScanResult scanAppraisalBitmap(Bitmap bmp) {
        if (bmp == null || bmp.getWidth() < 200 || bmp.getHeight() < 400) {
            return new ScanResult(false, 15, 15, 15);
        }
        final int w = bmp.getWidth();
        final int h = bmp.getHeight();
        return scanPixelSource(w, h, new PixelSource() {
            @Override
            public void getRow(int y, int[] outRow) {
                bmp.getPixels(outRow, 0, w, 0, y, w, 1);
            }

            @Override
            public int getPixel(int x, int y) {
                return bmp.getPixel(x, y);
            }
        });
    }

    /**
     * Pure JVM-testable geometric + color IV bar scanner.
     * Supports Pokémon GO's single-bubble appraisal layout (1 to 7+ lines) where the white IV card
     * shifts dynamically upward across yFrac 0.44..0.96 depending on text length & nav bar height.
     */
    public static ScanResult scanPixelSource(int w, int h, PixelSource src) {
        if (src == null || w < 200 || h < 400) {
            return new ScanResult(false, 15, 15, 15);
        }

        int xMin = (int) (w * 0.03f);
        int xMax = (int) (w * 0.60f);
        int yMin = (int) (h * 0.44f);
        int yMax = (int) (h * 0.96f);

        int maxGap = Math.max(6, (int) (w * 0.025f));
        int minSpan = (int) (w * 0.24f);
        int maxSpan = (int) (w * 0.48f);
        int margin = Math.max(4, (int) (w * 0.015f));
        int stepY = h > 1600 ? 2 : 1;

        List<RowRun> candidates = new ArrayList<>();
        int[] rowBuf = new int[w];

        for (int y = yMin; y < yMax; y += stepY) {
            src.getRow(y, rowBuf);
            int x = xMin;
            while (x < xMax) {
                if (!isBarPixel(rowBuf[x])) {
                    x++;
                    continue;
                }
                int runStart = x;
                int runEnd = x;
                int barPx = 0;
                int gap = 0;
                while (x < xMax) {
                    int px = rowBuf[x];
                    if (isBarPixel(px)) {
                        barPx++;
                        runEnd = x;
                        gap = 0;
                    } else if (isLightDivider(px) && gap < maxGap) {
                        gap++;
                    } else {
                        break;
                    }
                    x++;
                }

                int span = runEnd - runStart + 1;
                if (span >= minSpan && span <= maxSpan && barPx >= span * 0.78f) {
                    int leftStart = Math.max(0, runStart - margin - 2);
                    int leftEnd = Math.max(0, runStart - 2);
                    int leftWhite = 0;
                    for (int mx = leftStart; mx < leftEnd; mx++) {
                        if (isWhite(rowBuf[mx])) leftWhite++;
                    }

                    int rightStart = Math.min(w - 1, runEnd + 3);
                    int rightEnd = Math.min(w, runEnd + 3 + margin);
                    int rightWhite = 0;
                    for (int mx = rightStart; mx < rightEnd; mx++) {
                        if (isWhite(rowBuf[mx])) rightWhite++;
                    }

                    if (leftWhite >= margin * 0.6f && rightWhite >= margin * 0.6f) {
                        candidates.add(new RowRun(y, runStart, runEnd));
                    }
                }
            }
        }

        if (candidates.isEmpty()) {
            return new ScanResult(false, 15, 15, 15);
        }

        // Cluster contiguous rows into horizontal bar bands
        List<List<RowRun>> rawBands = new ArrayList<>();
        int maxRowGap = Math.max(4, stepY * 3);
        for (RowRun r : candidates) {
            if (rawBands.isEmpty()) {
                List<RowRun> first = new ArrayList<>();
                first.add(r);
                rawBands.add(first);
            } else {
                List<RowRun> last = rawBands.get(rawBands.size() - 1);
                if (r.y - last.get(last.size() - 1).y > maxRowGap) {
                    List<RowRun> next = new ArrayList<>();
                    next.add(r);
                    rawBands.add(next);
                } else {
                    last.add(r);
                }
            }
        }

        int maxBandH = Math.max(20, (int) (h * 0.035f));
        int padY = Math.max(4, (int) (h * 0.006f));
        List<BarBand> validBands = new ArrayList<>();

        for (List<RowRun> band : rawBands) {
            int topY = band.get(0).y;
            int botY = band.get(band.size() - 1).y;
            int bh = botY - topY + 1;
            if (bh < 3 || bh > maxBandH) continue;

            RowRun mid = band.get(band.size() / 2);
            int yAbove = Math.max(0, topY - padY);
            int yBelow = Math.min(h - 1, botY + padY);
            int s = mid.startX;
            int e = mid.endX;

            int aboveWhite = 0;
            int belowWhite = 0;
            int samples = 0;
            int sampleStep = Math.max(2, (e - s) / 40);
            for (int x = s; x <= e; x += sampleStep) {
                samples++;
                if (isWhite(src.getPixel(x, yAbove))) aboveWhite++;
                if (isWhite(src.getPixel(x, yBelow))) belowWhite++;
            }

            if (samples > 0 && aboveWhite >= samples * 0.65f && belowWhite >= samples * 0.65f) {
                validBands.add(new BarBand(mid.y, s, e));
            }
        }

        if (validBands.size() < 3) {
            return new ScanResult(false, 15, 15, 15);
        }

        // Find 3 aligned bands with equal vertical spacing
        BarBand[] triple = null;
        int minDy = (int) (h * 0.018f);
        int maxDy = (int) (h * 0.11f);
        int maxEdgeDiff = Math.max(8, (int) (w * 0.025f));

        outer:
        for (int i = 0; i < validBands.size(); i++) {
            for (int j = i + 1; j < validBands.size(); j++) {
                BarBand b1 = validBands.get(i);
                BarBand b2 = validBands.get(j);
                int dy1 = b2.centerY - b1.centerY;
                if (dy1 < minDy || dy1 > maxDy) continue;
                if (Math.abs(b1.startX - b2.startX) > maxEdgeDiff) continue;
                if (Math.abs(b1.endX - b2.endX) > maxEdgeDiff) continue;

                for (int k = j + 1; k < validBands.size(); k++) {
                    BarBand b3 = validBands.get(k);
                    int dy2 = b3.centerY - b2.centerY;
                    if (Math.abs(dy1 - dy2) > Math.max(6, (int) (dy1 * 0.22f))) continue;
                    if (Math.abs(b2.startX - b3.startX) > maxEdgeDiff) continue;
                    if (Math.abs(b2.endX - b3.endX) > maxEdgeDiff) continue;
                    triple = new BarBand[] { b1, b2, b3 };
                    break outer;
                }
            }
        }

        if (triple == null) {
            return new ScanResult(false, 15, 15, 15);
        }

        int barLeft = Math.min(triple[0].startX, Math.min(triple[1].startX, triple[2].startX));
        int barRight = Math.max(triple[0].endX, Math.max(triple[1].endX, triple[2].endX));
        int[] ivs = new int[3];

        for (int idx = 0; idx < 3; idx++) {
            int cy = triple[idx].centerY;
            int filledTotal = 0;
            int redTotal = 0;
            int trackTotal = 0;

            for (int dy = -1; dy <= 1; dy++) {
                int ry = Math.max(0, Math.min(h - 1, cy + dy));
                for (int x = barLeft; x <= barRight; x++) {
                    int px = src.getPixel(x, ry);
                    boolean o = isOrangeBar(px);
                    boolean rd = isFullRedBar(px);
                    boolean e = isEmptyTrack(px);
                    if (o || rd || e) {
                        trackTotal++;
                        if (o || rd) filledTotal++;
                        if (rd) redTotal++;
                    }
                }
            }

            if (trackTotal == 0) {
                ivs[idx] = 0;
            } else if (redTotal > trackTotal * 0.65f) {
                ivs[idx] = 15;
            } else {
                float ratio = (float) filledTotal / (float) trackTotal;
                ivs[idx] = Math.max(0, Math.min(15, Math.round(ratio * 15f)));
            }
        }

        return new ScanResult(true, ivs[0], ivs[1], ivs[2]);
    }
}
