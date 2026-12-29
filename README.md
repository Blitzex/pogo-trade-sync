# TradeSync PG

Aplicación Android nativa (Capacitor + React + TypeScript + Java) diseñada para entrenadores de Pokémon GO: sincronización cifrada de listas de intercambio (100%, Shinies, Vivillon, Unown, Formas y Disfraces), escáner flotante sobre el juego (IVs, Rango PvP, Exhibiciones XXL y Captura β), planificación de eventos, competición de 8 horas y utilidades de entrenador.

## Novedades recientes

### v3.7.3 (Keldeo Brío, Zygarde 10/50/100 %, Ultra Necrozma, Sincro de Shinies en Eventos, Arreglos OCR y Preparación Google Play)
- **Nuevas formas jugables e ilustradas:** añadidos **Keldeo (Forma Habitual / Forma Brío)**, **Zygarde (10 %, 50 % y Completo 100 %)** y **Ultra Necrozma** con etiquetas `//`, traducciones ES/EN/JA, estadísticas de combate/XXL, sprites oficiales y SVGs propios `pg-sprites`.
- **Eventos y OCR más fiables:** corregida la sincronización de **Shinies en Eventos** (investigaciones temporales/especiales y misiones de temporada que enviaban a *Paso* Pokémon buscados solo en Shiny), resueltos los fallos OCR de Caramelos XL (`VANILLITE ++`) y nombres dañados en el globo (`Cobalion`/`Aron`), aviso claro al escanear pantalla de captura en modo IV y nueva telemetría diagnóstica de capturas iPhone/japonés.
- **Protección de listas y preparación para Google Play Store:** bloqueo temporal de edición cuando hay elementos sin reconocer pendientes de adaptar en tu código, opción de eliminación permanente de cuenta + páginas públicas de Privacidad/Borrado y **empaquetado local de los iconos propios `pg-sprites`** (necesarios por derechos de imagen para el próximo lanzamiento oficial en Google Play Store, 100 % offline y comprimidos dentro de la app).

### v3.7.2 (Rediseño integral cel-shaded v4.3 de los 3.909 SVGs: Pokémon, Entrenadores, Disfraces de Invierno, Formas, Megas y Gigamax)
- **Catálogo SVG v4.3 unificado al 100 % (modo pruebas desarrollador):** los 1.025 Pokémon base, 393 formas regionales/alternas, 337 disfraces/clones, 101 Megas/Primigenios, 35 Gigamax y 35 formas especiales pasan al nuevo estilo cel-shaded unificado con reglas comunes de calidad (`SVG_QUALITY_RULES.md`) y auditoría 1 a 1 (`audit_v4_sprites.py`), eliminando siluetas genéricas y paletas shiny corruptas.
- **57 avatares de entrenador rediseñados en estilo retrato anime cel-shaded:** proporciones diferenciadas, expresiones, peinados/atuendos fieles y fondos temáticos por facción y región.
- **Cobertura completa sin huecos:** añadidos los SVGs faltantes de disfraces invernales (`Tangela`, `Wooper de Paldea` con su silueta/paleta regional real, `Tangrowth` y `Clodsire`, además del rediseño festivo de `Wooloo`/`Dubwool`), las 54 formas nativas y las entradas padre agrupadas (`m-678-mega`, `m-978-mega`, `g-892-gmax`).

### v3.7.1 (MegaDex/GigaDex con `+ Forma`, Eventos en español con diseño unificado, Escáner doble UI + Japonés y Pulido visual)
- **MegaDex y GigaDex refinados:** **Mega Clefable** y **Mega Staraptor** marcados como activos en Pokémon GO (**Mega Froslass** pendiente para su evento de enero) y variantes de forma agrupadas en una sola entrada con **`+ Forma`** (Mega Meowstic ♂/♀, Mega Magearna Normal/Vetusto, Mega Tatsugiri Curvada/Lánguida/Recta y Urshifu Gigamax Brusco/Fluido).
- **Planificador de Eventos en español y diseño unificado:** traducción automática al español y japonés de disfraces, bonus y tareas de eventos en vivo, y tarjetas adaptadas al diseño común por generación con cabecera alineada.
- **Escáner XXL/IV compatible con ambas interfaces de Pokémon GO (clásica + nueva) y japonés:** soporte simultáneo para la nueva UI con ubicación arriba, patrones OCR en japonés, selector de forma regional en el flotante Android y vista previa real de sprite + tipos al cambiar de forma regional en XXL, PvP y Raids.
- **Traducción japonesa y pulido general:** nombres japoneses completos para los 57 avatares de entrenador y formas regionales, corrección del corte de texto en el modal de Novedades, tutoriales delta actualizados (incluidos MegaDex y GigaDex) y ajustes de cobertura/colores en los SVGs v4 de prueba (Thundurus, Landorus y Vivillon).

### v3.7.0 (MegaDex, GigaDex, Colecciones, Diseño unificado y Modo de pruebas v4)
- **Nuevos menús principales `Códigos de búsqueda` y `Colecciones`:** Inicio organizado en 2 columnas (`Códigos de búsqueda` con Pokédex, Vivillon, Disfraces, Unown, Limpiar Inventario y Filtros; `Colecciones` con **MegaDex**, **GigaDex**, **Shundos** y **Nundos**).
- **MegaDex (99 entradas) y GigaDex (34 entradas):** catálogo completo actualizado con todas las Megaevoluciones (clásicas, Primigenios y *Leyendas Z-A* / *Mega Dimension*), seguimiento de **Nivel Mega 0–4 (incl. Nv.4 Super)**, sincronización con amigos, copias de seguridad y disponibilidad en Pokémon GO.
- **Unificación visual total (componentes compartidos):** tarjetas Pokémon HOME (`DexSpeciesCard`), acordeones de generación (`DexGenerationAccordion`), barras de filtros (`DexFilterBar`) y modales (`ModalSheet`) compartidos en todos los paneles de Pokédex y Colecciones — corrige el icono de regional y alturas desalineadas en Vitrinas de una sola vez.
- **Pruebas temporales de SVGs propios v4 (exclusivo desarrollador):** selector por cuenta en Modo Desarrollador para activar o desactivar la vista previa de SVGs v4 sin afectar al resto de usuarios.

### v3.6.0 (Fusión inteligente de duplicados OCR y descarga OTA fluida)
- **Fusión segura de duplicados OCR en 1 toque (*XP y Huevo Suerte*):** detecta y une automáticamente perfiles partidos por símbolos confundidos por OCR (`O↔0`, `l↔1`, `i↔j`, `W↔VW`, letra repetida o nicks largos cortados en la postal) conservando corazones y motivo de Vivillon, sin mezclar nunca cuentas distintas con diferente progreso o número final.
- **Descarga OTA más rápida y fluida en Android:** búfer de lectura y escritura de `64 KB` (`BufferedInputStream`/`BufferedOutputStream` + `Accept-Encoding: identity`) y barra de progreso continua de **1 % en 1 %**.
- **Base global de Vivillon depurada:** limpieza de duplicados OCR y corrección de referencias verificadas en el servidor.

### v3.5.13 (Auditoría integral, Vitrinas con disfraces, Japonés completo, Rendimiento y Seguridad)
- **Vitrinas de Shundos (100% ★) y Nundos (0%) con disfraces:** elige cualquier disfraz disponible desde la ficha de cada Pokémon con su sprite real shiny/normal y exhibe varios disfraces distintos del mismo Pokémon lado a lado, sincronizado con tus amigos.
- **Eventos y Misiones más precisos:** botón **«Tengo entrada»** independiente por evento y oculto en eventos gratuitos, cruce inteligente que descarta Pokémon buscados solo por Shiny cuando su shiny no está activo ni debuta en ese evento, y corrección tipográfica (`misiones` sin tilde).
- **Traducción japonesa pulida en toda la app:** nombres japoneses de Pokémon (`フシギダネ`, `ピカチュウ`…) y búsqueda japonesa/occidental en Disfraces, Formas, Shundos, Eventos, Intercambios, PvP, Exhibiciones e Incursiones, filtros nativos en japonés (`色違い&`, `!おきにいり`, `0こうげき&0ぼうぎょ&0HP`), traductor unificado de disfraces/formas y cierre de modales con botón Atrás también en EN/JA.
- **Velocidad, estabilidad y seguridad (Web + Servidor + Android):** arranque mucho más ligero con carga perezosa de paneles e i18n, eliminación de peticiones de red innecesarias y de ~1.000 líneas de código obsoleto de salas legacy, arreglo del Menú Rápido en tema claro («Honor») y del catálogo en vivo (`availability` + `pvpMetaRankings`), corrección de HTTP 500 en diagnóstico de desarrollador, cierre de suplantación de cabeceras y consultas N+1 en Cloudflare, separación de subregiones/países en `PostcardVivillonResolver.java`, selector manual de color de círculo en **Captura β**, retirada del toggle inútil de XXL y solución al bloqueo de burbuja al cancelar encadenado XXL.

### v3.5.12 (Traducción completa al Japonés, Idioma automático del dispositivo, Invitación con amigo automático y Precisión Vivillon/OCR)
- **Traducción completa al japonés (`日本語`):** interfaz al 100 %, los **1.025 nombres oficiales de Pokémon en japonés**, regiones (`イッシュ`, `パルデア`…), los **20 motivos de Vivillon** (`みやび`, `せつげん`, `マリン`…), comandos oficiales de búsqueda de Pokémon GO (`!色違い`, `!伝説のポケモン`, `!まぼろし`, `!アローラ`…), tutoriales interactivos y textos dinámicos de eventos/misiones.
- **Selector de idioma (Español / English / 日本語) + detección automática:** al abrir la app por primera vez detecta automáticamente el idioma del dispositivo y permite cambiarlo al instante tanto en la pantalla de acceso como en Ajustes.
- **Amigo automático al compartir enlace:** el enlace de **Compartir app** incluye tu invitación (`?ref=@tuUsuario`) para añadirse automáticamente como amigos al registrarse.
- **Precisión Vivillon y OCR de Amistades:** escaneo directo de postales sin texto duplicado, unión inteligente de ubicaciones partidas en varias líneas, reglas sincronizadas al 100 % entre app y menú flotante (incluidos Aomori, Cataluña, Canarias, Sudáfrica, Patagonia y Bálticos), fusión tolerante a errores OCR en nicks (`CaricasO0`/`Caricas00`), etiqueta `Falta 100% / ★` real en Vivillon, filtro recordado por evento, solo misiones puras de temporada en *Rotación activa* y aviso flotante adaptado a cada modo.

### v3.5.11 (Disponibilidad en blanco y negro, Postales Vivillon globales, OCR de Amistades blindado, Misiones de temporada y Formas/Disfraces)
- **Pokémon no activos y Shinies bloqueados en blanco y negro:** Pokédex, Disfraces y Formas muestran sprite en escala de grises + etiqueta `No activo` o `Shiny 🔒` (sin impedir incluirlos en tu código), actualizándose automáticamente en vivo desde la Pokémon GO Wiki (cron cada 2 h en servidor).
- **Postales Vivillon globales y sincronización real:** corregido el nombre español **`Isleño`** en la burbuja flotante, arreglado el indicador `Te falta` según tus listas reales de 100 % y Shiny, aprendizaje comunitario global con reporte de disputas y sugerencias de amistades para comprobar regalos en Modo Desarrollador.
- **Escáner OCR de Amistades blindado:** solucionado el bloqueo en pantallas estáticas sin Suerte, la lectura errónea del nick `Igual`, la creación de falsas «Buena Amistad · 1 pt» al escanear primero la postal (ahora quedan como *nivel pendiente* hasta escanear corazones), validación cruzada con el bloque `BONUS` y edición rápida de nick (`✎`).
- **Eventos, Formas y Disfraces:** cruce sensible a forma en eventos y radar (p. ej. `483,//origen` solo marca Dialga Origen), **Misiones de temporada** integradas en *Rotación activa*, ocultada la etiqueta `Gratis` en eventos sin parte de pago, añadidas formas de **Magearna**, **Pikachu Bufanda de Shaymin (GO Fest 2022)**, sincronización de disfraces personalizados entre 100 % y Shiny y recomendación de usar tu nick de Pokémon GO al crear cuenta.

### v3.5.10 (Amistad e Intercambios unificado, Escáner flotante de Postales, Remoto/Suerte, Inactividad y Tutoriales)
- **Submenú unificado *Amistad e Intercambios*:** **Intercambios** pasa dentro del submenú en orden lógico (**XP y Huevo Suerte**, **Intercambios**, **Buscador Vivillon**, **Escáner de Postales** y **Descubrir Entrenadores**).
- **Escáner OCR de Postales completo y sincronizado:** botón flotante en vivo sobre Pokémon GO (con acceso directo `Postal Viv` en el menú rápido), escaneo de capturas y sincronización automática del motivo de Vivillon en la ficha del remitente (conservando el nick aunque confirmes o corrijas una zona fronteriza).
- **XP y Huevo Suerte renovado:** ordenación por **Nivel de amistad** o **Puntos** en acordeones plegables, **Remoto ✓ / Remoto usado** activable/desactivable solo al alcanzar el nivel 5 por primera vez (barra de 90 pts), toggle de **✨ Suerte** en cada ficha, botones claros (**Interactuado hoy (-1)** y **Subir nivel**), vinculación compacta y **aviso automático de inactividad (+1 semana)** si un amigo sigue en el mismo punto al re-escanear.
- **Intercambios inteligentes y Radar con ubicación privada:** nivel de amistad automático por amigo conectado (hasta **Amistad Inquebrantable 5★**), solo cuentas conectadas en la app, Radar usando directamente tu ubicación privada del Perfil (sin GPS redundante) y tutoriales paso a paso completos para todas las secciones nuevas.

### v3.5.9 (Amistades y Experiencia como submenú coherente y ajustes visuales)
- **Amistades y Experiencia en formato de submenú oficial:** actualizado el nombre real en Inicio (y en `uiStudioConfig.json`) y estructurado como submenú de 4 tarjetas idéntico al resto de hubs (**XP y Huevo Suerte**, **Escáner de Postales**, **Buscador Vivillon** y **Descubrir Entrenadores**), eliminando las pestañas internas.
- **Coherencia en Eventos y burbuja flotante:** registrado **Radar y Avistamientos** en el submenú oficial de *Eventos y Competición*, respetado el idioma inglés sobre las etiquetas de estudio y ajustadas las 5 pestañas de la burbuja flotante en una sola línea sin saltos.

### v3.5.8 (Escáner PvP + PvPoke + Mote automático, Amistades y Experiencia OCR, Postales Vivillon y Radar de Avistamientos)
- **Escáner PvP inteligente (app + burbuja flotante Android):** distingue en qué liga sirve cada Pokémon (**Súper**, **Ultra** o **Máster**), muestra su **rango de IVs de especie** junto al **ranking global oficial de PvPoke** (auto-actualizable en vivo) y copia automáticamente el **mote PvP** de ≤ 12 caracteres (ej. `PvP #1 Ultra`, `PvP #12 Sup`).
- **Amistades y Experiencia (OCR prioritario + Postales Vivillon + Descubrir):** escanea en vivo o en lote tus pantallas de amistad (Buena, Gran, Ultra, Sin Igual, **Amistad Inquebrantable +150k XP** y repeticiones de barra de 90 pts + Suerte) con previsión de **Huevo Suerte (×2)**, fecha de última actualización, sincronización mutua vinculando cuentas de amigos en la app, **escáner OCR de postales Vivillon** con aprendizaje de correcciones y pestaña **Descubrir** (*Amigos de amigos* y *Más activos*).
- **Radar de Avistamientos entre amigos:** comparte spawns `100%` (30 min) o misiones de Poképaradas (hasta 00:00) con tus amigos, recibe avisos solo de lo que te falta dentro de tu radio local (con distancia exacta y Google Maps) y comprueba coordenadas pegadas de WhatsApp/Telegram.
- **Eventos, Amigos y pulido visual:** PC `100%` en **Incursiones (Nv. 20 / 25)** y **Huevos (Nv. 20)** dentro de los eventos, carrusel deslizable con todos tus amigos (favoritos primero), revisión única de nivel 40 real, arreglo del icono de planeta regional en Generaciones, botones de telemetría sin desbordamiento y retirada del número de build visible en Info y Ajustes.

### v3.5.7 (Inglés al 100 %, Perfil de amigos, Solicitudes reales en Vivillon y Eventos plegables)
- **Traducción completa al inglés (100 %):** todas las pantallas, modales, filtros, escáneres, tutoriales, eventos/misiones, formas, disfraces, Vivillon y regionales cambian al instante al inglés (incluyendo **Teselia → Unova** y **Código Cero → Type: Null**).
- **Perfil de amigo y solicitudes reales:** nueva ficha de perfil de cualquier amigo (avatar, equipo, nivel, Vivillon, códigos de Pokémon GO con QR escaneable y resumen de colección sin mostrar su código ni su ubicación), arreglo del Buscador de Vivillon para enviar solicitudes reales al servidor y retirada definitiva de amigos locales fantasma y herencias antiguas.
- **Planificador de Eventos más limpio:** secciones plegables/desplegables (*Salvajes*, *Misiones*, *Incursiones*, *Huevos*…) con botón `Plegar todo` y filtro rápido **`Todos` | `Interesa / Prioridad` | `Solo Prioridad`**.

### v3.5.6 (Misiones de eventos y limpieza total de redundancias)
- **Misiones en el Planificador de Eventos:** cada evento muestra ahora sus tareas de Investigación de campo, temporal y especial traducidas al español, agrupando los Pokémon que salen en cada misión, su **PC 100% (Nv. 15)**, formas regionales/disfraces y recompensas de objetos, cruzadas con tus listas.
- **Etiquetas personales en un único sitio:** eliminada la duplicidad de etiquetas en Ajustes y en la barra de código; ahora se gestionan solo desde **Filtros** y **Limpiar Inventario** las reutiliza automáticamente.
- **Interfaz sin duplicados:** limpiados los accesos repetidos en Ajustes (perfil recortado, pegar código y compartir), el selector duplicado de `Cienes | Shinies` en Pokédex y Código, y botones redundantes en Info, Inicio y Amigos.

### v3.5.5 (Amigos estilo Stories, Submenú de Eventos, Burbuja con memoria y pulido visual)
- **Amigos en Inicio estilo *Stories*:** carrusel compacto de avatares circulares escalable para 10+ amigos sin textos cortados y retirada de la pestaña redundante *Amigos y Sync* en Ajustes.
- **Planificador de Eventos por fichas:** cada evento en una tarjeta clara en submenú, rotaciones activas agrupadas en una sola ficha y formas regionales/Mega exactas (como **Darumaka de Galar** y **Mega Glalie**).
- **Burbuja flotante con memoria de posición:** guarda la última ubicación en cada dispositivo y reaparece ahí al volver a abrirla.
- **Interfaz más ordenada:** **Exhibiciones XXL** integrada en **Valoración, PvP y XXL**, botón de **Compartir app** junto a tu nick en Inicio, **Menú rápido** sin recortes arriba (cuadrícula 4×4), acceso a **Aviso legal y privacidad** en Ajustes y canal de actualizaciones fijado al repo oficial.

### v3.5.3 (Amigos y solicitudes, Avatares, Idioma Inglés, Eventos en vivo y Avisos sin spam)
- **Sección de Amigos con solicitudes y favoritos (`★`):** añade amigos con aceptación previa, destaca con estrella cuáles mostrar en Inicio y adiós definitivo a las antiguas salas.
- **Avatares de Unown y Entrenadores + Perfil renovado:** tu icono usa el Unown de tu inicial (o icono genérico si empieza por número/símbolo) y puedes elegir entre 57 sprites de entrenadores offline. Tu código de amigo de la app pasa a **Mi Perfil**.
- **Idioma Inglés y códigos compatibles entre idiomas:** cambia entre Español e Inglés en Ajustes; al copiar la lista de un amigo en otro idioma, los filtros se adaptan automáticamente al idioma de tu juego.
- **Eventos en tiempo real y regionales más precisos:** aparecen automáticamente eventos temporales (Community Day, Raids, semanales…), correcciones en Shellos/Mr. Mime/Ultraentes/Furfrou, motivo de Vivillon por zona y mejoras en el Planificador.
- **Notificaciones inteligentes sin spam:** avisos solo de amigos aceptados, detallando cambios puntuales y agrupando ediciones masivas en un único aviso.
- **Interfaz más limpia:** cabecera simplificada, motivos de Vivillon plegados por defecto en el Buscador y enlace directo de descarga Android en Compartir.

### v3.5.2 (Zona privada de regionales, Planificador mejorado y Etiquetas personales)
- **Regionales ordenados por forma y 100 % en español:** el detalle de cada Pokémon regional muestra una fila clara por forma y su zona geográfica sin textos en inglés ni encabezados redundantes.
- **Mi zona privada para regionales (desde Perfil):** introduce cualquier ciudad o región (p. ej. Ceuta, Madrid, Canarias, Tokio…) de forma estrictamente privada para filtrar en `Pokédex → Regionales` qué especies y formas salen ahí mismo.
- **Planificador de Eventos (`Interesa` automático, `Prioridad` personal y bonus plegables):** los Pokémon que te faltan se marcan por defecto como `Interesa`, `Prioridad` queda para tu elección manual, todos los estados (`Prioridad`, `Interesa`, `Paso`) se cambian libremente con estado visual claro y los bonus del evento se pueden desplegar y plegar.
- **Etiquetas excluidas estrictamente personales:** al copiar tu código o el de un amigo se aplican siempre tus propias `!etiqueta` y nunca las de otros entrenadores.

### v3.5.1 (Pokémon exclusivos regionales del mundo, filtro rápido y auto-sincronización diaria)
- **Indicador de regionales geográficos en toda la Pokédex:** los Pokémon exclusivos de ciertas regiones del planeta muestran un icono de globo terráqueo en `Cienes`, `Shinies`, `Shundos` y `0%`, y una insignia con su zona exacta al abrirlos.
- **Filtro rápido `Regionales` y búsqueda por zona:** nueva pastilla en la barra de Pokédex para listar de un toque los exclusivos del mundo y búsqueda directa por país, continente o hemisferio (`europa`, `japón`, `reino unido`, `hemisferio`, `regional`).
- **Base de datos actualizada y auto-sincronizable:** añadidos **Mime Jr.** (Europa huevos 5 km), **Minior** (hemisferio Norte/Sur), **Squawkabilly** (hemisferio Oriental/Occidental), las 3 razas de **Tauros de Paldea** y corregidos **Heatmor/Durant**, con refresco diario automático de nuevos exclusivos regionales sin esperar a una nueva APK.

### v3.5.0 (Compatibilidad completa iPhone / iOS, Base de Datos Viva en todos los apartados y Optimizaciones)
- **Compatibilidad completa con iPhone / iOS (`@capacitor/ios` + Safari PWA):** instalable desde Safari (`https://blitzex.github.io/pogo-trade-sync/`) compartiendo cuentas, amigos y listas; incluye **escaneo local de IVs por captura de pantalla** (en Escáner IV y Exhibiciones XXL, compatible con 1 a 7+ líneas), Web Share Target y **tutoriales específicos de iOS** manteniendo Android 100 % intacto.
- **Base de datos auto-actualizable en todos los apartados:** Pokédex (nuevas especies y formas regionales automáticamente clasificadas en su región), Formas, Disfraces, Incursiones activas, Estadísticas/XXL, Eventos y Bonus diarios se refrescan automáticamente en segundo plano (y manualmente desde Ajustes) sin esperar a una nueva APK.
- **Disfraces de Fiestas de Invierno 2026:** añadidos **Tangela, Tangrowth, Wooper de Paldea y Clodsire** con atuendo festivo + sincronización automática diaria del catálogo.
- **Optimización de código y carga:** separado el módulo de herramientas de desarrollo en carga diferida real y divididos los datos de Pokédex y Formas en cachés independientes para acelerar la carga en móvil y Safari PWA.

### v3.1.8 (Nuevo menú IV, Mejor Compañero exacto, Formas Origen, iPhone PWA y Compartir)
- **Nuevo menú de valoración de IV (1 a 7+ líneas):** el escáner localiza dinámicamente las barras de IV y el texto del líder aunque el nuevo mensaje único desplace la tarjeta hacia arriba, y espera a que termine la animación de las barras para evitar lecturas parciales.
- **Modo XXL más fiable en 2 pasos:** al empezar un escaneo XXL desde la valoración (con el líder visible), exige siempre la ficha limpia del Pokémon para leer altura y peso sin cifras tapadas, e ignora capturas accidentales sobre el listado de bolsa.
- **Exhibiciones de Mejor Compañero calibradas al punto:** ajustadas a la puntuación relativa por especie y forma (con `weightStdDev` exacto del Game Master en Dialga y Palkia Origen).
- **Formas del mismo tipo y límite de 12 caracteres:** Dialga, Palkia y Mewtwo normales ya no se marcan erróneamente como Origen/Acorazado, el selector rápido incluye la forma Normal junto a Origen/Negro/Blanco, y los rangos XXL > 12 caracteres quitan el espacio automáticamente (`XXL1067-1119`).
- **Compatible con iPhone (PWA Safari) y botón discreto de Compartir:** instalable en iOS desde Safari (`https://blitzex.github.io/pogo-trade-sync/` → Compartir → *Añadir a pantalla de inicio*) con aviso guiado solo en iPhone, y botón discreto en cabecera y Ajustes para compartir para **Android, iPhone o Ambos** (opcionalmente incluyendo tu Código de Amigo).

### v3.1.7 (Amigos reales con Código de 8 dígitos y cero residuos de salas)
- **Código de Amigo propio (`XXXX-XXXX`):** cada entrenador dispone de un código único de 8 dígitos y puede agregar amigos por código, `@usuario` o código de Pokémon GO con sincronización simultánea de listas y enlace automático al actualizar.
- **Feedback claro al cambiar de lista:** pastilla destacada en verde y barra superior para volver a tu lista cuando ves a un amigo, y aviso claro si un amigo aún está pendiente de actualizar.
- **Retirada total de residuos de salas:** eliminadas las referencias antiguas de *Ajustes* y *Crear cuenta* (las salas quedan únicamente en *Eventos → Competición 8h*).

### v3.1.6 (Solo Amigos, mejoras OCR reales y sincronización más ligera)
- **Solo Amigos por Código de Amigo:** retiradas las salas del menú principal con migración automática de conexiones existentes a Amigos directos (salas reservadas únicamente a *Eventos → Competición 8h*).
- **Escáner OCR reforzado:** corregidos los fallos detectados en escaneos reales (saludo del líder, lectura de `PC` con artefactos, frases pegadas en valoración, Pumpkaboo con botón *Evolucionar* y filtrado estricto de columnas de altura/peso).
- **Sincronización y rendimiento:** recuperación automática de la copia más reciente al cambiar de móvil, refresco inmediato al volver a la app y limpieza de código heredado.

### v3.1.5 (Cuentas privadas con usuario y contraseña)
- **Inicio de sesión con cuenta propia:** acceso por usuario y contraseña con recuperación automática de listas y ajustes en cualquier dispositivo.
- **Vinculación de perfiles existentes:** aviso integrado al actualizar para asignar contraseña a tu perfil actual sin perder datos, además de cambio de contraseña y copia manual desde Ajustes.

### v3.1.4 (Migración al servidor propio)
- **Nuevo servidor dedicado:** sincronización más rápida y estable para amigos, salas, buscador Vivillon, eventos y diagnóstico, conservando todos los datos al actualizar.

### v3.1.3 (Escáner 1 botón, Adaptador con regiones y '+', Shundos/0% regionales, Bucle Pumpkaboo y Eventos vivos)
- **Botón único `Activar / Quitar` en IV y XXL:** unificados los antiguos botones separados de *Escaneo* / *OCR*; al pulsar `Activar` se inicia la burbuja y se pide el permiso de pantalla automáticamente solo si aún no está concedido.
- **Adaptador inteligente de códigos con regiones y operador `+`:** al importar códigos con regiones enteras (`alola`, `galar`, `hisui`, `paldea`…) se expanden primero sus Pokémon y después se restan las exclusiones, incluyendo líneas evolutivas completas con `+` (`!+Rockruff` y abreviaturas como `!+Rock` al elegir especie).
- **Shundos (100% ★) y 0% con paridad total de Pokédex:** las formas regionales (`//alola`, `//galar`, `//hisui`, `//paldea`) se agrupan y cuentan en su región destino (`+N reg.`) en lugar de Kanto, y se elimina la pastilla redundante del encabezado para evitar solapamientos con el n.º de Pokédex.
- **Arreglo del bucle XXL en Pumpkaboo con mote y barras de 3 botones:** el aviso de espera de 1 toque se reubica arriba sin tapar el texto del líder, se enlaza el encadenado aunque la *Tarjeta de capturas* cubra el PC (con límite de 1 salto anti-bucle) y se respetan los márgenes `WindowInsets` de dispositivos con 3 botones de navegación.
- **Eventos y bonus auto-actualizables + export JSONL:** activada la carga viva real desde `dist-apk/data-version.json` en `DataCatalogService`, `EventPlannerPanel` y `DailyBonusBanner`, más botón de exportación `JSONL` en Ajustes → Telemetría.

### v3.1.2 (Lycanroc OCR con mote, Barra inferior 5 iconos, Temas Lujo/Honor, Amigos en línea reales y Disfraces simplificados)
- **Arreglo crítico OCR en Lycanroc Nocturno y evoluciones con mote:** la línea `CARAMELOS ROCKRUFF` ya no se confunde con el globo de valoración del líder ni invalida la altura (`1,83 m`); cuando un Pokémon tiene mote, el escáner infiere automáticamente la etapa evolutiva y forma exactas por altura, peso y tipo.
- **Barra inferior simétrica de 5 iconos (mismo espacio compacto):** icono fijo de **Casa** en el centro (sin texto, inamovible) flanqueado por hasta **4 accesos solo-icono** (2 a cada lado, fijables y desfijables con chincheta en cualquier tarjeta; por defecto `IV` a la izquierda y `XXL` a la derecha).
- **Temas «Lujo» y «Honor»:** renombrados y afinados sin negros puros ni blancos cegadores (Lujo Ball grafito/carmesí/oro suave y Honor Ball perla/rojo/grafito) conservando siempre los colores de juego de cada generación.
- **Inicio centrado en Amigos + presencia honesta:** menos peso a códigos de sala (Grupos reservados a eventos como 8h), indicador **En línea** solo con latido real reciente (si no, muestra cuándo se sincronizó) y pastilla central limpia solo con **Cienes (100%) | Shinies**.
- **Disfraces, Shundos/0% y Tutoriales completos:** Disfraces simplificados (`Faltan | Sin registrar | Todos | Tengo`, sin *No quiero*, con *Sin registrar* destacado en Intercambios), Shundos y 0% abriendo por defecto en `Nacional` + `Tengo`, y tutoriales revisados y presentes en **todas** las pestañas.

### v3.1.1 (Temas Lujo Ball / Pokéball, Pokédex unificada en Shundos/0%, Barra inferior, Eventos/Unown y Avisos fiables)
- **Temas Oscuro (Lujo Ball) y Claro (Pokéball) + contraste global:** paleta inspirada en el nuevo icono (obsidiana, rojo carmesí y destellos dorados en oscuro; blanco perla y rojo Pokéball en claro) respetando y reforzando los colores de juego de cada generación en la Pokédex. Corregidos todos los fallos de contraste en `+ Forma`, buscador, Eventos y Tutoriales.
- **Interfaz común de Pokédex en Shundos (100% ★) y nueva colección opcional 0% (Nundos):** generaciones desplegables con colores, vista Nacional y selector de formas/etiquetas sin cortes de paginación. En Inicio se elimina *En sala*, salen **Cienes y Shinies por defecto** y puedes personalizar hasta 3 tarjetas (añadiendo Shundos o 0%).
- **Barra inferior personalizable, Salas y banner diario:** los 3 accesos rápidos fijables ahora ocupan directamente los 3 botones flotantes inferiores (`Inicio`, `IV`, `XXL` por defecto), el recuadro de eventos de hoy es más compacto y renombrar una sala se refleja en toda la app.
- **Exhibiciones XXL, Buscador Vivillon y Eventos:** eliminadas las exhibiciones por especie (solo **Por tipo** y **Mejor Compañero** en app y flotante), selección múltiple + cuadrícula visible en **Buscador de Amigos por Vivillon**, tarjetas de Eventos limpias con **Unown A-L-M-N-O-S-U** individuales sincronizados con tu lista, botón de refresco oficial e **Historial de eventos jugados**.
- **Tutoriales completos y avisos en segundo plano mejorados:** añadidos los tutoriales faltantes y agrupados por menú desplegable en Ajustes; motor de avisos mejorado (`ELAPSED_REALTIME_WAKEUP` + `JobScheduler` 15 min + `version.json` prioritario + diagnóstico de batería HyperOS) manteniendo cero permisos sensibles.

### v3.1.0 (Estabilidad XXL en 1 toque, Escáner compacto, Buscador Vivillon, Eventos vivos y Tutoriales)
- **OCR y Exhibiciones XXL:** medias oficiales para las 4 tallas de Pumpkaboo/Gourgeist y formas del mismo tipo (Lycanroc Nocturno con selector rápido), OCR difuso reforzado para Bewear con mote, Minior exclusivamente en Forma Núcleo (`0,3 m / 0,3 kg`) con soporte `<1 kg`, Top 5 local por especie (aviso de entrada o transferible) y corrección de desbordamiento en tarjetas de *Otros* con colapso `+N más`.
- **Escáner flotante compacto en 1 toque:** burbuja más compacta con menú rápido nativo ligero (sin segundo WebView), resultados anclados abajo estilo PokeGenie, copiado automático (sin promediar rangos amplios), encadenado automático de 1 toque para XXL (misma `MediaProjection`), Captura β modo Incursión/Misión (`Nv. 15 / 20 / 25` con alerta **¡100% Master Ball!**) y telemetría diagnóstica local `JSONL` solo texto con exclusión en Ajustes.
- **Navegación híbrida, Shundos y Pokédex:** acceso directo a Amigos conectados + selector/renombrado de Salas, vitrina opcional **Shundos (100% ★)**, pastillas táctiles `+ Forma` en tarjetas, sincronización bidireccional **Formas ↔ Pokédex/Código** (prevaleciendo Pokédex al migrar), adaptación inteligente de códigos con regiones enteras (`alola`, `galar`, `hisui`...) y exclusiones de Pokémon completos o incompletos (`!tsareena`, `!rock`, `!whis`), **Limpiar Inventario** neutro por defecto sobre *Filtros*, y banner automático de Bonus Diarios.
- **Intercambios, Buscador Vivillon, Eventos y 8h:** panel de sesión diaria de intercambios y botón *«Copiar búsqueda en GO»* por amigo, **Buscador de Amigos por Vivillon** sin ubicación ni país (caducidad >15/>30 días y compatibilidad), **Tour de Pokémon GO: Alola (27–28 feb 2027)** con modalidad global *Gratis vs. Entrada* y objetivo Shundo, y sala rápida + invitados locales en Competición 8h.
- **Tutoriales, icono y Ajustes:** tutoriales contextuales versionados con avisos delta y acordeones en Ajustes, nueva paleta de icono evocando una Pokéball (flecha roja, flecha blanca y lupa dorada), hasta 3 accesos fijables en Inicio, botón nativo *Compartir TradeSync PG* y Aviso Legal actualizado a **Scopely, Inc.**

### v3.0.7 (Colores por generación, Hisui y Dex GO independientes, Limpiar Inventario completo y Cajas limpias)
- **Diseño: Degradados sutiles por generación (con terceras versiones):** cada generación/región y cada tarjeta de la Pokédex reemplazan el color del equipo por un degradado sutil con los colores oficiales de sus juegos (Rojo/Amarillo/Azul, Oro/Plata/Cristal, Rubí/Esmeralda/Zafiro, Diamante/Platino/Perla, Blanco/Negro, X/Z-A/Y, Sol/Prisma/Luna, Espada/Escudo, Arceus, Escarlata/Púrpura y GO).
- **Arreglo: Desplegables de Generaciones en 2 líneas + Hisui y Meltan aparte:** cabeceras legibles sin cortar nombres ni la barra superior; **Hisui** (`#899–#905`) y **Dex GO · Meltan** (`#808–#809`) pasan a sus propias secciones independientes.
- **Mejora: Limpiar Inventario Pokémon avanzado:** añadidos filtro de antigüedad (`edad0`, `edad0-1`, `edad0-7`, rango libre), valoración opcional (poder usar solo `!4*`), protección **`!#`** (excluir cualquier Pokémon etiquetado, también reconocido como filtro oficial), gestor propio de `!etiqueta` con espacios y protecciones extra (`!intercambiado`, `!compañero1-5`, `!megaevolucion1-3`, `!distancia100-`).
- **Arreglo: Calculadora de Cajas sin valores precargados:** inicia completamente vacía (`0 PC`) sin presets por defecto.

### v3.0.6 (Icono original de intercambio + filtro y avisos reales de actualización en segundo plano)
- **Diseño: Nuevo icono oficial original:** icono propio basado en flechas circulares de intercambio con lupa y filtro de búsqueda central (+ estrella dorada), aplicado a todos los iconos Android (adaptativo, redondo, burbuja flotante) y favicon web.
- **Arreglo: Avisos reales de actualización sin abrir la app (manteniendo limpieza de seguridad):** doble motor ligero cada 30 min (`JobScheduler` + `AlarmManager` no intrusivo `ELAPSED_REALTIME` y reactivación tras instalar con `MY_PACKAGE_REPLACED`), consulta directa sin caché a GitHub Releases y canal de alta importancia — todo **sin añadir ningún permiso nuevo** (cero `RECEIVE_BOOT_COMPLETED`, cero `WAKE_LOCK`, cero `SCHEDULE_EXACT_ALARM`).

### v3.0.5 (Pokédex por generaciones, sprites regionales y de Vivillon, Intercambios automáticos y 5.º nivel de amistad)
- **Nuevo: Pokédex plegable por generaciones:** pestaña `Generaciones` (y acceso rápido `Gen` desde `Nacional`) con acordeones desplegables de `Gen 1 · Kanto` a `Gen 9 · Paldea`, progreso y botón `Desplegar / Plegar` todas.
- **Arreglo: Compleción regional exacta con etiquetas:** un Pokémon con etiqueta de otra región (ej. `122,//galar`) sigue contando como obtenido en su región original (`Kanto`) y su pendiente regional aparece bajo su generación destino (`Galar`).
- **Nuevo: Sprites regionales, alternos y de los 20 Vivillon:** integrados los 57 sprites regionales (Alola, Galar, Hisui y Paldea), 29 formas alternas/hembra/Minior y los 20 patrones oficiales de Vivillon (normal y shiny).
- **Mejora: Estructura unificada (Faltan primero):** `Unown`, `Vivillon`, `Formas` y `Disfraces` muestran `Faltan` primero y ordenan pendientes antes que obtenidos, igual que `Pokédex`.
- **Mejora: Intercambios automáticos y 5 niveles de amistad:** nueva pestaña `Busco` sincronizada desde tus códigos separando **Cienes (100%)** y **★ Shinies** (también en `Matches`, `Ofrezco` y `Tarjeta PNG`), más el 5.º nivel oficial **Amistad eterna (5★ · Remoto)**.
- **Mejora: Limpiar Inventario Pokémon en Pokédex y Código:** renombrado desde *Limpiar Bolsa* y movido a `Pokédex y Código` (7 secciones); **Cajas Tienda** pasa directo al Inicio.

### v3.0.4 (Inicio por categorías troncales, cierre del botón flotante y endurecimiento de seguridad)
- **Diseño: Inicio reorganizado en 6 categorías troncales:** todas las funciones ligadas al código (`Pokédex`, `Vivillon`, `Unown`, `Formas`, `Disfraces` y `Filtros`) pasan a un sub-menú previo bajo **Pokédex y Código**, junto a **Valoración IV y PvP** (IV, PvP, Raids), **Exhibiciones XXL**, **Intercambios**, **Eventos y Competición** y **Bolsa y Tienda** (con navegación atrás paso a paso).
- **Arreglo: Cierre automático del botón flotante:** al cerrar por completo la app desde aplicaciones recientes de Android, la burbuja flotante se quita y libera la captura automáticamente (sigue activa al minimizar para jugar a Pokémon GO).
- **Seguridad: APK de producción endurecida:** compilación `Release` real (`debuggable=false`, optimizada con R8), tráfico estrictamente HTTPS (`usesCleartextTraffic=false`, `network_security_config`), `allowBackup=false`, y comprobador de actualizaciones migrado a `JobScheduler` nativo eliminando los permisos `RECEIVE_BOOT_COMPLETED` y `WAKE_LOCK`.

### v3.0.3 (Precisión XXL real, formas regionales OCR, revisión de códigos y catálogo)
- **Arreglo: Precisión exacta en Exhibiciones XXL:** sincronizados los multiplicadores oficiales de Game Master (`1.55` / `1.75` / `2.0`) en las 1.025 especies (ej. Ninetales `×2.0`), ajustado el redondeo de peso (`±0,005 kg`) y rango IV automático si aún no está valorado.
- **Nuevo: Detección automática de formas regionales en el escáner:** el OCR lee los tipos visibles (ej. `SINIESTRO / NORMAL` → Raticate de Alola `25,5 kg`) usando 86 formas regionales/alternas con sus medias exactas.
- **Nuevo: Revisión interactiva de códigos:** avisa si un código nuevo o ya guardado tiene elementos sin reconocer y permite elegir caso por caso (convertir a Pokémon/familia, expandir rango, filtro oficial, `!etiqueta`, mantener o eliminar).
- **Arreglo: Oricorio y Minior:** eliminada la etiqueta duplicada `//plácido` / `//placido` en Oricorio y añadidos los 7 colores de núcleo de Minior (`rojo`, `naranja`, `amarillo`, `verde`, `azul`, `añil`, `violeta`).
- **Mejora: Novedades de actualización concisas:** el aviso de nueva versión elimina repeticiones, prefijos duplicados y ruido Markdown.

### v3.0.2 (Cabecera compacta, avisos de actualización en segundo plano y lote inicial v4.0)
- **Cabecera móvil corregida sin desbordamiento:** ajuste de proporciones de la barra superior (`sala`, `@perfil`, notificaciones, información y ajustes) + `overflow-x: clip` global para que todos los iconos quepan sin desplazar nunca la pantalla hacia la derecha.
- **Notificaciones de actualización en segundo plano (`WorkManager`):** servicio nativo `UpdateCheckWorker` (canal `sideload`) que comprueba nuevas versiones cada 4 horas con red disponible y bajo consumo, enviando un aviso del sistema incluso si la app está cerrada o no se ha abierto recientemente (una sola vez por versión).
- **Preparación progresiva de sprites originales v4.0 (sin aplicar aún):** completado el lote **`#001`–`#050`** en `assets/v4-sprites/` (**50 especies base**, **8 formas regionales de Alola** y **160 disfraces y clones de película**; **436 archivos SVG validados** en versiones normal + shiny, con `appliedToApp: false`), listo para continuar a partir de `#051` hasta la v4.0.

### v3.0.1 (Parche de estabilidad y catálogo de formas)
- **Corrección definitiva de notificaciones en salas:** comparación estricta anti *ping-pong* entre relays, descarte de eventos Nostr antiguos por `created_at`, normalización automática `v2 → v3` (`{ dex }` → `dexId`) y deduplicación persistente para evitar notificaciones repetidas cuando un amigo no ha hecho cambios.
- **Nuevas formas y variantes:** Dialga y Palkia **Forma Origen**, **Rockruff** (Normal / Crepuscular), **Urshifu** (Estilo Brusco / Fluido), **Gimmighoul** (Andante / Cofre), las **63 variantes de Alcremie**, Kyurem Negro/Blanco, Hoopa Desatado, Necrozma Melena/Alas, Zacian/Zamazenta Supremos, Hippopotas, Hippowdon y Unfezant.
- **Etiquetas de Pokédex limpias:** los Pokémon sin formas alternas ya no muestran sugerencias falsas de región/forma; solo aparecen formas reales y etiquetas de género (`//macho`, `//hembra`) en especies con diferencias destacables o evolución dependiente de género.

### v3.0.0 — Refactor integral TradeSync PG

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

TradeSync PG es una herramienta comunitaria independiente creada por aficionados. No está afiliada, respaldada ni patrocinada por Scopely, Inc., Nintendo, Creatures Inc., GAME FREAK Inc. ni The Pokémon Company.
