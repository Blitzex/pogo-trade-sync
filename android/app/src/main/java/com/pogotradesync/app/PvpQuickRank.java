package com.pogotradesync.app;

/**
 * Lightweight native Android PvP Rank calculator (Great League 1500 & Ultra League 2500)
 * for instant display inside the floating overlay right after scanning IV bars.
 * Uses binary search over the official Lv 1.0..50.0 CPM table; runs in < 1.2ms on device.
 */
public final class PvpQuickRank {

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
}
