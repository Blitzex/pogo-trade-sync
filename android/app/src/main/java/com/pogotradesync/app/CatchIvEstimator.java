package com.pogotradesync.app;

import android.content.Context;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

/**
 * Experimental Wild-Catch IV Estimator using official Pokémon GO CP formula,
 * official CPM table (Levels 1–35), Base Stats, and Catch Ring Color probability.
 */
public final class CatchIvEstimator {

    public static final class CombatStats {
        public final int dexId;
        public final String name;
        public final int baseAtk;
        public final int baseDef;
        public final int baseSta;
        public final double bcr;

        public CombatStats(int dexId, String name, int baseAtk, int baseDef, int baseSta, double bcr) {
            this.dexId = dexId;
            this.name = name;
            this.baseAtk = baseAtk;
            this.baseDef = baseDef;
            this.baseSta = baseSta;
            this.bcr = bcr > 0 ? bcr : 0.20;
        }
    }

    public static final class EstimateResult {
        public final boolean valid;
        public final int minIvPct;
        public final int maxIvPct;
        public final int avgIvPct;
        public final int minLevel;
        public final int maxLevel;
        public final int combinations;
        public final boolean possibleHundo;
        public final boolean guaranteedHundo;
        public final boolean narrowedByRing;
        public final String note;

        public EstimateResult(
            boolean valid,
            int minIvPct,
            int maxIvPct,
            int avgIvPct,
            int minLevel,
            int maxLevel,
            int combinations,
            boolean possibleHundo,
            boolean guaranteedHundo,
            boolean narrowedByRing,
            String note
        ) {
            this.valid = valid;
            this.minIvPct = minIvPct;
            this.maxIvPct = maxIvPct;
            this.avgIvPct = avgIvPct;
            this.minLevel = minLevel;
            this.maxLevel = maxLevel;
            this.combinations = combinations;
            this.possibleHundo = possibleHundo;
            this.guaranteedHundo = guaranteedHundo;
            this.narrowedByRing = narrowedByRing;
            this.note = note;
        }

        public static EstimateResult invalid(String reason) {
            return new EstimateResult(false, 0, 0, 0, 0, 0, 0, false, false, false, reason);
        }

        public String rangeText() {
            if (!valid) return "—";
            if (minIvPct == maxIvPct) return minIvPct + "%";
            return minIvPct + "% – " + maxIvPct + "%";
        }
    }

    // Official Niantic CP Multipliers for integer wild levels 1..35 (index = level)
    private static final double[] CPM = {
        0.0,
        0.094,        // 1
        0.16639787,   // 2
        0.21573247,   // 3
        0.25572005,   // 4
        0.29024988,   // 5
        0.3210876,    // 6
        0.34921268,   // 7
        0.37523559,   // 8
        0.39956728,   // 9
        0.4225,       // 10
        0.44310755,   // 11
        0.46279839,   // 12
        0.48168495,   // 13
        0.49985844,   // 14
        0.51739395,   // 15
        0.53435433,   // 16
        0.55079269,   // 17
        0.56675452,   // 18
        0.58227891,   // 19
        0.5974,       // 20
        0.61215729,   // 21
        0.62656713,   // 22
        0.64065295,   // 23
        0.65443563,   // 24
        0.667934,     // 25
        0.68116492,   // 26
        0.69414365,   // 27
        0.70688421,   // 28
        0.71939909,   // 29
        0.7317,       // 30
        0.73776948,   // 31
        0.74378943,   // 32
        0.74976104,   // 33
        0.75568551,   // 34
        0.76156384    // 35
    };

    private static volatile boolean loaded = false;
    private static final Map<Integer, CombatStats> BY_DEX = new HashMap<>();
    private static final Map<String, CombatStats> BY_DEX_FORM = new HashMap<>();

    private CatchIvEstimator() {}

    public static synchronized void ensureLoaded(Context context) {
        if (loaded) return;
        try (BufferedReader br = new BufferedReader(
            new InputStreamReader(context.getAssets().open("pokemon_combat_stats.tsv"), StandardCharsets.UTF_8)
        )) {
            String line = br.readLine(); // skip header
            while ((line = br.readLine()) != null) {
                String[] parts = line.split("\t");
                if (parts.length < 6) continue;
                int dex = Integer.parseInt(parts[0].trim());
                String name = parts[1].trim();
                int atk = Integer.parseInt(parts[2].trim());
                int def = Integer.parseInt(parts[3].trim());
                int sta = Integer.parseInt(parts[4].trim());
                double bcr = Double.parseDouble(parts[5].trim());
                BY_DEX.put(dex, new CombatStats(dex, name, atk, def, sta, bcr));
            }
            // Load optional regional/alternate form combat stats
            try (BufferedReader fbr = new BufferedReader(
                new InputStreamReader(context.getAssets().open("pokemon_form_variants.tsv"), StandardCharsets.UTF_8)
            )) {
                String fline = fbr.readLine(); // skip header
                while ((fline = fbr.readLine()) != null) {
                    String[] p = fline.split("\t");
                    if (p.length < 6) continue;
                    int dex = Integer.parseInt(p[0].trim());
                    String formId = p[1].trim().toLowerCase();
                    String label = p[2].trim();
                    int atk = Integer.parseInt(p[3].trim());
                    int def = Integer.parseInt(p[4].trim());
                    int sta = Integer.parseInt(p[5].trim());
                    CombatStats base = BY_DEX.get(dex);
                    double bcr = base != null ? base.bcr : 0.20;
                    BY_DEX_FORM.put(dex + ":" + formId, new CombatStats(dex, label, atk, def, sta, bcr));
                }
            } catch (Exception ignored) {
                // Optional asset
            }
            loaded = true;
        } catch (Exception ignored) {
            // Graceful fallback
        }
    }

    public static CombatStats getByDex(int dexId) {
        return BY_DEX.get(dexId);
    }

    public static CombatStats getByDexAndForm(int dexId, String formId) {
        if (formId != null && !formId.trim().isEmpty()) {
            CombatStats form = BY_DEX_FORM.get(dexId + ":" + formId.trim().toLowerCase());
            if (form != null) return form;
        }
        return BY_DEX.get(dexId);
    }

    public static int computeCp(CombatStats st, int atk, int def, int sta, double cpm) {
        double raw = (st.baseAtk + atk)
            * Math.sqrt(st.baseDef + def)
            * Math.sqrt(st.baseSta + sta)
            * cpm * cpm / 10.0;
        return Math.max(10, (int) Math.floor(raw));
    }

    /**
     * Pokémon GO base catch probability shown by the shrinking ring color.
     */
    public static double ringCatchProbForLevel(double bcr, int level, double ballMult, double medalMult) {
        double cpm = CPM[Math.max(1, Math.min(35, level))];
        double inner = Math.min(0.9999, Math.max(0.0, bcr / (2.0 * cpm)));
        return 1.0 - Math.pow(1.0 - inner, ballMult * medalMult);
    }

    /**
     * Estimates IV% range from Species + CP + optional Catch Ring probability (0..1).
     * @param ballMult 1.0 Poké Ball, 1.5 Great Ball, 2.0 Ultra Ball
     * @param weatherBoosted true -> Levels 6..35 with IV floor 4; false -> Levels 1..30 with IV floor 0
     */
    public static EstimateResult estimate(
        int dexId,
        int targetCp,
        Double ringCatchProb,
        double ballMult,
        boolean weatherBoosted
    ) {
        CombatStats st = BY_DEX.get(dexId);
        if (st == null) {
            return EstimateResult.invalid("Especie no encontrada en la tabla de stats base");
        }
        if (targetCp < 10) {
            return EstimateResult.invalid("Introduce un PC válido (>= 10)");
        }

        int minAllowedLv = weatherBoosted ? 6 : 1;
        int maxAllowedLv = weatherBoosted ? 35 : 30;
        int ivFloor = weatherBoosted ? 4 : 0;

        // First try narrowing levels with the detected/selected catch circle color
        if (ringCatchProb != null && ringCatchProb >= 0.0 && ringCatchProb <= 1.0) {
            EstimateResult narrowed = solveForCp(
                st, targetCp, minAllowedLv, maxAllowedLv, ivFloor, ringCatchProb, ballMult
            );
            if (narrowed.valid) {
                return narrowed;
            }
            // If ring color didn't match any valid level for that CP (e.g. Berry active, wrong ball, or Pokémon color),
            // gracefully fall back to all CP-compatible levels and inform the user clearly!
            EstimateResult fallback = solveForCp(
                st, targetCp, minAllowedLv, maxAllowedLv, ivFloor, null, ballMult
            );
            if (fallback.valid) {
                return new EstimateResult(
                    true,
                    fallback.minIvPct,
                    fallback.maxIvPct,
                    fallback.avgIvPct,
                    fallback.minLevel,
                    fallback.maxLevel,
                    fallback.combinations,
                    fallback.possibleHundo,
                    fallback.guaranteedHundo,
                    false,
                    "El color del círculo no coincide con ese PC (¿baya/ball distinta?) · rango usando todos los niveles compatibles"
                );
            }
        }

        EstimateResult allLevels = solveForCp(
            st, targetCp, minAllowedLv, maxAllowedLv, ivFloor, null, ballMult
        );
        if (!allLevels.valid && !weatherBoosted) {
            // Maybe it's weather boosted (Lv 31–35)! Try automatically with weather boost
            EstimateResult wbRetry = solveForCp(st, targetCp, 6, 35, 4, ringCatchProb, ballMult);
            if (wbRetry.valid) {
                return new EstimateResult(
                    true,
                    wbRetry.minIvPct,
                    wbRetry.maxIvPct,
                    wbRetry.avgIvPct,
                    wbRetry.minLevel,
                    wbRetry.maxLevel,
                    wbRetry.combinations,
                    wbRetry.possibleHundo,
                    wbRetry.guaranteedHundo,
                    wbRetry.narrowedByRing,
                    "Detectado PC de potenciado por clima (Nv. 31–35 · IV mín. 4/4/4)"
                );
            }
        }
        return allLevels;
    }

    /**
     * Raid / Research fixed-level IV estimation (v3.1.0):
     * Fixed level (15 = Research, 20 = Raid default, 25 = Weather-boosted Raid)
     * with fixed 10/10/10 IV floor (10..15).
     */
    public static EstimateResult estimateFixedLevel(
        int dexId,
        String formId,
        int targetCp,
        int fixedLevel,
        int ivFloor
    ) {
        CombatStats st = getByDexAndForm(dexId, formId);
        if (st == null) {
            return EstimateResult.invalid("Especie no encontrada en la tabla de stats base");
        }
        return estimateFixedLevelStats(st, targetCp, fixedLevel, ivFloor);
    }

    public static EstimateResult estimateFixedLevelStats(
        CombatStats st,
        int targetCp,
        int fixedLevel,
        int ivFloor
    ) {
        if (st == null) {
            return EstimateResult.invalid("Especie no encontrada");
        }
        if (targetCp < 10) {
            return EstimateResult.invalid("Introduce un PC válido (>= 10)");
        }
        int clampedLv = Math.max(1, Math.min(35, fixedLevel));
        int clampedFloor = Math.max(0, Math.min(15, ivFloor));
        EstimateResult raw = solveForCp(st, targetCp, clampedLv, clampedLv, clampedFloor, null, 1.0);
        if (!raw.valid) {
            int cp100 = computeCp(st, 15, 15, 15, CPM[clampedLv]);
            int cpMin = computeCp(st, clampedFloor, clampedFloor, clampedFloor, CPM[clampedLv]);
            return EstimateResult.invalid(
                "PC " + targetCp + " fuera de rango para Nv. " + clampedLv
                    + " (" + cpMin + "–" + cp100 + " PC)"
            );
        }
        String modeLabel = clampedLv == 15
            ? "Misión Nv. 15"
            : (clampedLv == 25 ? "Incursión clima Nv. 25" : "Incursión Nv. 20");
        String note = raw.guaranteedHundo
            ? "¡100% IV GARANTIZADO! (" + modeLabel + " · candidato a Master Ball)"
            : (modeLabel + " · suelo " + clampedFloor + "/" + clampedFloor + "/" + clampedFloor
                + " · " + raw.combinations + " comb.");
        return new EstimateResult(
            true,
            raw.minIvPct,
            raw.maxIvPct,
            raw.avgIvPct,
            clampedLv,
            clampedLv,
            raw.combinations,
            raw.possibleHundo,
            raw.guaranteedHundo,
            false,
            note
        );
    }

    public static int getHundoCpForLevel(int dexId, String formId, int level) {
        CombatStats st = getByDexAndForm(dexId, formId);
        if (st == null) return 0;
        int clampedLv = Math.max(1, Math.min(35, level));
        return computeCp(st, 15, 15, 15, CPM[clampedLv]);
    }

    private static EstimateResult solveForCp(
        CombatStats st,
        int targetCp,
        int minAllowedLv,
        int maxAllowedLv,
        int ivFloor,
        Double ringCatchProb,
        double ballMult
    ) {
        int minSum = Integer.MAX_VALUE;
        int maxSum = Integer.MIN_VALUE;
        long totalSum = 0;
        int count = 0;
        int minLvFound = Integer.MAX_VALUE;
        int maxLvFound = Integer.MIN_VALUE;
        boolean hasHundo = false;

        // Precompute sqrt tables once (32 ops instead of ~40,000 Math.sqrt calls -> <0.2ms total)
        double[] sqrtDef = new double[16];
        double[] sqrtSta = new double[16];
        for (int iv = ivFloor; iv <= 15; iv++) {
            sqrtDef[iv] = Math.sqrt(st.baseDef + iv);
            sqrtSta[iv] = Math.sqrt(st.baseSta + iv);
        }
        double minDefSta = sqrtDef[ivFloor] * sqrtSta[ivFloor];
        double maxDefSta = sqrtDef[15] * sqrtSta[15];

        // Tolerance on ring color probability accounts for lighting, anti-aliasing, and Silver/Gold/Platinum type medals
        final double ringTolerance = 0.14;

        for (int lv = minAllowedLv; lv <= maxAllowedLv; lv++) {
            double cpm = CPM[lv];
            double cpmSq10 = (cpm * cpm) / 10.0;
            int cpLow = Math.max(10, (int) Math.floor((st.baseAtk + ivFloor) * minDefSta * cpmSq10));
            int cpHigh = Math.max(10, (int) Math.floor((st.baseAtk + 15) * maxDefSta * cpmSq10));
            if (targetCp < cpLow || targetCp > cpHigh) continue;

            if (ringCatchProb != null) {
                // Check across medal multiplier range [1.0 (no medal) .. 1.4 (platinum)]
                double pLowMedal = ringCatchProbForLevel(st.bcr, lv, ballMult, 1.0);
                double pHighMedal = ringCatchProbForLevel(st.bcr, lv, ballMult, 1.4);
                double lo = Math.min(pLowMedal, pHighMedal) - ringTolerance;
                double hi = Math.max(pLowMedal, pHighMedal) + ringTolerance;
                if (ringCatchProb < lo || ringCatchProb > hi) {
                    continue;
                }
            }

            boolean matchedThisLevel = false;
            for (int a = ivFloor; a <= 15; a++) {
                double atkTerm = (st.baseAtk + a) * cpmSq10;
                // Early skip if even max def/sta can't reach targetCp, or min def/sta exceeds targetCp
                if (Math.max(10, (int) Math.floor(atkTerm * maxDefSta)) < targetCp) continue;
                if (Math.max(10, (int) Math.floor(atkTerm * minDefSta)) > targetCp) break;

                for (int d = ivFloor; d <= 15; d++) {
                    double adTerm = atkTerm * sqrtDef[d];
                    if (Math.max(10, (int) Math.floor(adTerm * sqrtSta[15])) < targetCp) continue;
                    if (Math.max(10, (int) Math.floor(adTerm * sqrtSta[ivFloor])) > targetCp) break;

                    for (int s = ivFloor; s <= 15; s++) {
                        int cp = Math.max(10, (int) Math.floor(adTerm * sqrtSta[s]));
                        if (cp == targetCp) {
                            matchedThisLevel = true;
                            int sum = a + d + s;
                            if (sum < minSum) minSum = sum;
                            if (sum > maxSum) maxSum = sum;
                            totalSum += sum;
                            count++;
                            if (sum == 45) hasHundo = true;
                        } else if (cp > targetCp) {
                            break;
                        }
                    }
                }
            }
            if (matchedThisLevel) {
                if (lv < minLvFound) minLvFound = lv;
                if (lv > maxLvFound) maxLvFound = lv;
            }
        }

        if (count == 0) {
            return EstimateResult.invalid("Ninguna combinación de IV coincide con ese PC para " + st.name);
        }

        int minPct = (int) Math.round((minSum / 45.0) * 100.0);
        int maxPct = (int) Math.round((maxSum / 45.0) * 100.0);
        int avgPct = (int) Math.round((((double) totalSum / count) / 45.0) * 100.0);
        boolean guaranteedHundo = (minSum == 45 && maxSum == 45);

        String note = ringCatchProb != null
            ? ("Acotado por color del círculo · Nv. " + minLvFound + (minLvFound == maxLvFound ? "" : "–" + maxLvFound))
            : ("Sin color del círculo · todos los niveles posibles (Nv. " + minLvFound + (minLvFound == maxLvFound ? "" : "–" + maxLvFound) + ")");

        return new EstimateResult(
            true,
            minPct,
            maxPct,
            avgPct,
            minLvFound,
            maxLvFound,
            count,
            hasHundo,
            guaranteedHundo,
            ringCatchProb != null,
            note
        );
    }
}
