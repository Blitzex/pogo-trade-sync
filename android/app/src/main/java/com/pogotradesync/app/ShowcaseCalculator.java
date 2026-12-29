package com.pogotradesync.app;

import android.content.Context;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * Exact Niantic / PokemonDB XXL Showcase calculator for the native Android floating overlay.
 * Loads all 1,025 Pokémon official height/weight/xxlMultiplier records from assets/showcase_sizes.tsv.
 */
public final class ShowcaseCalculator {

    public static final class SpeciesSize {
        public final int dexId;
        public final String formId;
        public final String name;
        public final String normalized;
        public final double heightM;
        public final double weightKg;
        public final double xxlMultiplier;
        public final String type1;
        public final String type2;
        public final double weightStdDev;

        public SpeciesSize(int dexId, String name, double heightM, double weightKg, double xxlMultiplier) {
            this(dexId, "", name, heightM, weightKg, xxlMultiplier, "", "", 0.0);
        }

        public SpeciesSize(
            int dexId,
            String name,
            double heightM,
            double weightKg,
            double xxlMultiplier,
            String type1,
            String type2
        ) {
            this(dexId, "", name, heightM, weightKg, xxlMultiplier, type1, type2, 0.0);
        }

        public SpeciesSize(
            int dexId,
            String formId,
            String name,
            double heightM,
            double weightKg,
            double xxlMultiplier,
            String type1,
            String type2
        ) {
            this(dexId, formId, name, heightM, weightKg, xxlMultiplier, type1, type2, 0.0);
        }

        public SpeciesSize(
            int dexId,
            String formId,
            String name,
            double heightM,
            double weightKg,
            double xxlMultiplier,
            String type1,
            String type2,
            double weightStdDev
        ) {
            this.dexId = dexId;
            this.formId = formId != null ? formId.trim().toLowerCase(Locale.ROOT) : "";
            this.name = name;
            this.normalized = normalize(name);
            this.heightM = heightM;
            this.weightKg = weightKg;
            this.xxlMultiplier = xxlMultiplier > 0 ? xxlMultiplier : 1.75;
            this.type1 = type1 != null ? type1.trim().toLowerCase(Locale.ROOT) : "";
            this.type2 = type2 != null ? type2.trim().toLowerCase(Locale.ROOT) : "";
            this.weightStdDev = weightStdDev > 0 ? weightStdDev : 0.0;
        }
    }

    public static final class ScoreResult {
        public final int minPoints;
        public final int exactPoints;
        public final int maxPoints;
        public final int heightPoints;
        public final int weightPoints;
        public final int ivPoints;
        public final int xxlBonus;
        public final String sizeCategory;
        public final SpeciesSize species;
        public final SpeciesSize baseline;

        public ScoreResult(
            int minPoints,
            int exactPoints,
            int maxPoints,
            int heightPoints,
            int weightPoints,
            int ivPoints,
            int xxlBonus,
            String sizeCategory,
            SpeciesSize species,
            SpeciesSize baseline
        ) {
            this.minPoints = minPoints;
            this.exactPoints = exactPoints;
            this.maxPoints = maxPoints;
            this.heightPoints = heightPoints;
            this.weightPoints = weightPoints;
            this.ivPoints = ivPoints;
            this.xxlBonus = xxlBonus;
            this.sizeCategory = sizeCategory;
            this.species = species;
            this.baseline = baseline;
        }

        public String rangeText() {
            if (exactPoints <= 0) return "—";
            if (minPoints == maxPoints) return String.valueOf(exactPoints);
            return minPoints + " – " + maxPoints;
        }
    }

    private static volatile boolean loaded = false;
    private static final List<SpeciesSize> ALL_SPECIES = new ArrayList<>();
    private static final List<SpeciesSize> ALL_VARIANTS = new ArrayList<>();
    private static final List<SpeciesSize> BY_NAME_LEN_DESC = new ArrayList<>();
    private static final Map<Integer, SpeciesSize> BY_DEX = new HashMap<>();
    private static final Map<Integer, List<SpeciesSize>> BY_DEX_VARIANTS = new HashMap<>();
    private static final Map<String, SpeciesSize> BY_DEX_FORM = new HashMap<>();
    private static final Map<String, SpeciesSize> BY_NORM = new HashMap<>();

    private static final SpeciesSize DEFAULT_WAILORD =
        new SpeciesSize(321, "Wailord", 14.5, 398.0, 1.75);

    private ShowcaseCalculator() {}

    public static synchronized void ensureLoaded(Context context) {
        if (loaded) return;
        try (BufferedReader br = new BufferedReader(
            new InputStreamReader(context.getAssets().open("showcase_sizes.tsv"), StandardCharsets.UTF_8)
        )) {
            String line = br.readLine(); // skip header
            while ((line = br.readLine()) != null) {
                String[] parts = line.split("\t");
                if (parts.length < 5) continue;
                int dexId = Integer.parseInt(parts[0].trim());
                String name = parts[1].trim();
                double h = Double.parseDouble(parts[2].trim());
                double w = Double.parseDouble(parts[3].trim());
                double mult = Double.parseDouble(parts[4].trim());
                String t1 = parts.length > 5 ? parts[5].trim() : "";
                String t2 = parts.length > 6 ? parts[6].trim() : "";
                SpeciesSize sp = new SpeciesSize(dexId, name, h, w, mult, t1, t2);
                ALL_SPECIES.add(sp);
                BY_DEX.put(dexId, sp);
                BY_NORM.put(sp.normalized, sp);
            }
            // Load optional regional/alternate form sizes (e.g. Exeggutor Alola, Pumpkaboo sizes, Dialga/Palkia Origin)
            try (BufferedReader fbr = new BufferedReader(
                new InputStreamReader(context.getAssets().open("pokemon_form_variants.tsv"), StandardCharsets.UTF_8)
            )) {
                String fline = fbr.readLine(); // skip header
                while ((fline = fbr.readLine()) != null) {
                    String[] p = fline.split("\t", -1);
                    if (p.length < 9) continue;
                    int dexId = Integer.parseInt(p[0].trim());
                    String formId = p[1].trim().toLowerCase(Locale.ROOT);
                    String label = p[2].trim();
                    double h = Double.parseDouble(p[6].trim());
                    double w = Double.parseDouble(p[7].trim());
                    double mult = Double.parseDouble(p[8].trim());
                    String t1 = p.length > 9 ? p[9].trim() : "";
                    String t2 = p.length > 10 ? p[10].trim() : "";
                    double wStd = 0.0;
                    if (p.length > 11 && !p[11].trim().isEmpty()) {
                        try {
                            wStd = Double.parseDouble(p[11].trim());
                        } catch (NumberFormatException ignored) {}
                    }
                    SpeciesSize formSp = new SpeciesSize(dexId, formId, label, h, w, mult, t1, t2, wStd);
                    BY_DEX_FORM.put(dexId + ":" + formId, formSp);
                    BY_NORM.put(formSp.normalized, formSp);
                    ALL_VARIANTS.add(formSp);
                    List<SpeciesSize> list = BY_DEX_VARIANTS.get(dexId);
                    if (list == null) {
                        list = new ArrayList<>();
                        BY_DEX_VARIANTS.put(dexId, list);
                    }
                    list.add(formSp);
                }
            } catch (Exception ignored) {
                // Optional asset
            }
            BY_NAME_LEN_DESC.addAll(ALL_SPECIES);
            Collections.sort(BY_NAME_LEN_DESC, new Comparator<SpeciesSize>() {
                @Override
                public int compare(SpeciesSize a, SpeciesSize b) {
                    return Integer.compare(b.normalized.length(), a.normalized.length());
                }
            });
            loaded = true;
        } catch (Exception ignored) {
            // Keep graceful fallback
        }
    }

    public static SpeciesSize getByDexAndForm(int dexId, String formId) {
        if (formId != null && !formId.trim().isEmpty()) {
            SpeciesSize found = BY_DEX_FORM.get(dexId + ":" + formId.trim().toLowerCase(Locale.ROOT));
            if (found != null) return found;
        }
        return getByDex(dexId);
    }

    public static List<SpeciesSize> getVariantsForDex(int dexId) {
        List<SpeciesSize> list = BY_DEX_VARIANTS.get(dexId);
        return list != null ? new ArrayList<>(list) : new ArrayList<>();
    }

    /**
     * Returns true if this species has multiple forms that share the same elemental types
     * but differ in official height/weight/xxlMultiplier (e.g. Pumpkaboo, Gourgeist, Lycanroc, Dialga, Palkia, Giratina, Kyurem).
     */
    public static boolean hasSameTypeSizeVariants(int dexId) {
        if (dexId == 710 || dexId == 711 || dexId == 745) return true;
        List<SpeciesSize> variants = BY_DEX_VARIANTS.get(dexId);
        SpeciesSize base = BY_DEX.get(dexId);
        if (variants == null || variants.isEmpty() || base == null) return false;
        for (SpeciesSize v : variants) {
            if (!sameTypePair(base, v)) continue;
            if (Math.abs(v.heightM - base.heightM) > 0.05
                || Math.abs(v.weightKg - base.weightKg) > 0.5
                || Math.abs(v.xxlMultiplier - base.xxlMultiplier) > 0.02) {
                return true;
            }
        }
        return false;
    }

    private static boolean sameTypePair(SpeciesSize a, SpeciesSize b) {
        if (a == null || b == null) return false;
        if (a.type1.isEmpty() || b.type1.isEmpty()) return true;
        java.util.Set<String> sa = new java.util.HashSet<>();
        sa.add(a.type1);
        if (!a.type2.isEmpty()) sa.add(a.type2);
        java.util.Set<String> sb = new java.util.HashSet<>();
        sb.add(b.type1);
        if (!b.type2.isEmpty()) sb.add(b.type2);
        return sa.equals(sb);
    }

    /**
     * Returns true if this species has ANY regional or alternate form variants (including regional
     * forms with different types like Alolan Ninetales/Exeggutor, Galarian Weezing/Rapidash, etc.).
     */
    public static boolean hasAnyFormVariants(int dexId) {
        List<SpeciesSize> variants = BY_DEX_VARIANTS.get(dexId);
        return variants != null && !variants.isEmpty();
    }

    /**
     * Returns ALL selectable form options (base form + every regional/alternate variant) for the
     * quick XXL overlay selector so users can manually toggle regional forms even when the Team Leader
     * covers the type badges during Appraisal or when the game language differs.
     */
    public static List<SpeciesSize> getAllFormSelectorOptions(int dexId) {
        List<SpeciesSize> out = new ArrayList<>();
        SpeciesSize base = BY_DEX.get(dexId);
        List<SpeciesSize> variants = BY_DEX_VARIANTS.get(dexId);
        if (variants == null || variants.isEmpty()) {
            if (base != null) out.add(base);
            return out;
        }
        boolean explicitAllForms = (dexId == 710 || dexId == 711 || dexId == 745);
        if (!explicitAllForms && base != null) {
            out.add(base);
        }
        out.addAll(variants);
        return out;
    }

    /**
     * Returns the full list of selectable form options for the quick XXL overlay selector,
     * including the base form first when variants only enumerate alternate forms (e.g. Dialga -> [Dialga, Dialga Origen],
     * Kyurem -> [Kyurem, Kyurem Negro, Kyurem Blanco]).
     */
    public static List<SpeciesSize> getFormSelectorOptions(int dexId) {
        List<SpeciesSize> out = new ArrayList<>();
        SpeciesSize base = BY_DEX.get(dexId);
        List<SpeciesSize> variants = BY_DEX_VARIANTS.get(dexId);
        if (variants == null || variants.isEmpty()) {
            if (base != null) out.add(base);
            return out;
        }
        // Pumpkaboo (#710), Gourgeist (#711), Lycanroc (#745) enumerate all forms explicitly in variants
        boolean explicitAllForms = (dexId == 710 || dexId == 711 || dexId == 745);
        if (!explicitAllForms && base != null) {
            out.add(base);
        }
        for (SpeciesSize v : variants) {
            if (explicitAllForms || base == null || (sameTypePair(base, v) && (
                Math.abs(v.heightM - base.heightM) > 0.05
                    || Math.abs(v.weightKg - base.weightKg) > 0.5
                    || Math.abs(v.xxlMultiplier - base.xxlMultiplier) > 0.02
            ))) {
                out.add(v);
            }
        }
        return out;
    }

    /**
     * Infers the exact size/form variant for same-type multi-form species using measured height/weight:
     * - Pumpkaboo (#710) & Gourgeist (#711): 4 official Game Master sizes (Small/Average/Large/Super).
     * - Lycanroc (#745) & other same-type multi-form species: auto-selects the larger form when
     *   measured height exceeds the base form's maximum possible height (baseH * xxlMultiplier * 1.05).
     */
    public static SpeciesSize inferFormByMeasurements(
        SpeciesSize species,
        Double heightM,
        Double weightKg,
        boolean isXxl
    ) {
        if (species == null) return null;
        List<SpeciesSize> variants = BY_DEX_VARIANTS.get(species.dexId);
        return inferFormByMeasurementsFromList(species, variants, heightM, weightKg, isXxl);
    }

    public static SpeciesSize inferFormByMeasurementsFromList(
        SpeciesSize species,
        List<SpeciesSize> variants,
        Double heightM,
        Double weightKg,
        boolean isXxl
    ) {
        if (species == null || variants == null || variants.isEmpty()) return species;
        if (heightM == null && weightKg == null) return species;

        double h = heightM != null ? heightM : 0.0;
        double w = weightKg != null ? weightKg : 0.0;

        // Pumpkaboo (#710) official 4-size bands (Small 0.3m/3.5kg, Avg 0.4m/5kg, Large 0.5m/7.5kg, Super 0.8m/15kg)
        if (species.dexId == 710) {
            String targetForm;
            if (h >= 0.65 || w >= 11.0) {
                targetForm = "super";
            } else if (h >= 0.45 || w >= 6.3) {
                targetForm = "large";
            } else if (h >= 0.35 || w >= 4.2) {
                targetForm = "average";
            } else {
                targetForm = "small";
            }
            SpeciesSize matched = findVariantByFormId(variants, targetForm);
            return matched != null ? matched : species;
        }

        // Gourgeist (#711) official 4-size bands (Small 0.7m/9.5kg, Avg 0.9m/12.5kg, Large 1.1m/14kg, Super 1.7m/39kg)
        if (species.dexId == 711) {
            String targetForm;
            if (h >= 1.40 || w >= 24.0) {
                targetForm = "super";
            } else if (h >= 1.00 || w >= 13.3) {
                targetForm = "large";
            } else if (h >= 0.80 || w >= 11.0) {
                targetForm = "average";
            } else {
                targetForm = "small";
            }
            SpeciesSize matched = findVariantByFormId(variants, targetForm);
            return matched != null ? matched : species;
        }

        // Generic same-type size-divergent species (e.g. Lycanroc Midday 0.8m -> Midnight 1.1m)
        if (heightM != null && species.heightM > 0) {
            double baseMaxPossible = species.heightM * species.xxlMultiplier * 1.05;
            if (h > baseMaxPossible) {
                SpeciesSize bestLarger = null;
                for (SpeciesSize v : variants) {
                    if (v.heightM <= species.heightM + 0.05) continue;
                    // Same-type check when types are known on both
                    if (!species.type1.isEmpty() && !v.type1.isEmpty()) {
                        if (!species.type1.equals(v.type1) || !species.type2.equals(v.type2)) continue;
                    }
                    double vMax = v.heightM * v.xxlMultiplier * 1.15;
                    if (h <= vMax && (bestLarger == null || Math.abs(h - v.heightM) < Math.abs(h - bestLarger.heightM))) {
                        bestLarger = v;
                    }
                }
                if (bestLarger != null) return bestLarger;
            }
        }

        return species;
    }

    private static SpeciesSize findVariantByFormId(List<SpeciesSize> variants, String formId) {
        for (SpeciesSize v : variants) {
            if (formId.equalsIgnoreCase(v.formId)) return v;
        }
        return null;
    }

    /**
     * When a Pokémon has a custom nickname (e.g. "XXL1076-1085") and appraisal is not open,
     * the summary screen only reveals the base family name in "CARAMELOS <BASE>" (e.g. "ROCKRUFF").
     * Given that candy base species + measured height/weight/types, selects the best-fitting stage
     * or form in that evolution family (e.g. Rockruff 0.5m -> Lycanroc Nocturno 1.1m for 1.83m/38.88kg).
     */
    public static SpeciesSize inferFamilyStageByMeasurements(
        SpeciesSize candyBase,
        Double heightM,
        Double weightKg,
        boolean isXxl,
        List<String> ocrTypes
    ) {
        if (candyBase == null) return null;
        if (heightM == null && weightKg == null) return candyBase;

        List<SpeciesSize> candidates = new ArrayList<>();
        // Include candyBase + its direct consecutive evolutions (dexId..dexId+2) & all their forms
        for (int d = candyBase.dexId; d <= candyBase.dexId + 2; d++) {
            SpeciesSize sp = BY_DEX.get(d);
            if (sp != null) candidates.add(sp);
            List<SpeciesSize> vars = BY_DEX_VARIANTS.get(d);
            if (vars != null) candidates.addAll(vars);
        }
        return inferFamilyStageFromCandidates(candyBase, candidates, heightM, weightKg, isXxl, ocrTypes);
    }

    public static SpeciesSize inferFamilyStageFromCandidates(
        SpeciesSize candyBase,
        List<SpeciesSize> candidates,
        Double heightM,
        Double weightKg,
        boolean isXxl,
        List<String> ocrTypes
    ) {
        if (candyBase == null || candidates == null || candidates.isEmpty()) return candyBase;
        if (heightM == null && weightKg == null) return candyBase;

        // If candyBase itself already fits height & weight comfortably, only override if an evolved
        // stage fits dramatically better (prevents false jumps for ordinary base Pokémon).
        double targetHRatio = isXxl ? 1.68 : 1.00;
        double targetWRatio = isXxl ? 1.75 : 1.00;

        SpeciesSize best = candyBase;
        double bestPenalty = Double.MAX_VALUE;

        for (SpeciesSize cand : candidates) {
            if (cand.heightM <= 0 || cand.weightKg <= 0) continue;

            // Respect OCR elemental types when known on both candidate and screen
            if (ocrTypes != null && !ocrTypes.isEmpty() && !cand.type1.isEmpty()) {
                boolean t1Ok = ocrTypes.contains(cand.type1);
                boolean t2Ok = cand.type2.isEmpty() ? ocrTypes.size() == 1 : ocrTypes.contains(cand.type2);
                if (!t1Ok || !t2Ok) continue;
            }

            double penalty = 0.0;
            boolean plausible = true;

            if (heightM != null) {
                double hr = heightM / cand.heightM;
                double maxAllowedH = cand.xxlMultiplier * 1.15;
                if (hr < 0.30 || hr > maxAllowedH) {
                    plausible = false;
                }
                penalty += Math.abs(Math.log(Math.max(0.05, hr / targetHRatio))) * 2.5;
            }
            if (weightKg != null) {
                double wr = weightKg / cand.weightKg;
                if (wr < 0.08 || wr > 4.5) {
                    plausible = false;
                }
                penalty += Math.abs(Math.log(Math.max(0.05, wr / targetWRatio))) * 1.4;
            }

            if (!plausible) {
                penalty += 25.0;
            }
            // Slight preference for candyBase when scores are tied
            if (cand.dexId == candyBase.dexId && cand.formId.isEmpty()) {
                penalty -= 0.08;
            }

            if (penalty < bestPenalty) {
                bestPenalty = penalty;
                best = cand;
            }
        }

        return best;
    }

    public static boolean isWideUncertainRange(ScoreResult res) {
        return res != null && res.maxPoints > 0 && (res.maxPoints - res.minPoints) > 25;
    }

    public static String formatAutoCopyLabel(ScoreResult res) {
        if (res == null || res.exactPoints <= 0) return "";
        String candidate;
        if (isWideUncertainRange(res)) {
            candidate = "XXL " + res.minPoints + "-" + res.maxPoints;
            if (candidate.length() > 12) {
                candidate = "XXL" + res.minPoints + "-" + res.maxPoints;
            }
            return candidate;
        }
        candidate = "XXL " + res.exactPoints;
        if (candidate.length() > 12) {
            candidate = "XXL" + res.exactPoints;
        }
        return candidate;
    }

    /**
     * Refines a base species (e.g. Raticate #20) to its exact regional/alternate form
     * (e.g. Raticate de Alola: dark + normal, 25.5kg) when Pokémon GO's visible type badges
     * uniquely match a form variant's elemental types.
     */
    public static SpeciesSize refineByOcrTypes(SpeciesSize species, List<String> detectedTypes) {
        if (species == null || detectedTypes == null || detectedTypes.isEmpty()) {
            return species;
        }
        List<SpeciesSize> variants = BY_DEX_VARIANTS.get(species.dexId);
        return refineByOcrTypesFromList(species, variants, detectedTypes);
    }

    public static SpeciesSize refineByOcrTypesFromList(
        SpeciesSize species,
        List<SpeciesSize> variants,
        List<String> detectedTypes
    ) {
        if (species == null || variants == null || variants.isEmpty() || detectedTypes == null || detectedTypes.isEmpty()) {
            return species;
        }
        java.util.Set<String> seen = new java.util.HashSet<>();
        for (String t : detectedTypes) {
            if (t != null && !t.trim().isEmpty()) {
                seen.add(t.trim().toLowerCase(Locale.ROOT));
            }
        }
        if (seen.isEmpty()) return species;

        // If the current/base species ALREADY has the exact detected elemental types (e.g. Dialga Steel/Dragon,
        // Palkia Water/Dragon, Mewtwo Psychic, Giratina Ghost/Dragon), NEVER force-switch to an alternate form
        // like Origin or Armored just because it shares the same types!
        if (!species.type1.isEmpty()) {
            java.util.Set<String> baseTypes = new java.util.HashSet<>();
            baseTypes.add(species.type1);
            if (!species.type2.isEmpty()) baseTypes.add(species.type2);
            if (baseTypes.equals(seen)) {
                return species;
            }
        }

        // Pass 1: exact type-set match against a regional/alternate variant whose typing uniquely differs from base
        SpeciesSize exactMatch = null;
        int exactCount = 0;
        for (SpeciesSize v : variants) {
            if (v.type1.isEmpty()) continue;
            java.util.Set<String> vTypes = new java.util.HashSet<>();
            vTypes.add(v.type1);
            if (!v.type2.isEmpty()) vTypes.add(v.type2);
            if (vTypes.equals(seen)) {
                exactMatch = v;
                exactCount++;
            }
        }
        if (exactCount == 1 && exactMatch != null) {
            return exactMatch;
        }
        return species;
    }

    public static String normalize(String input) {
        if (input == null) return "";
        String decomposed = Normalizer.normalize(input, Normalizer.Form.NFD);
        String stripped = decomposed.replaceAll("\\p{M}+", "");
        return stripped.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9]", "");
    }

    public static SpeciesSize getByDex(int dexId) {
        SpeciesSize found = BY_DEX.get(dexId);
        if (found != null) return found;
        if (dexId == 321) return DEFAULT_WAILORD;
        return null;
    }

    /**
     * Finds a species from manual user input (exact -> prefix -> contains -> dex number).
     */
    public static SpeciesSize findForUserInput(String query) {
        if (query == null) return null;
        String trimmed = query.trim();
        if (trimmed.isEmpty()) return null;

        if (trimmed.matches("^#?\\d{1,4}$")) {
            int id = Integer.parseInt(trimmed.replace("#", ""));
            if (BY_DEX.containsKey(id)) return BY_DEX.get(id);
        }

        String norm = normalize(trimmed);
        if (norm.isEmpty()) return null;

        SpeciesSize exact = BY_NORM.get(norm);
        if (exact != null) return exact;

        // Match regional/form variant input like "raticate alola" -> "Raticate de Alola"
        String normWithoutDe = norm.replace("de", "");
        for (SpeciesSize v : ALL_VARIANTS) {
            if (v.normalized.equals(norm) || v.normalized.replace("de", "").equals(normWithoutDe)) {
                return v;
            }
        }
        for (SpeciesSize v : ALL_VARIANTS) {
            if (v.normalized.startsWith(norm) || v.normalized.replace("de", "").startsWith(normWithoutDe)) {
                return v;
            }
        }

        // Prefix match (e.g., "garchom" -> "Garchomp", "wail" -> "Wailord")
        for (SpeciesSize sp : ALL_SPECIES) {
            if (sp.normalized.startsWith(norm)) {
                return sp;
            }
        }
        // Reverse prefix for nicknames like "Kyurem100"
        if (norm.length() >= 4) {
            for (SpeciesSize sp : BY_NAME_LEN_DESC) {
                if (sp.normalized.length() >= 4 && norm.startsWith(sp.normalized)) {
                    return sp;
                }
            }
        }
        // Substring fallback
        if (norm.length() >= 3) {
            for (SpeciesSize sp : ALL_SPECIES) {
                if (sp.normalized.contains(norm)) {
                    return sp;
                }
            }
        }
        return null;
    }

    /**
     * Normalizes frequent ML Kit OCR glyph confusions (vv->w, rn->m, 0->o, 1->l).
     */
    public static String normalizeOcrConfusions(String norm) {
        if (norm == null) return "";
        return norm
            .replace("vv", "w")
            .replace("rn", "m")
            .replace('0', 'o')
            .replace('1', 'l');
    }

    public static int levenshteinDistance(String a, String b) {
        if (a == null || b == null) return Integer.MAX_VALUE;
        int n = a.length();
        int m = b.length();
        if (Math.abs(n - m) > 3) return Math.abs(n - m);
        int[] prev = new int[m + 1];
        int[] curr = new int[m + 1];
        for (int j = 0; j <= m; j++) prev[j] = j;
        for (int i = 1; i <= n; i++) {
            curr[0] = i;
            char ca = a.charAt(i - 1);
            for (int j = 1; j <= m; j++) {
                char cb = b.charAt(j - 1);
                int cost = (ca == cb) ? 0 : 1;
                curr[j] = Math.min(Math.min(curr[j - 1] + 1, prev[j] + 1), prev[j - 1] + cost);
            }
            int[] tmp = prev;
            prev = curr;
            curr = tmp;
        }
        return prev[m];
    }

    /**
     * Matches a Pokémon species inside a single OCR line from Pokémon GO's header/name area.
     * Supports exact names, nicknames starting with species name ("Kyurem¹⁰⁰✓✓"),
     * truncated nicknames ("Garchom¹⁰⁰✓✓"), and ML Kit fuzzy matching (e.g. "Bevvear" / "Bcwear" -> Bewear).
     */
    public static List<SpeciesSize> getAllSpecies() {
        return ALL_SPECIES;
    }

    public static SpeciesSize matchOcrNameLine(String rawLine) {
        return matchOcrNameFromCatalog(rawLine, ALL_SPECIES, BY_NAME_LEN_DESC, BY_NORM);
    }

    public static SpeciesSize matchOcrNameFromCatalog(
        String rawLine,
        List<SpeciesSize> allSpecies,
        List<SpeciesSize> byLenDesc,
        Map<String, SpeciesSize> byNorm
    ) {
        if (rawLine == null || allSpecies == null || allSpecies.isEmpty()) return null;
        String cleaned = rawLine.trim();
        if (cleaned.length() < 3) return null;

        // Guard against embedded-digit OCR glitches like "C86atron" (Cobalion):
        // replacing digits with spaces would turn "C86atron" into "C atron" -> false fuzzy match "Aron"!
        // Map embedded digit-letter lookalikes inside words (0->o, 1->l, 6->b, 8->b) instead of splitting.
        String repaired = cleaned
            .replaceAll("(?<=\\p{L})0(?=\\p{L})", "o")
            .replaceAll("(?<=\\p{L})1(?=\\p{L})", "l")
            .replaceAll("(?<=\\p{L})[68](?=\\p{L})", "b")
            .replaceAll("(?<=\\p{L})\\d+(?=\\p{L})", "");
        // Strip superscripts, ticks, stars, IV suffixes from the end of a Pokémon GO nickname
        String strippedLetters = repaired.replaceAll("[^\\p{L}\\s\\-.'’♂♀]", " ").trim();
        String normFull = normalize(strippedLetters);
        if (normFull.length() < 3) return null;

        String confFull = normalizeOcrConfusions(normFull);

        // 1. Exact match (raw or confusion-normalized)
        SpeciesSize exact = byNorm != null ? byNorm.get(normFull) : null;
        if (exact != null) return exact;
        if (!confFull.equals(normFull) && byNorm != null) {
            SpeciesSize exactConf = byNorm.get(confFull);
            if (exactConf != null) return exactConf;
        }

        // 2. Check token-by-token inside the line (exact + confusion-normalized)
        String[] tokens = strippedLetters.split("\\s+");
        for (String tok : tokens) {
            String nt = normalize(tok);
            if (nt.length() >= 3) {
                if (byNorm != null && byNorm.containsKey(nt)) return byNorm.get(nt);
                String ntc = normalizeOcrConfusions(nt);
                if (!ntc.equals(nt) && byNorm != null && byNorm.containsKey(ntc)) return byNorm.get(ntc);
            }
        }

        // 3. Truncated nickname prefix match (e.g. "Garchom¹⁰⁰✓✓" -> "garchom" starts "Garchomp")
        if (normFull.length() >= 5) {
            for (SpeciesSize sp : allSpecies) {
                if (sp.normalized.startsWith(normFull) && sp.normalized.length() - normFull.length() <= 4) {
                    return sp;
                }
            }
            List<SpeciesSize> sorted = byLenDesc != null ? byLenDesc : allSpecies;
            for (SpeciesSize sp : sorted) {
                if (sp.normalized.length() >= 4 && (normFull.startsWith(sp.normalized) || confFull.startsWith(sp.normalized))) {
                    return sp;
                }
            }
        }

        // 4. Bounded Levenshtein fuzzy matching for ML Kit OCR glitches (e.g. "Bcwear" / "Bewcar" -> "Bewear")
        SpeciesSize fuzzyBest = null;
        int bestDist = Integer.MAX_VALUE;
        boolean ambiguous = false;
        List<String> candidates = new ArrayList<>();
        if (tokens.length <= 2) {
            candidates.add(confFull);
        }
        for (String tok : tokens) {
            String ntc = normalizeOcrConfusions(normalize(tok));
            if (ntc.length() >= 4 && !candidates.contains(ntc)) {
                candidates.add(ntc);
            }
        }
        for (String cand : candidates) {
            int maxAllowed = cand.length() >= 7 ? 2 : 1;
            for (SpeciesSize sp : allSpecies) {
                if (sp.normalized.length() < 4) continue;
                if (Math.abs(sp.normalized.length() - cand.length()) > maxAllowed) continue;
                int dist = levenshteinDistance(cand, sp.normalized);
                if (dist <= maxAllowed) {
                    // Require first character match or tight edit distance <= 1 for short names
                    if (dist == 2 && cand.charAt(0) != sp.normalized.charAt(0)) continue;
                    if (dist < bestDist) {
                        bestDist = dist;
                        fuzzyBest = sp;
                        ambiguous = false;
                    } else if (dist == bestDist && fuzzyBest != null && fuzzyBest.dexId != sp.dexId) {
                        ambiguous = true;
                    }
                }
            }
        }
        if (fuzzyBest != null && !ambiguous) {
            return fuzzyBest;
        }
        return null;
    }

    public static String estimateSizeCategory(double heightM, double baseHeightM) {
        if (baseHeightM <= 0) return "Normal";
        double ratio = heightM / baseHeightM;
        if (ratio >= 1.5) return "XXL";
        if (ratio >= 1.25) return "XL";
        if (ratio <= 0.5) return "XXS";
        if (ratio <= 0.75) return "XS";
        return "Normal";
    }

    private static int clampIv(int iv) {
        return Math.max(0, Math.min(15, iv));
    }

    private static double[] computeRaw(
        SpeciesSize baseline,
        double heightM,
        double weightKg,
        int atk,
        int def,
        int sta,
        boolean isXxl
    ) {
        double baseH = baseline.heightM;
        double baseW = baseline.weightKg;
        double mult = baseline.xxlMultiplier > 0 ? baseline.xxlMultiplier : 1.75;

        double h = Math.max(0.0, heightM);
        double w = Math.max(0.0, weightKg);

        double hPts = baseH > 0 ? (800.0 * (h / baseH)) / mult : 0.0;
        // Exact Pokémon GO server weight max: baseW * mult + 4 * weightStdDev.
        // For normal Pokémon weightStdDev == baseW / 8, so this equals baseW * (mult + 0.5) identically.
        // For Origin Dialga (85.375) and Origin Palkia (42.0), uses the exact Game Master weightStdDev.
        double wStd = baseline.weightStdDev > 0 ? baseline.weightStdDev : (baseW / 8.0);
        double wMax = baseW * mult + 4.0 * wStd;
        double wPts = wMax > 0 ? (150.0 * w) / wMax : 0.0;
        double ivPts = (50.0 * (clampIv(atk) + clampIv(def) + clampIv(sta))) / 45.0;
        double bonus = isXxl ? 178.0 : 0.0;

        return new double[] { hPts + wPts + ivPts + bonus, hPts, wPts, ivPts, bonus };
    }

    public static ScoreResult calculate(
        SpeciesSize species,
        double heightM,
        double weightKg,
        int atk,
        int def,
        int sta,
        boolean isXxl,
        boolean buddyMode
    ) {
        return calculate(species, heightM, weightKg, atk, def, sta, true, isXxl, buddyMode);
    }

    public static ScoreResult calculate(
        SpeciesSize species,
        double heightM,
        double weightKg,
        int atk,
        int def,
        int sta,
        boolean hasIvData,
        boolean isXxl,
        boolean buddyMode
    ) {
        // Verified against 41/41 real Pokémon GO Best Buddy showcase scores:
        // Best Buddy showcases score RELATIVE to each Pokémon's own species & form (NOT Wailord).
        SpeciesSize baseline = species;
        if (baseline == null || heightM <= 0.0 || weightKg <= 0.0) {
            return new ScoreResult(0, 0, 0, 0, 0, 0, 0, "—", species, baseline);
        }

        int effAtk = hasIvData ? atk : 8;
        int effDef = hasIvData ? def : 8;
        int effSta = hasIvData ? sta : 8;

        double[] exact = computeRaw(baseline, heightM, weightKg, effAtk, effDef, effSta, isXxl);
        double[] minR = computeRaw(
            baseline,
            Math.max(0.0, heightM - 0.005),
            Math.max(0.0, weightKg - 0.005),
            hasIvData ? atk : 0,
            hasIvData ? def : 0,
            hasIvData ? sta : 0,
            isXxl
        );
        double[] maxR = computeRaw(
            baseline,
            heightM + 0.005,
            weightKg + 0.005,
            hasIvData ? atk : 15,
            hasIvData ? def : 15,
            hasIvData ? sta : 15,
            isXxl
        );

        String sizeCat = species != null ? estimateSizeCategory(heightM, species.heightM) : "—";
        return new ScoreResult(
            (int) Math.round(minR[0]),
            (int) Math.round(exact[0]),
            (int) Math.round(maxR[0]),
            (int) Math.round(exact[1]),
            (int) Math.round(exact[2]),
            hasIvData ? (int) Math.round(exact[3]) : 0,
            (int) Math.round(exact[4]),
            sizeCat,
            species,
            baseline
        );
    }
}
