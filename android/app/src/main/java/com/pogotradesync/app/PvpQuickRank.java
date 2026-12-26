package com.pogotradesync.app;

import android.content.Context;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * Lightweight native Android PvP Rank & PvPoke Global Meta Viability calculator
 * (Great 1500, Ultra 2500, Master ∞) for instant display inside the floating overlay
 * right after scanning IV bars.
 * Uses binary search over the official Lv 1.0..50.0 CPM table + embedded PvPoke meta rankings TSV.
 */
public final class PvpQuickRank {

    public static final int CAP_GREAT = 1500;
    public static final int CAP_ULTRA = 2500;
    public static final int CAP_MASTER = 99999;

    public static final class QuickRankResult {
        public final int rank;
        public final double statProductPct;
        public final int finalCp;
        public final double finalLevel;

        public QuickRankResult(int rank, double statProductPct, int finalCp, double finalLevel) {
            this.rank = rank;
            this.statProductPct = statProductPct;
            this.finalCp = finalCp;
            this.finalLevel = finalLevel;
        }
    }

    public static final class MetaRank {
        public final int gRank;
        public final double gScore;
        public final int uRank;
        public final double uScore;
        public final int mRank;
        public final double mScore;

        public MetaRank(int gRank, double gScore, int uRank, double uScore, int mRank, double mScore) {
            this.gRank = gRank;
            this.gScore = gScore;
            this.uRank = uRank;
            this.uScore = uScore;
            this.mRank = mRank;
            this.mScore = mScore;
        }
    }

    private static final class LeagueAssessment {
        final String key;
        final String label;
        final QuickRankResult ivRes;
        final int metaRank;
        final double metaScore;
        final int suitability;
        final int usefulnessLevel; // 3 = ideal, 2 = good, 1 = meta_low_iv, 0 = offmeta

        LeagueAssessment(
            String key,
            String label,
            QuickRankResult ivRes,
            int metaRank,
            double metaScore,
            int suitability,
            int usefulnessLevel
        ) {
            this.key = key;
            this.label = label;
            this.ivRes = ivRes;
            this.metaRank = metaRank;
            this.metaScore = metaScore;
            this.suitability = suitability;
            this.usefulnessLevel = usefulnessLevel;
        }
    }

    public static final class SmartOverlayResult {
        public final String summaryText;
        public final String bestLeagueKey;
        public final String bestLeagueLabel;
        public final int bestIvRank;
        public final double bestStatPct;
        public final int bestMetaRank;
        public final boolean isRecommended;
        public final boolean isMetaLowIv;
        public final String bestNickname;
        public final int greatIvRank;
        public final int ultraIvRank;
        public final int masterIvRank;
        public final String greatNickname;
        public final String ultraNickname;
        public final String masterNickname;

        public SmartOverlayResult(
            String summaryText,
            String bestLeagueKey,
            String bestLeagueLabel,
            int bestIvRank,
            double bestStatPct,
            int bestMetaRank,
            boolean isRecommended,
            boolean isMetaLowIv,
            String bestNickname,
            int greatIvRank,
            int ultraIvRank,
            int masterIvRank,
            String greatNickname,
            String ultraNickname,
            String masterNickname
        ) {
            this.summaryText = summaryText;
            this.bestLeagueKey = bestLeagueKey;
            this.bestLeagueLabel = bestLeagueLabel;
            this.bestIvRank = bestIvRank;
            this.bestStatPct = bestStatPct;
            this.bestMetaRank = bestMetaRank;
            this.isRecommended = isRecommended;
            this.isMetaLowIv = isMetaLowIv;
            this.bestNickname = bestNickname;
            this.greatIvRank = greatIvRank;
            this.ultraIvRank = ultraIvRank;
            this.masterIvRank = masterIvRank;
            this.greatNickname = greatNickname;
            this.ultraNickname = ultraNickname;
            this.masterNickname = masterNickname;
        }
    }

    private static volatile boolean metaLoaded = false;
    private static final Map<String, MetaRank> META_BY_KEY = new HashMap<>();

    // Official CPM table Lv 1.0 .. 50.0 in half-level steps (99 entries)
    private static final double[] CPM = {
        0.094, 0.1351374318, 0.16639787, 0.192650919, 0.21573247, 0.2365726613,
        0.25572005, 0.2735303812, 0.29024988, 0.3060573775, 0.3210876, 0.3354450362,
        0.34921268, 0.3624577511, 0.37523559, 0.387592416, 0.39956728, 0.4111935514,
        0.4225, 0.4329264191, 0.44310755, 0.4530599578, 0.46279839, 0.472336083,
        0.48168495, 0.4908558003, 0.49985844, 0.508701765, 0.51739395, 0.5259425113,
        0.53435433, 0.5426357675, 0.55079269, 0.5588305762, 0.56675452, 0.574569153,
        0.58227891, 0.589887917, 0.5974, 0.6048236651, 0.61215729, 0.6194041216,
        0.62656713, 0.6336491432, 0.64065295, 0.6475809666, 0.65443563, 0.6612192524,
        0.667934, 0.6745818959, 0.68116492, 0.6876849038, 0.69414365, 0.70054287,
        0.70688421, 0.7131691091, 0.71939909, 0.7255756136, 0.7317, 0.7347410093,
        0.73776948, 0.7407855797, 0.74378943, 0.7467812109, 0.74976104, 0.7527290867,
        0.75568551, 0.7586303783, 0.76156384, 0.7644860647, 0.76739717, 0.7702972656,
        0.7731865, 0.7760649616, 0.77893275, 0.7817900548, 0.78463697, 0.7874735775,
        0.7903, 0.792803968, 0.79530001, 0.797800015, 0.8003, 0.802799995,
        0.8053, 0.8078, 0.81029999, 0.812799985, 0.81529999, 0.81779999,
        0.82029999, 0.82279999, 0.82529999, 0.82779999, 0.83029999, 0.83279999,
        0.83529999, 0.83779999, 0.84029999
    };

    private PvpQuickRank() {}

    /** Loads the embedded PvPoke global meta rankings table once from APK assets. */
    public static synchronized void ensureLoaded(Context context) {
        if (metaLoaded || context == null) return;
        try (BufferedReader br = new BufferedReader(
            new InputStreamReader(context.getAssets().open("pvp_meta_rankings.tsv"), StandardCharsets.UTF_8)
        )) {
            String line;
            while ((line = br.readLine()) != null) {
                if (line.isEmpty() || line.startsWith("#")) continue;
                String[] parts = line.split("\t");
                if (parts.length < 7) continue;
                try {
                    String key = parts[0].trim();
                    int gRank = Integer.parseInt(parts[1].trim());
                    double gScore = Double.parseDouble(parts[2].trim());
                    int uRank = Integer.parseInt(parts[3].trim());
                    double uScore = Double.parseDouble(parts[4].trim());
                    int mRank = Integer.parseInt(parts[5].trim());
                    double mScore = Double.parseDouble(parts[6].trim());
                    META_BY_KEY.put(key, new MetaRank(gRank, gScore, uRank, uScore, mRank, mScore));
                } catch (NumberFormatException ignored) {
                    // skip malformed row
                }
            }
            metaLoaded = true;
        } catch (Exception ignored) {
            // Non-fatal: falls back to IV rank without meta badges
        }
    }

    public static MetaRank getMetaRank(int dexId) {
        return getMetaRank(dexId, null);
    }

    public static MetaRank getMetaRank(int dexId, String formId) {
        if (formId != null && !formId.isEmpty()) {
            MetaRank formMeta = META_BY_KEY.get(dexId + ":" + formId);
            if (formMeta != null) return formMeta;
        }
        return META_BY_KEY.get(String.valueOf(dexId));
    }

    private static int computeCp(int baseAtk, double sqrtDef, double sqrtSta, int atkIv, double cpm) {
        double raw = (baseAtk + atkIv) * sqrtDef * sqrtSta * cpm * cpm * 0.1;
        int cp = (int) Math.floor(raw);
        return Math.max(10, cp);
    }

    private static int findMaxIdx(int baseAtk, double sqrtDef, double sqrtSta, int atkIv, int cpCap) {
        int lo = 0;
        int hi = CPM.length - 1;
        int best = 0;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int cp = computeCp(baseAtk, sqrtDef, sqrtSta, atkIv, CPM[mid]);
            if (cp <= cpCap) {
                best = mid;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return best;
    }

    private static double statProductAtIdx(int baseAtk, int baseDef, int baseSta, int a, int d, int s, int idx) {
        double cpm = CPM[idx];
        double effAtk = (baseAtk + a) * cpm;
        double effDef = (baseDef + d) * cpm;
        int effHp = Math.max(10, (int) Math.floor((baseSta + s) * cpm));
        return effAtk * effDef * effHp;
    }

    /**
     * Evaluates the exact PvP rank (1..4096) for a spread against all 0..15 IV combinations up to Lv. 50.
     */
    public static QuickRankResult evaluate(
        CatchIvEstimator.CombatStats stats,
        int atkIv,
        int defIv,
        int staIv,
        int cpCap
    ) {
        if (stats == null) return null;
        int aClamped = Math.max(0, Math.min(15, atkIv));
        int dClamped = Math.max(0, Math.min(15, defIv));
        int sClamped = Math.max(0, Math.min(15, staIv));

        double[] sqrtDefs = new double[16];
        double[] sqrtStas = new double[16];
        for (int i = 0; i < 16; i++) {
            sqrtDefs[i] = Math.sqrt(stats.baseDef + i);
            sqrtStas[i] = Math.sqrt(stats.baseSta + i);
        }

        int targetIdx = findMaxIdx(stats.baseAtk, sqrtDefs[dClamped], sqrtStas[sClamped], aClamped, cpCap);
        double targetProd = statProductAtIdx(
            stats.baseAtk, stats.baseDef, stats.baseSta, aClamped, dClamped, sClamped, targetIdx
        );
        int targetCp = computeCp(stats.baseAtk, sqrtDefs[dClamped], sqrtStas[sClamped], aClamped, CPM[targetIdx]);

        int betterCount = 0;
        double maxProd = targetProd;

        for (int a = 0; a <= 15; a++) {
            for (int d = 0; d <= 15; d++) {
                double sd = sqrtDefs[d];
                for (int s = 0; s <= 15; s++) {
                    int idx = findMaxIdx(stats.baseAtk, sd, sqrtStas[s], a, cpCap);
                    double prod = statProductAtIdx(stats.baseAtk, stats.baseDef, stats.baseSta, a, d, s, idx);
                    if (prod > maxProd) maxProd = prod;
                    if (prod > targetProd + 1e-6) {
                        betterCount++;
                    }
                }
            }
        }

        double pct = maxProd > 0 ? Math.round((targetProd / maxProd) * 1000.0) / 10.0 : 0.0;
        return new QuickRankResult(betterCount + 1, pct, targetCp, 1.0 + targetIdx * 0.5);
    }

    /**
     * Formats a Pokémon GO-compliant (<= 12 chars) PvP nickname:
     * e.g. "PvP #1 Ultra", "PvP #1 Super", "PvP #1 Mast", "PvP #12 Sup", "PvP#1234 Ult".
     */
    public static String formatPvpNickname(String leagueKey, int rank) {
        int safeRank = Math.max(1, Math.min(4096, rank));
        String rankStr = String.valueOf(safeRank);
        if ("little".equals(leagueKey)) {
            return (rankStr.length() >= 4 ? "PvP#" : "PvP #") + rankStr + " 500";
        }
        if (rankStr.length() == 1) {
            String full = "ultra".equals(leagueKey) ? "Ultra" : ("master".equals(leagueKey) ? "Mast" : "Super");
            return "PvP #" + rankStr + " " + full;
        }
        String shortLg = "ultra".equals(leagueKey) ? "Ult" : ("master".equals(leagueKey) ? "Mst" : "Sup");
        String prefix = rankStr.length() >= 4 ? "PvP#" : "PvP #";
        return prefix + rankStr + " " + shortLg;
    }

    private static LeagueAssessment assessLeague(
        String key,
        String label,
        int cpCap,
        QuickRankResult ivRes,
        int metaRank,
        double metaScore
    ) {
        if (ivRes == null || metaRank <= 0) {
            return new LeagueAssessment(key, label, ivRes, 0, 0.0, 0, 0);
        }

        double metaFactor;
        if (metaRank <= 30) metaFactor = metaScore;
        else if (metaRank <= 100) metaFactor = metaScore * 0.94;
        else if (metaRank <= 250) metaFactor = metaScore * 0.80;
        else if (metaRank <= 450) metaFactor = metaScore * 0.55;
        else metaFactor = metaScore * 0.30;

        int r = ivRes.rank;
        double ivFactor;
        if (r <= 10) ivFactor = 1.0;
        else if (r <= 50) ivFactor = 0.97;
        else if (r <= 150) ivFactor = 0.92;
        else if (r <= 400) ivFactor = 0.84;
        else if (r <= 1000) ivFactor = 0.72;
        else if (r <= 2000) ivFactor = 0.58;
        else ivFactor = 0.42;

        boolean isMaster = cpCap >= CAP_MASTER;
        if (isMaster && ivRes.statProductPct < 96.5) {
            ivFactor *= 0.65;
        }

        double cpPenalty = 1.0;
        if (cpCap == CAP_ULTRA && ivRes.finalCp < 2000 && metaRank > 120) {
            cpPenalty = 0.4;
        } else if (cpCap == CAP_GREAT && ivRes.finalCp < 1150 && metaRank > 120) {
            cpPenalty = 0.4;
        }

        int suitability = (int) Math.round(metaFactor * ivFactor * cpPenalty);

        int usefulness = 0;
        if (metaRank <= 100 && r <= 150 && (!isMaster || ivRes.statProductPct >= 97.5)) {
            usefulness = 3; // ideal
        } else if (metaRank <= 250 && r <= 600 && (!isMaster || ivRes.statProductPct >= 96.0)) {
            usefulness = 2; // good
        } else if (metaRank <= 150) {
            usefulness = 1; // strong species meta, weak IVs
        }

        return new LeagueAssessment(key, label, ivRes, metaRank, metaScore, suitability, usefulness);
    }

    /**
     * Full multi-league PvP evaluation for the floating overlay, returning summary badge text,
     * recommended league, and ready-to-copy <=12-char Pokémon GO PvP nicknames.
     */
    public static SmartOverlayResult evaluateSmartOverlay(
        int dexId,
        String formId,
        CatchIvEstimator.CombatStats stats,
        int atkIv,
        int defIv,
        int staIv
    ) {
        if (stats == null) return null;

        QuickRankResult gl = evaluate(stats, atkIv, defIv, staIv, CAP_GREAT);
        QuickRankResult ul = evaluate(stats, atkIv, defIv, staIv, CAP_ULTRA);
        QuickRankResult ml = evaluate(stats, atkIv, defIv, staIv, CAP_MASTER);

        int gRankIv = gl != null ? gl.rank : 0;
        int uRankIv = ul != null ? ul.rank : 0;
        int mRankIv = ml != null ? ml.rank : 0;
        String gNick = gRankIv > 0 ? formatPvpNickname("great", gRankIv) : "";
        String uNick = uRankIv > 0 ? formatPvpNickname("ultra", uRankIv) : "";
        String mNick = mRankIv > 0 ? formatPvpNickname("master", mRankIv) : "";

        MetaRank meta = getMetaRank(dexId, formId);
        if (meta == null) {
            // Unranked (e.g., pre-evolution) or meta table not loaded: pick best IV rank among feasible leagues
            String bestKey = "great";
            String bestLabel = "Súper";
            QuickRankResult bestRes = gl;
            if (ul != null && ul.finalCp >= 1900 && (bestRes == null || ul.rank < bestRes.rank)) {
                bestKey = "ultra";
                bestLabel = "Ultra";
                bestRes = ul;
            }
            if (ml != null && ml.finalCp >= 3200 && ml.statProductPct >= 97.0 && (bestRes == null || ml.rank < bestRes.rank)) {
                bestKey = "master";
                bestLabel = "Máster";
                bestRes = ml;
            }

            StringBuilder fb = new StringBuilder();
            if (gl != null) {
                fb.append("Súper IV #").append(gl.rank)
                    .append(" (").append(String.format(Locale.US, "%.1f", gl.statProductPct)).append("%)");
            }
            if (ul != null && ul.finalCp >= 1900) {
                if (fb.length() > 0) fb.append(" · ");
                fb.append("Ultra IV #").append(ul.rank);
            }
            if (ml != null && ml.finalCp >= 3200) {
                if (fb.length() > 0) fb.append(" · ");
                fb.append("Máster IV #").append(ml.rank);
            }
            if (metaLoaded && fb.length() > 0) {
                fb.append(" · Sin meta");
            }
            int bestIv = bestRes != null ? bestRes.rank : 1;
            double bestPct = bestRes != null ? bestRes.statProductPct : 0.0;
            return new SmartOverlayResult(
                fb.toString(),
                bestKey,
                bestLabel,
                bestIv,
                bestPct,
                0,
                false,
                false,
                formatPvpNickname(bestKey, bestIv),
                gRankIv,
                uRankIv,
                mRankIv,
                gNick,
                uNick,
                mNick
            );
        }

        List<LeagueAssessment> list = new ArrayList<>(3);
        list.add(assessLeague("great", "Súper", CAP_GREAT, gl, meta.gRank, meta.gScore));
        list.add(assessLeague("ultra", "Ultra", CAP_ULTRA, ul, meta.uRank, meta.uScore));
        list.add(assessLeague("master", "Máster", CAP_MASTER, ml, meta.mRank, meta.mScore));

        Collections.sort(list, (a, b) -> {
            if (b.suitability != a.suitability) return Integer.compare(b.suitability, a.suitability);
            int ra = a.metaRank > 0 ? a.metaRank : 99999;
            int rb = b.metaRank > 0 ? b.metaRank : 99999;
            if (ra != rb) return Integer.compare(ra, rb);
            int ia = a.ivRes != null ? a.ivRes.rank : 99999;
            int ib = b.ivRes != null ? b.ivRes.rank : 99999;
            return Integer.compare(ia, ib);
        });

        LeagueAssessment best = list.get(0);
        int bestIv = best.ivRes != null ? best.ivRes.rank : 1;
        double bestPct = best.ivRes != null ? best.ivRes.statProductPct : 0.0;
        String bestNick = formatPvpNickname(best.key, bestIv);
        String summary;

        if (best.usefulnessLevel >= 2 && best.ivRes != null) {
            StringBuilder sb = new StringBuilder();
            sb.append("★ ").append(best.label)
                .append(" · IV #").append(best.ivRes.rank)
                .append(" (").append(String.format(Locale.US, "%.1f", best.ivRes.statProductPct)).append("%)")
                .append(" · Meta #").append(best.metaRank);

            LeagueAssessment second = list.get(1);
            if (second.usefulnessLevel >= 2 && second.ivRes != null) {
                sb.append("\nTambién ").append(second.label)
                    .append(" · IV #").append(second.ivRes.rank)
                    .append(" · Meta #").append(second.metaRank);
            }
            summary = sb.toString();
        } else if (best.usefulnessLevel == 1 && best.ivRes != null) {
            summary = best.label + " (IV bajos #" + best.ivRes.rank + ") · Meta #" + best.metaRank;
        } else if (best.metaRank > 0 && best.ivRes != null) {
            summary = "Fuera de meta · " + best.label + " IV #" + best.ivRes.rank + " · Meta #" + best.metaRank;
        } else {
            summary = gl != null
                ? "Fuera de meta · Súper IV #" + gl.rank + " (" + String.format(Locale.US, "%.1f", gl.statProductPct) + "%)"
                : "";
        }

        return new SmartOverlayResult(
            summary,
            best.key,
            best.label,
            bestIv,
            bestPct,
            best.metaRank,
            best.usefulnessLevel >= 2,
            best.usefulnessLevel == 1,
            bestNick,
            gRankIv,
            uRankIv,
            mRankIv,
            gNick,
            uNick,
            mNick
        );
    }

    /**
     * Produces a concise multi-league overlay verdict distinguishing which league(s)
     * (Súper / Ultra / Máster) the scanned Pokémon is useful for, its species IV rank,
     * and its official PvPoke global meta ranking.
     */
    public static String formatSmartOverlaySummary(
        int dexId,
        CatchIvEstimator.CombatStats stats,
        int atkIv,
        int defIv,
        int staIv
    ) {
        return formatSmartOverlaySummary(dexId, null, stats, atkIv, defIv, staIv);
    }

    public static String formatSmartOverlaySummary(
        int dexId,
        String formId,
        CatchIvEstimator.CombatStats stats,
        int atkIv,
        int defIv,
        int staIv
    ) {
        SmartOverlayResult res = evaluateSmartOverlay(dexId, formId, stats, atkIv, defIv, staIv);
        return res != null ? res.summaryText : "";
    }
}
