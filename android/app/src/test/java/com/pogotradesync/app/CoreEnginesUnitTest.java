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

    @Test
    public void testPumpkabooGourgeistAndLycanrocFormInference() {
        java.util.List<ShowcaseCalculator.SpeciesSize> pumpkabooForms = java.util.Arrays.asList(
            new ShowcaseCalculator.SpeciesSize(710, "small", "Pumpkaboo Pequeño", 0.3, 3.5, 1.3333, "ghost", "grass"),
            new ShowcaseCalculator.SpeciesSize(710, "average", "Pumpkaboo Normal", 0.4, 5.0, 1.25, "ghost", "grass"),
            new ShowcaseCalculator.SpeciesSize(710, "large", "Pumpkaboo Grande", 0.5, 7.5, 1.2, "ghost", "grass"),
            new ShowcaseCalculator.SpeciesSize(710, "super", "Pumpkaboo Extragrande", 0.8, 15.0, 1.0, "ghost", "grass")
        );
        ShowcaseCalculator.SpeciesSize pSuper = ShowcaseCalculator.inferFormByMeasurementsFromList(
            pumpkabooForms.get(0), pumpkabooForms, 0.82, 15.6, true
        );
        assertEquals("super", pSuper.formId);

        ShowcaseCalculator.SpeciesSize pAvg = ShowcaseCalculator.inferFormByMeasurementsFromList(
            pumpkabooForms.get(0), pumpkabooForms, 0.41, 5.1, false
        );
        assertEquals("average", pAvg.formId);

        // Lycanroc Midday (0.8m) vs Midnight (1.1m), both pure Rock
        ShowcaseCalculator.SpeciesSize midday =
            new ShowcaseCalculator.SpeciesSize(745, "midday", "Lycanroc Diurno", 0.8, 25.0, 1.75, "rock", "");
        ShowcaseCalculator.SpeciesSize midnight =
            new ShowcaseCalculator.SpeciesSize(745, "midnight", "Lycanroc Nocturno", 1.1, 25.0, 1.75, "rock", "");
        ShowcaseCalculator.SpeciesSize inferredLycan = ShowcaseCalculator.inferFormByMeasurementsFromList(
            midday, java.util.Arrays.asList(midday, midnight), 1.78, 39.0, true
        );
        assertEquals("midnight", inferredLycan.formId);
    }

    @Test
    public void testBewearFuzzyOcrSpeechBubbleAndSubOneKgMiniorWeight() {
        ShowcaseCalculator.SpeciesSize bewear =
            new ShowcaseCalculator.SpeciesSize(760, "Bewear", 2.1, 135.0, 1.75);
        java.util.List<ShowcaseCalculator.SpeciesSize> catalog = java.util.Collections.singletonList(bewear);
        java.util.Map<String, ShowcaseCalculator.SpeciesSize> byNorm = new java.util.HashMap<>();
        byNorm.put(bewear.normalized, bewear);

        assertEquals(760, PokemonScreenOcr.matchFromSpeechBubbleInCatalog(
            "Este Bewear fue capturado el 12/11/2026", catalog, catalog, byNorm
        ).dexId);
        assertEquals(760, PokemonScreenOcr.matchFromSpeechBubbleInCatalog(
            "Tu Bewear es muy grande", catalog, catalog, byNorm
        ).dexId);
        // ML Kit confusion vv -> w and e -> c
        assertEquals(760, PokemonScreenOcr.matchFromSpeechBubbleInCatalog(
            "Este Bevvear fue atrapado en Madrid", catalog, catalog, byNorm
        ).dexId);
        assertEquals(760, ShowcaseCalculator.matchOcrNameFromCatalog(
            "Bcwear", catalog, catalog, byNorm
        ).dexId);

        // Minior Core Form (< 1 kg weights)
        assertEquals(0.30, PokemonScreenOcr.parseWeightKgToken("0,30kg"), 0.001);
        assertEquals(0.05, PokemonScreenOcr.parseWeightKgToken("0.05 kg"), 0.001);
        assertEquals(0.01, PokemonScreenOcr.parseWeightKgToken("0,01kg"), 0.001);
        assertEquals(0.28, PokemonScreenOcr.parseWeightKgToken(",28kg"), 0.001);
    }

    @Test
    public void testCatchBetaFixedLevels15_20_25AndMasterBallAlert() {
        CatchIvEstimator.CombatStats rayquaza =
            new CatchIvEstimator.CombatStats(384, "Rayquaza", 284, 170, 213, 0.02);

        // Lv. 20 Raid 100% = 2191 CP -> guaranteedHundo!
        CatchIvEstimator.EstimateResult lv20Hundo =
            CatchIvEstimator.estimateFixedLevelStats(rayquaza, 2191, 20, 10);
        assertTrue(lv20Hundo.valid);
        assertTrue(lv20Hundo.guaranteedHundo);
        assertEquals(100, lv20Hundo.minIvPct);
        assertEquals(100, lv20Hundo.maxIvPct);

        // Lv. 25 Weather-boosted Raid 100% = 2739 CP -> guaranteedHundo!
        CatchIvEstimator.EstimateResult lv25Hundo =
            CatchIvEstimator.estimateFixedLevelStats(rayquaza, 2739, 25, 10);
        assertTrue(lv25Hundo.valid);
        assertTrue(lv25Hundo.guaranteedHundo);

        // Lv. 15 Research 100% = 1643 CP -> guaranteedHundo!
        int cp15Hundo = CatchIvEstimator.computeCp(rayquaza, 15, 15, 15, 0.51739395);
        CatchIvEstimator.EstimateResult lv15Hundo =
            CatchIvEstimator.estimateFixedLevelStats(rayquaza, cp15Hundo, 15, 10);
        assertTrue(lv15Hundo.valid);
        assertTrue(lv15Hundo.guaranteedHundo);
    }

    @Test
    public void testTelemetryNicknameFilterAndTop5StoreEvaluation() {
        assertFalse(TelemetryLogger.shouldIncludePriorNickname("Chatot", "Chatot"));
        assertTrue(TelemetryLogger.shouldIncludePriorNickname("XXL 1050", "Chatot"));

        String lineSame = TelemetryLogger.buildJsonLine(
            1000L, "xxl", 441, "Chatot", "", 0.85, 3.2, "12/13/14", "1050 pts", true, "Chatot", null
        );
        assertFalse(lineSame.contains("priorNick"));

        String lineCustom = TelemetryLogger.buildJsonLine(
            1000L, "xxl", 441, "Chatot", "", 0.85, 3.2, "12/13/14", "1050 pts", true, "XXL 1050", null
        );
        assertTrue(lineCustom.contains("\"priorNick\":\"XXL 1050\""));

        // Circular buffer limit
        java.util.List<String> many = new java.util.ArrayList<>();
        for (int i = 0; i < 600; i++) many.add("{\"i\":" + i + "}");
        java.util.List<String> trimmed = TelemetryLogger.trimLinesToLimits(many, 500, 1_048_576);
        assertEquals(500, trimmed.size());

        // Top 5 evaluation
        java.util.List<Integer> top5 = java.util.Arrays.asList(1120, 1090, 1060, 1040, 1010);
        OverlayTop5Store.EvalResult enters = OverlayTop5Store.evaluate(top5, 1075);
        assertTrue(enters.entersTop5);
        assertEquals(3, enters.rank);
        OverlayTop5Store.EvalResult lower = OverlayTop5Store.evaluate(top5, 980);
        assertFalse(lower.entersTop5);
        assertEquals(1010, lower.fifthScore);
    }

    @Test
    public void testUpdateCheckWorkerParsingAndCadence() {
        assertEquals(15L * 60L * 1000L, UpdateCheckWorker.JOB_INTERVAL_MS);
        assertEquals(20L * 60L * 1000L, UpdateCheckWorker.CHECK_INTERVAL_MS);

        String sampleJson =
            "{\"versionName\":\"3.1.1\",\"versionCode\":27,\"releaseNotes\":\"Avisos en segundo plano mejorados\"}";
        UpdateCheckWorker.ParsedRelease rel = UpdateCheckWorker.parseRemoteVersionJson(sampleJson);
        assertNotNull(rel);
        assertEquals(27, rel.versionCode);
        assertEquals("3.1.1", rel.versionName);
        assertTrue(UpdateCheckWorker.isRemoteNewer(rel, 26, "3.1.0"));
        assertFalse(UpdateCheckWorker.isRemoteNewer(rel, 27, "3.1.1"));
    }

    @Test
    public void testNicknamedLycanrocMidnightNeverMisreadAsRockruff() {
        ShowcaseCalculator.SpeciesSize rockruff =
            new ShowcaseCalculator.SpeciesSize(744, "", "Rockruff", 0.5, 9.2, 1.75, "rock", "");
        ShowcaseCalculator.SpeciesSize lycanrocMidday =
            new ShowcaseCalculator.SpeciesSize(745, "midday", "Lycanroc Diurno", 0.8, 25.0, 1.75, "rock", "");
        ShowcaseCalculator.SpeciesSize lycanrocMidnight =
            new ShowcaseCalculator.SpeciesSize(745, "midnight", "Lycanroc Nocturno", 1.1, 25.0, 1.75, "rock", "");

        java.util.List<ShowcaseCalculator.SpeciesSize> family =
            java.util.Arrays.asList(rockruff, lycanrocMidday, lycanrocMidnight);
        java.util.Map<String, ShowcaseCalculator.SpeciesSize> byNorm = new java.util.HashMap<>();
        byNorm.put("rockruff", rockruff);
        byNorm.put("lycanroc", lycanrocMidday);

        // Bare Candy line "ROCKRUFF" must NEVER match as an appraisal speech bubble!
        assertNull(PokemonScreenOcr.matchFromSpeechBubbleInCatalog("ROCKRUFF", family, family, byNorm));
        assertNull(PokemonScreenOcr.matchFromSpeechBubbleInCatalog("CARAMELOS ROCKRUFF", family, family, byNorm));

        // Nicknamed Lycanroc Midnight (1.83m / 38.88kg / XXL / ROCA) inferred cleanly from Rockruff candy hint
        ShowcaseCalculator.SpeciesSize inferred = ShowcaseCalculator.inferFamilyStageFromCandidates(
            rockruff,
            family,
            1.83,
            38.88,
            true,
            java.util.Collections.singletonList("rock")
        );
        assertEquals(745, inferred.dexId);
        assertEquals("midnight", inferred.formId);

        // Score for 1.83m / 38.88kg / XXL on Lycanroc Midnight must land right in ~1050-1120 (never 2128!)
        ShowcaseCalculator.ScoreResult score =
            ShowcaseCalculator.calculate(inferred, 1.83, 38.88, 12, 12, 12, true, false);
        assertTrue("Expected ~1050-1120 pts, got " + score.exactPoints,
            score.exactPoints >= 1050 && score.exactPoints <= 1120);
    }

    @Test
    public void testTelemetryAuditOcrFixesV316() {
        // 1. CP OCR confusions ("tpC877", "PČ1205") must parse cleanly
        assertEquals(Integer.valueOf(877), PokemonScreenOcr.parseCpFromLine("tpC877"));
        assertEquals(Integer.valueOf(1205), PokemonScreenOcr.parseCpFromLine("PČ1205"));
        assertEquals(Integer.valueOf(1500), PokemonScreenOcr.parseCpFromLine("PC 1500"));

        // 2. Team leader greeting with a trainer name similar to Blitzle must NEVER match Blitzle
        ShowcaseCalculator.SpeciesSize blitzle =
            new ShowcaseCalculator.SpeciesSize(522, "", "Blitzle", 0.8, 29.8, 1.75, "electric", "");
        ShowcaseCalculator.SpeciesSize lycanroc =
            new ShowcaseCalculator.SpeciesSize(745, "midnight", "Lycanroc", 1.1, 25.0, 1.75, "rock", "");
        java.util.List<ShowcaseCalculator.SpeciesSize> catalog = java.util.Arrays.asList(blitzle, lycanroc);
        java.util.Map<String, ShowcaseCalculator.SpeciesSize> byNorm = new java.util.HashMap<>();
        byNorm.put("blitzle", blitzle);
        byNorm.put("lycanroc", lycanroc);

        assertNull(
            PokemonScreenOcr.matchFromSpeechBubbleInCatalog(
                "¡Hola, Blitzal! Vamos a echar un vistazo a tu XXL",
                catalog,
                catalog,
                byNorm
            )
        );

        // 3. Merged glitched Spanish appraisal phrase ("EsteLycansosifue atrapado...") must match Lycanroc
        ShowcaseCalculator.SpeciesSize merged =
            PokemonScreenOcr.matchFromSpeechBubbleInCatalog(
                "EsteLycansosifue atrapado el 10/01/2024",
                catalog,
                catalog,
                byNorm
            );
        assertNotNull(merged);
        assertEquals(745, merged.dexId);
    }
}
