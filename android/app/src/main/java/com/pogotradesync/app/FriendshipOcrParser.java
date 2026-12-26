package com.pogotradesync.app;

import android.content.Context;
import android.content.SharedPreferences;
import android.graphics.Bitmap;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;
import java.text.Normalizer;
import java.util.ArrayList;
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
        "(?:jugad\\s+juntos\\s+para\\s+ganar|ganar)\\s+(\\d{1,2})\\s+puntos?\\s+de\\s+amistad\\s+mas(?:\\s+y\\s+obtener\\s+bonus)?"
    );
    private static final Pattern REPEAT_EN = Pattern.compile(
        "(?:play\\s+together\\s+to\\s+earn|earn)\\s+(\\d{1,2})\\s+more\\s+friendship\\s+points?(?:\\s+(?:for|to\\s+(?:earn|get))\\s+additional\\s+bonus)?"
    );
    private static final Pattern LEVEL_ES = Pattern.compile(
        "(?:consigue|juega)\\s+(\\d{1,2})\\s+(?:puntos?\\s+de\\s+amistad|dias?)\\s+mas[\\s\\S]{0,90}?alcanzar\\s+(?:una?\\s+)?([^!.]{3,45})"
    );
    private static final Pattern LEVEL_EN = Pattern.compile(
        "play\\s+together\\s+for\\s+(\\d{1,2})\\s+more\\s+(?:days?|friendship\\s+points?)[\\s\\S]{0,90}?(?:become|reach)\\s+([^!.]{3,45})"
    );
    private static final Pattern LOOSE_NUM = Pattern.compile(
        "(\\d{1,2})\\s+(?:puntos?\\s+de\\s+amistad|friendship\\s+points?|dias?\\s+mas|more\\s+days?)"
    );

    private FriendshipOcrParser() {}

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        if (bmp == null || bmp.isRecycled()) {
            callback.onResult(new FriendshipScanResult(false, "", "", 0, false, ""));
            return;
        }
        try {
            TextRecognizer recognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
            InputImage image = InputImage.fromBitmap(bmp, 0);
            recognizer.process(image)
                .addOnSuccessListener(visionText -> {
                    String raw = visionText != null && visionText.getText() != null ? visionText.getText() : "";
                    callback.onResult(parse(raw));
                    try { recognizer.close(); } catch (Exception ignored) {}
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
        if (clean.length() < 3 || clean.length() > 24 || clean.contains(" ")) return true;
        boolean hasLetter = false;
        for (int i = 0; i < clean.length(); i++) {
            char c = clean.charAt(i);
            if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
                hasLetter = true;
                break;
            }
        }
        if (!hasLetter) return true;
        String n = stripAccentsLower(raw);
        return n.startsWith("buena amistad")
            || n.startsWith("gran amistad")
            || n.startsWith("ultraamistad")
            || n.startsWith("amistad ")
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
            if (n.contains("amistad con suerte") || n.contains("lucky friend") || detectTier(lines.get(i)) != null) {
                anchorIdx = i;
                break;
            }
        }
        if (anchorIdx > 0) {
            for (int i = anchorIdx - 1; i >= Math.max(0, anchorIdx - 3); i--) {
                String raw = lines.get(i);
                String clean = raw.replaceAll("^[^A-Za-z0-9_]+|[^A-Za-z0-9_]+$", "").trim();
                if (!isIgnoredLine(raw, clean)) return clean;
            }
        }
        for (String raw : lines) {
            String clean = raw.replaceAll("^[^A-Za-z0-9_]+|[^A-Za-z0-9_]+$", "").trim();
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
        String normFull = stripAccentsLower(sb.toString());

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

        if (targetTier == null) {
            for (String l : lines) {
                String d = detectTier(l);
                if (d != null) {
                    targetTier = d;
                    break;
                }
            }
        }

        if (targetTier == null || points < 1) {
            return new FriendshipScanResult(false, "", "", 0, isLucky, rawText);
        }

        int clamped = Math.max(1, Math.min(90, points));
        String trainer = extractTrainerName(lines);
        return new FriendshipScanResult(true, trainer, targetTier, clamped, isLucky, rawText);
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
