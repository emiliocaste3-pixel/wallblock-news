# Sistema de vídeos de WallBlock News

Documento de referencia para no empezar de cero cada vez. Escrito el 13 nov 2026 después de rehacer el vídeo
de apertura tres veces por no tener esto guardado.

## 1. Reglas fijas (de la skill `wallblock-news` de Emilio)

- **Solo los avatares oficiales nuevos:** Wallie (robot blanco y dorado), Bullish (toro robot blindado verde) y
  Bearish (oso robot blindado rojo). Nunca el Wallie antiguo con el logo de la NYSE.
- **Nombres sin traducir** en todos los idiomas: Wallie, Bullish, Bearish, WallBlock News. En español **nunca**
  «toro» ni «oso»: siempre «Bullish» y «Bearish».
- **Siempre dos idiomas:** español **y** inglés (`_ES` / `_EN`), salvo que Emilio pida uno solo.
- Horas como «hora europea» / «European time» (y ET si ayuda).
- **Informar, nunca aconsejar.** Sin cifras inventadas: si no hay dato fiable, se deja fuera.
- Formato de números: español `7.405,2` y `−0,82 %`; inglés `7,405.2` y `−0.82%`.
- Sin calavera. Sin Nvidia mientras Emilio no diga lo contrario (petición del 13 nov).
- Menos de 1 minuto para redes sociales; vertical 1080×1920.

## 2. Formato diario (lo que Emilio ya tiene hecho)

Referencia: `assets/e9a146e0e7fb29d63192df5d1072e3c0.mp4` (apertura del mié 11 nov, 56 s, 1080×1920, en inglés).
Contactos en `video/ref/formato_diario_11nov_contactos.png`.

Es un **diálogo de los tres avatares en bocadillos**, no una voz en off:

| Elemento | Qué es |
|---|---|
| Etiqueta arriba a la derecha | quién habla: `NEUTRAL · WALLIE`, `BULLISH` (verde), `BEARISH` (rojo) |
| Wallie (abajo izq.) | guía neutral: abre («Hi! I'm Wallie. Today we learn to read 4 market charts») y cierra («Follow WallBlock News so you don't miss a thing!») |
| Bullish | la visión alcista de cada dato, bocadillo verde |
| Bearish | la visión bajista de cada dato, bocadillo rojo |
| Pantallas | «Wall Street Open» → «How the market opens» (S&P, Nasdaq, Dow) → 4 gráficos de TradingView con recuadro **LESSON** (CoreWeave, S&P 500, Brent, Bitcoin) → «This week» (calendario) |
| Pie | `WALLBLOCK NEWS` · «Not financial advice» |

**Esa pista de audio está vacía** (−91 dB): el vídeo del 11 nov y el de presentación del equipo
(`cb31f64a…mp4`) no llevan voz. Los diálogos son solo texto en bocadillos.

## 3. Voces (resuelto el 4 dic 2026: sí existen y están guardadas)

Carpeta `video/voces/`:
- `voz-wallie-es.mp3` y `voz-wallie-en.mp3`: la voz de Wallie (ES y EN).
- `wallblock-intro-es.mp4`: Wallie, Bullish y Bearish presentándose en español (las tres voces).
- `wallblock-video-dia-2026-12-04.mp4`: **previsualización SIN voz** (lleva la etiqueta «PREVISUALIZACIÓN · SIN VOZ» y el
  audio está vacío, −91 dB). No es una referencia de voz, sí de estructura y diseño: cartel 1 con gancho en pregunta,
  mapa de burbujas, Bullish con lo que sube y Bearish con lo que cae, en 38,5 s.

Según la skill `wallblock-videos` (copia en `skills-backup/wallblock-videos.md`) son **voces naturales de un conector de
voz (ElevenLabs)**: Wallie = su voz establecida (ES y EN); Bearish = voz establecida, más activa y con gancho
(sobre todo en español); Bullish = español: mezcla 60 % «Alex» + 40 % «Adam», inglés: «Michael». Nunca robóticas.

Antes de cada vídeo se comprueba que hay herramienta de voz en la sesión (conector o audios de Emilio). Si no la hay:
**parar y avisarle en una línea** y ofrecer (a) reconectar el conector, (b) que envíe los audios por línea, (c) hacerlo
desde su ordenador con la app de escritorio. Nunca entregar un vídeo mudo ni con voz sintética básica.

Emilio pidió también que se abriera una carpeta de su ordenador con las voces de los avatares. El 4 dic no había
ningún ordenador conectado (`list_computer_folders` vacío); hay que conectarlo desde la app de escritorio
(Ajustes → Claude Code → Remote Control) y compartir esa carpeta.

Los motores del contenedor (`espeak-ng`, MBROLA, SVOX Pico) son voces básicas: **Emilio las rechazó**. No usarlas.

## 4. Qué NO repetir (error del 13 nov) y reglas vigentes de la skill

- El 13 nov se entregó un vídeo con **una sola voz sintética en off, sin los avatares hablando, con música de fondo y
  efectos**: contra la skill (avatares con su propia voz, sin música, sin campana) y contra el formato.
- Reglas vigentes (resumen; texto completo en `skills-backup/wallblock-videos.md`): solo **español** desde el 26 nov
  (salvo que pida inglés); 30–40 s (explicativos 20 s); los avatares cambian cada 3–4 s en orden
  Wallie → Bullish → Bearish con cortes secos; el primer fotograma es el cartel 1 con la voz de Wallie desde el
  segundo 0 (nunca en blanco); **sin música ni campana**; pie «Deja tu comentario, dale a me gusta si te ha gustado y
  compártelo» + iconos de X, YouTube, TikTok e Instagram; **proponer primero el texto y la estructura y construir solo
  tras el sí de Emilio**; archivos `WallBlock_<tipo>_<YYYY-MM-DD>_ES.mp4`.
- El formato del 11 nov (bocadillos) sigue siendo referencia visual (§2).

## 5. Guion por avatar (plantilla)

Cada línea lleva su avatar. Wallie abre y cierra; Bullish y Bearish dan su visión de cada dato (siempre como
información, sin recomendar comprar ni vender). Escenas del 13 nov, aprovechables como base:
hook cripto → Wall Street → Asia → petróleo → Fed 9 dic → cierre.

## 6. Herramientas (carpeta `video/tools/`)

Render de escenas HTML → vídeo (Playwright + ffmpeg), tiempos a partir de la duración de cada frase, subtítulos
palabra a palabra, mezcla de audio con ducking y loudnorm en dos pasadas.

```
python3 gen_voice.py            # voz (motor básico) por segmento; escribe durations.json y speech.json
python3 build_cfg.py            # calendario de escenas -> cfg_es.json / cfg_en.json
python3 mix2.py es|en           # mezcla de audio
NODE_PATH=$(npm root -g) node render.js cfg_es.json silent_es.mp4     # imagen
ffmpeg -i silent_es.mp4 -i audio_es.m4a -c copy -movflags +faststart salida_ES.mp4
```

Las escenas (`scene.html`) hoy son el vídeo de voz en off del 13 nov. Para el formato diario correcto hay que
rehacerlas con bocadillos por avatar (§2).

## 7. Qué hay guardado en este repositorio (4 dic 2026)

| Carpeta | Contenido |
|---|---|
| `video/voces/` | voces de Wallie (mp3), la intro con los tres avatares hablando y la previsualización SIN voz del 4 dic |
| `video/entregas/` | mis 4 vídeos del 13 nov (v1 y v2, ES y EN); **ninguno aprobado** |
| `video/tools/`, `video/ref/` | herramientas de montaje y contactos de referencia |
| `skills-backup/` | copia del texto de las skills `wallblock-news`, `wallblock-videos` y `noticias-financieras` |
| `versions/` | las versiones de la web (ver `versions/README.md`) |

## 8. ElevenLabs conectado (4 dic 2026) y lo que se encontró

- El conector ya funciona en la sesión: `creative_generate_speech` (voz), `creative_list_voices`, `creative_design_voice` +
  `creative_save_designed_voice` (diseñar una voz nueva), `creative_transcribe_audio`, `creative_generate_video`, etc.
- **La cuenta conectada es de nivel gratuito**: 10.000 caracteres al mes (8.701 sin gastar el 4 dic), límite de 3 voces
  propias y **0 voces guardadas**. Tampoco tiene **ningún flujo** previo. Es decir: **aquí no están guardadas las voces de
  Wallie, Bullish y Bearish**. Si se hicieron con otra cuenta de ElevenLabs, hay que conectar esa o pasar los nombres/IDs.
- Los nombres de la skill son ambiguos: en la biblioteca hay decenas de voces llamadas «Alex», «Adam» o «Michael». IDs
  candidatos, **sin confirmar con Emilio**: Adam (voz predefinida de ElevenLabs) `pNInz6obpgDQGcFmaJgB`; Michael
  «Calm and helpful» (inglés) `xFBlc0lDJLcnFIXXtMm2`. Para Alex en español hay varias (p. ej. `HQ5bXqNBmx4NxyFLSjCA`,
  `7ilYbYb99yBZGMUUKSaf`); no se sabe cuál.
- Referencia de cómo suena Wallie: `video/voces/voz-wallie-es.mp3` y `voz-wallie-en.mp3`.
- Gasto: un vídeo de 30–40 s son unos 600–800 caracteres. Usar **`generations_count: 1`** (por defecto genera 2 versiones y
  gasta el doble) y **nunca reintentar** una generación (cobra otra). Antes de generar, comprobar los créditos con
  `account_get_usage` y, si es largo, `estimate_only`.
- Regla de la skill: **proponer el guion por avatar y esperar el sí de Emilio antes de generar nada.**

## 9. Emilio: su cara y su voz (4 dic 2026)

- **Su cara:** sale en la imagen del equipo, `versions/base-2026-12-04/assets/wallblock-equipo.jpg` (y `wallblock-equipo.mp4`):
  traje azul marino, camisa blanca y gafas, entre Bullish, Wallie y Bearish en un estudio. Es la base del cartel 3. Emilio
  dijo que se puede coger la cara de ahí, que puede dar una foto suya o que se puede crear un avatar suyo.
- **Su voz:** Emilio confirma que **no ha clonado su voz** y que nadie más ha usado su cuenta. La cuenta de ElevenLabs
  conectada no tiene ninguna voz guardada. Opciones: (a) crear una clonación de voz en ElevenLabs con una grabación limpia de
  1–3 minutos (puede exigir plan de pago; la cuenta es gratuita) y luego usarla desde el conector; (b) pasar un vídeo o
  audio suyo y usar su grabación real (sin clonar), p. ej. para el gancho que él mismo añade al principio.
- Un avatar suyo hablando con los labios sincronizados es posible con las herramientas de vídeo del conector
  (guía `lipsync-or-combine`), pero gasta muchos más créditos; no hacerlo sin avisarle antes del coste.
- Las voces de Wallie, Bullish y Bearish siguen **sin confirmar**: proponer a Emilio una frase de prueba por avatar
  (1 versión cada una, unos 300 caracteres) para que elija, antes de generar ningún vídeo.

## 10. Carpeta de voces y cuenta de ElevenLabs (4 dic 2026, tarde)

- `video/voces/LEEME.md` explica cada archivo. Las voces de Bullish y Bearish solo existen, de momento, en los cortes de la intro
  (`video/voces/avatares/`, con música de fondo). Las pistas limpias están en el historial de la cuenta de ElevenLabs con la
  que se hicieron.
- **Hipótesis fuerte:** el conector quedó enlazado a una cuenta de ElevenLabs **distinta** (gratuita y vacía) de la que Emilio
  usó para las voces y para clonar la suya (él dice que tiene una clonación suya). Hay que **desconectar y volver a conectar**
  ElevenLabs en https://claude.ai/customize/connectors entrando con la cuenta correcta (la que muestra «My Voices»).
- El vídeo del equipo (`wallblock-equipo.mp4`, 8 s) tiene audio de ambiente, no una frase hablada de Emilio.

## 11. Zip de voces recibido (4 dic 2026)

Emilio subió `Voces_avatares_WallBlock.zip`: solo contiene `Voces avatares WallBlock News.md` (copia en `video/voces/`). No trae audios ni
IDs de voz. Las voces exactas de Wallie y Bearish siguen sin identificar; ver `video/voces/LEEME.md` para lo que sí se sabe y las
candidatas por probar.

## 12. Voz clonada de Emilio: está en Fish Audio (4 dic 2026)

Emilio subió `Emilio-voz-clonada.mp3` (copia en `video/voces/emilio/`). Metadatos: `fish.audio`. Su voz clonada vive en **Fish Audio**,
no en ElevenLabs; para usarla se genera el audio allí y se sube aquí (o, opcionalmente, se guarda su clave de Fish Audio con el
formulario seguro y se genera desde aquí). Las voces de los avatares siguen sin identificar (ver §10 y §11). Ejemplo hecho:
`video/entregas/WallBlock_prueba-voz-Emilio_2026-12-04.mp4`.

## 13. Dónde pueden estar las voces de los avatares: almacén de la web viva (4 dic 2026, pendiente de revisar)

- La web viva (https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs) tiene un **almacén de archivos con 717 ficheros (471 MB)**. Además de las intros,
  hay **cientos de clips mp4 cortos (120–350 KB, unos 3–4 s)** subidos el 6 y el 12 nov (p. ej. 30 clips el 12 nov a las 13:00 y 18 a las 20:54).
  Por tamaño y duración podrían ser **las frases sueltas de cada avatar**. **Sin comprobar** (no se descargó ninguno).
- Cómo seguir: listar con `Artifact list scope=assets`; la paginación admite un cursor (`after`) que es base64 de `<nanosegundos>.<id>`, así se
  salta a una fecha (12 nov 00:00 UTC = `1794441600000000000`). **Cada archivo se lee con una llamada** (`read` con el id de 32 caracteres como
  `path`; en el primer intento con varios a la vez falló). Mirar si llevan voz (`volumedetect`), de quién es (subtítulos o tono) y copiar los
  buenos a `video/voces/avatares/`.
- La web base y el borrador (`GAdt8…`) tienen el almacén **vacío** (0 archivos): los archivos de allí están dentro de la propia página.
- El otro chat de Emilio (con búsqueda en chats anteriores) cita vídeos con las voces de siempre: cierre 12 nov
  (`WallBlock_cierre_2026-11-12_ES.mp4`), apertura 13 nov ES y EN (v3) y apertura 16 nov ES y EN. Están en **chats anteriores**, a los que esta
  sesión no llega; si Emilio los descarga y los sube aquí se pueden sacar las voces de cada avatar.

### 13b. Resultado de la búsqueda en el almacén (4 dic 2026)

Muestras descargadas (en `video/voces/almacen-web-viva/`, el nombre es el id del almacén):
- `270be3c7…`, `28caa2e3…`, `8bdbc853…`: **solo audio** (mp4 sin imagen), 23,7 / 30,4 / 31,0 s, voz **masculina grave** (tono medio 118–120 Hz), sin
  música. Del 6 y el 12 nov. Son pistas de voz de vídeos.
- `16010792…`: vídeo vertical de **66 s** del 6 nov («Fri Nov 6 · Midday», en inglés, Wallie con el diseño antiguo del círculo dorado), voz masculina
  (132 Hz) leyendo los bocadillos. Es la voz de Wallie «de siempre» en esa época.
- **Los lotes**: el almacén guarda las pistas en tandas por fecha (30 el 12 nov a las 13:00, 18 el 12 nov a las 20:54, ~31 el 17 nov a las 13:05, 8 el 17 nov
  a las 20:50, 10 el 17 nov a las 21:56…). Por tamaño (120–470 KB) y por ser de las fechas en que se fijaron las voces (17–19 nov) **es muy probable que ahí estén las
  voces de Wallie, Bullish y Bearish**, una por frase. **Falta**: descargarlas (una llamada por archivo, ~700 en total), separar por tono quién habla en
  cada una y copiarlas a `video/voces/avatares/`. No se pudo escuchar ninguna, así que no se sabe aún qué avatar es cada una.
- Cursores útiles para listar (base64 de `<ns>.<id>`): 12 nov 00:00 UTC `MTc5NDQ0MTYwMDAwMDAwMDAwMC4wMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMA`;
  17 nov 00:00 UTC `MTc5NDg3MzYwMDAwMDAwMDAwMC4wMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMA`.
- **Emilio guardará la información de las voces en la skill** (4 dic): cuando lo haga, usarla como fuente principal y repetir esta búsqueda solo si falta algo.
