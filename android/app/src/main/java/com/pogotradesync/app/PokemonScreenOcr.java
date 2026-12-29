package com.pogotradesync.app;

import android.graphics.Bitmap;
import android.graphics.Rect;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.Text;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * On-device ML Kit OCR parser for Pokémon GO Pokémon summary & appraisal screens.
 * Reads Species Name (including from the bottom appraisal speech bubble "Este Litwick fue atrapado..."),
 * Weight (kg), Height (m), explicit XXL badge detection (never guessed when absent),
 * and detects leader occlusion / truncated numbers (e.g. Candela covering "0," in "0,49m" -> "49m").
 */
public final class PokemonScreenOcr {

    public static final class OcrResult {
        public final ShowcaseCalculator.SpeciesSize species;
        public final Integer cp;
        public final Double heightM;
        public final Double weightKg;
        public final boolean xxlBadgeDetected;
        public final boolean otherSizeBadgeDetected;
        public final boolean heightOccluded;
        public final String occludedHeightRaw;
        public final boolean weightOccluded;
        public final String occludedWeightRaw;
        public final List<String> detectedTypes;
        public final String rawNicknameLine;
        public final boolean weatherBoostDetected;
        public final String rawOcrExcerpt;
        public final boolean appraisalScreenDetected;
        public final boolean storageGridDetected;
        public final boolean catchScreenDetected;

        public OcrResult(
            ShowcaseCalculator.SpeciesSize species,
            Integer cp,
            Double heightM,
            Double weightKg,
            boolean xxlBadgeDetected,
            boolean otherSizeBadgeDetected,
            boolean heightOccluded,
            String occludedHeightRaw,
            boolean weightOccluded,
            String occludedWeightRaw
        ) {
            this(
                species,
                cp,
                heightM,
                weightKg,
                xxlBadgeDetected,
                otherSizeBadgeDetected,
                heightOccluded,
                occludedHeightRaw,
                weightOccluded,
                occludedWeightRaw,
                new ArrayList<>(),
                null,
                false,
                ""
            );
        }

        public OcrResult(
            ShowcaseCalculator.SpeciesSize species,
            Integer cp,
            Double heightM,
            Double weightKg,
            boolean xxlBadgeDetected,
            boolean otherSizeBadgeDetected,
            boolean heightOccluded,
            String occludedHeightRaw,
            boolean weightOccluded,
            String occludedWeightRaw,
            List<String> detectedTypes
        ) {
            this(
                species,
                cp,
                heightM,
                weightKg,
                xxlBadgeDetected,
                otherSizeBadgeDetected,
                heightOccluded,
                occludedHeightRaw,
                weightOccluded,
                occludedWeightRaw,
                detectedTypes,
                null,
                false,
                ""
            );
        }

        public OcrResult(
            ShowcaseCalculator.SpeciesSize species,
            Integer cp,
            Double heightM,
            Double weightKg,
            boolean xxlBadgeDetected,
            boolean otherSizeBadgeDetected,
            boolean heightOccluded,
            String occludedHeightRaw,
            boolean weightOccluded,
            String occludedWeightRaw,
            List<String> detectedTypes,
            String rawNicknameLine,
            boolean weatherBoostDetected,
            String rawOcrExcerpt
        ) {
            this(
                species,
                cp,
                heightM,
                weightKg,
                xxlBadgeDetected,
                otherSizeBadgeDetected,
                heightOccluded,
                occludedHeightRaw,
                weightOccluded,
                occludedWeightRaw,
                detectedTypes,
                rawNicknameLine,
                weatherBoostDetected,
                rawOcrExcerpt,
                false,
                false
            );
        }

        public OcrResult(
            ShowcaseCalculator.SpeciesSize species,
            Integer cp,
            Double heightM,
            Double weightKg,
            boolean xxlBadgeDetected,
            boolean otherSizeBadgeDetected,
            boolean heightOccluded,
            String occludedHeightRaw,
            boolean weightOccluded,
            String occludedWeightRaw,
            List<String> detectedTypes,
            String rawNicknameLine,
            boolean weatherBoostDetected,
            String rawOcrExcerpt,
            boolean appraisalScreenDetected,
            boolean storageGridDetected
        ) {
            this(
                species,
                cp,
                heightM,
                weightKg,
                xxlBadgeDetected,
                otherSizeBadgeDetected,
                heightOccluded,
                occludedHeightRaw,
                weightOccluded,
                occludedWeightRaw,
                detectedTypes,
                rawNicknameLine,
                weatherBoostDetected,
                rawOcrExcerpt,
                appraisalScreenDetected,
                storageGridDetected,
                false
            );
        }

        public OcrResult(
            ShowcaseCalculator.SpeciesSize species,
            Integer cp,
            Double heightM,
            Double weightKg,
            boolean xxlBadgeDetected,
            boolean otherSizeBadgeDetected,
            boolean heightOccluded,
            String occludedHeightRaw,
            boolean weightOccluded,
            String occludedWeightRaw,
            List<String> detectedTypes,
            String rawNicknameLine,
            boolean weatherBoostDetected,
            String rawOcrExcerpt,
            boolean appraisalScreenDetected,
            boolean storageGridDetected,
            boolean catchScreenDetected
        ) {
            this.species = species;
            this.cp = cp;
            this.heightM = heightM;
            this.weightKg = weightKg;
            this.xxlBadgeDetected = xxlBadgeDetected;
            this.otherSizeBadgeDetected = otherSizeBadgeDetected;
            this.heightOccluded = heightOccluded;
            this.occludedHeightRaw = occludedHeightRaw;
            this.weightOccluded = weightOccluded;
            this.occludedWeightRaw = occludedWeightRaw;
            this.detectedTypes = detectedTypes != null ? detectedTypes : new ArrayList<>();
            this.rawNicknameLine = rawNicknameLine;
            this.weatherBoostDetected = weatherBoostDetected;
            this.rawOcrExcerpt = rawOcrExcerpt != null ? rawOcrExcerpt : "";
            this.appraisalScreenDetected = appraisalScreenDetected;
            this.storageGridDetected = storageGridDetected;
            this.catchScreenDetected = catchScreenDetected;
        }

        public static OcrResult empty() {
            return new OcrResult(null, null, null, null, false, false, false, null, false, null);
        }

        public boolean hasSizeData() {
            return heightM != null || weightKg != null;
        }
    }

    public interface Callback {
        void onComplete(OcrResult result);
    }

    private static final Pattern CP_PATTERN =
        Pattern.compile("(?:^|[^\\p{L}0-9])[tTlI]?(?:P[CÇČ]|CP)\\s*([0-9OoIl|Ss]{2,4})\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern WEIGHT_PATTERN =
        Pattern.compile("([0-9OoIl|]{1,4}(?:[.,][0-9OoIl|]{1,3})?)\\s*(?:kg|kq|k9)\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern LEADING_DOT_WEIGHT =
        Pattern.compile("(?<![0-9OoIl|])([.,][0-9OoIl|]{1,3})\\s*(?:kg|kq|k9)\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern HEIGHT_PATTERN =
        Pattern.compile("(?<![a-zA-Z])([0-9OoIl|]{1,3}(?:[.,][0-9OoIl|]{1,3})?)\\s*m\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern LEADING_DOT_HEIGHT =
        Pattern.compile("(?<![\\d])([.,][0-9OoIl|]{1,3})\\s*m\\b", Pattern.CASE_INSENSITIVE);

    /**
     * Normalizes common ML Kit OCR character confusions inside numeric tokens:
     * O/o -> 0, I/l/| -> 1, S/s -> 5 (applied only to matched CP/height/weight tokens).
     */
    public static String normalizeOcrDigits(String raw) {
        if (raw == null) return "";
        StringBuilder sb = new StringBuilder(raw.length());
        for (int i = 0; i < raw.length(); i++) {
            char c = raw.charAt(i);
            switch (c) {
                case 'O':
                case 'o':
                    sb.append('0');
                    break;
                case 'I':
                case 'l':
                case '|':
                    sb.append('1');
                    break;
                case 'S':
                case 's':
                    sb.append('5');
                    break;
                default:
                    sb.append(c);
                    break;
            }
        }
        return sb.toString();
    }

    // Spanish & English appraisal speech bubble patterns:
    // "Este Bewear fue capturado el...", "Tu Bewear es...", "Este Litwick fue atrapado el...", "This Litwick was caught..."
    private static final Pattern SPEECH_SPECIES_ES =
        Pattern.compile("\\b(?:este|esta|tu|el|la|un|una|ese|esa)\\s+([\\p{L}0-9\\-.'’♂♀]+(?:\\s+[\\p{L}0-9\\-.'’]+)?)", Pattern.CASE_INSENSITIVE);
    // Handles ML Kit dropping spaces in Spanish leader bubbles, e.g. "EsteLycansosifue atrapado el..."
    private static final Pattern SPEECH_MERGED_ES =
        Pattern.compile("\\b(?:este|esta|tu)([\\p{L}]{4,22}?)(?:fue|es|ha|era)\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern SPEECH_SPECIES_EN =
        Pattern.compile("\\b(?:this|your)\\s+([\\p{L}0-9\\-.'’♂♀]+(?:\\s+[\\p{L}0-9\\-.'’]+)?)", Pattern.CASE_INSENSITIVE);
    private static final Pattern SPEECH_SPECIES_JA =
        Pattern.compile("この([ァ-ヶーヴ・♂♀A-Za-z0-9]{2,16}?)(?:を|は|の)");
    private static final Pattern CANDY_JA_PATTERN =
        Pattern.compile("([ァ-ヶーヴ・♂♀A-Za-z0-9]{2,16})のアメ");
    private static final Pattern LOCATION_DATE_LINE =
        Pattern.compile("^\\d{4}[/.-]\\d{1,2}[/.-]\\d{1,2}$|^\\d{1,2}[/.-]\\d{1,2}[/.-]\\d{2,4}$");
    private static final Pattern LEADER_GREETING_PATTERN =
        Pattern.compile("(?:¡?hola,|vamos a echar un vistazo|let['’]s take a look|check out your)", Pattern.CASE_INSENSITIVE);
    private static final Pattern APPRAISAL_HINT_PATTERN =
        Pattern.compile("(?:\\b(?:capturado|atrapado|eclosion|intercambi|caught|hatched|traded|alrededor|encuentro)\\b|捕まえた|タマゴ|交換|今まで見たことない)", Pattern.CASE_INSENSITIVE);

    private static boolean containsJapanese(String s) {
        if (s == null) return false;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if ((c >= 0x3040 && c <= 0x30FF) || (c >= 0x4E00 && c <= 0x9FFF)) {
                return true;
            }
        }
        return false;
    }

    private static TextRecognizer recognizer;

    private PokemonScreenOcr() {}

    private static synchronized TextRecognizer getRecognizer() {
        if (recognizer == null) {
            recognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
        }
        return recognizer;
    }

    public static synchronized void closeRecognizer() {
        if (recognizer != null) {
            try {
                recognizer.close();
            } catch (Exception ignored) {}
            recognizer = null;
        }
    }

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        if (bmp == null || bmp.isRecycled()) {
            callback.onComplete(OcrResult.empty());
            return;
        }

        final int bmpWidth = bmp.getWidth();
        final int bmpHeight = bmp.getHeight();
        try {
            InputImage image = InputImage.fromBitmap(bmp, 0);
            getRecognizer()
                .process(image)
                .addOnSuccessListener(visionText -> {
                    OcrResult parsed = parseVisionText(visionText, bmpWidth, bmpHeight);
                    callback.onComplete(parsed);
                })
                .addOnFailureListener(e -> callback.onComplete(OcrResult.empty()));
        } catch (Exception e) {
            callback.onComplete(OcrResult.empty());
        }
    }

    /**
     * Extracts canonical English type IDs ("dark", "normal", "ice", "fairy", etc.)
     * from Pokémon GO's visible type label line in ES, EN, or JA
     * (e.g. "SINIESTRO / NORMAL", "HIELO / HADA", "こおり / フェアリー", "FUEGO").
     */
    public static List<String> extractTypesFromLine(String line) {
        List<String> out = new ArrayList<>();
        if (line == null || line.trim().isEmpty()) return out;
        String[] parts = line.split("[/／|,、•·\\s]+");
        for (String rawPart : parts) {
            String trimmedPart = rawPart.trim();
            if (trimmedPart.isEmpty()) continue;
            String mapped = mapJapaneseTypeToken(trimmedPart);
            if (mapped == null) {
                String tok = ShowcaseCalculator.normalize(trimmedPart);
                if (!tok.isEmpty()) {
                    mapped = mapTypeToken(tok);
                }
            }
            if (mapped != null && !out.contains(mapped)) {
                out.add(mapped);
            }
        }
        return out;
    }

    private static String mapJapaneseTypeToken(String raw) {
        switch (raw) {
            case "ノーマル": return "normal";
            case "ほのお": return "fire";
            case "みず": return "water";
            case "でんき": return "electric";
            case "くさ": return "grass";
            case "こおり": return "ice";
            case "かくとう": return "fighting";
            case "どく": return "poison";
            case "じめん": return "ground";
            case "ひこう": return "flying";
            case "エスパー": return "psychic";
            case "むし": return "bug";
            case "いわ": return "rock";
            case "ゴースト": return "ghost";
            case "ドラゴン": return "dragon";
            case "あく": return "dark";
            case "はがね": return "steel";
            case "フェアリー": return "fairy";
            default: return null;
        }
    }

    private static String mapTypeToken(String norm) {
        switch (norm) {
            case "normal": return "normal";
            case "fuego": case "fire": return "fire";
            case "agua": case "water": return "water";
            case "electrico": case "electr": case "electri": case "electric": return "electric";
            case "planta": case "plant": case "grass": return "grass";
            case "hielo": case "ice": return "ice";
            case "lucha": case "luch": case "fighting": return "fighting";
            case "veneno": case "venen": case "poison": return "poison";
            case "tierra": case "tierr": case "ground": return "ground";
            case "volador": case "volad": case "flying": return "flying";
            case "psiquico": case "psiquic": case "psychic": return "psychic";
            case "bicho": case "bug": return "bug";
            case "roca": case "rock": return "rock";
            case "fantasma": case "fantas": case "ghost": return "ghost";
            case "dragon": return "dragon";
            case "siniestro": case "siniest": case "dark": return "dark";
            case "acero": case "steel": return "steel";
            case "hada": case "fairy": return "fairy";
            default: return null;
        }
    }

    private static OcrResult parseVisionText(Text visionText, int screenWidth, int screenHeight) {
        Integer foundCp = null;
        Double foundWeight = null;
        String foundWeightRaw = null;
        boolean weightHasDecimal = false;
        boolean weightOccluded = false;
        String occludedWeightRaw = null;

        Double foundHeight = null;
        String foundHeightRaw = null;
        boolean heightHasDecimal = false;
        boolean heightOccluded = false;
        String occludedHeightRaw = null;

        boolean foundXxlBadge = false;
        boolean foundOtherSizeBadge = false;

        ShowcaseCalculator.SpeciesSize speechSpecies = null;
        ShowcaseCalculator.SpeciesSize bestNameSpecies = null;
        ShowcaseCalculator.SpeciesSize fallbackSpecies = null;
        ShowcaseCalculator.SpeciesSize candyBaseSpecies = null;
        int candyLabelWindow = 0;
        boolean sawEvolveButton = false;
        boolean sawSummaryCardUi = false;
        boolean sawHpBarLine = false;
        boolean sawArToggle = false;
        boolean sawAppraisalLabel = false;
        boolean sawStorageHeader = false;
        int cpLineCount = 0;
        List<String> detectedTypes = new ArrayList<>();
        String rawNicknameLine = null;
        boolean weatherBoostDetected = false;
        StringBuilder ocrExcerpt = new StringBuilder();

        List<Text.Line> allLines = new ArrayList<>();
        for (Text.TextBlock block : visionText.getTextBlocks()) {
            allLines.addAll(block.getLines());
        }
        // Sort lines top-to-bottom so the real Pokémon nickname (above HP bar) is always read before
        // tag pills ("Cienes", "Lvl 50", "Cero") and "CARAMELOS <SPECIES>" stays in reading order.
        java.util.Collections.sort(allLines, (a, b) -> {
            Rect ra = a.getBoundingBox();
            Rect rb = b.getBoundingBox();
            int topA = ra != null ? ra.top : Integer.MAX_VALUE;
            int topB = rb != null ? rb.top : Integer.MAX_VALUE;
            if (topA != topB) return Integer.compare(topA, topB);
            int leftA = ra != null ? ra.left : Integer.MAX_VALUE;
            int leftB = rb != null ? rb.left : Integer.MAX_VALUE;
            return Integer.compare(leftA, leftB);
        });

        for (Text.Line line : allLines) {
            String text = line.getText();
            if (text == null || text.trim().isEmpty()) continue;
            String trimmed = text.trim();
            String upper = trimmed.toUpperCase(Locale.ROOT);
            Rect box = line.getBoundingBox();
            float yFrac = (box != null && screenHeight > 0)
                ? ((float) box.centerY() / (float) screenHeight)
                : 0.5f;
            float xFrac = (box != null && screenWidth > 0)
                ? ((float) box.centerX() / (float) screenWidth)
                : 0.5f;

            // Track Pokémon storage grid screens ("ETIQUETAS" / "MOSTRAR CADENA EVOLUTIVA" / >=3 CP badges)
            if (upper.contains("MOSTRAR CADENA EVOLUTIVA") || upper.contains("SHOW EVOLUTIONARY LINE")
                || (yFrac < 0.22f && (upper.equals("ETIQUETAS") || upper.equals("TAGS")))) {
                sawStorageHeader = true;
            }
            if (parseCpFromLine(trimmed) != null) {
                cpLineCount++;
            }

            // Detect leader IV card labels (ES, EN, JA — even if bars failed to scan or are mid-animation)
            if (yFrac >= 0.44f && yFrac <= 0.94f && xFrac <= 0.56f
                && (upper.equals("ATAQUE") || upper.equals("DEFENSA") || upper.equals("DEFERRSA")
                    || upper.equals("ATTACK") || upper.equals("DEFENSE")
                    || trimmed.equals("こうげき") || trimmed.equals("ぼうぎょ"))) {
                sawAppraisalLabel = true;
            }

            // Detect CP / PC near the top half (both summary screen & encounter screen, tolerating "tpC877" / "PČ1205")
            if (foundCp == null && yFrac > 0.03f && yFrac < 0.36f) {
                Integer parsedCp = parseCpFromLine(trimmed);
                if (parsedCp != null) {
                    foundCp = parsedCp;
                }
            }

            // Detect Pokémon GO's XXL / XL / XS / XXS pill badges in the stats section
            // Dual-UI safe: yFrac 0.30..0.82 covers BOTH classic UI and new UI (location banner up + 1-3 tag rows).
            // Never matches digits (prevents nicknames like "XXL 1072" or "XXL2.07m" from false-matching).
            if (yFrac >= 0.30f && yFrac <= 0.82f) {
                boolean inStatColumn = (box == null) || (xFrac < 0.42f || xFrac > 0.58f);
                boolean hasDigits = upper.matches(".*\\d.*");
                if (inStatColumn && !hasDigits) {
                    if (upper.equals("XXL") || upper.matches(".*\\bXXL\\b.*")) {
                        foundXxlBadge = true;
                    } else if (upper.matches(".*\\b(?:XXS|XS|XL)\\b.*")) {
                        foundOtherSizeBadge = true;
                    }
                }
            }

            // Detect Pokémon GO type labels in the center column of the stats band (e.g. "SINIESTRO / NORMAL", "こおり / フェアリー")
            // Dual-UI safe: yFrac 0.42..0.78 covers both classic UI and new UI with multiple tag rows.
            if (yFrac >= 0.42f && yFrac <= 0.78f && xFrac >= 0.22f && xFrac <= 0.78f) {
                List<String> lineTypes = extractTypesFromLine(trimmed);
                if (!lineTypes.isEmpty()) {
                    // Only accept pure type lines (avoid matching attack names or random sentences)
                    String[] words = trimmed.split("[/／|,、•·\\s]+");
                    if (words.length <= 3 && lineTypes.size() >= Math.max(1, words.length - 1)) {
                        for (String t : lineTypes) {
                            if (!detectedTypes.contains(t) && detectedTypes.size() < 2) {
                                detectedTypes.add(t);
                            }
                        }
                    }
                }
            }

            if (ocrExcerpt.length() < 320) {
                if (ocrExcerpt.length() > 0) ocrExcerpt.append(" | ");
                ocrExcerpt.append(trimmed);
            }

            // Detect Weather Boost text/badge near encounter CP or summary attacks
            if (upper.contains("BONUS POR TIEMPO") || upper.contains("WEATHER BOOST")
                || upper.contains("POTENCIADO POR EL CLIMA") || trimmed.contains("天候ブースト")) {
                weatherBoostDetected = true;
            }

            // Detect wild catch screen AR toggle ("RA" / "AR") near top of screen
            if (yFrac < 0.24f && (upper.equals("RA") || upper.equals("AR") || upper.equals("AR+"))) {
                sawArToggle = true;
            }

            // Detect summary HP bar line (e.g. "88/88 PS", "147/147 HP")
            if (yFrac >= 0.34f && yFrac <= 0.62f && trimmed.matches(".*\\d+\\s*/\\s*\\d+.*")) {
                sawHpBarLine = true;
            }

            // Track summary-only controls (never visible simultaneously with a real leader appraisal overlay)
            if (upper.contains("POLVO") || upper.contains("ESTELAR") || upper.contains("STARDUST")
                || upper.contains("MÁS PODER") || upper.contains("MAS PODER") || upper.contains("POWER UP")
                || upper.contains("GIMNASIO") || upper.contains("COMBATES DE")
                || trimmed.contains("ほしのすな") || trimmed.equals("強化")) {
                sawSummaryCardUi = true;
            }

            // Track whether the EVOLUCIONAR / EVOLVE / 進化 button is visible (dual-UI safe: yFrac 0.56..0.97)
            if (yFrac >= 0.56f && yFrac <= 0.97f
                && (upper.contains("EVOLUCION") || upper.equals("EVOLVE") || upper.startsWith("EVOLVE ")
                    || trimmed.equals("進化"))) {
                sawEvolveButton = true;
                sawSummaryCardUi = true;
            }

            // Detect Weight (kg) in the stats band (dual-UI & swapped-column safe: yFrac 0.34..0.82).
            // Skip custom nickname lines glued to size badges (e.g. "XXL2.07m") in the title row.
            boolean looksLikeNickSize = yFrac < 0.46f && upper.matches("^(?:XXL|XXS|XL|XS)\\s*\\d.*");
            if (foundWeight == null && !weightOccluded && !looksLikeNickSize && yFrac > 0.34f && yFrac < 0.82f) {
                Matcher ldw = LEADING_DOT_WEIGHT.matcher(trimmed);
                if (ldw.find()) {
                    String numToken = "0" + normalizeOcrDigits(ldw.group(1));
                    Double val = parseDecimal(numToken);
                    if (val != null && val >= 0.01 && val < 1.0) {
                        foundWeight = val;
                        foundWeightRaw = ldw.group(0).trim();
                        weightHasDecimal = true;
                    }
                } else {
                    Matcher wm = WEIGHT_PATTERN.matcher(trimmed);
                    if (wm.find()) {
                        String numToken = normalizeOcrDigits(wm.group(1));
                        Double val = parseDecimal(numToken);
                        boolean hasDec = numToken != null && (numToken.contains(".") || numToken.contains(","));
                        if (val != null && val >= 0.01 && val < 9999.0) {
                            foundWeight = val;
                            foundWeightRaw = wm.group(0).trim();
                            weightHasDecimal = hasDec;
                        }
                    }
                }
            }

            // Detect Height (m) in the stats band (dual-UI & swapped-column safe: yFrac 0.34..0.82).
            if (foundHeight == null && !heightOccluded && !looksLikeNickSize && yFrac > 0.34f && yFrac < 0.82f) {
                Matcher dm = LEADING_DOT_HEIGHT.matcher(trimmed);
                Matcher hm = HEIGHT_PATTERN.matcher(trimmed);
                if (dm.find() && !hm.find()) {
                    // Clipped leading digit e.g. ",49m"
                    heightOccluded = true;
                    occludedHeightRaw = dm.group(0).trim();
                } else {
                    hm.reset();
                    if (hm.find()) {
                        String numToken = normalizeOcrDigits(hm.group(1));
                        String rawMatch = hm.group(0).trim();
                        boolean hasDec = numToken != null && (numToken.contains(".") || numToken.contains(","));
                        Double val = parseDecimal(numToken);
                        if (val != null && val > 0.02 && val < 100.0) {
                            foundHeight = val;
                            foundHeightRaw = rawMatch;
                            heightHasDecimal = hasDec;
                        }
                    }
                }
            }

            // Ignore catch/trade location date lines (e.g. "2025/11/16", "2019/04/04") in the new UI location banner
            if (LOCATION_DATE_LINE.matcher(trimmed).matches()) {
                continue;
            }

            // Track "CARAMELOS <SPECIES>" / "<SPECIES> CANDY" / "<SPECIES>のアメ" as a LAST-RESORT family hint.
            // Dual-UI safe: yFrac 0.54..0.90 covers BOTH classic UI (0.58..0.74) AND new UI where the catch
            // location banner moved above Stardust/Candy (pushing Candy down to 0.74..0.88).
            // Keeps candyLabelWindow alive across up to 2 lines so garbled stardust lines ("Atads ARES")
            // between "CARAMELOS" and "COBALION" never break family detection.
            if (yFrac >= 0.54f && yFrac <= 0.90f) {
                Matcher jaCandy = CANDY_JA_PATTERN.matcher(trimmed);
                if (jaCandy.find()) {
                    candyLabelWindow = 2;
                    if (candyBaseSpecies == null) {
                        candyBaseSpecies = ShowcaseCalculator.matchOcrNameLine(jaCandy.group(1));
                    }
                    continue;
                }
                if (upper.contains("CARAMELO") || upper.contains("CANDY")) {
                    candyLabelWindow = 3;
                    String stripped = upper
                        .replace("CARAMELOS", "")
                        .replace("CARAMELO", "")
                        .replace("CANDY", "")
                        .replace("++", "")
                        .replace("XL", "")
                        .trim();
                    if (stripped.length() >= 3 && candyBaseSpecies == null) {
                        candyBaseSpecies = ShowcaseCalculator.matchOcrNameLine(stripped);
                    }
                    continue;
                }
                if (candyLabelWindow > 0 && candyBaseSpecies == null) {
                    candyLabelWindow--;
                    String stripped = upper.replace("++", "").replace("XL", "").trim();
                    if (stripped.length() >= 3 && !stripped.contains(" ")) {
                        ShowcaseCalculator.SpeciesSize cm = ShowcaseCalculator.matchOcrNameLine(stripped);
                        if (cm != null) {
                            candyBaseSpecies = cm;
                            candyLabelWindow = 0;
                            continue;
                        }
                    }
                }
                // Explicitly skip Candy XL labels like "VANILLITE ++" or "COBALION XL" so they NEVER
                // fall through into appraisal speech-bubble matching!
                if (trimmed.contains("++") || upper.endsWith(" XL")) {
                    continue;
                }
            }

            // Bottom appraisal speech bubble ("Este Bewear fue capturado...", "This Litwick was caught...", "このキュウコンを捕まえた...")
            // Supports both short 1-line bubbles (~0.88), tall 5-7+ line bubbles (~0.70+), and Japanese lines without spaces.
            // Never treat Candy XL ("VANILLITE ++") or summary-card buttons as an appraisal speech bubble!
            boolean isSummaryUiLine = upper.contains("MÁS PODER") || upper.contains("POLVO")
                || upper.contains("ESTELAR") || upper.contains("CARAMELO")
                || upper.contains("GIMNASIO") || upper.contains("NUEVO ATAQUE")
                || upper.contains("POWER UP") || upper.contains("STARDUST")
                || trimmed.contains("++") || upper.endsWith(" XL")
                || trimmed.contains("ほしのすな") || trimmed.contains("のアメ")
                || trimmed.contains("ジム&レイド") || trimmed.contains("トレーナーバトル");
            boolean hasSpeechCue = APPRAISAL_HINT_PATTERN.matcher(trimmed).find()
                || SPEECH_SPECIES_ES.matcher(trimmed).find()
                || SPEECH_MERGED_ES.matcher(trimmed).find()
                || SPEECH_SPECIES_EN.matcher(trimmed).find()
                || SPEECH_SPECIES_JA.matcher(trimmed).find();
            if (speechSpecies == null && !isSummaryUiLine && hasSpeechCue
                && ((yFrac >= 0.70f && ((trimmed.contains(" ") && trimmed.length() >= 12)
                        || (containsJapanese(trimmed) && trimmed.length() >= 8)))
                    || (yFrac >= 0.55f && APPRAISAL_HINT_PATTERN.matcher(trimmed).find()))) {
                if (APPRAISAL_HINT_PATTERN.matcher(trimmed).find()) {
                    sawAppraisalLabel = true;
                }
                speechSpecies = matchFromSpeechBubble(trimmed);
                if (speechSpecies != null) {
                    sawAppraisalLabel = true;
                    continue;
                }
            }

            // Ignore obvious UI labels & leader greetings (ES, EN, JA)
            if (LEADER_GREETING_PATTERN.matcher(trimmed).find()
                || upper.contains("PESO") || upper.contains("ALTURA") || upper.contains("WEIGHT")
                || upper.contains("HEIGHT") || upper.contains("POLVO")
                || upper.contains("ESTELAR") || upper.contains("STARDUST")
                || upper.contains("MEGAENERG") || upper.contains("MEGA ENERG")
                || upper.contains("DAR MÁS") || upper.contains("MÁS PODER")
                || upper.contains("POWER UP") || upper.contains("EVOLUCION")
                || upper.contains("CARAMELO") || upper.contains("CANDY")
                || upper.contains("ATAQUE") || upper.contains("DEFENSA")
                || upper.contains("ATTACK") || upper.contains("DEFENSE")
                || upper.contains("GIMNASIO") || upper.contains("INCURSION")
                || upper.contains("COMBATE") || upper.contains("ENTRENADOR")
                || upper.contains("INTERCAMBIO") || upper.contains("TARJETA")
                || upper.contains("GRANDE") || upper.contains("PEQUEÑ")
                || upper.contains("CON SUERTE") || upper.contains("LUCKY POK")
                || upper.contains("HA APARE") || upper.contains("POKÉMON OSCURO")
                || upper.startsWith("PC") || upper.startsWith("CP")
                || upper.equals("PS") || upper.equals("HP")
                || upper.equals("XXL") || upper.equals("XXS")
                || trimmed.equals("重さ") || trimmed.equals("高さ")
                || trimmed.equals("最長") || trimmed.equals("最重")
                || trimmed.equals("強化") || trimmed.equals("進化")
                || trimmed.equals("こうげき") || trimmed.equals("ぼうぎょ")
                || trimmed.contains("ほしのすな") || trimmed.contains("ジム&レイド")
                || trimmed.contains("トレーナーバトル")) {
                continue;
            }

            // Capture raw nickname line from the Pokémon summary title zone (above HP bar, yFrac 0.33..0.46, center column)
            // so Pokémon GO tag pills ("Cienes", "Lvl 50") and orange catch-year badges ("2025") are never logged as nicknames.
            if (rawNicknameLine == null && yFrac >= 0.33f && yFrac <= 0.46f
                && (box == null || xFrac <= 0.76f)
                && trimmed.length() >= 2 && trimmed.length() <= 24
                && !trimmed.matches("^\\d{4}$")
                && !trimmed.matches("^\\d+\\s*/\\s*\\d+.*")) {
                rawNicknameLine = trimmed;
            }

            // Pokémon name ONLY sits in encounter header (0.14..0.34) or summary card title (0.34..0.54).
            // Never read species names from y > 0.56 (where Candies, Mega Energy, and Attacks live!).
            if (yFrac >= 0.14f && yFrac <= 0.54f) {
                if (bestNameSpecies == null) {
                    ShowcaseCalculator.SpeciesSize matched = ShowcaseCalculator.matchOcrNameLine(trimmed);
                    if (matched != null) {
                        bestNameSpecies = matched;
                    }
                }
            } else if (fallbackSpecies == null && yFrac > 0.08f && yFrac <= 0.58f) {
                ShowcaseCalculator.SpeciesSize matched = ShowcaseCalculator.matchOcrNameLine(trimmed);
                if (matched != null) {
                    fallbackSpecies = matched;
                }
            }
        }

        // Prefer appraisal speech bubble (official un-renamed species!) -> middle card name -> fallback -> candy family,
        // EXCEPT when a garbled speech bubble (e.g. "Este C86atron" -> Aron) disagrees with an exact header/candy/type match
        // (e.g. "Cobalion?1" + "COBALION" candy + "ACERO / LUCH").
        boolean speciesFromCandyHint = false;
        ShowcaseCalculator.SpeciesSize finalSpecies;
        if (speechSpecies != null && bestNameSpecies != null && speechSpecies.dexId != bestNameSpecies.dexId) {
            boolean candySupportsHeader = candyBaseSpecies != null && candyBaseSpecies.dexId == bestNameSpecies.dexId;
            boolean typesSupportHeader = matchesDetectedTypes(bestNameSpecies, detectedTypes) > matchesDetectedTypes(speechSpecies, detectedTypes);
            finalSpecies = (candySupportsHeader || typesSupportHeader) ? bestNameSpecies : speechSpecies;
        } else {
            finalSpecies = speechSpecies != null ? speechSpecies
                : (bestNameSpecies != null ? bestNameSpecies : fallbackSpecies);
        }

        if (finalSpecies == null && candyBaseSpecies != null) {
            speciesFromCandyHint = true;
            // If the EVOLUCIONAR button is visible on a 2-stage line (e.g. Pumpkaboo -> Gourgeist),
            // never upgrade the base species to its final evolution!
            if (sawEvolveButton) {
                finalSpecies = candyBaseSpecies;
            } else {
                finalSpecies = ShowcaseCalculator.inferFamilyStageByMeasurements(
                    candyBaseSpecies, foundHeight, foundWeight, foundXxlBadge, detectedTypes
                );
            }
        }

        // Auto-refine regional/alternate forms (e.g. Raticate + SINIESTRO/NORMAL -> Raticate de Alola 25.5kg)
        if (finalSpecies != null && !detectedTypes.isEmpty()) {
            finalSpecies = ShowcaseCalculator.refineByOcrTypes(finalSpecies, detectedTypes);
        }

        // Auto-refine same-type multi-form species by measurements BEFORE sanity-checking occlusion
        // (e.g. Pumpkaboo/Gourgeist 4 sizes, Lycanroc Midnight 1.1m vs Midday 0.8m)
        if (finalSpecies != null && (foundHeight != null || foundWeight != null)) {
            finalSpecies = ShowcaseCalculator.inferFormByMeasurements(
                finalSpecies, foundHeight, foundWeight, foundXxlBadge
            );
        }

        // Sanity-check height & weight against the species' official base measurements.
        // Never falsely reject a valid decimal height/weight as "occluded by leader" when species came only from Candy hint
        // and no leader appraisal is even visible on screen!
        if (finalSpecies != null && (!speciesFromCandyHint || speechSpecies != null)) {
            if (foundHeight != null && finalSpecies.heightM > 0) {
                double hRatio = foundHeight / finalSpecies.heightM;
                if (hRatio < 0.20 || hRatio > 3.10) {
                    heightOccluded = true;
                    occludedHeightRaw = foundHeightRaw != null ? foundHeightRaw : String.format(Locale.US, "%.2fm", foundHeight);
                    foundHeight = null;
                }
            }
            if (foundWeight != null && finalSpecies.weightKg > 0) {
                double wRatio = foundWeight / finalSpecies.weightKg;
                double minRatio = finalSpecies.weightKg <= 1.0 ? 0.01 : 0.02;
                double maxRatio = finalSpecies.weightKg <= 1.0 ? 12.0 : 7.0;
                if (!weightHasDecimal && (wRatio < 0.05 || wRatio > 4.5)) {
                    weightOccluded = true;
                    occludedWeightRaw = foundWeightRaw;
                    foundWeight = null;
                } else if (wRatio < minRatio || wRatio > maxRatio) {
                    weightOccluded = true;
                    occludedWeightRaw = foundWeightRaw != null ? foundWeightRaw : String.format(Locale.US, "%.2fkg", foundWeight);
                    foundWeight = null;
                }
            }
        } else if (foundHeight != null && !heightHasDecimal && foundHeight >= 20.0) {
            // Without species name, a bare integer >= 20m (like "49m") is almost certainly occluded
            heightOccluded = true;
            occludedHeightRaw = foundHeightRaw;
            foundHeight = null;
        }

        boolean storageGridDetected = sawStorageHeader || cpLineCount >= 3;
        boolean appraisalScreenDetected = sawAppraisalLabel || speechSpecies != null;
        boolean catchScreenDetected = sawArToggle && foundCp != null && !sawHpBarLine && !sawSummaryCardUi
            && foundHeight == null && foundWeight == null && !appraisalScreenDetected;

        return new OcrResult(
            finalSpecies,
            foundCp,
            foundHeight,
            foundWeight,
            foundXxlBadge,
            foundOtherSizeBadge,
            heightOccluded,
            occludedHeightRaw,
            weightOccluded,
            occludedWeightRaw,
            detectedTypes,
            rawNicknameLine,
            weatherBoostDetected,
            ocrExcerpt.toString(),
            appraisalScreenDetected,
            storageGridDetected,
            catchScreenDetected
        );
    }

    private static int matchesDetectedTypes(ShowcaseCalculator.SpeciesSize sp, List<String> detectedTypes) {
        if (sp == null || detectedTypes == null || detectedTypes.isEmpty()) return 0;
        int score = 0;
        for (String dt : detectedTypes) {
            if (dt.equals(sp.type1) || dt.equals(sp.type2)) score++;
        }
        return score;
    }

    public static Integer parseCpFromLine(String rawLine) {
        if (rawLine == null || rawLine.trim().isEmpty()) return null;
        Matcher cpm = CP_PATTERN.matcher(rawLine.trim());
        if (cpm.find()) {
            try {
                String normCp = normalizeOcrDigits(cpm.group(1));
                int val = Integer.parseInt(normCp);
                if (val >= 10 && val <= 9999) return val;
            } catch (NumberFormatException ignored) {}
        }
        return null;
    }

    public static ShowcaseCalculator.SpeciesSize matchFromSpeechBubble(String line) {
        return matchFromSpeechBubbleInCatalog(line, null, null, null);
    }

    public static ShowcaseCalculator.SpeciesSize matchFromSpeechBubbleInCatalog(
        String line,
        List<ShowcaseCalculator.SpeciesSize> allSpecies,
        List<ShowcaseCalculator.SpeciesSize> byLenDesc,
        java.util.Map<String, ShowcaseCalculator.SpeciesSize> byNorm
    ) {
        if (line == null || line.trim().isEmpty()) return null;
        // Never parse trainer greeting bubbles ("¡Hola, <trainer>! Vamos a echar un vistazo...") as species!
        if (LEADER_GREETING_PATTERN.matcher(line).find()) return null;

        Matcher mEs = SPEECH_SPECIES_ES.matcher(line);
        while (mEs.find()) {
            String candidate = mEs.group(1);
            ShowcaseCalculator.SpeciesSize found = matchFirstTokensInCatalog(candidate, allSpecies, byLenDesc, byNorm);
            if (found != null) return found;
        }
        Matcher mMerged = SPEECH_MERGED_ES.matcher(line);
        while (mMerged.find()) {
            String candidate = mMerged.group(1);
            ShowcaseCalculator.SpeciesSize found = matchFirstTokensInCatalog(candidate, allSpecies, byLenDesc, byNorm);
            if (found != null) return found;
            // Relaxed 3-edit prefix match for severely glitched merged leader tokens (e.g. "EsteLycansosifue" -> Lycanroc)
            if (candidate != null && candidate.length() >= 7) {
                String normCand = ShowcaseCalculator.normalizeOcrConfusions(ShowcaseCalculator.normalize(candidate));
                List<ShowcaseCalculator.SpeciesSize> pool = allSpecies != null ? allSpecies : ShowcaseCalculator.getAllSpecies();
                ShowcaseCalculator.SpeciesSize best = null;
                int bestDist = 4;
                for (ShowcaseCalculator.SpeciesSize sp : pool) {
                    if (sp.normalized.length() >= 6 && normCand.length() >= 6
                        && sp.normalized.substring(0, 3).equals(normCand.substring(0, 3))) {
                        int d = ShowcaseCalculator.levenshteinDistance(normCand, sp.normalized);
                        if (d < bestDist) {
                            bestDist = d;
                            best = sp;
                        }
                    }
                }
                if (best != null && bestDist <= 3) return best;
            }
        }
        Matcher mEn = SPEECH_SPECIES_EN.matcher(line);
        while (mEn.find()) {
            String candidate = mEn.group(1);
            ShowcaseCalculator.SpeciesSize found = matchFirstTokensInCatalog(candidate, allSpecies, byLenDesc, byNorm);
            if (found != null) return found;
        }
        Matcher mJa = SPEECH_SPECIES_JA.matcher(line);
        while (mJa.find()) {
            String candidate = mJa.group(1);
            ShowcaseCalculator.SpeciesSize found = matchFirstTokensInCatalog(candidate, allSpecies, byLenDesc, byNorm);
            if (found != null) return found;
        }
        // Never run bare fallback name matching on short 1-word UI/Candy lines like "ROCKRUFF", "VANILLITE ++", or "CARAMELOS"
        String upper = line.toUpperCase(Locale.ROOT);
        if (!line.trim().contains(" ") || line.trim().length() < 14
            || line.contains("++") || upper.endsWith(" XL")
            || upper.contains("CARAMELO") || upper.contains("CANDY")
            || upper.contains("MEGAENERG") || upper.contains("POLVO")
            || !APPRAISAL_HINT_PATTERN.matcher(line).find()) {
            return null;
        }
        return allSpecies != null
            ? ShowcaseCalculator.matchOcrNameFromCatalog(line, allSpecies, byLenDesc, byNorm)
            : ShowcaseCalculator.matchOcrNameLine(line);
    }

    private static ShowcaseCalculator.SpeciesSize matchFirstTokensInCatalog(
        String candidate,
        List<ShowcaseCalculator.SpeciesSize> allSpecies,
        List<ShowcaseCalculator.SpeciesSize> byLenDesc,
        java.util.Map<String, ShowcaseCalculator.SpeciesSize> byNorm
    ) {
        if (candidate == null) return null;
        ShowcaseCalculator.SpeciesSize full = allSpecies != null
            ? ShowcaseCalculator.matchOcrNameFromCatalog(candidate, allSpecies, byLenDesc, byNorm)
            : ShowcaseCalculator.matchOcrNameLine(candidate);
        if (full != null) return full;
        String[] parts = candidate.trim().split("\\s+");
        if (parts.length > 1) {
            return allSpecies != null
                ? ShowcaseCalculator.matchOcrNameFromCatalog(parts[0], allSpecies, byLenDesc, byNorm)
                : ShowcaseCalculator.matchOcrNameLine(parts[0]);
        }
        return null;
    }

    public static Double parseWeightKgToken(String rawLine) {
        if (rawLine == null) return null;
        Matcher ldw = LEADING_DOT_WEIGHT.matcher(rawLine);
        if (ldw.find()) {
            Double val = parseDecimal("0" + normalizeOcrDigits(ldw.group(1)));
            if (val != null && val >= 0.01 && val < 1.0) return val;
        }
        Matcher wm = WEIGHT_PATTERN.matcher(rawLine);
        if (wm.find()) {
            Double val = parseDecimal(normalizeOcrDigits(wm.group(1)));
            if (val != null && val >= 0.01 && val < 9999.0) return val;
        }
        return null;
    }

    private static Double parseDecimal(String raw) {
        if (raw == null) return null;
        try {
            return Double.parseDouble(raw.replace(',', '.'));
        } catch (NumberFormatException e) {
            return null;
        }
    }
}
