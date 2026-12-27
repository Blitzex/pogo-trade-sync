package com.pogotradesync.app;

import android.content.Context;
import android.content.SharedPreferences;
import android.graphics.Bitmap;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import org.json.JSONArray;
import org.json.JSONObject;

/**
 * Offline on-device ML Kit OCR parser for Pokémon GO Gift / Postcard screens.
 * Handles slightly tilted postcard cards, wrapped multi-line locations
 * (e.g. "Fuengirola, Andalucía,\nEspaña" or "Brand, Bayern, Alemania"),
 * and sender nickname extraction ("adriatico87", "0Xgrimnoldsxs").
 * Resolves exact Vivillon pattern OR explicit border possibilities.
 */
public final class PostcardVivillonResolver {

    private static final String KEY_PENDING_POSTCARDS = "pending_postcard_scans_v1";
    public static final String KEY_POSTCARD_OVERRIDES = "postcard_vivillon_overrides_v1";

    /** Official Spanish (España) Pokémon GO names for all 18 regional Vivillon patterns (100% synced with vivillon.ts). */
    public static String patternNameEs(String patternId) {
        if (patternId == null) return "";
        switch (patternId.trim().toLowerCase(Locale.ROOT)) {
            case "icy-snow": return "Polar";
            case "polar": return "Taiga";
            case "tundra": return "Tundra";
            case "continental": return "Continental";
            case "garden": return "Vergel";
            case "elegant": return "Oriental";
            case "meadow": return "Floral";
            case "modern": return "Moderno";
            case "marine": return "Marino";
            case "archipelago": return "Isleño";
            case "high-plains": return "Estepa";
            case "sandstorm": return "Desierto";
            case "river": return "Oasis";
            case "monsoon": return "Monzón";
            case "savanna": return "Pantano";
            case "sun": return "Solar";
            case "ocean": return "Océano";
            case "jungle": return "Jungla";
            default: return "";
        }
    }

    public static final class PostcardResult {
        public final boolean found;
        public final String locationText;
        public final String senderName;
        public final String primaryPatternEs;
        public final String primaryPatternId;
        public final String alternativesEs;
        public final boolean exact;
        public final String rawText;

        public PostcardResult(
            boolean found,
            String locationText,
            String senderName,
            String primaryPatternEs,
            String primaryPatternId,
            String alternativesEs,
            boolean exact,
            String rawText
        ) {
            this.found = found;
            this.locationText = locationText;
            this.senderName = senderName;
            this.primaryPatternEs = primaryPatternEs;
            this.primaryPatternId = primaryPatternId;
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
                } else if (exact) {
                    sb.append(" (exacto)");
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

        public JSONObject toJson(long scannedAt) {
            JSONObject obj = new JSONObject();
            try {
                obj.put("locationText", locationText);
                obj.put("senderName", senderName);
                obj.put("primaryPatternId", primaryPatternId);
                obj.put("exact", exact);
                obj.put("rawText", rawText);
                obj.put("scannedAt", scannedAt);
            } catch (Exception ignored) {}
            return obj;
        }
    }

    public interface Callback {
        void onResult(PostcardResult result);
    }

    private static final class Rule {
        final String[] tokens;
        final String primaryEs;
        final String primaryId;
        final String altsEs;
        final boolean exact;

        Rule(String primaryEs, String primaryId, String altsEs, boolean exact, String... tokens) {
            this.primaryEs = primaryEs;
            this.primaryId = primaryId;
            this.altsEs = altsEs;
            this.exact = exact;
            this.tokens = tokens;
        }
    }

    private static final Rule[] RULES = new Rule[] {
        // High-precision subregions first
        new Rule("Oasis", "river", "", true, "canarias", "canary islands", "tenerife", "las palmas", "gran canaria", "lanzarote", "fuerteventura"),
        new Rule("Floral", "meadow", "Marino", false, "cataluna", "catalunya", "catalonia", "barcelona", "girona", "tarragona", "lleida", "andorra"),
        new Rule("Marino", "marine", "", true, "andalucia", "madrid", "valencia", "galicia", "pais vasco", "asturias", "cantabria", "murcia", "extremadura", "castilla", "navarra", "baleares", "mallorca", "ceuta", "melilla", "fuengirola", "malaga", "sevilla", "cadiz", "granada", "zaragoza", "aragon", "alicante", "bilbao"),
        new Rule("Continental", "continental", "Floral", false, "bayern", "bavaria", "baviera", "munchen", "munich", "nurnberg", "nuremberg", "augsburg", "regensburg", "wurzburg"),
        new Rule("Floral", "meadow", "Continental", false, "baden-wurttemberg", "stuttgart", "freiburg", "saarland", "rheinland-pfalz"),
        new Rule("Continental", "continental", "", true, "berlin", "hamburg", "hamburgo", "bremen", "nordrhein-westfalen", "koln", "cologne", "dusseldorf", "frankfurt", "hessen", "sachsen", "dresden", "leipzig"),
        new Rule("Tundra", "tundra", "", true, "hokkaido", "sapporo", "iceland", "islandia", "reykjavik", "greenland", "groenlandia", "oslo", "bergen"),
        new Rule("Monzón", "monsoon", "", true, "okinawa", "naha", "india", "taiwan", "taipei", "hong kong", "thailand", "tailandia", "vietnam", "philippines", "filipinas"),
        new Rule("Oriental", "elegant", "", true, "tokyo", "tokio", "osaka", "kyoto", "kioto", "yokohama", "nagoya", "fukuoka", "hiroshima", "sendai", "kobe", "chiba", "saitama", "kanagawa"),
        new Rule("Océano", "ocean", "", true, "hawaii", "hawai", "honolulu", "maui", "oahu", "guam", "fiji", "fiyi", "tahiti", "reunion", "mauritius", "maldives"),
        new Rule("Polar", "icy-snow", "", true, "finland", "finlandia", "helsinki", "tampere", "oulu", "tromso", "lapland", "laponia"),
        new Rule("Isleño", "archipelago", "Moderno", false, "miami", "orlando", "tampa", "florida", "puerto rico"),
        new Rule("Estepa", "high-plains", "", true, "california", "los angeles", "san francisco", "oregon", "washington", "seattle", "nevada", "arizona", "utah", "colorado", "idaho", "montana"),
        new Rule("Moderno", "modern", "", true, "texas", "illinois", "chicago", "ohio", "georgia", "virginia", "north carolina", "tennessee", "alabama", "louisiana", "missouri", "indiana"),
        new Rule("Taiga", "polar", "Moderno", false, "new york", "nueva york", "massachusetts", "boston", "maine", "michigan", "minnesota", "wisconsin", "pennsylvania", "new jersey"),
        new Rule("Jungla", "jungle", "", true, "amazonas", "manaus", "colombia", "bogota", "ecuador", "panama", "costa rica", "singapore", "singapur", "malaysia", "malasia", "indonesia", "kenya", "nigeria"),
        new Rule("Pantano", "savanna", "", true, "sao paulo", "rio de janeiro", "minas gerais", "brasilia", "bahia", "curitiba", "porto alegre", "peru", "lima", "bolivia", "paraguay"),
        new Rule("Solar", "sun", "", true, "darwin", "cairns", "mexico", "mejico", "guadalajara", "monterrey", "cancun", "guatemala", "madagascar"),
        new Rule("Oasis", "river", "", true, "sydney", "melbourne", "brisbane", "perth", "adelaide", "new south wales", "victoria", "queensland", "australia", "south africa", "sudafrica", "egypt", "egipto", "morocco", "marruecos"),
        new Rule("Desierto", "sandstorm", "", true, "dubai", "abu dhabi", "united arab emirates", "emiratos arabes", "saudi arabia", "arabia saudi", "qatar", "oman", "kuwait", "israel", "jordan", "jordania"),
        new Rule("Vergel", "garden", "", true, "united kingdom", "reino unido", "england", "inglaterra", "scotland", "escocia", "wales", "ireland", "irlanda", "new zealand", "nueva zelanda", "london", "londres", "dublin", "auckland"),
        new Rule("Floral", "meadow", "", true, "switzerland", "suiza", "austria", "luxembourg", "paris", "lyon", "toulouse", "bordeaux", "marseille", "provence"),
        new Rule("Floral", "meadow", "Marino", false, "lombardia", "milano", "milan", "piemonte", "torino", "veneto", "venezia"),
        new Rule("Marino", "marine", "", true, "roma", "rome", "lazio", "napoli", "sicilia", "toscana", "firenze", "portugal", "greece", "grecia", "croatia", "croacia", "hungary", "romania", "bulgaria", "chile"),
        new Rule("Continental", "continental", "", true, "netherlands", "paises bajos", "belgium", "belgica", "poland", "polonia", "denmark", "dinamarca", "czech", "chequia", "south korea", "corea del sur", "seoul", "seul", "argentina", "uruguay"),
        new Rule("Isleño", "archipelago", "", true, "cuba", "dominican republic", "republica dominicana", "jamaica", "bahamas", "barbados", "aruba", "caribbean", "caribe"),
        // Broad country fallbacks (explicit possibilities!)
        new Rule("Marino", "marine", "Floral / Oasis", false, "espana", "spain"),
        new Rule("Continental", "continental", "Floral", false, "alemania", "germany", "deutschland"),
        new Rule("Floral", "meadow", "Continental / Marino", false, "francia", "france"),
        new Rule("Marino", "marine", "Floral", false, "italia", "italy"),
        new Rule("Oriental", "elegant", "Tundra / Monzón", false, "japon", "japan"),
        new Rule("Moderno", "modern", "Estepa / Taiga / Isleño", false, "estados unidos", "united states", "usa"),
        new Rule("Taiga", "polar", "Polar", false, "canada", "suecia", "sweden"),
        new Rule("Tundra", "tundra", "Polar", false, "noruega", "norway"),
        new Rule("Pantano", "savanna", "Jungla", false, "brasil", "brazil"),
        new Rule("Continental", "continental", "Polar / Taiga", false, "rusia", "russia"),
        new Rule("Estepa", "high-plains", "Marino", false, "turquia", "turkey"),
    };

    private PostcardVivillonResolver() {}

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        if (bmp == null || bmp.isRecycled()) {
            callback.onResult(new PostcardResult(false, "", "", "", "", "", false, ""));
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
                    callback.onResult(new PostcardResult(false, "", "", "", "", "", false, ""));
                    try { recognizer.close(); } catch (Exception ignored) {}
                });
        } catch (Exception e) {
            callback.onResult(new PostcardResult(false, "", "", "", "", "", false, ""));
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

    private static boolean isUiNoiseLine(String line) {
        String n = norm(line);
        return n.isEmpty()
            || n.equals("abrir")
            || n.equals("open")
            || n.equals("x")
            || n.equals("enviar")
            || n.equals("send")
            || n.startsWith("saludos desde")
            || n.startsWith("greetings from")
            || line.matches("^\\d{1,2}[:.]\\d{2}.*")
            || line.matches("^\\d{1,3}%?$");
    }

    private static Rule matchBestRule(String text) {
        String nLoc = " " + norm(text) + " ";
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
        return best;
    }

    private static String lookupLearnedOverridePatternId(Context ctx, String locationText) {
        if (ctx == null || locationText == null || locationText.trim().isEmpty()) return "";
        try {
            SharedPreferences prefs = ctx.getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE);
            String json = prefs.getString(KEY_POSTCARD_OVERRIDES, "");
            if (json == null || json.isEmpty()) return "";
            JSONObject map = new JSONObject(json);
            String key = normKey(locationText);
            if (key.isEmpty()) return "";
            String direct = map.optString(key, "");
            if (!direct.isEmpty()) return direct;
            // Also check comma-stripped key just in case punctuation differed slightly
            String plain = norm(locationText);
            return map.optString(plain, "");
        } catch (Exception ignored) {
            return "";
        }
    }

    private static String normKey(String s) {
        if (s == null) return "";
        String d = Normalizer.normalize(s, Normalizer.Form.NFD);
        String out = d.replaceAll("[\\p{InCombiningDiacriticalMarks}]", "")
            .toLowerCase(Locale.ROOT)
            .replaceAll("\\s+", " ")
            .trim();
        return out.length() > 120 ? out.substring(0, 120) : out;
    }

    public static PostcardResult parse(String rawText) {
        return parse(null, rawText);
    }

    public static PostcardResult parse(Context ctx, String rawText) {
        if (rawText == null || rawText.trim().length() < 4) {
            return new PostcardResult(false, "", "", "", "", "", false, rawText == null ? "" : rawText);
        }
        String[] split = rawText.split("\\r?\\n");
        List<String> lines = new ArrayList<>();
        for (String s : split) {
            String t = s.trim();
            if (!t.isEmpty()) lines.add(t);
        }

        // Filter out status bar & button noise while keeping relative order
        List<String> cleanLines = new ArrayList<>();
        int greetCleanIdx = -1;
        for (String l : lines) {
            String n = norm(l);
            if (n.startsWith("saludos desde") || n.startsWith("greetings from")) {
                greetCleanIdx = cleanLines.size();
                continue;
            }
            if (!isUiNoiseLine(l)) {
                cleanLines.add(l);
            }
        }

        String locationText = "";
        int locEndIdx = -1;

        // 1. Prefer comma-containing location line (e.g. "Fuengirola, Andalucía," + "España" or "Brand, Bayern, Alemania")
        int searchStart = greetCleanIdx >= 0 ? greetCleanIdx : 0;
        for (int i = searchStart; i < cleanLines.size(); i++) {
            if (cleanLines.get(i).contains(",")) {
                String loc = cleanLines.get(i);
                int end = i;
                if (loc.endsWith(",") && i + 1 < cleanLines.size()) {
                    loc = loc + " " + cleanLines.get(i + 1);
                    end = i + 1;
                }
                locationText = loc.replaceAll("\\s+", " ").trim();
                locEndIdx = end;
                break;
            }
        }

        // 2. Fallback across ALL lines (in case ML Kit ordered the greeting block after the location block)
        if (locationText.isEmpty()) {
            for (int i = 0; i < cleanLines.size(); i++) {
                if (cleanLines.get(i).contains(",")) {
                    String loc = cleanLines.get(i);
                    int end = i;
                    if (loc.endsWith(",") && i + 1 < cleanLines.size()) {
                        loc = loc + " " + cleanLines.get(i + 1);
                        end = i + 1;
                    }
                    locationText = loc.replaceAll("\\s+", " ").trim();
                    locEndIdx = end;
                    break;
                }
            }
        }

        // 3. Extract sender nickname (single-word alphanumeric handle, preferring bottom-right after location,
        //    with fallback before location in case ML Kit emitted blocks out of visual order)
        String senderName = "";
        int locStartIdx = locEndIdx >= 0
            ? (locEndIdx > 0 && cleanLines.get(locEndIdx - 1).endsWith(",") ? locEndIdx - 1 : locEndIdx)
            : -1;
        int senderStart = locEndIdx >= 0 ? locEndIdx + 1 : 0;
        for (int i = cleanLines.size() - 1; i >= senderStart; i--) {
            String cand = cleanLines.get(i).replaceAll("^[^A-Za-z0-9_.-]+|[^A-Za-z0-9_.-]+$", "").trim();
            if (
                cand.length() >= 3 &&
                cand.length() <= 24 &&
                !cand.contains(" ") &&
                !cand.contains(",") &&
                cand.matches(".*[A-Za-z].*") &&
                matchBestRule(cand) == null
            ) {
                senderName = cand;
                break;
            }
        }
        if (senderName.isEmpty() && locStartIdx > 0) {
            for (int i = locStartIdx - 1; i >= 0; i--) {
                if (greetCleanIdx >= 0 && i == greetCleanIdx) continue; // likely PokéStop title
                String cand = cleanLines.get(i).replaceAll("^[^A-Za-z0-9_.-]+|[^A-Za-z0-9_.-]+$", "").trim();
                if (
                    cand.length() >= 3 &&
                    cand.length() <= 24 &&
                    !cand.contains(" ") &&
                    !cand.contains(",") &&
                    cand.matches(".*[A-Za-z].*") &&
                    matchBestRule(cand) == null
                ) {
                    senderName = cand;
                    break;
                }
            }
        }

        // 4. Check user/community-learned overrides synced from foreground app FIRST!
        if (!locationText.isEmpty()) {
            String learnedId = lookupLearnedOverridePatternId(ctx, locationText);
            if (!learnedId.isEmpty()) {
                String learnedEs = patternNameEs(learnedId);
                if (!learnedEs.isEmpty()) {
                    return new PostcardResult(
                        true,
                        locationText,
                        senderName,
                        learnedEs,
                        learnedId,
                        "",
                        true,
                        rawText
                    );
                }
            }
        }

        // 5. Match Vivillon rule from locationText (or full text if greeting was present without comma)
        Rule best = !locationText.isEmpty() ? matchBestRule(locationText) : null;
        if (best == null && greetCleanIdx >= 0) {
            StringBuilder joined = new StringBuilder();
            for (String l : cleanLines) {
                if (joined.length() > 0) joined.append(", ");
                joined.append(l);
            }
            best = matchBestRule(joined.toString());
            if (best != null && locationText.isEmpty()) {
                locationText = joined.toString();
            }
        }

        if (locationText.isEmpty() && best == null) {
            return new PostcardResult(false, "", "", "", "", "", false, rawText);
        }

        if (best == null) {
            return new PostcardResult(true, locationText, senderName, "", "", "", false, rawText);
        }

        return new PostcardResult(
            true,
            locationText,
            senderName,
            best.primaryEs,
            best.primaryId,
            best.altsEs,
            best.exact,
            rawText
        );
    }

    public static synchronized void appendPendingPostcardScan(Context ctx, PostcardResult res) {
        if (ctx == null || res == null || !res.found || res.locationText.isEmpty()) return;
        try {
            SharedPreferences prefs = ctx.getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE);
            String existing = prefs.getString(KEY_PENDING_POSTCARDS, "[]");
            JSONArray arr = new JSONArray(existing);
            JSONArray next = new JSONArray();
            int start = Math.max(0, arr.length() - 19);
            for (int i = start; i < arr.length(); i++) {
                JSONObject item = arr.optJSONObject(i);
                if (item != null) next.put(item);
            }
            next.put(res.toJson(System.currentTimeMillis()));
            prefs.edit().putString(KEY_PENDING_POSTCARDS, next.toString()).apply();
        } catch (Exception ignored) {}
    }

    public static synchronized String consumePendingPostcardScansJson(Context ctx) {
        if (ctx == null) return "[]";
        try {
            SharedPreferences prefs = ctx.getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE);
            String json = prefs.getString(KEY_PENDING_POSTCARDS, "[]");
            prefs.edit().remove(KEY_PENDING_POSTCARDS).apply();
            return json == null || json.isEmpty() ? "[]" : json;
        } catch (Exception e) {
            return "[]";
        }
    }
}
