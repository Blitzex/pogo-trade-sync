package com.pogotradesync.app;

import android.content.Context;
import android.content.SharedPreferences;
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Local circular JSONL diagnostic telemetry logger for the floating scanner.
 * - Text-only (zero screenshots, zero personal data).
 * - Circular buffer capped strictly at 500 entries and 1 MB.
 * - Records priorNickname internally ONLY when it differs from the official species name.
 * - Respects user opt-out toggle stored in SharedPreferences.
 */
public final class TelemetryLogger {

    public static final String PREFS_NAME = "tradesync_overlay_prefs";
    public static final String KEY_OPT_OUT = "telemetry_opt_out";
    public static final int MAX_ENTRIES = 500;
    public static final int MAX_BYTES = 1_048_576; // 1 MB
    private static final String FILE_NAME = "scanner_telemetry.jsonl";

    private static final Object LOCK = new Object();

    private TelemetryLogger() {}

    public static boolean isOptedOut(Context context) {
        if (context == null) return false;
        SharedPreferences sp = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        return sp.getBoolean(KEY_OPT_OUT, false);
    }

    public static void setOptOut(Context context, boolean optOut) {
        if (context == null) return;
        SharedPreferences sp = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        sp.edit().putBoolean(KEY_OPT_OUT, optOut).apply();
    }

    /**
     * Builds a single sanitized JSONL diagnostic line.
     * Omits priorNickname whenever it matches the official species name (normalized).
     */
    public static String buildJsonLine(
        long timestampMs,
        String mode,
        int dexId,
        String species,
        String formId,
        double heightM,
        double weightKg,
        String ivText,
        String computedResult,
        boolean ok,
        String priorNickname,
        String errorOcr
    ) {
        StringBuilder sb = new StringBuilder(220);
        sb.append('{');
        sb.append("\"ts\":").append(timestampMs);
        sb.append(",\"mode\":\"").append(escape(mode)).append('"');
        sb.append(",\"dexId\":").append(dexId);
        sb.append(",\"species\":\"").append(escape(species)).append('"');
        if (formId != null && !formId.trim().isEmpty()) {
            sb.append(",\"form\":\"").append(escape(formId.trim())).append('"');
        }
        if (heightM > 0) {
            sb.append(",\"h\":").append(String.format(Locale.US, "%.2f", heightM));
        }
        if (weightKg > 0) {
            sb.append(",\"w\":").append(String.format(Locale.US, "%.2f", weightKg));
        }
        if (ivText != null && !ivText.trim().isEmpty()) {
            sb.append(",\"iv\":\"").append(escape(ivText.trim())).append('"');
        }
        sb.append(",\"res\":\"").append(escape(computedResult)).append('"');
        sb.append(",\"ok\":").append(ok);

        // Internal nickname vs calculation check: include ONLY if nickname differs from official species name
        if (shouldIncludePriorNickname(priorNickname, species)) {
            sb.append(",\"priorNick\":\"").append(escape(priorNickname.trim())).append('"');
        }

        if (!ok && errorOcr != null && !errorOcr.trim().isEmpty()) {
            String clipped = errorOcr.trim();
            if (clipped.length() > 260) clipped = clipped.substring(0, 260);
            sb.append(",\"errOcr\":\"").append(escape(clipped)).append('"');
        }
        sb.append('}');
        return sb.toString();
    }

    public static boolean shouldIncludePriorNickname(String priorNickname, String officialSpecies) {
        if (priorNickname == null) return false;
        String trimmed = priorNickname.trim();
        if (trimmed.length() < 2 || trimmed.length() > 28) return false;
        if (officialSpecies == null || officialSpecies.trim().isEmpty()) return true;
        String normNick = ShowcaseCalculator.normalize(trimmed);
        String normSp = ShowcaseCalculator.normalize(officialSpecies);
        if (normNick.isEmpty()) return false;
        return !normNick.equals(normSp);
    }

    public static List<String> trimLinesToLimits(List<String> lines, int maxEntries, int maxBytes) {
        if (lines == null || lines.isEmpty()) return new ArrayList<>();
        int start = Math.max(0, lines.size() - maxEntries);
        List<String> sliced = new ArrayList<>(lines.subList(start, lines.size()));
        int totalBytes = 0;
        for (String s : sliced) {
            totalBytes += s.getBytes(StandardCharsets.UTF_8).length + 1;
        }
        while (sliced.size() > 1 && totalBytes > maxBytes) {
            String removed = sliced.remove(0);
            totalBytes -= removed.getBytes(StandardCharsets.UTF_8).length + 1;
        }
        return sliced;
    }

    public static void append(
        Context context,
        String mode,
        int dexId,
        String species,
        String formId,
        double heightM,
        double weightKg,
        String ivText,
        String computedResult,
        boolean ok,
        String priorNickname,
        String errorOcr
    ) {
        if (context == null || isOptedOut(context)) return;
        String jsonLine = buildJsonLine(
            System.currentTimeMillis(),
            mode,
            dexId,
            species,
            formId,
            heightM,
            weightKg,
            ivText,
            computedResult,
            ok,
            priorNickname,
            errorOcr
        );
        synchronized (LOCK) {
            try {
                File f = new File(context.getFilesDir(), FILE_NAME);
                List<String> lines = readAllLocked(f);
                lines.add(jsonLine);
                List<String> bounded = trimLinesToLimits(lines, MAX_ENTRIES, MAX_BYTES);
                writeAllLocked(f, bounded);
            } catch (Exception ignored) {
                // Telemetry must never crash scanner
            }
        }
    }

    public static List<String> readAll(Context context) {
        if (context == null) return new ArrayList<>();
        synchronized (LOCK) {
            return readAllLocked(new File(context.getFilesDir(), FILE_NAME));
        }
    }

    public static void clear(Context context) {
        if (context == null) return;
        synchronized (LOCK) {
            File f = new File(context.getFilesDir(), FILE_NAME);
            if (f.exists()) {
                //noinspection ResultOfMethodCallIgnored
                f.delete();
            }
        }
    }

    private static List<String> readAllLocked(File f) {
        List<String> out = new ArrayList<>();
        if (f == null || !f.exists()) return out;
        try (BufferedReader br = new BufferedReader(
            new InputStreamReader(new FileInputStream(f), StandardCharsets.UTF_8)
        )) {
            String line;
            while ((line = br.readLine()) != null) {
                if (!line.trim().isEmpty()) out.add(line);
            }
        } catch (Exception ignored) {}
        return out;
    }

    private static void writeAllLocked(File f, List<String> lines) {
        try (BufferedWriter bw = new BufferedWriter(
            new OutputStreamWriter(new FileOutputStream(f, false), StandardCharsets.UTF_8)
        )) {
            for (String l : lines) {
                bw.write(l);
                bw.newLine();
            }
        } catch (Exception ignored) {}
    }

    private static String escape(String s) {
        if (s == null) return "";
        StringBuilder out = new StringBuilder(s.length() + 8);
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            switch (c) {
                case '\\': out.append("\\\\"); break;
                case '"': out.append("\\\""); break;
                case '\n': out.append("\\n"); break;
                case '\r': out.append("\\r"); break;
                case '\t': out.append("\\t"); break;
                default:
                    if (c >= 0x20) out.append(c);
                    break;
            }
        }
        return out.toString();
    }
}
