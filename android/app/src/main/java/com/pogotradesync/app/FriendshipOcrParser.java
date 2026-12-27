package com.pogotradesync.app;

import android.content.Context;
import android.content.SharedPreferences;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.ColorMatrix;
import android.graphics.ColorMatrixColorFilter;
import android.graphics.Paint;
import android.graphics.Rect;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.Text;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import org.json.JSONArray;
import org.json.JSONObject;

/**
 * Offline on-device ML Kit OCR parser for Pokémon GO Friendship Level screens.
 * Calibrated directly on real Spanish & English 2026 screens:
 * - Buena Amistad (3k/6k XP), Gran Amistad (10k/20k), Ultraamistad (50k/100k),
 *   Amistad sin Igual (100k/200k), Amistad Inquebrantable (150k/300k + Remote Trade),
 *   and Post-5-Heart 90-point Bonus Bar (150k/300k + Remote Trade).
 * - Detects Lucky Friend ("amistad con suerte") even when the ribbon is replaced.
 */
public final class FriendshipOcrParser {

    private static final String KEY_PENDING_SCANS = "pending_friendship_scans_v1";

    public static final class FriendshipScanResult {
        public final boolean found;
        public final String trainerName;
        public final String targetTier; // good | great | ultra | best | forever | forever_repeat
        public final int pointsRemaining;
        public final boolean isLuckyFriend;
        public final String rawText;

        public FriendshipScanResult(
            boolean found,
            String trainerName,
            String targetTier,
            int pointsRemaining,
            boolean isLuckyFriend,
            String rawText
        ) {
            this.found = found;
            this.trainerName = trainerName;
            this.targetTier = targetTier;
            this.pointsRemaining = pointsRemaining;
            this.isLuckyFriend = isLuckyFriend;
            this.rawText = rawText;
        }

        public int baseXp() {
            if ("great".equals(targetTier)) return 10_000;
            if ("ultra".equals(targetTier)) return 50_000;
            if ("best".equals(targetTier)) return 100_000;
            if ("forever".equals(targetTier) || "forever_repeat".equals(targetTier)) return 150_000;
            return 3_000;
        }

        public String tierLabelEs() {
            if ("great".equals(targetTier)) return "Gran Amistad";
            if ("ultra".equals(targetTier)) return "Ultraamistad";
            if ("best".equals(targetTier)) return "Amistad sin Igual";
            if ("forever".equals(targetTier)) return "Inquebrantable";
            if ("forever_repeat".equals(targetTier)) return "Inquebrantable +";
            return "Buena Amistad";
        }

        public JSONObject toJson(long scannedAt, String source) {
            JSONObject obj = new JSONObject();
            try {
                obj.put("found", found);
                obj.put("trainerName", trainerName);
                obj.put("targetTier", targetTier);
                obj.put("pointsRemaining", pointsRemaining);
                obj.put("isLuckyFriend", isLuckyFriend);
                obj.put("updatedAt", scannedAt);
                obj.put("source", source);
            } catch (Exception ignored) {}
            return obj;
        }
    }

    public interface Callback {
        void onResult(FriendshipScanResult result);
    }

    private static final Pattern REPEAT_ES = Pattern.compile(
        "(?:jugad\\s+juntos\\s+para\\s+ganar|para\\s+ganar|ganar)\\s+(\\d{1,2})\\s+punt[oa0]s?\\s*(?:de\\s*)?am[i1l]stad(?:\\s+mas)?(?:\\s+y\\s+obtener\\s+bonus)?"
    );
    private static final Pattern REPEAT_EN = Pattern.compile(
        "(?:play\\s+together\\s+to\\s+earn|earn)\\s+(\\d{1,2})\\s+more\\s+friendship\\s+points?(?:\\s+(?:for|to\\s+(?:earn|get))\\s+additional\\s+bonus)?"
    );
    private static final Pattern LEVEL_ES = Pattern.compile(
        "(?:consigue|juega|conseguir)\\s+(\\d{1,2})\\s+(?:punt[oa0]s?\\s*(?:de\\s*)?am[i1l]stad|dias?)(?:\\s+mas)?[\\s\\S]{0,120}?alcanzar\\s*(?:una?\\s*)?([^!.]{3,45})"
    );
    private static final Pattern LEVEL_EN = Pattern.compile(
        "play\\s+together\\s+for\\s+(\\d{1,2})\\s+more\\s+(?:days?|friendship\\s+points?)[\\s\\S]{0,120}?(?:become|reach)\\s+([^!.]{3,45})"
    );
    private static final Pattern LOOSE_NUM = Pattern.compile(
        "(?:(?:consigue|ganar|juega|for|earn)\\s+)?(\\d{1,2})\\s+(?:punt[oa0]s?\\s*(?:de\\s*)?(?:am[i1l]stad)?|friendship\\s+points?|dias?\\s+mas|more\\s+days?)"
    );
    private static final Pattern OCR_DIGIT_CONTEXT = Pattern.compile(
        "(consigue|ganar|juega|for|earn)\\s+([0-9il|o]{1,2})\\s+(punt|dias?|day|more|friend)"
    );

    private FriendshipOcrParser() {}

    private static Bitmap buildContrastCenterCrop(Bitmap src) {
        try {
            int w = src.getWidth();
            int h = src.getHeight();
            int x = Math.max(0, Math.round(w * 0.03f));
            int y = Math.max(0, Math.round(h * 0.16f));
            int cw = Math.min(w - x, Math.round(w * 0.94f));
            int ch = Math.min(h - y, Math.round(h * 0.50f));
            if (cw < 120 || ch < 120) return null;

            // Slight upscale (up to 1.35x) + crisp contrast boost so pale ribbon & animated golden bokeh pop cleanly
            float scale = cw < 720 ? 1.35f : 1.15f;
            int outW = Math.round(cw * scale);
            int outH = Math.round(ch * scale);
            Bitmap out = Bitmap.createBitmap(outW, outH, Bitmap.Config.ARGB_8888);
            Canvas canvas = new Canvas(out);
            Paint paint = new Paint(Paint.FILTER_BITMAP_FLAG);
            float contrast = 1.48f;
            float translate = (-0.5f * contrast + 0.5f) * 255f - 10f;
            ColorMatrix cm = new ColorMatrix(new float[] {
                contrast, 0, 0, 0, translate,
                0, contrast, 0, 0, translate,
                0, 0, contrast, 0, translate,
                0, 0, 0, 1, 0
            });
            paint.setColorFilter(new ColorMatrixColorFilter(cm));
            android.graphics.Rect srcRect = new android.graphics.Rect(x, y, x + cw, y + ch);
            android.graphics.Rect dstRect = new android.graphics.Rect(0, 0, outW, outH);
            canvas.drawBitmap(src, srcRect, dstRect, paint);
            return out;
        } catch (Exception ignored) {
            return null;
        }
    }

    /**
     * Extracts ML Kit text lines sorted strictly top-to-bottom by boundingBox.top
     * (filtering out top status bar noise) so the trainer nickname above the ribbon
     * ALWAYS precedes the hearts & points text in visual order.
     */
    private static String extractSortedVisionText(Text visionText, int imgHeight, boolean skipStatusBar) {
        if (visionText == null) return "";
        List<Text.Line> allLines = new ArrayList<>();
        int minTop = skipStatusBar ? Math.round(imgHeight * 0.08f) : 0;
        for (Text.TextBlock block : visionText.getTextBlocks()) {
            for (Text.Line line : block.getLines()) {
                Rect box = line.getBoundingBox();
                if (box != null && box.top < minTop) continue;
                allLines.add(line);
            }
        }
        if (allLines.isEmpty()) {
            return visionText.getText() != null ? visionText.getText() : "";
        }
        Collections.sort(allLines, (a, b) -> {
            Rect ba = a.getBoundingBox();
            Rect bb = b.getBoundingBox();
            int ta = ba != null ? ba.top : 0;
            int tb = bb != null ? bb.top : 0;
            if (Math.abs(ta - tb) > 12) return Integer.compare(ta, tb);
            int la = ba != null ? ba.left : 0;
            int lb = bb != null ? bb.left : 0;
            return Integer.compare(la, lb);
        });
        StringBuilder sb = new StringBuilder();
        for (Text.Line l : allLines) {
            String t = l.getText();
            if (t != null && !t.trim().isEmpty()) {
                if (sb.length() > 0) sb.append('\n');
                sb.append(t.trim());
            }
        }
        return sb.toString();
    }

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        if (bmp == null || bmp.isRecycled()) {
            callback.onResult(new FriendshipScanResult(false, "", "", 0, false, ""));
            return;
        }
        final int srcHeight = bmp.getHeight();
        try {
            TextRecognizer recognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
            InputImage image = InputImage.fromBitmap(bmp, 0);
            recognizer.process(image)
                .addOnSuccessListener(visionText -> {
                    String raw = extractSortedVisionText(visionText, srcHeight, true);
                    FriendshipScanResult pass1 = parse(raw);
                    if (pass1.found && !pass1.trainerName.isEmpty()) {
                        try { recognizer.close(); } catch (Exception ignored) {}
                        callback.onResult(pass1);
                        return;
                    }
                    // Automatic Pass 2: high-contrast center crop (cuts through animated Lucky bokeh & light-gray ribbons!)
                    Bitmap enhanced = !bmp.isRecycled() ? buildContrastCenterCrop(bmp) : null;
                    if (enhanced == null) {
                        try { recognizer.close(); } catch (Exception ignored) {}
                        callback.onResult(pass1);
                        return;
                    }
                    final int enhHeight = enhanced.getHeight();
                    InputImage img2 = InputImage.fromBitmap(enhanced, 0);
                    recognizer.process(img2)
                        .addOnSuccessListener(vt2 -> {
                            try { if (!enhanced.isRecycled()) enhanced.recycle(); } catch (Exception ignored) {}
                            try { recognizer.close(); } catch (Exception ignored) {}
                            String raw2 = extractSortedVisionText(vt2, enhHeight, false);
                            FriendshipScanResult pass2 = parse(raw2);
                            if (pass2.found) {
                                // Merge trainer name if one pass caught it and the other missed it
                                String bestName = !pass2.trainerName.isEmpty() ? pass2.trainerName : pass1.trainerName;
                                callback.onResult(new FriendshipScanResult(
                                    true,
                                    bestName,
                                    pass2.targetTier,
                                    pass2.pointsRemaining,
                                    pass2.isLuckyFriend || pass1.isLuckyFriend,
                                    raw.isEmpty() ? raw2 : (raw + "\n" + raw2)
                                ));
                            } else if (pass1.found) {
                                callback.onResult(pass1);
                            } else {
                                // Try parsing combined text in case Pass 1 caught the ribbon and Pass 2 caught the points
                                String combined = (raw + "\n" + raw2).trim();
                                FriendshipScanResult merged = parse(combined);
                                callback.onResult(merged.found ? merged : new FriendshipScanResult(false, "", "", 0, pass1.isLuckyFriend || pass2.isLuckyFriend, combined));
                            }
                        })
                        .addOnFailureListener(err2 -> {
                            try { if (!enhanced.isRecycled()) enhanced.recycle(); } catch (Exception ignored) {}
                            try { recognizer.close(); } catch (Exception ignored) {}
                            callback.onResult(pass1);
                        });
                })
                .addOnFailureListener(err -> {
                    callback.onResult(new FriendshipScanResult(false, "", "", 0, false, ""));
                    try { recognizer.close(); } catch (Exception ignored) {}
                });
        } catch (Exception e) {
            callback.onResult(new FriendshipScanResult(false, "", "", 0, false, ""));
        }
    }

    private static String stripAccentsLower(String s) {
        if (s == null) return "";
        String norm = Normalizer.normalize(s, Normalizer.Form.NFD);
        return norm.replaceAll("[\\p{InCombiningDiacriticalMarks}]", "").toLowerCase(Locale.ROOT);
    }

    private static String detectTier(String fragment) {
        String n = stripAccentsLower(fragment);
        if (n.contains("inquebrantable") || n.contains("forever")) return "forever";
        if (n.contains("sin igual") || n.contains("mejores amigos") || n.contains("best friend")) return "best";
        if (n.contains("ultra")) return "ultra";
        if (n.contains("gran amistad") || n.contains("great friend")) return "great";
        if (n.contains("buena amistad") || n.contains("good friend")) return "good";
        return null;
    }

    private static boolean isIgnoredLine(String raw, String clean) {
        if (raw == null || clean == null) return true;
        String trimmedRaw = raw.trim();
        // Pokémon GO trainer nicknames never end with sentence punctuation (! ? .) or contain accents
        if (
            trimmedRaw.endsWith("!")
            || trimmedRaw.endsWith("?")
            || trimmedRaw.endsWith(".")
            || trimmedRaw.startsWith("¡")
            || trimmedRaw.startsWith("¿")
        ) {
            return true;
        }
        if (clean.length() < 3 || clean.length() > 24 || clean.contains(" ")) return true;
        if (!clean.matches("^[A-Za-z0-9_]+$")) return true;
        boolean hasLetter = false;
        for (int i = 0; i < clean.length(); i++) {
            char c = clean.charAt(i);
            if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
                hasLetter = true;
                break;
            }
        }
        if (!hasLetter) return true;
        String n = stripAccentsLower(trimmedRaw);
        return n.startsWith("buena amistad")
            || n.startsWith("gran amistad")
            || n.startsWith("ultraamistad")
            || n.startsWith("amistad ")
            || n.equals("amistad")
            || n.equals("igual")
            || n.equals("buena")
            || n.equals("gran")
            || n.equals("ultra")
            || n.equals("inquebrantable")
            || n.equals("suerte")
            || n.equals("puntos")
            || n.equals("punto")
            || n.equals("alcanzar")
            || n.equals("adicionales")
            || n.equals("remoto")
            || n.equals("abrir")
            || n.equals("open")
            || n.equals("ball")
            || n.equals("balls")
            || n.equals("ataque")
            || n.equals("polvos")
            || n.equals("estelares")
            || n.equals("friend")
            || n.equals("friends")
            || n.equals("forever")
            || n.equals("best")
            || n.equals("great")
            || n.equals("good")
            || n.equals("lucky")
            || n.equals("remote")
            || n.equals("trade")
            || n.startsWith("good friend")
            || n.startsWith("great friend")
            || n.startsWith("ultra friend")
            || n.startsWith("best friend")
            || n.startsWith("forever friend")
            || n.startsWith("lucky friend")
            || n.equals("bonus")
            || n.startsWith("intercambio")
            || n.startsWith("combate")
            || n.startsWith("descuento")
            || n.startsWith("consigue")
            || n.startsWith("jugad")
            || n.startsWith("play together");
    }

    private static String extractTrainerName(List<String> lines) {
        int anchorIdx = -1;
        for (int i = 0; i < lines.size(); i++) {
            String n = stripAccentsLower(lines.get(i));
            if (
                n.contains("amistad con suerte")
                || n.contains("lucky friend")
                || n.contains("consigue ")
                || n.contains("jugad juntos")
                || n.contains("play together")
                || detectTier(lines.get(i)) != null
            ) {
                anchorIdx = i;
                break;
            }
        }
        if (anchorIdx > 0) {
            for (int i = anchorIdx - 1; i >= Math.max(0, anchorIdx - 4); i--) {
                String raw = lines.get(i);
                String clean = raw.trim();
                if (!isIgnoredLine(raw, clean)) return clean;
            }
        }
        for (String raw : lines) {
            String n = stripAccentsLower(raw);
            if (n.equals("bonus") || n.startsWith("intercambio") || n.startsWith("combate")) {
                break;
            }
            String clean = raw.trim();
            if (!isIgnoredLine(raw, clean)) return clean;
        }
        return "";
    }

    public static FriendshipScanResult parse(String rawText) {
        if (rawText == null || rawText.trim().length() < 8) {
            return new FriendshipScanResult(false, "", "", 0, false, rawText == null ? "" : rawText);
        }
        String[] split = rawText.split("\\r?\\n");
        List<String> lines = new ArrayList<>();
        StringBuilder sb = new StringBuilder();
        for (String line : split) {
            String t = line.trim();
            if (!t.isEmpty()) {
                lines.add(t);
                if (sb.length() > 0) sb.append(' ');
                sb.append(t);
            }
        }
        String normFull = normalizeOcrNumericNoise(stripAccentsLower(sb.toString()));

        boolean isLucky = normFull.contains("amistad con suerte")
            || (normFull.contains("proximo intercambio") && normFull.contains("suerte"))
            || normFull.contains("lucky friend");

        String targetTier = null;
        int points = -1;

        Matcher mRepEs = REPEAT_ES.matcher(normFull);
        Matcher mRepEn = REPEAT_EN.matcher(normFull);
        if (mRepEs.find()) {
            targetTier = "forever_repeat";
            points = safeInt(mRepEs.group(1), -1);
        } else if (mRepEn.find()) {
            targetTier = "forever_repeat";
            points = safeInt(mRepEn.group(1), -1);
        }

        if (points < 0) {
            Matcher mLvlEs = LEVEL_ES.matcher(normFull);
            Matcher mLvlEn = LEVEL_EN.matcher(normFull);
            if (mLvlEs.find()) {
                points = safeInt(mLvlEs.group(1), -1);
                targetTier = detectTier(mLvlEs.group(2));
            } else if (mLvlEn.find()) {
                points = safeInt(mLvlEn.group(1), -1);
                targetTier = detectTier(mLvlEn.group(2));
            }
        }

        if (points < 0) {
            Matcher mLoose = LOOSE_NUM.matcher(normFull);
            if (mLoose.find()) {
                points = safeInt(mLoose.group(1), -1);
            }
        }

        if (targetTier == null && (normFull.contains("jugad juntos") || normFull.contains("bonus adicionales") || normFull.contains("additional bonus"))) {
            targetTier = "forever_repeat";
        }

        if (targetTier == null) {
            targetTier = detectTier(normFull);
        }

        if (targetTier == null) {
            for (String l : lines) {
                String d = detectTier(l);
                if (d != null) {
                    targetTier = d;
                    break;
                }
            }
        }

        // Cross-check with visible BONUS clues (protects against faint ribbons or wrapped lines)
        boolean hasRemoteBonus = normFull.contains("intercambio remoto") || normFull.contains("remote trade");
        if (hasRemoteBonus && !"forever".equals(targetTier) && !"forever_repeat".equals(targetTier)) {
            targetTier = (normFull.contains("jugad juntos") || normFull.contains("bonus adicionales") || normFull.contains("additional bonus") || normFull.contains("para ganar"))
                ? "forever_repeat"
                : "forever";
        }
        boolean has4Balls = Pattern.compile("\\+\\s*4\\s*balls?").matcher(normFull).find();
        boolean has2Balls = Pattern.compile("\\+\\s*2\\s*balls?").matcher(normFull).find();
        boolean has1Ball = Pattern.compile("\\+\\s*1\\s*ball\\b").matcher(normFull).find();
        if (targetTier == null) {
            if (has4Balls) targetTier = "best";
            else if (has2Balls) targetTier = "ultra";
            else if (has1Ball) targetTier = "great";
            else if (normFull.contains("excepto los singulares") || normFull.contains("except mythical")) targetTier = "good";
        }

        if (targetTier == null || points < 1) {
            return new FriendshipScanResult(false, "", "", 0, isLucky, rawText);
        }

        int clamped = Math.max(1, Math.min(90, points));
        // Points-vs-tier sanity guard using BONUS clues
        if ("good".equals(targetTier) && clamped > 1) {
            if (hasRemoteBonus) targetTier = "forever";
            else if (has4Balls || clamped > 30) targetTier = "best";
            else if (has2Balls || clamped > 7) targetTier = "ultra";
            else targetTier = "great";
        } else if ("great".equals(targetTier) && clamped > 7) {
            if (hasRemoteBonus) targetTier = "forever";
            else if (has4Balls || clamped > 30) targetTier = "best";
            else targetTier = "ultra";
        } else if ("ultra".equals(targetTier) && clamped > 30) {
            targetTier = hasRemoteBonus ? "forever" : "best";
        }

        String trainer = extractTrainerName(lines);
        return new FriendshipScanResult(true, trainer, targetTier, clamped, isLucky, rawText);
    }

    /** Fixes common ML Kit digit confusions (I/l/| -> 1, O/o -> 0) strictly inside friendship point phrases. */
    private static String normalizeOcrNumericNoise(String norm) {
        if (norm == null || norm.isEmpty()) return "";
        Matcher m = OCR_DIGIT_CONTEXT.matcher(norm);
        StringBuffer out = new StringBuffer();
        while (m.find()) {
            String digits = m.group(2)
                .replace('i', '1')
                .replace('l', '1')
                .replace('|', '1')
                .replace('o', '0');
            m.appendReplacement(out, Matcher.quoteReplacement(m.group(1) + " " + digits + " " + m.group(3)));
        }
        m.appendTail(out);
        return out.toString();
    }

    private static int safeInt(String s, int fallback) {
        try {
            return Integer.parseInt(s.trim());
        } catch (Exception e) {
            return fallback;
        }
    }

    public static synchronized void appendPendingScan(Context ctx, FriendshipScanResult res) {
        if (ctx == null || res == null || !res.found || res.trainerName.isEmpty()) return;
        try {
            SharedPreferences prefs = ctx.getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE);
            String existing = prefs.getString(KEY_PENDING_SCANS, "[]");
            JSONArray arr = new JSONArray(existing);
            JSONArray next = new JSONArray();
            String normNew = res.trainerName.trim().toLowerCase(Locale.ROOT);
            for (int i = 0; i < arr.length(); i++) {
                JSONObject item = arr.optJSONObject(i);
                if (item == null) continue;
                String oldName = item.optString("trainerName", "").trim().toLowerCase(Locale.ROOT);
                if (!normNew.equals(oldName)) {
                    next.put(item);
                }
            }
            next.put(res.toJson(System.currentTimeMillis(), "ocr_overlay"));
            prefs.edit().putString(KEY_PENDING_SCANS, next.toString()).apply();
        } catch (Exception ignored) {}
    }

    public static synchronized String consumePendingScansJson(Context ctx) {
        if (ctx == null) return "[]";
        try {
            SharedPreferences prefs = ctx.getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE);
            String json = prefs.getString(KEY_PENDING_SCANS, "[]");
            prefs.edit().remove(KEY_PENDING_SCANS).apply();
            return json == null || json.isEmpty() ? "[]" : json;
        } catch (Exception e) {
            return "[]";
        }
    }
}
