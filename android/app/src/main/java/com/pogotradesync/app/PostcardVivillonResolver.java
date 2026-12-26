package com.pogotradesync.app;

import android.graphics.Bitmap;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Offline on-device ML Kit OCR parser for Pokémon GO Gift / Postcard screens.
 * Extracts "Saludos desde / Greetings from" location (e.g. "Fuengirola, Andalucía, España",
 * "Brand, Bayern, Alemania") and sender nickname, then resolves the Vivillon pattern
 * with explicit exact vs border-possibility reporting.
 */
public final class PostcardVivillonResolver {

    public static final class PostcardResult {
        public final boolean found;
        public final String locationText;
        public final String senderName;
        public final String primaryPatternEs;
        public final String alternativesEs;
        public final boolean exact;
        public final String rawText;

        public PostcardResult(
            boolean found,
            String locationText,
            String senderName,
            String primaryPatternEs,
            String alternativesEs,
            boolean exact,
            String rawText
        ) {
            this.found = found;
            this.locationText = locationText;
            this.senderName = senderName;
            this.primaryPatternEs = primaryPatternEs;
            this.alternativesEs = alternativesEs;
            this.exact = exact;
            this.rawText = rawText;
        }

        public String formattedOverlaySummary() {
            if (!found) return "";
            StringBuilder sb = new StringBuilder();
            if (!primaryPatternEs.isEmpty()) {
                sb.append("🦋 ").append(primaryPatternEs);
                if (!exact && !alternativesEs.isEmpty()) {
                    sb.append(" (posible: ").append(alternativesEs).append(")");
                }
            } else {
                sb.append("🦋 Zona no clasificada");
            }
            if (!locationText.isEmpty()) {
                sb.append("\n📍 ").append(locationText);
            }
            if (!senderName.isEmpty()) {
                sb.append(" · @").append(senderName);
            }
            return sb.toString();
        }
    }

    public interface Callback {
        void onResult(PostcardResult result);
    }

    private static final class Rule {
        final String[] tokens;
        final String primaryEs;
        final String altsEs;
        final boolean exact;

        Rule(String primaryEs, String altsEs, boolean exact, String... tokens) {
            this.primaryEs = primaryEs;
            this.altsEs = altsEs;
            this.exact = exact;
            this.tokens = tokens;
        }
    }

    private static final Rule[] RULES = new Rule[] {
        // High-precision subregions first
        new Rule("Oasis", "", true, "canarias", "canary islands", "tenerife", "las palmas", "gran canaria", "lanzarote", "fuerteventura"),
        new Rule("Floral", "Marino", false, "cataluna", "catalunya", "catalonia", "barcelona", "girona", "tarragona", "lleida", "andorra"),
        new Rule("Marino", "", true, "andalucia", "madrid", "valencia", "galicia", "pais vasco", "asturias", "cantabria", "murcia", "extremadura", "castilla", "navarra", "baleares", "mallorca", "ceuta", "melilla", "fuengirola", "malaga", "sevilla", "cadiz", "granada", "zaragoza", "aragon", "alicante", "bilbao"),
        new Rule("Continental", "Floral", false, "bayern", "bavaria", "baviera", "munchen", "munich", "nurnberg", "nuremberg", "augsburg", "regensburg", "wurzburg"),
        new Rule("Floral", "Continental", false, "baden-wurttemberg", "stuttgart", "freiburg", "saarland", "rheinland-pfalz"),
        new Rule("Continental", "", true, "berlin", "hamburg", "hamburgo", "bremen", "nordrhein-westfalen", "koln", "cologne", "dusseldorf", "frankfurt", "hessen", "sachsen", "dresden", "leipzig"),
        new Rule("Tundra", "", true, "hokkaido", "sapporo", "iceland", "islandia", "reykjavik", "greenland", "groenlandia", "oslo", "bergen"),
        new Rule("Monzón", "", true, "okinawa", "naha", "india", "taiwan", "taipei", "hong kong", "thailand", "tailandia", "vietnam", "philippines", "filipinas"),
        new Rule("Oriental", "", true, "tokyo", "tokio", "osaka", "kyoto", "kioto", "yokohama", "nagoya", "fukuoka", "hiroshima", "sendai", "kobe", "chiba", "saitama", "kanagawa"),
        new Rule("Océano", "", true, "hawaii", "hawai", "honolulu", "maui", "oahu", "guam", "fiji", "fiyi", "tahiti", "reunion", "mauritius", "maldives"),
        new Rule("Polar", "", true, "finland", "finlandia", "helsinki", "tampere", "oulu", "tromso", "lapland", "laponia"),
        new Rule("Archipiélago", "Moderno", false, "miami", "orlando", "tampa", "florida", "puerto rico"),
        new Rule("Estepa", "", true, "california", "los angeles", "san francisco", "oregon", "washington", "seattle", "nevada", "arizona", "utah", "colorado", "idaho", "montana"),
        new Rule("Moderno", "", true, "texas", "illinois", "chicago", "ohio", "georgia", "virginia", "north carolina", "tennessee", "alabama", "louisiana", "missouri", "indiana"),
        new Rule("Taiga", "Moderno", false, "new york", "nueva york", "massachusetts", "boston", "maine", "michigan", "minnesota", "wisconsin", "pennsylvania", "new jersey"),
        new Rule("Jungla", "", true, "amazonas", "manaus", "colombia", "bogota", "ecuador", "panama", "costa rica", "singapore", "singapur", "malaysia", "malasia", "indonesia", "kenya", "nigeria"),
        new Rule("Pantano", "", true, "sao paulo", "rio de janeiro", "minas gerais", "brasilia", "bahia", "curitiba", "porto alegre", "peru", "lima", "bolivia", "paraguay"),
        new Rule("Solar", "", true, "darwin", "cairns", "mexico", "mejico", "guadalajara", "monterrey", "cancun", "guatemala", "madagascar"),
        new Rule("Oasis", "", true, "sydney", "melbourne", "brisbane", "perth", "adelaide", "new south wales", "victoria", "queensland", "australia", "south africa", "sudafrica", "egypt", "egipto", "morocco", "marruecos"),
        new Rule("Desierto", "", true, "dubai", "abu dhabi", "united arab emirates", "emiratos arabes", "saudi arabia", "arabia saudi", "qatar", "oman", "kuwait", "israel", "jordan", "jordania"),
        new Rule("Vergel", "", true, "united kingdom", "reino unido", "england", "inglaterra", "scotland", "escocia", "wales", "ireland", "irlanda", "new zealand", "nueva zelanda", "london", "londres", "dublin", "auckland"),
        new Rule("Floral", "", true, "switzerland", "suiza", "austria", "luxembourg", "paris", "lyon", "toulouse", "bordeaux", "marseille", "provence"),
        new Rule("Floral", "Marino", false, "lombardia", "milano", "milan", "piemonte", "torino", "veneto", "venezia"),
        new Rule("Marino", "", true, "roma", "rome", "lazio", "napoli", "sicilia", "toscana", "firenze", "portugal", "greece", "grecia", "croatia", "croacia", "hungary", "romania", "bulgaria", "chile"),
        new Rule("Continental", "", true, "netherlands", "paises bajos", "belgium", "belgica", "poland", "polonia", "denmark", "dinamarca", "czech", "chequia", "south korea", "corea del sur", "seoul", "seul", "argentina", "uruguay"),
        new Rule("Archipiélago", "", true, "cuba", "dominican republic", "republica dominicana", "jamaica", "bahamas", "barbados", "aruba", "caribbean", "caribe"),
        // Broad country fallbacks (explicit possibilities!)
        new Rule("Marino", "Floral / Oasis", false, "espana", "spain"),
        new Rule("Continental", "Floral", false, "alemania", "germany", "deutschland"),
        new Rule("Floral", "Continental / Marino", false, "francia", "france"),
        new Rule("Marino", "Floral", false, "italia", "italy"),
        new Rule("Oriental", "Tundra / Monzón", false, "japon", "japan"),
        new Rule("Moderno", "Estepa / Taiga / Archipiélago", false, "estados unidos", "united states", "usa"),
        new Rule("Taiga", "Polar", false, "canada", "suecia", "sweden"),
        new Rule("Tundra", "Polar", false, "noruega", "norway"),
        new Rule("Pantano", "Jungla", false, "brasil", "brazil"),
        new Rule("Continental", "Polar / Taiga", false, "rusia", "russia"),
        new Rule("Estepa", "Marino", false, "turquia", "turkey"),
    };

    private PostcardVivillonResolver() {}

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        if (bmp == null || bmp.isRecycled()) {
            callback.onResult(new PostcardResult(false, "", "", "", "", false, ""));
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
                    callback.onResult(new PostcardResult(false, "", "", "", "", false, ""));
                    try { recognizer.close(); } catch (Exception ignored) {}
                });
        } catch (Exception e) {
            callback.onResult(new PostcardResult(false, "", "", "", "", false, ""));
        }
    }

    private static String norm(String s) {
        if (s == null) return "";
        String d = Normalizer.normalize(s, Normalizer.Form.NFD);
        return d.replaceAll("[\\p{InCombiningDiacriticalMarks}]", "")
            .toLowerCase(Locale.ROOT)
            .replaceAll("[^a-z0-9\\s-]", " ")
            .replaceAll("\\s+", " ")
            .trim();
    }

    public static PostcardResult parse(String rawText) {
        if (rawText == null || rawText.trim().length() < 4) {
            return new PostcardResult(false, "", "", "", "", false, rawText == null ? "" : rawText);
        }
        String[] split = rawText.split("\\r?\\n");
        List<String> lines = new ArrayList<>();
        for (String s : split) {
            String t = s.trim();
            if (!t.isEmpty()) lines.add(t);
        }

        int greetIdx = -1;
        for (int i = 0; i < lines.size(); i++) {
            String n = norm(lines.get(i));
            if (n.startsWith("saludos desde") || n.startsWith("greetings from")) {
                greetIdx = i;
                break;
            }
        }

        String locationText = "";
        String senderName = "";

        if (greetIdx >= 0) {
            List<String> after = new ArrayList<>();
            for (int i = greetIdx + 1; i < lines.size(); i++) {
                String l = lines.get(i);
                String n = norm(l);
                if (n.equals("abrir") || n.equals("open") || n.equals("x") || l.matches("^\\d{1,2}:\\d{2}.*")) {
                    continue;
                }
                after.add(l);
            }
            int commaIdx = -1;
            for (int i = 0; i < after.size(); i++) {
                if (after.get(i).contains(",")) {
                    commaIdx = i;
                    break;
                }
            }
            if (commaIdx >= 0) {
                String loc = after.get(commaIdx);
                int nextIdx = commaIdx + 1;
                if (loc.endsWith(",") && nextIdx < after.size()) {
                    loc = loc + " " + after.get(nextIdx);
                    nextIdx++;
                }
                locationText = loc.replaceAll("\\s+", " ").trim();
                for (int i = after.size() - 1; i >= nextIdx; i--) {
                    String cand = after.get(i).trim();
                    if (cand.length() >= 3 && cand.length() <= 24 && !cand.contains(" ") && cand.matches(".*[A-Za-z].*")) {
                        senderName = cand;
                        break;
                    }
                }
            } else if (!after.isEmpty()) {
                locationText = after.get(0);
            }
        } else {
            // Check if any line looks like "City, Region, Country"
            for (String l : lines) {
                if (l.contains(",")) {
                    locationText = l;
                    break;
                }
            }
        }

        if (locationText.isEmpty()) {
            return new PostcardResult(false, "", "", "", "", false, rawText);
        }

        String nLoc = " " + norm(locationText) + " ";
        Rule best = null;
        int bestLen = 0;
        for (Rule r : RULES) {
            for (String tok : r.tokens) {
                String nt = norm(tok);
                if (nt.length() < 3) continue;
                if (nLoc.contains(" " + nt + " ") || (nt.length() >= 6 && nLoc.contains(nt))) {
                    if (nt.length() > bestLen) {
                        bestLen = nt.length();
                        best = r;
                    }
                }
            }
        }

        if (best == null) {
            return new PostcardResult(true, locationText, senderName, "", "", false, rawText);
        }

        return new PostcardResult(
            true,
            locationText,
            senderName,
            best.primaryEs,
            best.altsEs,
            best.exact,
            rawText
        );
    }
}
