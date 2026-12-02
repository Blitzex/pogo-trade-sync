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
        public final String name;
        public final String normalized;
        public final double heightM;
        public final double weightKg;
        public final double xxlMultiplier;

        public SpeciesSize(int dexId, String name, double heightM, double weightKg, double xxlMultiplier) {
            this.dexId = dexId;
            this.name = name;
            this.normalized = normalize(name);
            this.heightM = heightM;
            this.weightKg = weightKg;
            this.xxlMultiplier = xxlMultiplier > 0 ? xxlMultiplier : 1.75;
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
    private static final List<SpeciesSize> BY_NAME_LEN_DESC = new ArrayList<>();
    private static final Map<Integer, SpeciesSize> BY_DEX = new HashMap<>();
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
                SpeciesSize sp = new SpeciesSize(dexId, name, h, w, mult);
                ALL_SPECIES.add(sp);
                BY_DEX.put(dexId, sp);
                BY_NORM.put(sp.normalized, sp);
            }
            // Load optional regional/alternate form sizes (e.g. Exeggutor Alola, Pumpkaboo sizes)
            try (BufferedReader fbr = new BufferedReader(
                new InputStreamReader(context.getAssets().open("pokemon_form_variants.tsv"), StandardCharsets.UTF_8)
            )) {
                String fline = fbr.readLine(); // skip header
                while ((fline = fbr.readLine()) != null) {
                    String[] p = fline.split("\t");
                    if (p.length < 9) continue;
                    int dexId = Integer.parseInt(p[0].trim());
                    String formId = p[1].trim().toLowerCase(Locale.ROOT);
                    String label = p[2].trim();
                    double h = Double.parseDouble(p[6].trim());
                    double w = Double.parseDouble(p[7].trim());
                    double mult = Double.parseDouble(p[8].trim());
                    SpeciesSize formSp = new SpeciesSize(dexId, label, h, w, mult);
                    BY_DEX_FORM.put(dexId + ":" + formId, formSp);
                    BY_NORM.put(formSp.normalized, formSp);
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
     * Matches a Pokémon species inside a single OCR line from Pokémon GO's header/name area.
     * Supports exact names, nicknames starting with species name ("Kyurem¹⁰⁰✓✓"),
     * and truncated nicknames ("Garchom¹⁰⁰✓✓" -> Garchomp when prefix >= 5 chars).
     */
    public static SpeciesSize matchOcrNameLine(String rawLine) {
        if (rawLine == null) return null;
        String cleaned = rawLine.trim();
        if (cleaned.length() < 3) return null;

        // Strip superscripts, ticks, stars, IV suffixes from the end of a Pokémon GO nickname
        String strippedLetters = cleaned.replaceAll("[^\\p{L}\\s\\-.'’♂♀]", " ").trim();
        String normFull = normalize(strippedLetters);
        if (normFull.length() < 3) return null;

        // 1. Exact match
        SpeciesSize exact = BY_NORM.get(normFull);
        if (exact != null) return exact;

        // 2. Line contains a full species name (longest first, minimum 4 chars to avoid noise like "Mew" in random words)
        for (SpeciesSize sp : BY_NAME_LEN_DESC) {
            if (sp.normalized.length() >= 4 && normFull.equals(sp.normalized)) {
                return sp;
            }
        }
        // Check token-by-token inside the line
        String[] tokens = strippedLetters.split("\\s+");
        for (String tok : tokens) {
            String nt = normalize(tok);
            if (nt.length() >= 3 && BY_NORM.containsKey(nt)) {
                return BY_NORM.get(nt);
            }
        }
        // 3. Truncated nickname prefix match (e.g. "Garchom¹⁰⁰✓✓" -> "garchom" starts "Garchomp")
        if (normFull.length() >= 5) {
            for (SpeciesSize sp : ALL_SPECIES) {
                if (sp.normalized.startsWith(normFull) && sp.normalized.length() - normFull.length() <= 4) {
                    return sp;
                }
            }
            // Or line starts with full species name ("PikachuXXL")
            for (SpeciesSize sp : BY_NAME_LEN_DESC) {
                if (sp.normalized.length() >= 4 && normFull.startsWith(sp.normalized)) {
                    return sp;
                }
            }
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
        double wPts = baseW > 0 ? (150.0 * (w / baseW)) / (mult + 0.5) : 0.0;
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
        SpeciesSize baseline = buddyMode ? getByDex(321) : species;
        if (baseline == null || heightM <= 0.0 || weightKg <= 0.0) {
            return new ScoreResult(0, 0, 0, 0, 0, 0, 0, "—", species, baseline);
        }

        double[] exact = computeRaw(baseline, heightM, weightKg, atk, def, sta, isXxl);
        double[] minR = computeRaw(
            baseline,
            Math.max(0.0, heightM - 0.005),
            Math.max(0.0, weightKg - 0.05),
            atk,
            def,
            sta,
            isXxl
        );
        double[] maxR = computeRaw(
            baseline,
            heightM + 0.005,
            weightKg + 0.05,
            atk,
            def,
            sta,
            isXxl
        );

        String sizeCat = species != null ? estimateSizeCategory(heightM, species.heightM) : "—";
        return new ScoreResult(
            (int) Math.round(minR[0]),
            (int) Math.round(exact[0]),
            (int) Math.round(maxR[0]),
            (int) Math.round(exact[1]),
            (int) Math.round(exact[2]),
            (int) Math.round(exact[3]),
            (int) Math.round(exact[4]),
            sizeCat,
            species,
            baseline
        );
    }
}
