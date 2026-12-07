package com.pogotradesync.app;

import static org.junit.Assert.*;
import org.junit.Test;

/**
 * Native Android JVM unit tests verifying core calculation & OCR helper engines
 * (runs via `./gradlew testSideloadDebugUnitTest`).
 */
public class CoreEnginesUnitTest {

    @Test
    public void testOcrDigitNormalization() {
        assertEquals("0,67", PokemonScreenOcr.normalizeOcrDigits("O,67"));
        assertEquals("385", PokemonScreenOcr.normalizeOcrDigits("38S"));
        assertEquals("12,50", PokemonScreenOcr.normalizeOcrDigits("I2,5o"));
        assertEquals("100", PokemonScreenOcr.normalizeOcrDigits("lOO"));
        assertEquals("", PokemonScreenOcr.normalizeOcrDigits(null));
    }

    @Test
    public void testShowcaseDuraludonExactIntegerHeightAndAlolaExeggutor() {
        ShowcaseCalculator.SpeciesSize duraludon =
            new ShowcaseCalculator.SpeciesSize(884, "Duraludon", 1.8, 40.0, 1.75);
        ShowcaseCalculator.ScoreResult res =
            ShowcaseCalculator.calculate(duraludon, 2.0, 50.63, 11, 10, 11, true, false);
        assertTrue("Expected positive XXL score", res.exactPoints > 700 && res.exactPoints < 1100);
        assertEquals(178, res.xxlBonus);

        ShowcaseCalculator.SpeciesSize exeggutorAlola =
            new ShowcaseCalculator.SpeciesSize(103, "Exeggutor de Alola", 10.9, 415.6, 1.75);
        ShowcaseCalculator.ScoreResult alolaRes =
            ShowcaseCalculator.calculate(exeggutorAlola, 16.5, 600.0, 15, 15, 15, true, false);
        assertTrue("Alola Exeggutor score must be realistic", alolaRes.exactPoints > 950 && alolaRes.exactPoints < 1200);
    }

    @Test
    public void testCatchIvEstimatorRayquazaExactRaidCp() {
        CatchIvEstimator.CombatStats rayquaza =
            new CatchIvEstimator.CombatStats(384, "Rayquaza", 284, 170, 213, 0.02);
        // Official Lv. 20 CPM = 0.5974 -> 15/15/15 = 2191 CP
        assertEquals(2191, CatchIvEstimator.computeCp(rayquaza, 15, 15, 15, 0.5974));
        // Official Lv. 25 CPM = 0.667934 -> 15/15/15 = 2739 CP
        assertEquals(2739, CatchIvEstimator.computeCp(rayquaza, 15, 15, 15, 0.667934));
    }

    @Test
    public void testPvpQuickRankAzumarillRankOne() {
        CatchIvEstimator.CombatStats azumarill =
            new CatchIvEstimator.CombatStats(184, "Azumarill", 112, 152, 225, 0.2);
        PvpQuickRank.QuickRankResult r1 = PvpQuickRank.evaluate(azumarill, 0, 15, 15, 1500);
        assertNotNull(r1);
        assertEquals(1, r1.rank);
        assertEquals(100.0, r1.statProductPct, 0.1);
        assertTrue("CP must stay <= 1500", r1.finalCp <= 1500 && r1.finalCp >= 1495);

        PvpQuickRank.QuickRankResult hundo = PvpQuickRank.evaluate(azumarill, 15, 15, 15, 1500);
        assertNotNull(hundo);
        assertTrue("15/15/15 should rank worse than 0/15/15 in Great League", hundo.rank > 500);
    }

    @Test
    public void testOverlayScanHistoryBoundedAndDeduplicated() {
        OverlayScanHistory hist = new OverlayScanHistory();
        hist.record("IV", "Pikachu · IV 13/13/11");
        hist.record("IV", "Pikachu · IV 13/13/11"); // consecutive duplicate ignored
        assertEquals(1, hist.size());

        for (int i = 0; i < 15; i++) {
            hist.record("XXL", "Mon" + i + " · 900 pts");
        }
        assertEquals(10, hist.size());
        assertTrue(hist.getAll().get(0).summary.contains("Mon14"));
    }

    @Test
    public void testUpdateCheckWorkerManifestParser() {
        UpdateCheckWorker.ParsedRelease parsed = UpdateCheckWorker.parseRemoteVersionJson(
            "{\"versionCode\":20,\"versionName\":\"3.0.2\",\"releaseNotes\":\"Mejoras\"}"
        );
        assertNotNull(parsed);
        assertEquals(20, parsed.versionCode);
        assertEquals("3.0.2", parsed.versionName);
        assertEquals("Mejoras", parsed.releaseNotes);
        assertNull(UpdateCheckWorker.parseRemoteVersionJson("{}"));

        UpdateCheckWorker.ParsedRelease gh = UpdateCheckWorker.parseGithubReleaseJson(
            "{\"tag_name\":\"v3.0.6\",\"body\":\"- Nuevo: icono original\\n- Arreglo: avisos\"}"
        );
        assertNotNull(gh);
        assertEquals("3.0.6", gh.versionName);
        assertTrue(gh.releaseNotes.contains("icono original"));
        assertTrue(UpdateCheckWorker.isRemoteNewer(gh, 23, "3.0.5"));
        assertFalse(UpdateCheckWorker.isRemoteNewer(gh, 24, "3.0.6"));
        assertTrue(UpdateCheckWorker.compareSemver("3.0.10", "3.0.9") > 0);
    }

    @Test
    public void testShowcaseExactMultipliersAndOcrRegionalTypeRefinement() {
        // Ninetales uses Game Master xxlMultiplier = 2.0 (2.14m / 38.17kg / IV 14-13-13 -> ~1116 pts, NOT 1240!)
        ShowcaseCalculator.SpeciesSize ninetales =
            new ShowcaseCalculator.SpeciesSize(38, "Ninetales", 1.1, 19.9, 2.0, "fire", "");
        ShowcaseCalculator.ScoreResult ntRes =
            ShowcaseCalculator.calculate(ninetales, 2.14, 38.17, 14, 13, 13, true, true, false);
        assertTrue("Ninetales must be ~1116 pts, got " + ntRes.exactPoints, ntRes.exactPoints >= 1114 && ntRes.exactPoints <= 1118);

        // OCR reads "SINIESTRO / NORMAL" -> refines Kanto Raticate (18.5kg) to Alolan Raticate (25.5kg)
        java.util.List<String> ocrTypes = PokemonScreenOcr.extractTypesFromLine("SINIESTRO / NORMAL");
        assertEquals(2, ocrTypes.size());
        assertTrue(ocrTypes.contains("dark"));
        assertTrue(ocrTypes.contains("normal"));

        ShowcaseCalculator.SpeciesSize raticateKanto =
            new ShowcaseCalculator.SpeciesSize(20, "Raticate", 0.7, 18.5, 1.75, "normal", "");
        ShowcaseCalculator.SpeciesSize raticateAlola =
            new ShowcaseCalculator.SpeciesSize(20, "Raticate de Alola", 0.7, 25.5, 1.75, "dark", "normal");
        ShowcaseCalculator.SpeciesSize refined = ShowcaseCalculator.refineByOcrTypesFromList(
            raticateKanto,
            java.util.Collections.singletonList(raticateAlola),
            ocrTypes
        );
        assertEquals("Raticate de Alola", refined.name);

        ShowcaseCalculator.ScoreResult ratRes =
            ShowcaseCalculator.calculate(refined, 1.13, 42.78, 2, 0, 5, true, true, false);
        assertTrue("Alolan Raticate score must be ~1036 pts, got " + ratRes.exactPoints, ratRes.exactPoints >= 1032 && ratRes.exactPoints <= 1039);
    }
}
