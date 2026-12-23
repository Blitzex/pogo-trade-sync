# AGENTS.md — TradeSync PG Engineering Standards

These rules are **binding for v3.0 and every future release or agent session** working on **TradeSync PG**.

## 1. Official Naming Conventions
- **Code language**: All source code, filenames, classes, interfaces, types, variables, and comments in clean, consistent **technical English**.
- **UI language**: All user-facing copy in natural **Spanish**.
- **No legacy or ad-hoc prefixes**: Never reintroduce deprecated prefixes (`Calcy*`, personal presets, hardcoded trainer names, etc.). Every new module must follow the official conventions below.
- **Standard file suffixes**:
  - React panels: `*Panel.tsx`
  - React modals: `*Modal.tsx`
  - Pure domain/calculation engines: `*Engine.ts`
  - Services & orchestration: `*Service.ts`
  - Network/storage providers: `*Provider.ts`
  - Canvas/image/data exporters: `*Exporter.ts`
  - Capacitor Android plugins: `*Plugin.java`
  - Android background/foreground services: `*Service.java`
- **Unified Pokédex identifier**: Always use `dexId` across TypeScript models, engines, storage migrations, and Java code.

## 2. Zero Personal Defaults
- Never embed personal trainer names, real user search filters, personal room codes, or pre-populated Pokémon lists anywhere in source code, UI placeholders, or tests (except developer identity verification hashes/constants where required for Developer Mode).
- Every new trainer profile starts completely empty (`0` Pokémon, blank scanner fields).

## 3. Automatic Cleanup of Old Builds & Update Caches
- Every release build must remove previous APKs from `dist-apk/` so only the active `TradeSync-PG.apk` (or `PoGO-Trade-Sync.apk` compatibility asset) and `version.json` remain.
- `ApkUpdaterPlugin.java` must clear `cache/updates/` on app startup and immediately before starting any new APK download, and reject concurrent downloads.

## 4. Offline-First Dataset Sync & Fallback
- Before compiling any new APK, run `scripts/sync_all_datasets.py` to refresh datasets from official upstream sources (PokeMiners Game Master, Addressable Assets, PokéAPI) into a temporary staging cache and validate integrity before replacing local files.
- If any upstream source is down or invalid, keep the last known valid local dataset intact and log a warning.
- In-app `DataCatalogService` follows strict fallback order: **latest valid cached download → embedded APK datasets**. Never overwrite valid data with malformed payloads.

## 5. Mandatory Performance & Battery Optimization Gate
Before every APK build, verify:
- Immediate `Bitmap.recycle()` after capture/OCR, `VirtualDisplay.setSurface(null)` while idle, and `MediaProjection` + ML Kit recognizer release when the floating overlay closes.
- Zero background polling loops when screen is off or app is backgrounded (`visibilitychange` / Capacitor lifecycle).
- `React.memo`, `useMemo`, `useCallback`, `React.lazy` code-splitting, debounced storage/network writes, and `content-visibility: auto` on large grids.

## 6. Mandatory Full Test Suite & Telemetry/Scanner Audit Gate
- **Pre-Release Scanner & Telemetry Audit (Mandatory):** Before preparing or compiling **every** new TradeSync PG release, run `python3 scripts/pull_telemetry.py` to pull and analyze **all** accumulated scanner telemetry logs (IV, XXL, Captura β, PvP, nickname vs. calculated discrepancies, and OCR failures) and open bug reports from the server, fix any detected recurring OCR/scanner inaccuracies or edge cases before cutting the release, and **delete the already-analyzed records** via `python3 scripts/pull_telemetry.py --purge-up-to <max_id>` so future audits only inspect fresh scans.
- Run both `npm test` (Vitest) and `./gradlew testSideloadDebugUnitTest` (or `./gradlew testDebugUnitTest`) covering all engines, migrations, UI flows, and Android calculators.
- **Never compile or publish an APK if any test fails.**

## 7. Synchronized & Concise Documentation (Every Release & Patch)
- On **every** update (major, minor, or patch `x.y.z`), update `README.md` and `dist-apk/version.json` with the real shipped changes and push the updated `README.md` to the repository before closing the release. **Never bump `dist-apk/version.json` until the release APK is actually compiled and published** (otherwise OTA notifications fire early with a 404 download URL).
- **Synchronized Android + iOS Release Parity (Mandatory):** Never publish UI or code changes exclusively to the iPhone web (`gh-pages`) leaving Android behind. App releases must always ship **simultaneously on both Android and iPhone** when the user explicitly requests a build/release (only pure live-data updates in the server catalog push independently without changing the app version).
- **Concise, zero-repetition release notes**: GitHub Release bodies, `dist-apk/version.json` (`highlights`), and `README.md` entries must be short, clear, single-pass bullet points (`- Categoría: cambio conciso`). Never repeat the same change in an intro summary paragraph and again in bullets or across multiple sections.

## 8. Visual Design Flexibility & Consistency
- Navigation and layout may evolve to accommodate new tools, while preserving **≥80% of the core visual identity**: Pokémon HOME-inspired 3-column grid structure, Lujo/Honor surfaces adapted to the trainer's Team color (`Sabiduría`, `Valor`, `Instinto`), and the unified bottom navigation bar.
- **Unified Pokédex Collection Architecture (Mandatory):** Every Pokédex-style collection screen (`Cienes`, `Shinies`, `Shundos`, `0% Nundos`, `Formas`) **must** share the exact same regional classification engine (`classifyDexEntryRegionalStatus` + `isNoteForRegion`) so regional variants (`//alola`, `//galar`, `//hisui`, `//paldea`) appear and count under their destination region (`+N reg.`) instead of their native dex region, and **must** share the exact same compact card header (`● N.° 0001` + compact check icon, never redundant text badges that clip or overlap dex numbers).
- **Multi-Device Safe-Area & 3-Button Navigation Bar Adaptability:** Both the web UI and native Android floating overlay **must** respect `safe-area-inset-*` and Android `WindowInsets` (`navigationBars` + `displayCutout`) so devices with classic 3-button navigation bars, gesture pills, or camera cutouts never experience overlapping controls or clipped content.

## 9. Mandatory Tutorial & Delta Synchronization Rule
- Any UI change, relocated control, or new feature shipped in future releases **must** update the corresponding section tutorial in `src/features/tutorials/tutorialCatalog.ts`, bump that section's `version`, and register the new/modified step with `sinceVersion` so existing users receive a concise delta notice instead of repeating the full tutorial.

## 10. Dedicated Server & Private Accounts (Active Since v3.1.4)
- Public Nostr relays are **permanently retired** and must never be reintroduced. All room sync, profiles, Vivillon directory, live catalogs, telemetry, and bug reports run exclusively on the dedicated Cloudflare Workers + D1 backend via `CustomServerBackendProvider`.
- Every trainer profile is secured by an authenticated username + password account (`accountAuthService.ts`) with an end-to-end AES-256-GCM encrypted cloud vault. Keep internal server URLs, endpoints, database schemas, and crypto implementation details **out of `README.md` and public GitHub Release notes**.
- **Mandatory Client ↔ Server Synchronization:** Any client change that introduces or alters endpoints, custom HTTP headers (`Access-Control-Allow-Headers` / `Access-Control-Expose-Headers`), D1 schema tables, or JSON contracts **must** be updated, deployed (`wrangler d1 execute` + `wrangler deploy`), and live-verified (including a real `OPTIONS` CORS preflight check from `Origin: https://localhost`) in the exact same turn before finishing or compiling an APK.
- For every future version after `v3.0.0`, before compiling the APK, explicitly ask the developer (`Blitzex`) which new features should be enabled for all users and which should stay behind Developer Mode Feature Flags for staging tests.

## 11. Roadmap Milestones
- **v3.5.0 — iPhone / iOS Compatibility & Unified Live Catalog (Shipped):**
  - Installable Safari PWA (`https://blitzex.github.io/pogo-trade-sync/`) + `@capacitor/ios` target sharing the exact same dedicated backend, accounts, friends, and encrypted rooms.
  - **Strict platform isolation (`isIOSPlatform()`):** Android remains 100% intact with zero feature cuts. On iOS, IV/XXL scanning uses client-side Canvas screenshot import (`screenshotScannerEngine.ts`) + Web Share Target (`manifest.webmanifest`) and serves **iOS-specific tutorials** (`platform: 'ios'` in `tutorialCatalog.ts`).
  - **Unified Auto-Updating Live Catalog (`DataCatalogService` v2):** Pokédex species, regional forms, alternate forms, costumes, combat stats, showcase sizes, rotating raid bosses, regional spawn hints, events, and daily bonuses auto-refresh offline-first without requiring an APK rebuild (backed by daily Cloudflare Worker cron `0 6 * * *` + `scripts/sync_all_datasets.py`).
- **v4.0.0 — Additional Languages & Custom Original Sprites (Reserved — Do Not Implement Now):**
  - Spanish (`es`) and English (`en`, including native Pokémon GO English search keywords) are already active. Additional locales (FR, DE, IT, PT, JA, etc.) remain reserved for v4.0.0, always verifying official Pokémon GO translations building upon `src/i18n/es.ts` and `src/i18n/en.ts`.
  - Progressive generation and full application of 100% original copyright-free v4.0 creature avatars (continuing from `#051` onward across normal, shiny, regional/alternate forms, and costumes) wired through `CreatureAvatar.tsx`.
- **Google Play Release:** When explicitly requested, compile `.aab` using the `playStore` Gradle product flavor and **purge all obsolete sideload-only code** (`ApkUpdaterPlugin`, `REQUEST_INSTALL_PACKAGES`, `dist-apk/`, temporary flags, and these migration notes).
