# TradeSync PG

Aplicación Android nativa (Capacitor + React + TypeScript + Java) diseñada para entrenadores de Pokémon GO: sincronización cifrada de listas de intercambio (100%, Shinies, Vivillon, Unown, Formas y Disfraces), escáner flotante sobre el juego (IVs, Rango PvP, Exhibiciones XXL y Captura β), planificación de eventos, competición de 8 horas y utilidades de entrenador.

## Novedades principales en v3.0.0

- **Identidad TradeSync PG y arquitectura preparada para Google Play:**
  - *Product flavors* de Gradle: `sideload` (distribución directa con auto-actualizador OTA) y `playStore` (sin `REQUEST_INSTALL_PACKAGES`, sin auto-actualizador externo y listo para `.aab` con R8/ProGuard).
  - Capa de red desacoplada (`RelayBackendProvider` activo por defecto sin servidor propio + `CustomServerBackendProvider` listo para conectar un servidor futuro).
  - Migración automática de datos y respaldos `.json` desde versiones anteriores (`{ dex }` → `dexId`) sin pérdida de información.
- **Perfiles protegidos y Salas multi-usuario:**
  - Nicks únicos con clave criptográfica de propiedad y recuperación local (impide duplicados y suplantaciones).
  - Ficha de entrenador con región de Vivillon (18 patrones), código de amigo en 1 toque, **código QR local escaneable** y opción de añadir códigos extra.
  - Salas con nombre, límite configurable de miembros (`2 / 4 / 8 / 16 / Sin límite`), contraseña opcional y buscador de participantes.
- **Intercambios inteligentes:**
  - Lista de *Ofrezco* sincronizada en la sala, cruce automático bidireccional de *Matches* con coste oficial de Polvos Estelares según nivel de amistad, seguimiento de intercambios con suerte y exportación de tarjeta infográfica **PNG** (*Busco / Ofrezco*).
- **Nuevas herramientas activas para todos los usuarios:**
  - **Evaluador de Rangos PvP:** Copa Chica (`500`), Liga Super (`1500`), Liga Ultra (`2500`) y Liga Máster, tope Nv. 40/50/51, suelos de IV, familia evolutiva completa, coste exacto en Polvos/Caramelos/XL y tabla Top 5.
  - **Calculadora de Cajas de tienda:** valor oficial vs valor real histórico, modo *Solo lo que te importa* (ignorar relleno farmeable), presets, extractor de texto pegado y tabla de precios editables.
  - **Planificador de Eventos:** eventos estructurados y personalizados, cruce automático con tus faltantes 100%/Shiny, prioridades/etiquetas y exportación PNG.
  - **Limpiador de Bolsa:** constructor visual de cadenas seguras (`0*,1*,2*&!4*&!variocolor...`) con presets guardables.
  - **Chuleta de Incursiones:** PC exacto de 100% y mínimo (Nv. 20 normal y Nv. 25 con clima) + tabla de debilidades (`×2,56` / `×1,6`).
- **Escáner flotante nativo mejorado:**
  - Burbuja con el **logo oficial de la app** y badge de modo (`IV / XXL / PC`).
  - **Modo compacto** (`Expandido ↔ Compacto ↔ Burbuja`), historial reciente de los últimos 10 escaneos y **rango PvP instantáneo (Super/Ultra)** tras escanear IVs.
  - Captura bajo demanda (`VirtualDisplay.setSurface(null)` en reposo = 0% consumo GPU/batería inactivo), normalización OCR de dígitos y caché bidireccional entre ficha normal y valoración.
- **Competición 8h, Datasets offline-first y Soporte in-app:**
  - Confirmación de reinicio a 0, deshacer último registro, horario/cuenta atrás configurable, desglose por jugador y aviso de reglas distintas en la sala.
  - Script unificado `scripts/sync_all_datasets.py` con respaldo offline (1.025 especies completas incluyendo `#902 Basculegion`, BCR oficiales auditados y 35 formas regionales/tamaño).
  - Ventana de Información/Privacidad/Aviso Legal in-app y reporte de errores cifrado.

## Desarrollo, Tests y Compilación

```bash
# 1. Sincronizar y auditar datasets offline-first (obligatorio antes de compilar)
python3 scripts/sync_all_datasets.py

# 2. Ejecutar tests unitarios web (Vitest) y compilar bundle
npm test
npm run build

# 3. Sincronizar proyecto Android Capacitor
npx cap sync android

# 4. Ejecutar tests unitarios nativos Android (JUnit)
cd android
./gradlew testSideloadDebugUnitTest

# 5. Compilar APK (sideload) o verificar compilación Google Play
./gradlew assembleSideloadDebug
./gradlew assemblePlayStoreDebug
```

## Aviso Legal

TradeSync PG es una herramienta comunitaria independiente creada por aficionados. No está afiliada, respaldada ni patrocinada por Niantic, Inc., Nintendo, Creatures Inc. ni GAME FREAK Inc.
