package com.pogotradesync.app;

import android.graphics.Bitmap;
import android.graphics.Color;

/**
 * Lightweight native pixel scanner for Pokémon GO's Appraisal card.
 * Detects the 3 horizontal IV stat bars (Attack, Defense, HP) by locating
 * the white appraisal card in the lower portion of the screen and measuring
 * orange (0-14) or pink/red (15) bar fill ratios against the gray track.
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

    private AppraisalScanner() {}

    private static boolean isOrangeBar(int pixel) {
        int r = Color.red(pixel);
        int g = Color.green(pixel);
        int b = Color.blue(pixel);
        return r > 205 && g > 110 && g < 185 && b < 80;
    }

    private static boolean isFullRedBar(int pixel) {
        int r = Color.red(pixel);
        int g = Color.green(pixel);
        int b = Color.blue(pixel);
        return r > 195 && g > 75 && g < 145 && b > 80 && b < 155 && (r - g) > 60;
    }

    private static boolean isEmptyTrack(int pixel) {
        int r = Color.red(pixel);
        int g = Color.green(pixel);
        int b = Color.blue(pixel);
        int maxDiff = Math.max(Math.abs(r - g), Math.max(Math.abs(g - b), Math.abs(r - b)));
        return maxDiff < 18 && r > 195 && r < 238;
    }

    public static ScanResult scanAppraisalBitmap(Bitmap bmp) {
        if (bmp == null || bmp.getWidth() < 200 || bmp.getHeight() < 400) {
            return new ScanResult(false, 15, 15, 15);
        }

        int w = bmp.getWidth();
        int h = bmp.getHeight();

        // Appraisal card resides in lower-left ~55% to ~92% vertically, 8% to 68% horizontally
        int yStart = (int) (h * 0.52f);
        int yEnd = (int) (h * 0.93f);
        int xStart = (int) (w * 0.07f);
        int xEnd = (int) (w * 0.72f);

        int[] barRowYs = new int[3];
        int[] barValues = new int[3];
        int foundBars = 0;
        int minBarGap = Math.max(18, (int) (h * 0.025f));

        for (int y = yStart; y < yEnd && foundBars < 3; y += 2) {
            int trackStart = -1;
            int trackEnd = -1;
            int filledPixels = 0;
            int redPixels = 0;
            int trackPixels = 0;

            for (int x = xStart; x < xEnd; x += 2) {
                int px = bmp.getPixel(x, y);
                boolean orange = isOrangeBar(px);
                boolean red = isFullRedBar(px);
                boolean empty = isEmptyTrack(px);

                if (orange || red || empty) {
                    if (trackStart == -1) trackStart = x;
                    trackEnd = x;
                    trackPixels++;
                    if (orange) filledPixels++;
                    if (red) {
                        filledPixels++;
                        redPixels++;
                    }
                }
            }

            int span = trackEnd - trackStart;
            if (span > w * 0.25f && trackPixels > (span / 2) * 0.55f && (filledPixels > 4 || trackPixels > 40)) {
                if (foundBars == 0 || (y - barRowYs[foundBars - 1]) > minBarGap) {
                    barRowYs[foundBars] = y;
                    if (redPixels > trackPixels * 0.65f) {
                        barValues[foundBars] = 15;
                    } else {
                        float ratio = trackPixels > 0 ? ((float) filledPixels / (float) trackPixels) : 0f;
                        int iv = Math.round(ratio * 15f);
                        barValues[foundBars] = Math.max(0, Math.min(15, iv));
                    }
                    foundBars++;
                    y += minBarGap / 2;
                }
            }
        }

        if (foundBars == 3) {
            return new ScanResult(true, barValues[0], barValues[1], barValues[2]);
        }
        return new ScanResult(false, 15, 15, 15);
    }
}
