# TradeSync PG — Kit de Publicación para Google Play Console

Guía lista para copiar y pegar en Google Play Console una vez aprobada la cuenta de desarrollador.

---

## 1. URLs públicas obligatorias (GitHub Pages)
Se publican automáticamente con el sitio web (`public/privacy.html` y `public/delete-account.html`):
- **Política de Privacidad:** `https://blitzex.github.io/pogo-trade-sync/privacy.html`
- **Eliminación de cuenta y datos:** `https://blitzex.github.io/pogo-trade-sync/delete-account.html`

---

## 2. Ficha de tienda (ES / EN / JA)

### Español (`es-ES`)
- **Nombre de la app (≤ 30 car.):** `TradeSync PG`
- **Descripción breve (≤ 80 car.):**
  `Organiza códigos de búsqueda, colecciones, intercambios, PvP y exhibiciones XXL.`
- **Descripción completa:**
  > TradeSync PG es una herramienta de apoyo offline-first, gratuita y sin anuncios pensada para organizar tu colección, preparar intercambios con amigos y evaluar capturas en cuestión de segundos.
  >
  > **Funciones principales:**
  > - **Códigos de búsqueda inteligentes:** genera y actualiza automáticamente tus filtros para 100 %, Variocolor, Vivillon, Disfraces y Unown.
  > - **Colecciones completas:** lleva el control de tus Lucky, Nundos, MegaDex (incl. Nivel Mega 4), GigaDex y regiones.
  > - **Amistad e intercambios:** cruza automáticamente qué te falta y qué ofreces con tus amigos aceptados, gestiona intercambios con suerte y calcula subidas de XP de amistad.
  > - **Escáner flotante local (100 % en el dispositivo):** lee barras de IV, ranking PvP, estimación en captura y puntuación de exhibiciones XXL sin subir ninguna captura a servidores externos.
  > - **Planificador de eventos y cajas de tienda:** cruza cada evento con tus listas para saber al instante qué te interesa y compara el valor real de cada caja.
  > - **Privacidad primero:** copia en la nube opcional cifrada de extremo a extremo (AES-256-GCM), cero publicidad y cero rastreadores.
  >
  > *Aviso: TradeSync PG es una utilidad independiente creada por fans y no está afiliada, respaldada ni patrocinada por Niantic, Scopely, The Pokémon Company ni Nintendo.*

### English (`en-US`)
- **App name (≤ 30 chars):** `TradeSync PG`
- **Short description (≤ 80 chars):**
  `Organize search strings, collections, friend trades, PvP ranks & XXL Showcases.`
- **Full description:**
  > TradeSync PG is a free, ad-free, offline-first companion utility designed to organize your collection, coordinate trades with friends, and evaluate IVs, PvP ranks, and XXL Showcase scores in seconds.
  >
  > **Key features:**
  > - **Smart search strings:** build and maintain custom filters for 100% Hundos, Shinies, Vivillon, Costumes, and Unown.
  > - **Full collections:** track Lucky, Nundo, MegaDex (incl. Mega Level 4), GigaDex, and regional forms.
  > - **Friends & Trade Matching:** cross-match wanted and offered lists with accepted friends, track Lucky Trades, and plan friendship XP milestones.
  > - **On-device floating scanner:** analyze IV bars, PvP rankings, catch estimates, and XXL Showcase points strictly in local RAM — zero screenshots are ever uploaded.
  > - **Event Planner & Box Value Calculator:** cross-reference upcoming events against your checklists and compare shop box coin value.
  > - **Privacy-first:** optional end-to-end encrypted cloud backup (AES-256-GCM), zero ads, and zero commercial trackers.
  >
  > *Disclaimer: TradeSync PG is an independent fan-made companion utility and is not affiliated with, endorsed by, or sponsored by Niantic, Scopely, The Pokémon Company, or Nintendo.*

### 日本語 (`ja-JP`)
- **アプリ名 (≤ 30文字):** `TradeSync PG`
- **簡単な説明 (≤ 80文字):**
  `検索文字列・コレクション・フレンド交換・PvP評価・XXLおひろめを一括管理。`
- **詳しい説明:**
  > TradeSync PGは、完全無料・広告なし・オフライン対応のコレクション＆交換管理ユーティリティです。
  >
  > **主な機能：**
  > - **検索文字列ビルダー：** 100%・色違い・ビビヨン・衣装・アンノーンの検索コードを自動生成。
  > - **コレクション管理：** キラ・逆100%・メガ図鑑・キョダイマックス図鑑・リージョンフォームを一覧管理。
  > - **フレンド＆交換照合：** 承認済みフレンド同士で「求む／出せる」を自動マッチングし、キラ交換や仲良し度XPを管理。
  > - **端末内OCRスキャナー：** 個体値・PvP順位・XXLおひろめスコアを端末メモリ内のみで高速解析（画像は一切サーバーへ送信しません）。
  > - **イベント計画＆ボックス価値計算：** イベント対象と手持ちリストを自動照合。
  > - **プライバシー重視：** エンドツーエンド暗号化バックアップ（AES-256-GCM）、広告・追跡SDKゼロ。
  >
  > *※本アプリはファン制作の非公式ツールであり、Niantic・Scopely・株式会社ポケモン・任天堂とは一切関係ありません。*

---

## 3. Productos integrados de Google Play Billing (Bote de propinas)
En Play Console → **Monetización → Productos → Productos integrados** (consumibles de pago único, sin ventajas digitales):

| Product ID | Nombre (ES) | Nombre (EN) | Precio sugerido |
|---|---|---|---|
| `tradesync_tip_soda` | Invitar a un refresco | Buy a soda | 0,99 € |
| `tradesync_tip_support` | Apoyar el proyecto | Support the project | 3,99 € |
| `tradesync_tip_super` | Súper apoyo | Super support | 8,99 € |

---

## 4. Seguridad de datos (Data Safety)
- **¿Recoge o comparte datos de usuarios?** Sí (solo si el usuario crea cuenta opcional o activa sincronización/telemetría diagnóstica).
- **¿Cifrados en tránsito?** Sí (HTTPS estricto).
- **¿Ofrece forma de solicitar eliminación de datos?** Sí (botón dentro de la app + `https://blitzex.github.io/pogo-trade-sync/delete-account.html`).
- **Tipos de datos declarados:**
  - *Información personal → IDs de usuario* (nick de cuenta elegido por el usuario): funcionalidad de la app y gestión de cuenta (opcional, nunca compartido con terceros).
  - *Actividad en la app / Diagnósticos* (telemetría OCR opcional en texto sin imágenes ni usuario): análisis/mejora de precisión, opcional (opt-out en Ajustes).
  - *Imágenes / Ubicación / Datos financieros:* **NO recopilados** (capturas y ubicación se procesan 100 % en local; pagos gestionados solo por Google Play Billing).

---

## 5. Declaración de Servicios en Primer Plano (Foreground Service)
En Play Console → **Contenido de la app → Permisos de servicio en primer plano**:

- **Tipo `mediaProjection` + `specialUse` (`FloatingOverlayService`):**
  - **Justificación (EN para revisores):**
    > TradeSync PG provides an optional, user-initiated floating companion overlay (`SYSTEM_ALERT_WINDOW`) that evaluates IV appraisal bars, PvP rankings, catch CP ranges, and XXL Showcase points on demand. The foreground service starts ONLY when the user explicitly taps "Enable Floating Scanner" and approves Android's MediaProjection consent dialog, displays an ongoing notification with a Stop action, captures a single on-demand frame solely in RAM when the user taps the floating Scan button, runs offline on-device ML Kit OCR, immediately recycles the bitmap (never saved or uploaded), and stops automatically when closed.
  - **Guión del vídeo oculto de YouTube (~25–30 s):**
    1. Abrir TradeSync PG → ir a *Valoración / XXL* → pulsar **Activar escáner flotante**.
    2. Mostrar el diálogo del sistema de Android pidiendo permiso de captura de pantalla (*MediaProjection*) y aceptarlo.
    3. Mostrar la notificación persistente en la barra superior indicando que el escáner está activo.
    4. Cambiar a una pantalla de valoración/ficha, pulsar el botón flotante **Escanear**, mostrar cómo aparece el resultado calculado al instante en el panel flotante.
    5. Pulsar **Detener / Cerrar** en el flotante y mostrar que el servicio y la notificación desaparecen.

---

## 6. Generación del Upload Keystore (cuando vayas a compilar el primer `.aab`)
Comando para crear la clave persistente (guardar copia de seguridad segura fuera del PC):
```bash
mkdir -p ~/.local/share/tradesync-pg
keytool -genkeypair -v \
  -keystore ~/.local/share/tradesync-pg/playstore-upload.jks \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -alias tradesync-upload
```
Y crear `~/.local/share/tradesync-pg/playstore-upload.properties` (permisos `chmod 600`):
```properties
storeFile=/home/Blitzex/.local/share/tradesync-pg/playstore-upload.jks
storePassword=TU_PASSWORD
keyAlias=tradesync-upload
keyPassword=TU_PASSWORD
```
Con ese archivo presente, `./gradlew bundlePlayStoreRelease` firmará automáticamente el `.aab` de Play Store sin alterar la firma de `sideload`.
