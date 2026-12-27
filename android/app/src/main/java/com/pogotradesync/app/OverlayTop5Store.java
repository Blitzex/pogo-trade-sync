package com.pogotradesync.app;

import android.content.Context;
import android.content.SharedPreferences;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONObject;

/**
 * Local per-species Top 5 XXL score store shared between the React app and the native overlay.
 * Matches Pokémon GO's Showcase Tuesdays 5-entry cap so scanned specimens immediately indicate
 * whether they enter the trainer's Top 5 or are safely transferable.
 */
public final class OverlayTop5Store {

    private static final String PREFS_NAME = "tradesync_top5_prefs";
    private static final String KEY_PREFIX = "dex_";
    public static final int LIMIT = 5;

    public static final class EvalResult {
        public final boolean entersTop5;
        public final int rank; // 1..5 if entersTop5, else 0
        public final int fifthScore; // 0 if fewer than 5 saved
        public final boolean firstRecord;

        public EvalResult(boolean entersTop5, int rank, int fifthScore, boolean firstRecord) {
            this.entersTop5 = entersTop5;
            this.rank = rank;
            this.fifthScore = fifthScore;
            this.firstRecord = firstRecord;
        }
    }

    private OverlayTop5Store() {}

    public static List<Integer> getScores(Context context, int dexId) {
        List<Integer> out = new ArrayList<>();
        if (context == null || dexId <= 0) return out;
        SharedPreferences sp = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        String raw = sp.getString(KEY_PREFIX + dexId, "");
        if (raw == null || raw.trim().isEmpty()) return out;
        String[] parts = raw.split(",");
        for (String p : parts) {
            try {
                int v = Integer.parseInt(p.trim());
                if (v > 0) out.add(v);
            } catch (NumberFormatException ignored) {}
        }
        Collections.sort(out, Collections.reverseOrder());
        if (out.size() > LIMIT) {
            return new ArrayList<>(out.subList(0, LIMIT));
        }
        return out;
    }

    public static EvalResult evaluate(List<Integer> existingDesc, int score) {
        if (score <= 0) return new EvalResult(false, 0, 0, existingDesc.isEmpty());
        if (existingDesc.isEmpty()) return new EvalResult(true, 1, 0, true);
        int rank = 1;
        for (int s : existingDesc) {
            if (score > s) break;
            rank++;
        }
        int fifth = existingDesc.size() >= LIMIT ? existingDesc.get(LIMIT - 1) : 0;
        boolean enters = rank <= LIMIT;
        return new EvalResult(enters, enters ? rank : 0, fifth, false);
    }

    public static EvalResult evaluateAndRecord(Context context, int dexId, int score) {
        List<Integer> existing = getScores(context, dexId);
        EvalResult eval = evaluate(existing, score);
        if (eval.entersTop5 && context != null && dexId > 0 && score > 0) {
            List<Integer> next = new ArrayList<>(existing);
            next.add(score);
            Collections.sort(next, Collections.reverseOrder());
            if (next.size() > LIMIT) {
                next = next.subList(0, LIMIT);
            }
            saveScores(context, dexId, next);
        }
        return eval;
    }

    public static void syncFromJson(Context context, String jsonMap) {
        if (context == null || jsonMap == null || jsonMap.trim().isEmpty()) return;
        try {
            JSONObject obj = new JSONObject(jsonMap);
            SharedPreferences sp = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
            SharedPreferences.Editor ed = sp.edit();
            // Prune stale dex_* keys removed in JS so native Top 5 stays 100% synced
            for (String existingKey : sp.getAll().keySet()) {
                if (existingKey.startsWith(KEY_PREFIX)) {
                    ed.remove(existingKey);
                }
            }
            java.util.Iterator<String> keys = obj.keys();
            while (keys.hasNext()) {
                String k = keys.next();
                int dexId = Integer.parseInt(k);
                JSONArray arr = obj.optJSONArray(k);
                if (arr == null) continue;
                List<Integer> list = new ArrayList<>();
                for (int i = 0; i < arr.length(); i++) {
                    int val = arr.optInt(i, 0);
                    if (val > 0) list.add(val);
                }
                Collections.sort(list, Collections.reverseOrder());
                if (list.size() > LIMIT) list = list.subList(0, LIMIT);
                ed.putString(KEY_PREFIX + dexId, joinInts(list));
            }
            ed.apply();
        } catch (Exception ignored) {}
    }

    private static void saveScores(Context context, int dexId, List<Integer> scores) {
        SharedPreferences sp = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        sp.edit().putString(KEY_PREFIX + dexId, joinInts(scores)).apply();
    }

    private static String joinInts(List<Integer> list) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < list.size(); i++) {
            if (i > 0) sb.append(',');
            sb.append(list.get(i));
        }
        return sb.toString();
    }
}
