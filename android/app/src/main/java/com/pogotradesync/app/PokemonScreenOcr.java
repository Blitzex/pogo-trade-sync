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
 * Reads Species Name (including from the bottom appraisal speech bubble "Este Pyukumuku fue atrapado..."),
 * Weight (kg), Height (m), and XXL/XL/XS/XXS size tags directly from a screenshot.
 */
public final class PokemonScreenOcr {

    public static final class OcrResult {
        public final ShowcaseCalculator.SpeciesSize species;
        public final Double heightM;
        public final Double weightKg;
        public final Boolean isXxl;

        public OcrResult(
            ShowcaseCalculator.SpeciesSize species,
            Double heightM,
            Double weightKg,
            Boolean isXxl
        ) {
            this.species = species;
            this.heightM = heightM;
            this.weightKg = weightKg;
            this.isXxl = isXxl;
        }

        public boolean hasSizeData() {
            return heightM != null || weightKg != null;
        }
    }

    public interface Callback {
        void onComplete(OcrResult result);
    }

    private static final Pattern WEIGHT_PATTERN =
        Pattern.compile("(\\d{1,4}(?:[.,]\\d{1,3})?)\\s*(?:kg|kq|k9)\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern HEIGHT_PATTERN =
        Pattern.compile("(?<![a-zA-Z])(\\d{1,3}(?:[.,]\\d{1,3})?)\\s*m\\b", Pattern.CASE_INSENSITIVE);

    // Spanish & English appraisal speech bubble patterns:
    // "Este Pyukumuku fue atrapado el...", "Tu Garchomp es...", "This Pyukumuku was caught..."
    private static final Pattern SPEECH_SPECIES_ES =
        Pattern.compile("\\b(?:este|esta|tu|el|la)\\s+([\\p{L}0-9\\-.'’♂♀]+(?:\\s+[\\p{L}0-9\\-.'’]+)?)", Pattern.CASE_INSENSITIVE);
    private static final Pattern SPEECH_SPECIES_EN =
        Pattern.compile("\\b(?:this|your)\\s+([\\p{L}0-9\\-.'’♂♀]+(?:\\s+[\\p{L}0-9\\-.'’]+)?)", Pattern.CASE_INSENSITIVE);

    private static TextRecognizer recognizer;

    private PokemonScreenOcr() {}

    private static synchronized TextRecognizer getRecognizer() {
        if (recognizer == null) {
            recognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
        }
        return recognizer;
    }

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        if (bmp == null || bmp.isRecycled()) {
            callback.onComplete(new OcrResult(null, null, null, null));
            return;
        }

        final int bmpHeight = bmp.getHeight();
        try {
            InputImage image = InputImage.fromBitmap(bmp, 0);
            getRecognizer()
                .process(image)
                .addOnSuccessListener(visionText -> {
                    OcrResult parsed = parseVisionText(visionText, bmpHeight);
                    callback.onComplete(parsed);
                })
                .addOnFailureListener(e -> callback.onComplete(new OcrResult(null, null, null, null)));
        } catch (Exception e) {
            callback.onComplete(new OcrResult(null, null, null, null));
        }
    }

    private static OcrResult parseVisionText(Text visionText, int screenHeight) {
        Double foundWeight = null;
        Double foundHeight = null;
        Boolean foundXxl = null;
        ShowcaseCalculator.SpeciesSize speechSpecies = null;
        ShowcaseCalculator.SpeciesSize bestNameSpecies = null;
        ShowcaseCalculator.SpeciesSize fallbackSpecies = null;

        List<Text.Line> allLines = new ArrayList<>();
        for (Text.TextBlock block : visionText.getTextBlocks()) {
            allLines.addAll(block.getLines());
        }

        for (Text.Line line : allLines) {
            String text = line.getText();
            if (text == null || text.trim().isEmpty()) continue;
            String trimmed = text.trim();
            String upper = trimmed.toUpperCase(Locale.ROOT);
            Rect box = line.getBoundingBox();
            float yFrac = (box != null && screenHeight > 0)
                ? ((float) box.centerY() / (float) screenHeight)
                : 0.5f;

            // Detect XXL / XL / XS / XXS badges (skip bottom speech bubble)
            if (yFrac < 0.80f) {
                if (upper.matches(".*\\bXXL\\b.*")) {
                    foundXxl = Boolean.TRUE;
                } else if (foundXxl == null && upper.matches(".*\\b(?:XXS|XS|XL)\\b.*")) {
                    foundXxl = Boolean.FALSE;
                }
            }

            // Detect Weight (kg)
            if (foundWeight == null && yFrac > 0.25f && yFrac < 0.82f) {
                Matcher wm = WEIGHT_PATTERN.matcher(trimmed);
                if (wm.find()) {
                    Double val = parseDecimal(wm.group(1));
                    if (val != null && val > 0.01 && val < 9999.0) {
                        foundWeight = val;
                    }
                }
            }

            // Detect Height (m), ignoring km/cm/mm and status bar
            if (foundHeight == null && yFrac > 0.25f && yFrac < 0.82f) {
                Matcher hm = HEIGHT_PATTERN.matcher(trimmed);
                if (hm.find()) {
                    Double val = parseDecimal(hm.group(1));
                    if (val != null && val > 0.02 && val < 80.0) {
                        foundHeight = val;
                    }
                }
            }

            // Bottom appraisal speech bubble ("Este Pyukumuku fue atrapado...", "This Pyukumuku was caught...")
            if (yFrac >= 0.82f && speechSpecies == null) {
                speechSpecies = matchFromSpeechBubble(trimmed);
                if (speechSpecies != null) continue;
            }

            // Ignore obvious UI labels when looking for Pokémon species name
            if (upper.contains("PESO") || upper.contains("ALTURA") || upper.contains("WEIGHT")
                || upper.contains("HEIGHT") || upper.contains("POLVOESTELAR")
                || upper.contains("STARDUST") || upper.contains("DAR MÁS")
                || upper.contains("POWER UP") || upper.contains("EVOLUCION")
                || upper.contains("CARAMELO") || upper.contains("CANDY")
                || upper.contains("ATAQUE") || upper.contains("DEFENSA")
                || upper.contains("ATTACK") || upper.contains("DEFENSE")
                || upper.startsWith("PC") || upper.startsWith("CP")
                || upper.equals("PS") || upper.equals("HP")) {
                continue;
            }

            // Pokémon name sits between ~30% and ~65% of screen height on the summary card
            if (yFrac >= 0.30f && yFrac <= 0.65f) {
                if (bestNameSpecies == null) {
                    ShowcaseCalculator.SpeciesSize matched = ShowcaseCalculator.matchOcrNameLine(trimmed);
                    if (matched != null) {
                        bestNameSpecies = matched;
                    }
                }
            } else if (fallbackSpecies == null && yFrac > 0.12f && yFrac < 0.85f) {
                ShowcaseCalculator.SpeciesSize matched = ShowcaseCalculator.matchOcrNameLine(trimmed);
                if (matched != null) {
                    fallbackSpecies = matched;
                }
            }
        }

        // Prefer appraisal speech bubble (always official un-renamed species!) -> middle card name -> fallback
        ShowcaseCalculator.SpeciesSize finalSpecies =
            speechSpecies != null ? speechSpecies
                : (bestNameSpecies != null ? bestNameSpecies : fallbackSpecies);

        return new OcrResult(finalSpecies, foundHeight, foundWeight, foundXxl);
    }

    private static ShowcaseCalculator.SpeciesSize matchFromSpeechBubble(String line) {
        Matcher mEs = SPEECH_SPECIES_ES.matcher(line);
        while (mEs.find()) {
            String candidate = mEs.group(1);
            ShowcaseCalculator.SpeciesSize found = matchFirstTokens(candidate);
            if (found != null) return found;
        }
        Matcher mEn = SPEECH_SPECIES_EN.matcher(line);
        while (mEn.find()) {
            String candidate = mEn.group(1);
            ShowcaseCalculator.SpeciesSize found = matchFirstTokens(candidate);
            if (found != null) return found;
        }
        return ShowcaseCalculator.matchOcrNameLine(line);
    }

    private static ShowcaseCalculator.SpeciesSize matchFirstTokens(String candidate) {
        if (candidate == null) return null;
        // Try full 2-word name first (e.g. "Mr. Mime", "Tapu Koko")
        ShowcaseCalculator.SpeciesSize full = ShowcaseCalculator.matchOcrNameLine(candidate);
        if (full != null) return full;
        String[] parts = candidate.trim().split("\\s+");
        if (parts.length > 1) {
            return ShowcaseCalculator.matchOcrNameLine(parts[0]);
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
