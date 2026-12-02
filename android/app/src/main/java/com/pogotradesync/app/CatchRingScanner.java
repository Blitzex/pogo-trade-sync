package com.pogotradesync.app;

import android.graphics.Bitmap;
import android.graphics.Color;

/**
 * Battery- & speed-optimized HSV detector for Pokémon GO's shrinking colored catch circle.
 * Uses a single bulk getPixels() copy (zero per-pixel JNI calls -> ~2ms total on Android).
 */
public final class CatchRingScanner {

    public static final class RingResult {
        public final boolean detected;
        public final double hueDeg;       // 0..120
        public final double catchProb;    // 0.0..1.0
        public final String colorLabel;   // "Verde", "Amarillo", "Naranja", "Rojo"
        public final int displayColorHex;
        public final int sampleCount;

        public RingResult(
            boolean detected,
            double hueDeg,
            double catchProb,
            String colorLabel,
            int displayColorHex,
            int sampleCount
        ) {
            this.detected = detected;
            this.hueDeg = hueDeg;
            this.catchProb = catchProb;
            this.colorLabel = colorLabel;
            this.displayColorHex = displayColorHex;
            this.sampleCount = sampleCount;
        }

        public static RingResult none() {
            return new RingResult(false, -1, -1, "No detectado", Color.parseColor("#949BA4"), 0);
        }

        public static RingResult fromManualColor(String colorKey) {
            if ("green".equals(colorKey)) {
                return new RingResult(true, 112.0, 0.93, "Verde", Color.parseColor("#22C55E"), 100);
            }
            if ("yellow".equals(colorKey)) {
                return new RingResult(true, 62.0, 0.52, "Amarillo", Color.parseColor("#EAB308"), 100);
            }
            if ("orange".equals(colorKey)) {
                return new RingResult(true, 30.0, 0.25, "Naranja", Color.parseColor("#F97316"), 100);
            }
            if ("red".equals(colorKey)) {
                return new RingResult(true, 6.0, 0.05, "Rojo", Color.parseColor("#EF4444"), 100);
            }
            return none();
        }
    }

    private CatchRingScanner() {}

    public static RingResult scanEncounterBitmap(Bitmap bmp) {
        if (bmp == null || bmp.isRecycled()) return RingResult.none();
        int w = bmp.getWidth();
        int h = bmp.getHeight();
        if (w < 200 || h < 300) return RingResult.none();

        int xStart = (int) (w * 0.18f);
        int xEnd = (int) (w * 0.82f);
        int yStart = (int) (h * 0.24f);
        int yEnd = (int) (h * 0.72f);
        int roiW = xEnd - xStart;
        int roiH = yEnd - yStart;
        if (roiW < 20 || roiH < 20) return RingResult.none();

        // Single bulk pixel read avoids ~100k slow JNI calls
        int[] pixels = new int[roiW * roiH];
        bmp.getPixels(pixels, 0, roiW, xStart, yStart, roiW, roiH);

        int stride = Math.max(2, w / 360);
        int edgeOffset = Math.max(4, stride * 2);

        int[] hist = new int[28];
        double[] hueSum = new double[28];
        int totalCandidates = 0;

        float[] hsv = new float[3];
        float[] hsvNeighbor = new float[3];

        for (int ly = edgeOffset; ly < roiH - edgeOffset; ly += stride) {
            int rowOff = ly * roiW;
            int downRowOff = (ly + edgeOffset) * roiW;
            for (int lx = edgeOffset; lx < roiW - edgeOffset; lx += stride) {
                int px = pixels[rowOff + lx];
                int r = (px >> 16) & 0xFF;
                int g = (px >> 8) & 0xFF;
                int b = px & 0xFF;

                // Fast integer reject before HSV conversion
                if (b > 75 || (r < 185 && g < 185)) continue;

                Color.RGBToHSV(r, g, b, hsv);
                float hue = hsv[0];
                if (hsv[1] < 0.78f || hsv[2] < 0.72f) continue;
                if (hue > 136f && hue < 352f) continue;

                float clampedHue = hue >= 352f ? 0f : Math.min(125f, hue);

                int n1 = pixels[rowOff + lx + edgeOffset];
                int n2 = pixels[downRowOff + lx];
                if (isSameRingTone(n1, clampedHue, hsvNeighbor) && isSameRingTone(n2, clampedHue, hsvNeighbor)) {
                    continue;
                }

                int bin = Math.min(27, Math.max(0, (int) (clampedHue / 5f)));
                hist[bin]++;
                hueSum[bin] += clampedHue;
                totalCandidates++;
            }
        }

        if (totalCandidates < 16) {
            return RingResult.none();
        }

        int bestCenter = 0;
        int bestWindowCount = 0;
        for (int i = 0; i < 28; i++) {
            int count = hist[i]
                + (i > 0 ? hist[i - 1] : 0)
                + (i < 27 ? hist[i + 1] : 0);
            if (count > bestWindowCount) {
                bestWindowCount = count;
                bestCenter = i;
            }
        }

        if (bestWindowCount < 14 || ((double) bestWindowCount / totalCandidates) < 0.32) {
            return RingResult.none();
        }

        double weightedHue = 0.0;
        int wCount = 0;
        for (int i = Math.max(0, bestCenter - 1); i <= Math.min(27, bestCenter + 1); i++) {
            weightedHue += hueSum[i];
            wCount += hist[i];
        }
        double peakHue = wCount > 0 ? Math.min(120.0, weightedHue / wCount) : (bestCenter * 5.0);
        double prob = Math.max(0.0, Math.min(1.0, peakHue / 120.0));

        String label;
        int colorHex;
        if (peakHue >= 92.0) {
            label = "Verde";
            colorHex = Color.parseColor("#22C55E");
        } else if (peakHue >= 72.0) {
            label = "Verde-Amarillo";
            colorHex = Color.parseColor("#84CC16");
        } else if (peakHue >= 45.0) {
            label = "Amarillo";
            colorHex = Color.parseColor("#EAB308");
        } else if (peakHue >= 18.0) {
            label = "Naranja";
            colorHex = Color.parseColor("#F97316");
        } else {
            label = "Rojo";
            colorHex = Color.parseColor("#EF4444");
        }

        return new RingResult(true, peakHue, prob, label, colorHex, bestWindowCount);
    }

    private static boolean isSameRingTone(int px, float targetHue, float[] hsvTmp) {
        int r = (px >> 16) & 0xFF;
        int g = (px >> 8) & 0xFF;
        int b = px & 0xFF;
        if (b > 95 || (r < 160 && g < 160)) return false;
        Color.RGBToHSV(r, g, b, hsvTmp);
        if (hsvTmp[1] < 0.65f || hsvTmp[2] < 0.65f) return false;
        float h = hsvTmp[0] >= 352f ? 0f : hsvTmp[0];
        return Math.abs(h - targetHue) <= 18f;
    }
}
