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

    /**
     * Subregions, cities, states & prefectures checked FIRST (100% aligned with postcardVivillonEngine.ts).
     * Separating SUBREGION_RULES from COUNTRY_RULES prevents long country names ("estados unidos",
     * "deutschland", "australia", "south africa") from overriding shorter state/city tokens ("hawaii",
     * "california", "stuttgart", "darwin", "johannesburg").
     */
    private static final Rule[] SUBREGION_RULES = new Rule[] {
        new Rule("Marino", "marine", "Oasis", false, "canarias", "canary islands", "tenerife", "las palmas", "gran canaria", "lanzarote", "fuerteventura", "la palma", "la gomera", "el hierro"),
        new Rule("Marino", "marine", "Floral", false, "cataluna", "catalunya", "catalonia", "barcelona", "girona", "gerona", "tarragona", "lleida", "lerida"),
        new Rule("Floral", "meadow", "Marino", false, "andorra"),
        new Rule("Marino", "marine", "", true, "andalucia", "madrid", "valencia", "comunidad valenciana", "galicia", "pais vasco", "euskadi", "asturias", "cantabria", "murcia", "extremadura", "castilla", "castilla-la mancha", "navarra", "la rioja", "baleares", "illes balears", "balears", "mallorca", "ibiza", "menorca", "ceuta", "melilla", "fuengirola", "malaga", "marbella", "sevilla", "cadiz", "granada", "cordoba", "zaragoza", "aragon", "alicante", "bilbao", "vigo", "coruna", "mieres"),
        new Rule("Continental", "continental", "Floral", false, "bayern", "bavaria", "baviera", "munchen", "munich", "nurnberg", "nuremberg", "augsburg", "regensburg", "wurzburg", "passau", "brand"),
        new Rule("Floral", "meadow", "Continental", false, "baden-wurttemberg", "baden wuerttemberg", "stuttgart", "freiburg", "karlsruhe", "heidelberg", "saarland", "rheinland-pfalz"),
        new Rule("Continental", "continental", "", true, "berlin", "hamburg", "hamburgo", "bremen", "niedersachsen", "hannover", "hildesheim", "nordrhein-westfalen", "koln", "cologne", "dusseldorf", "dortmund", "essen", "frankfurt", "hessen", "sachsen", "dresden", "leipzig", "schleswig-holstein", "brandenburg", "thuringen", "mecklenburg"),
        new Rule("Continental", "continental", "Floral", false, "hauts-de-france", "lille", "grand est", "strasbourg", "estrasburgo", "alsace", "metz"),
        new Rule("Tundra", "tundra", "", true, "hokkaido", "sapporo", "hakodate", "asahikawa", "aomori", "kuroishi", "hirosaki", "hachinohe", "reykjavik", "reikiavik", "oslo", "bergen", "stavanger", "trondheim", "vestland"),
        new Rule("Monzón", "monsoon", "", true, "okinawa", "naha", "ishigaki", "taipei", "hong kong", "new territories", "bangkok", "manila"),
        new Rule("Oriental", "elegant", "", true, "tokyo", "tokio", "osaka", "kyoto", "kioto", "yokohama", "nagoya", "fukuoka", "hiroshima", "sendai", "kobe", "chiba", "saitama", "kanagawa", "aichi", "toyota", "kasugai", "hyogo", "shizuoka", "nara", "niigata", "nagasaki", "kumamoto", "koshi", "okayama", "kurashiki", "ibaraki", "mito", "tochigi", "oyama", "tokushima", "iwate", "shizukuishi"),
        new Rule("Océano", "ocean", "", true, "hawaii", "hawai", "honolulu", "maui", "oahu", "kauai", "guam", "saipan", "tahiti"),
        new Rule("Polar", "icy-snow", "Taiga", false, "alaska", "anchorage", "fairbanks", "juneau", "yukon", "nunavut", "northwest territories", "saskatoon", "winnipeg", "manitoba", "saskatchewan"),
        new Rule("Taiga", "polar", "Polar", false, "alberta", "edmonton", "calgary", "medicine hat", "ontario", "toronto", "ottawa", "brockville", "whitby", "quebec", "montreal", "dorval", "british columbia", "vancouver", "coquitlam", "campbell river", "nova scotia", "halifax", "new brunswick", "vasternorrlands", "dalarnas"),
        new Rule("Polar", "icy-snow", "", true, "helsinki", "tampere", "oulu", "rovaniemi", "tromso", "lapland", "laponia"),
        new Rule("Moderno", "modern", "", true, "lake city", "jacksonville", "tallahassee", "gainesville", "brooksville", "north dakota", "south dakota", "pennsylvania", "lititz"),
        new Rule("Isleño", "archipelago", "Moderno", false, "miami", "fort lauderdale", "key west", "naples", "orlando", "tampa", "florida", "puerto rico", "san juan"),
        new Rule("Estepa", "high-plains", "", true, "california", "los angeles", "san francisco", "san diego", "pleasanton", "oregon", "portland", "washington", "seattle", "nevada", "las vegas", "arizona", "phoenix", "utah", "colorado", "denver", "idaho", "montana", "wyoming", "new mexico", "nuevo mexico"),
        new Rule("Estepa", "high-plains", "Solar", false, "tijuana", "mexicali", "baja california", "ciudad juarez", "chihuahua", "sonora", "hermosillo", "san luis potosi"),
        new Rule("Moderno", "modern", "", true, "texas", "dallas", "houston", "austin", "san antonio", "illinois", "chicago", "ohio", "georgia", "atlanta", "virginia", "maryland", "baltimore", "north carolina", "south carolina", "tennessee", "kentucky", "alabama", "louisiana", "missouri", "indiana", "kansas", "oklahoma", "iowa", "arkansas", "mississippi", "nebraska"),
        new Rule("Taiga", "polar", "Moderno", false, "new york", "nueva york", "massachusetts", "boston", "peabody", "maine", "camden", "vermont", "new hampshire", "connecticut", "rhode island", "michigan", "livonia", "minnesota", "wisconsin", "philadelphia", "pittsburgh", "new jersey"),
        new Rule("Jungla", "jungle", "", true, "amazonas", "manaus", "para", "belem", "roraima", "amapa", "acre", "bogota", "medellin", "jakarta", "bali"),
        new Rule("Pantano", "savanna", "", true, "sao paulo", "rio de janeiro", "minas gerais", "belo horizonte", "brasilia", "bahia", "salvador", "ceara", "curitiba", "parana", "porto alegre", "rio grande do sul", "fortaleza", "recife", "pernambuco", "santa catarina", "goias", "lima"),
        new Rule("Solar", "sun", "", true, "darwin", "northern territory", "cairns", "townsville", "monterrey", "cancun", "cdmx", "ciudad de mexico", "san salvador"),
        new Rule("Isleño", "archipelago", "Oasis", false, "cape town", "ciudad del cabo", "western cape", "eastern cape"),
        new Rule("Oasis", "river", "", true, "johannesburg", "sydney", "sidney", "melbourne", "brisbane", "perth", "adelaide", "canberra", "hobart", "new south wales", "victoria", "western australia", "south australia", "tasmania", "queensland", "cairo", "el cairo", "casablanca", "erongo"),
        new Rule("Taiga", "polar", "", true, "patagonia", "ushuaia", "punta arenas", "tierra del fuego", "saint petersburg", "san petersburgo"),
        new Rule("Continental", "continental", "Monzón", false, "new delhi", "delhi", "mumbai", "rajasthan", "gujarat"),
        new Rule("Desierto", "sandstorm", "", true, "dubai", "abu dhabi"),
        new Rule("Vergel", "garden", "", true, "london", "londres", "manchester", "dublin", "auckland", "wellington", "england", "inglaterra", "scotland", "escocia", "wales", "gales"),
        new Rule("Floral", "meadow", "", true, "paris", "ile-de-france", "lyon", "auvergne", "occitanie", "toulouse", "bordeaux", "nouvelle-aquitaine", "marseille", "provence", "nice", "niza", "bretagne", "normandie", "loire", "bourgogne", "bourgogne-franche"),
        new Rule("Floral", "meadow", "Marino", false, "lombardia", "milano", "milan", "piemonte", "torino", "turin", "veneto", "venezia", "venecia", "trentino", "alto adige", "liguria", "genova", "valle d aosta"),
        new Rule("Marino", "marine", "", true, "roma", "rome", "lazio", "napoli", "napoles", "campania", "sicilia", "palermo", "catania", "sardegna", "cerdena", "puglia", "calabria", "toscana", "firenze", "florencia", "bologna", "emilia-romagna"),
        new Rule("Continental", "continental", "", true, "amsterdam", "brussels", "bruselas", "warsaw", "varsovia", "prague", "praga", "copenhagen", "copenhague", "kyiv", "seoul", "seul", "busan", "buenos aires", "montevideo"),
        new Rule("Taiga", "polar", "Polar", false, "stockholm", "estocolmo", "gothenburg"),
        new Rule("Continental", "continental", "Polar / Taiga", false, "moscow", "moscu"),
    };

    /** Broad country-level rules used ONLY when no subregion/city/state matched */
    private static final Rule[] COUNTRY_RULES = new Rule[] {
        new Rule("Tundra", "tundra", "", true, "iceland", "islandia", "greenland", "groenlandia"),
        new Rule("Polar", "icy-snow", "", true, "finland", "finlandia"),
        new Rule("Monzón", "monsoon", "", true, "india", "taiwan", "thailand", "tailandia", "vietnam", "philippines", "filipinas", "bangladesh", "myanmar", "cambodia", "laos", "nepal", "sri lanka"),
        new Rule("Océano", "ocean", "", true, "fiji", "fiyi", "reunion", "mauritius", "maldives"),
        new Rule("Jungla", "jungle", "", true, "colombia", "venezuela", "ecuador", "panama", "costa rica", "singapore", "singapur", "malaysia", "malasia", "indonesia", "kenya", "kenia", "nigeria", "ghana", "uganda", "tanzania"),
        new Rule("Pantano", "savanna", "", true, "peru", "bolivia", "paraguay"),
        new Rule("Solar", "sun", "", true, "mexico", "mejico", "guatemala", "el salvador", "honduras", "nicaragua", "belize", "madagascar", "zimbabwe", "mozambique", "zambia", "botswana"),
        new Rule("Isleño", "archipelago", "Oasis", false, "south africa", "sudafrica"),
        new Rule("Oasis", "river", "", true, "australia", "egypt", "egipto", "morocco", "marruecos", "algeria", "argelia", "tunisia", "tunez", "libya", "namibia"),
        new Rule("Taiga", "polar", "", true, "estonia", "latvia", "letonia", "lithuania", "lituania", "belarus", "bielorrusia"),
        new Rule("Continental", "continental", "Monzón", false, "pakistan"),
        new Rule("Desierto", "sandstorm", "", true, "united arab emirates", "emiratos arabes", "saudi arabia", "arabia saudi", "qatar", "oman", "kuwait", "israel", "jordan", "jordania"),
        new Rule("Vergel", "garden", "", true, "united kingdom", "reino unido", "ireland", "irlanda", "new zealand", "nueva zelanda"),
        new Rule("Floral", "meadow", "", true, "switzerland", "suiza", "schweiz", "austria", "osterreich", "luxembourg", "luxemburgo", "monaco"),
        new Rule("Marino", "marine", "", true, "portugal", "greece", "grecia", "croatia", "croacia", "hungary", "hungria", "romania", "rumania", "bulgaria", "chile", "serbia", "slovenia", "eslovenia", "albania", "montenegro", "bosnia"),
        new Rule("Continental", "continental", "", true, "netherlands", "paises bajos", "holanda", "belgium", "belgica", "poland", "polonia", "denmark", "dinamarca", "czech", "chequia", "republica checa", "slovakia", "eslovaquia", "ukraine", "ucrania", "south korea", "corea del sur", "korea", "argentina", "uruguay"),
        new Rule("Isleño", "archipelago", "", true, "cuba", "dominican republic", "republica dominicana", "jamaica", "bahamas", "barbados", "aruba", "caribbean", "caribe"),
        new Rule("Marino", "marine", "Floral / Oasis", false, "espana", "spain"),
        new Rule("Continental", "continental", "Floral", false, "alemania", "germany", "deutschland"),
        new Rule("Floral", "meadow", "Continental / Marino", false, "francia", "france"),
        new Rule("Marino", "marine", "Floral", false, "italia", "italy"),
        new Rule("Oriental", "elegant", "Tundra / Monzón", false, "japon", "japan", "nippon"),
        new Rule("Moderno", "modern", "Estepa / Taiga / Isleño", false, "estados unidos", "united states", "usa", "ee uu"),
        new Rule("Taiga", "polar", "Polar", false, "canada", "suecia", "sweden"),
        new Rule("Tundra", "tundra", "Polar", false, "noruega", "norway"),
        new Rule("Pantano", "savanna", "Jungla", false, "brasil", "brazil"),
        new Rule("Continental", "continental", "Polar / Taiga", false, "rusia", "russia"),
        new Rule("Estepa", "high-plains", "Marino", false, "turquia", "turkey"),
    };

    private PostcardVivillonResolver() {}

    public static void scanBitmap(Bitmap bmp, Callback callback) {
        scanBitmap(null, bmp, callback);
    }

    public static void scanBitmap(Context ctx, Bitmap bmp, Callback callback) {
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
                    callback.onResult(parse(ctx, raw));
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

    private static Rule matchBestInArray(String nLoc, Rule[] list) {
        Rule best = null;
        int bestLen = 0;
        for (Rule r : list) {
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

    private static Rule matchBestRule(String text) {
        String nLoc = " " + norm(text) + " ";
        Rule sub = matchBestInArray(nLoc, SUBREGION_RULES);
        if (sub != null) return sub;
        return matchBestInArray(nLoc, COUNTRY_RULES);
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

            String plain = norm(locationText);
            if (!plain.isEmpty()) {
                String plainHit = map.optString(plain, "");
                if (!plainHit.isEmpty()) return plainHit;
            }

            // Check region/prefecture suffix when the postcard has "City, Prefecture, Country"
            String[] commaParts = key.split(",");
            if (commaParts.length >= 2) {
                StringBuilder suffix = new StringBuilder();
                for (int i = 1; i < commaParts.length; i++) {
                    String part = commaParts[i].trim();
                    if (part.isEmpty()) continue;
                    if (suffix.length() > 0) suffix.append(", ");
                    suffix.append(part);
                }
                String suffixKey = suffix.toString();
                if (suffixKey.length() >= 5) {
                    String suffixHit = map.optString(suffixKey, "");
                    if (!suffixHit.isEmpty()) return suffixHit;
                    String suffixPlain = norm(suffixKey);
                    String suffixPlainHit = map.optString(suffixPlain, "");
                    if (!suffixPlainHit.isEmpty()) return suffixPlainHit;
                }
            }

            // Match longest learned override key cleanly contained as a phrase inside this location
            // (e.g. saved "aomori, japon" matches "hirosaki, aomori, japon" or "aomori-shi, aomori, japon")
            String paddedPlain = " " + plain + " ";
            String bestPat = "";
            int bestLen = 0;
            java.util.Iterator<String> it = map.keys();
            while (it.hasNext()) {
                String k = it.next();
                String nk = norm(k);
                if (nk.length() < 5) continue;
                if (paddedPlain.contains(" " + nk + " ") && nk.length() > bestLen) {
                    String val = map.optString(k, "");
                    if (!val.isEmpty()) {
                        bestLen = nk.length();
                        bestPat = val;
                    }
                }
            }
            return bestPat;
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

        // 1. Prefer comma-containing location line, joining wrapped continuation lines
        //    (handles ML Kit misreading trailing ',' as '.' or wrapping "Estados\nUnidos", "British\nColumbia, Canada", etc.)
        int searchStart = greetCleanIdx >= 0 ? greetCleanIdx : 0;
        for (int pass = 0; pass < 2 && locationText.isEmpty(); pass++) {
            int startIdx = pass == 0 ? searchStart : 0;
            for (int i = startIdx; i < cleanLines.size(); i++) {
                if (cleanLines.get(i).contains(",")) {
                    String loc = cleanLines.get(i);
                    int end = i;
                    while (end + 1 < cleanLines.size() && end < i + 2) {
                        String nextLine = cleanLines.get(end + 1);
                        boolean endsWithSep = loc.endsWith(",") || loc.endsWith(".") || loc.endsWith("-");
                        String nNext = norm(nextLine);
                        boolean looksLikeGeoContinuation =
                            nextLine.contains(",")
                            || nextLine.contains(" ")
                            || matchBestRule(nextLine) != null
                            || nNext.equals("unidos")
                            || nNext.equals("states")
                            || nNext.equals("columbia")
                            || nNext.equals("kong")
                            || nNext.equals("salvador")
                            || nNext.equals("mancha")
                            || nNext.equals("dakota")
                            || nNext.equals("carolina")
                            || nNext.equals("potosi")
                            || nNext.equals("comte")
                            || nNext.equals("balears")
                            || nNext.equals("baleares")
                            || nNext.equals("autonoma");
                        if (!endsWithSep && !looksLikeGeoContinuation) break;
                        // Avoid swallowing a single-word sender handle when the current line didn't end with separator
                        if (
                            !endsWithSep
                            && !nextLine.contains(" ")
                            && !nextLine.contains(",")
                            && matchBestRule(nextLine) == null
                            && !looksLikeGeoContinuation
                        ) {
                            break;
                        }
                        if (loc.endsWith(".")) {
                            loc = loc.substring(0, loc.length() - 1) + ",";
                        }
                        loc = loc + " " + nextLine;
                        end++;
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
