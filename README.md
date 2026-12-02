# PoGO Trade Sync (Android APK)

Aplicación móvil Android para gestionar, visualizar, exportar y sincronizar en tiempo real entre dos o más entrenadores en redes distintas (p. ej. Madrid ↔ Sevilla) tus filtros de búsqueda de **Pokémon GO** para **Cienes (100% IV)**, **Shinies (Variocolor)**, **Patrones de Vivillon/Scatterbug** y **Excepciones visuales de Disfraces**.

## Características principales

- **Motor bidireccional de filtros Pokémon GO (español)**:
  - Importa tu código actual limpiando saltos de línea accidentales (p. ej. `22\n2` → `222`).
  - Conserva y permite editar notas inline `//` por Pokémon (`083,//kanto`, `144,//galar`, `412,//hembra,//arena`, `550,//azul,//blanca`, `585,//primavera,//invierno`, `641,//avatar`, etc.).
  - Soporta entradas por nombre y familia (`raichu,//alola`, `+mr.mime,//galar`, `+yamask,//galar`) con opción de mantener el orden exacto original u optimizar la precedencia de operadores `,` y `&` de Pokémon GO.
  - Incluye **Simulador de prueba de filtro** integrado para comprobar si un Pokémon concreto aparece o queda excluido.
- **Dos categorías independientes**:
  - **Cienes (100%)** (precargada con tu código real actual).
  - **Shinies (Variocolor)**.
- **Panel visual de 18 patrones de Scatterbug / Vivillon**:
  - Toca un patrón obtenido (p. ej. `Floral`) para añadir `!Floral` automáticamente al código, personalizando el texto exacto (`!Oceano`, `!Monzon`, `!Taiga`...) y con botón rápido para quitar `664, 665, 666`.
- **Excepciones de Disfraces (solo en la app)**:
  - Catálogo visual específico (*Snorlax chaqueta de cuero*, *Snorlax sombrero de cowboy*, *Decidueye Halloween*, *Pikachu*, *Eevee*, *Gengar*...) + botón para crear cualquier disfraz personalizado.
  - Tres estados independientes para Cienes y Shinies: **Me falta / Ya lo tengo / No lo quiero**.
- **Sincronización en tiempo real Madrid ↔ Sevilla**:
  - Compatible con **Firebase Realtime Database** (plan Spark 100% gratuito) y con servidor propio (`server/sync-relay.mjs`).
  - Invitación en 1 toque mediante código `POGO-SYNC:...` para enviar por WhatsApp.
  - **Notificaciones nativas Android** cuando tu amigo actualiza su lista + historial de cambios con resumen de diferencias.
  - **Cola offline automática**: si editas sin cobertura, se sube solo al recuperar internet.
- **Perfiles, inicio de sesión y respaldo al cambiar de móvil**:
  - Configura tu nombre de entrenador (`Blitzex`, `ElSirEscopeta`, etc.), ciudad, equipo y PIN local opcional.
  - **Exportar / Importar respaldo `.json`** completo con tus listas, disfraces, etiquetas protegidas y sala.

## Instalar la APK en Android

La APK compilada y verificada está en:
`dist-apk/PoGO-Trade-Sync.apk`

1. Pasa `PoGO-Trade-Sync.apk` a ambos móviles Android (por WhatsApp, Telegram, Google Drive o USB).
2. Ábrela y permite **Instalar aplicaciones de orígenes desconocidos** si Android lo solicita.
3. En el primer arranque, cada entrenador crea su perfil (ej. `Blitzex` en Madrid y `ElSirEscopeta` en Sevilla).

## Conectar ambos móviles en tiempo real (todo desde la app, sin webs externas)

1. Instala `PoGO-Trade-Sync.apk` en ambos móviles Android.
2. El primer entrenador abre la app, escribe su nombre (ej. `Blitzex`) y pulsa **Crear sala nueva**: la app genera al instante un código corto cifrado de extremo a extremo (ej. `PIKA-7K4M`).
3. Pásale ese código a tu amigo por WhatsApp (o toca el código arriba en la cabecera / botón **Enviar a mi amigo**).
4. Tu amigo abre la app, escribe su nombre (ej. `ElSirEscopeta`), elige **Unirme a una sala**, escribe `PIKA-7K4M` y entra.
5. ¡Listo! Ambos quedáis sincronizados en tiempo real entre Madrid y Sevilla, con notificaciones nativas y respaldo automático en la nube sin tener que registrar cuentas ni visitar páginas externas.

## Comandos de desarrollo y pruebas

```bash
npm test            # Ejecuta todos los tests unitarios, de sincronización 2 dispositivos y de UI
npm run build       # Compila TypeScript y bundle web
npm run android:apk # Recompila la APK Android en android/app/build/outputs/apk/debug/app-debug.apk
```
