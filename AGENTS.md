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

## 6. Mandatory Full Test Suite Gate
- Run both `npm test` (Vitest) and `./gradlew testSideloadDebugUnitTest` (or `./gradlew testDebugUnitTest`) covering all engines, migrations, UI flows, and Android calculators.
- **Never compile or publish an APK if any test fails.**

## 7. Synchronized & Concise Documentation (Every Release & Patch)
- On **every** update (major, minor, or patch `x.y.z`), update `README.md` and `dist-apk/version.json` with the real shipped changes and push the updated `README.md` to the repository before closing the release.
- **Concise, zero-repetition release notes**: GitHub Release bodies, `dist-apk/version.json` (`highlights`), and `README.md` entries must be short, clear, single-pass bullet points (`- Categoría: cambio conciso`). Never repeat the same change in an intro summary paragraph and again in bullets or across multiple sections.

## 8. Visual Design Flexibility & Consistency
- Navigation and layout may evolve to accommodate new tools, while preserving **≥80% of the core visual identity**: Pokémon HOME-inspired 3-column grid structure, Discord-grade dark surfaces adapted to the trainer's Team color (`Sabiduría`, `Valor`, `Instinto`), and the unified bottom code/navigation bar.

## 9. Post-v3.0 Feature Rollout Rule
- For every future version after `v3.0.0`, before compiling the APK, explicitly ask the developer (`Blitzex`) which new features should be enabled for all users and which should stay behind Developer Mode Feature Flags for staging tests.

## 10. Pending Milestones (Do Not Execute Without Explicit Order)
- **v4.0 — Custom Original Sprites**: Progressive generation of 100% original copyright-free creature avatars (normal, shiny, regional/alternate forms, and every costume at 720p/1080p SVG/WebP) wired through `CreatureAvatar.tsx`. **Blocked until explicit order.**
- **Google Play Release**: When explicitly requested, compile `.aab` using the `playStore` Gradle product flavor and **purge all obsolete sideload-only code** (`ApkUpdaterPlugin`, `REQUEST_INSTALL_PACKAGES`, `dist-apk/`, temporary flags, and these migration notes).
