# PROJECT_RULES.md — Reglas Permanentes de TradeSync PG

Documento normativo complementario a `AGENTS.md` con las reglas operativas del proyecto **TradeSync PG** a partir de la **v3.0.0**.

## 1. Arquitectura y Nomenclatura
- **Código en inglés técnico**, **textos visibles en español natural**.
- Convención de sufijos obligatoria: `*Panel.tsx`, `*Modal.tsx`, `*Engine.ts`, `*Service.ts`, `*Provider.ts`, `*Exporter.ts`, `*Plugin.java`, `*Service.java`.
- Identificador único de especie: `dexId`.
- Separación estricta por dominios en `src/features/{pvp,boxValue,events,tradeMatch,bagCleaner,raids,rooms,profile,devTools}` manteniendo lógica pura (`*Engine.ts`) independiente de la interfaz.
- Red desacoplada en `src/services/backend/` (`RoomSyncProvider`, `ProfileRegistryProvider`, `BugReportProvider`, `DataCatalogProvider`) con soporte dual `relay` (activo) y `custom_server` (preparado para servidor propio futuro).

## 2. Privacidad, Perfiles y Cero Datos Personales
- Cero datos personales, nicks reales ni filtros precargados por defecto en el código fuente.
- Todo perfil nuevo empieza vacío.
- Nombres de perfil únicos normalizados (sin distinguir mayúsculas/espacios) respaldados por propiedad criptográfica local y exportable en `.json` / clave de recuperación.

## 3. Estrategia de Compilación (`sideload` vs `playStore`)
- **`sideload`** (activo): `applicationId "com.pogotradesync.app"`, actualización in-app con limpieza automática de `cache/updates/` y `dist-apk/`.
- **`playStore`** (preparado, inactivo hasta orden explícita): `applicationId "com.tradesyncpg.app"`, sin `REQUEST_INSTALL_PACKAGES`, sin auto-actualizador sideload, sin tráfico en claro y listo para R8/ProGuard `.aab`.

## 4. Pipeline Obligatorio de Release
1. Ejecutar `python3 scripts/sync_all_datasets.py` con respaldo offline en caso de caída de fuentes externas.
2. Revisar optimización de batería, reciclaje de `Bitmap`, pausa en segundo plano y rendimiento WebView.
3. Ejecutar **100% de tests** (`npm test` + `./gradlew testSideloadDebugUnitTest`). Prohibido compilar si falla algún test.
4. Actualizar `README.md` y `dist-apk/version.json`.
5. Limpiar APKs previas en `dist-apk/` y compilar la versión vigente verificando firma (`apksigner`) y `versionCode`/`versionName`.

## 5. Sincronización Integral Obligatoria (Regla Permanente)
- **Fuente única de verdad entre módulos:** toda función que dependa de datos existentes en otra sección de la app debe leer y sincronizarse directamente con ella (por ejemplo: motivos Vivillon obtenidos desde `excludedVivillon` de Cienes 100% y Shinies en Postales/XP/Buscador; nivel de amistad, Remoto y Suerte de `XP y Huevo Suerte` en `Intercambios`; ubicación privada del Perfil en `Radar`; correcciones aprendidas de Postales en el servidor y en la burbuja flotante).
- **Copia cifrada en la nube (Cloud Vault):** cualquier dato persistente de usuario (`friendshipEntries`, `luckyTrades`, `eventPlans`, `radarSettings`, listas, etc.) debe incluirse siempre tanto en el guardado automático como en la restauración multi-dispositivo.

## 6. Política Post-v3.0 y Hitos en Espera
- **Post-v3.0**: Antes de compilar futuras versiones con funciones nuevas, consultar siempre a `Blitzex` qué funcionalidades activar globalmente y cuáles mantener bajo *Feature Flags* en Modo Desarrollador.
- **v4.0 (en espera)**: Generación progresiva de sprites 100% originales sin copyright (normal, shiny, formas y cada disfraz en 720p/1080p) usando el componente puente `CreatureAvatar.tsx`.
- **Google Play (en espera)**: Al solicitarse publicación oficial, compilar `.aab` con `playStore` y purgar todo código sideload obsoleto (`ApkUpdaterPlugin`, `REQUEST_INSTALL_PACKAGES`, `dist-apk/`, flags temporales y estas notas de transición).
