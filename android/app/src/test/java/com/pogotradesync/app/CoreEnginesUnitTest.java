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
    }
}
