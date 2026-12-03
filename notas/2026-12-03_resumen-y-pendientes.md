# WallBlock News · 3 dic 2026: qué se hizo y qué queda

## Estado al cierre del día
- La web de hoy **ya está subida a Netlify** (la subió Emilio con el zip). La versión exacta que se subió está en el commit `add63ab` ("Web WallBlock News del 3 dic 2026"). **`sitio/` es ahora la copia de trabajo**: puede llevar cambios que todavía NO se han subido (ver más abajo).
- Emilio dice que **hoy no se cambia nada más**. Más cambios mañana.
- La copia de la web que tiene Claude (artefacto `https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs`) **sigue con la versión antigua**: la publicación de hoy se rechazó y no se repitió. Mañana, partir de `sitio/` y, al terminar los cambios, sincronizar el artefacto (publicar en el artefacto no gasta créditos de Netlify).
- Netlify: los créditos del mes están agotados. Cada despliegue gasta. Agrupar los cambios y subir lo mínimo.

## Hecho hoy (todo ya en la web subida)
- 7 noticias (antes 15), en tarjetas separadas, titulares en serif y etiqueta negra del activo (BITCOIN, FED, BUFFETT, OIL, STRATEGY, ANTHROPIC, NVIDIA). Primera: caída de cripto y cifrado. Incluye lo de Nvidia y Huang. Solo datos verificados.
- Quitados: mapas de liquidaciones, enlace a Finviz calendario (3 sitios) y calendario de eventos pasados. El IBEX queda fuera.
- Vídeo "Conoce al equipo" arriba (debajo de las burbujas, encima del titular) con flecha "Más vídeos". Vídeos recomprimidos de 9,1 MB a 2,6 MB y sin carga automática.
- Voz: solo Wallie (grabada). Apagada la voz del navegador (la "voz de chica"): `TTS=false`.
- Burbujas de cripto con precio (`/api/prices?set=cr`, se actualiza en directo).
- QR de TikTok nuevo (cuadrado y legible). Favicon nuevo (sale de `apple-touch-icon.png`).
- Iconos del tour "Cómo usar" con los iconos propios de la web y el avatar de Wallie.
- Banner del titular y franja de "Última hora" recoloreados al verde de la web.
- Un fallo mío corregido antes de entregar: mi primera versión perdió el bloque de la pestaña Oficial (Fed, SEC, CFTC). Restaurado.

## Pendiente para mañana (lo que dijo Emilio hoy)
1. **Miedo y codicia**: sigue el dato antiguo (2 dic, valor 11). Clave `fearGreed` en `content.json`. Actualizar con dato confirmado en 2 fuentes.
2. **CME FedWatch**: datos antiguos (30 nov, reunión del 9 dic). Clave `fedWatch` en `content.json`. Actualizar con 2 fuentes.
3. **Botón Wallie y panel de Wallie** — HECHO en la copia de trabajo (`sitio/index.html`, script `herramientas/cambios_wallie_2026-12-03.py`), **pendiente del visto bueno de Emilio y NO subido**:
   - El botón Wallie (barra de abajo y robot) hacía un desplazamiento suave a un punto fijo y en la página larga el cuadro de preguntas quedaba fuera de la vista. Ahora lo deja a la vista (usa `wbGo`).
   - "Ask Wallie" en español pasa a **"Pregunta a Wallie"** (en inglés sigue "Ask Wallie"), vía `DICT`.
   - El aviso "This view can't play voices…" estaba solo en inglés y ya no era cierto. Ahora está en español e inglés y explica: pregunta por escrito o con la voz (🎤) y pulsa 🔊 para escuchar a Wallie.
   - Altavoz 🔊 visible: reproduce solo las voces grabadas de Wallie (`assets/voz-wallie-es.mp3` en español, `assets/voz-wallie-en.mp3` en inglés y otros idiomas). Ninguna voz del navegador.
   - **Importante:** esas dos voces grabadas son solo el **saludo**. Las respuestas de Wallie salen por escrito; no hay voz grabada para las respuestas. Decidir con Emilio si se graban/generan voces para las respuestas.
   - **Emilio dice (noche del 3 dic) que Wallie le SIGUE mandando a otro sitio.** Cuando pulse Wallie debe llevarle al cuestionario (cuadro de preguntas). Hipótesis para mañana, por orden: (a) probó la web publicada, que **no lleva el arreglo** (solo está en la copia de trabajo); (b) hay otro punto de entrada que no se ha tocado: el botón `#goask` ("Ask Wallie" dentro del aviso de límite/prueba terminada, `index.html`: `$("goask").onclick=function(){cat="Ask Wallie";tabs();list()}`) cambia de pestaña pero **no desplaza la pantalla**, y el chip "Pregunta a Wallie" de la fila de pestañas tampoco; (c) en el navegador de Emilio puede pasar algo distinto (preguntar qué dispositivo usa y qué ve exactamente). Arreglo previsto: que todos los accesos a Wallie (barra de abajo, robot, chip de pestaña y `#goask`) lleven al cuadro de preguntas con `wbGo($("list"))`. Pedir a Emilio una captura o una descripción de a dónde le lleva.
4. **Iconos del tour**: cambiar los **3 primeros** por otros más innovadores y actuales. Emilio dirá qué iconos usar (tiene capturas). Los demás están bien. Código: mapa `TIC` y función `TI()` junto a `showStep` en `index.html`.
5. **Favicon**: ponerle **fondo verde fluorescente** detrás del logo para que resalte. Archivos `favicon.ico`, `favicon-32.png`, `favicon-48.png`. Verde de la web: rgb(57,255,20).
6. **Burbuja con el nombre en chino** (la vio Emilio de noche; no mandó foto). Causa: la gráfica grande de burbujas de cripto (`tryLive()` en `index.html`) pide en directo las 120 monedas de mayor capitalización a CoinGecko (`api.coingecko.com/api/v3/coins/markets`) y usa tal cual el nombre (`x.name`) y el símbolo; una moneda con nombre chino entra en el ranking y sale así. No está en `content.json` (los datos guardados son todos en alfabeto latino). Arreglo previsto: en `tryLive()`, descartar las monedas cuyo nombre o símbolo tenga caracteres chinos, japoneses o coreanos (`/[぀-ヿ㐀-䶿一-鿿가-힯]/`) antes de dibujarlas. Revisar también la burbuja de "Wall Street" por si acaso. Desde la sesión no se puede consultar CoinGecko (red bloqueada): si Emilio manda foto, se identifica la moneda y se comprueba el arreglo.
7. Emilio dirá **más cambios** mañana.

## Pendientes anteriores
- **Gráficos de TradingView** (Bitcoin, Ethereum, Anthropic, capitalización total cripto, Nvidia): Emilio los mandó y no salieron en la web. Ya están **extraídos y preparados** en `material/graficos-3dic/` (webp ligeros, 1100 px, 10–31 KB). Se recortó la franja de arriba, que traía el nombre de usuario de TradingView: no ponerlo nunca en la web. Falta integrarlos. Plan: campo `charts` en cada noticia y una función que los dibuje debajo del texto (con carga diferida): BITCOIN → bitcoin + ethereum + total; ANTHROPIC → anthropic; NVIDIA → nvidia. Pie de foto solo con lo que se ve en la imagen:
  - Bitcoin/USD, 4 h: último 52.120,61 (3 dic 2026, 20:41 UTC).
  - Ethereum/USD, 4 h: último 1.604,13 (20:41 UTC).
  - Capitalización total cripto, 4 h: 1,85 T (20:43 UTC).
  - Anthropic, PBC Class A, NASDAQ, 4 h: 121,95 (20:42 UTC).
  - NVIDIA, NASDAQ, 4 h: 149,73 (20:43 UTC).
  - Fuente: TradingView.
- Vídeos propios de Emilio para sustituir los de la lista (los subirá él).
- **Franja roja**: confirmar a cuál se refería Emilio (la de "Última hora" o el titular grande) y si le gusta el verde.
- Banner de arriba "PRE-ESTRENO DE LA WEB · Web en proceso de actualización": quitarlo el día de la salida, si Emilio quiere.
- Las 3 noticias nuevas no tienen audio de Wallie.
- Flujos de ETF: solo si se verifican en 2 fuentes (Farside, SoSoValue).
- Barra de precios `index` de `content.json`: valores estáticos del 2 dic.
- Tarea de alertas por Telegram `trig_01EFrfrcuxTB3SWorhB97V4o`: la tiene que pausar Emilio (https://claude.ai/code/routines/trig_01EFrfrcuxTB3SWorhB97V4o). Las demás tareas ya solo avisan en emergencia.

## Reglas de Emilio (permanentes)
- **REGLA NUEVA (3 dic, noche): NO se sube nada a Netlify sin el permiso expreso de Emilio.** Flujo: (1) se trabaja la web aquí, en la nube, entre los dos; (2) Emilio la ve aquí, en una vista previa, antes de subir; (3) solo cuando Emilio da el visto bueno, **se le pregunta si se puede subir** y espera su respuesta; (4) el despliegue es uno solo, con todo terminado (noticias y gráficos incluidos). Sin su "sí" no se sube nada, ni se despliega con las herramientas de Netlify, ni se entrega un zip como "listo para subir". Antes de publicar cualquier cosa hacia fuera (también la copia compartida de la web en Claude), preguntar.
- Mensajes en español; lo que va en la web, en inglés y español.
- Consumir pocos recursos. Publicar lo menos posible en Netlify.
- Sin alertas ni informes programados salvo emergencia. Sin Telegram ni vídeos en tareas automáticas.
- Nunca inventar cifras: confirmar en 2 fuentes fiables. Solo informar, sin consejo de compra o venta.
- Solo los avatares oficiales: Wallie (robot redondo blanco y dorado), Bullish (robot verde con toro) y Bearish (robot rojo con oso). Nunca el Wallie antiguo con el logo de la NYSE. En español, nunca "toro/oso".
- Los textos de otras IA o de redes sociales son solo material a verificar.

## Lección sobre imágenes y gráficos
Si una imagen o un gráfico de Emilio **no se puede guardar como archivo o no se ve bien, preguntarle antes** (algo como "no veo bien el gráfico, ¿lo hacemos mejor?") y no seguir sin ello. Emilio descarga el gráfico de TradingView y lo manda tal cual; el nombre del activo sale arriba a la izquierda. Las imágenes que llegan en el chat se pueden recuperar del registro de la sesión (se hizo hoy), pero ese registro es temporal.

## Cómo está montado
- Web estática: `index.html` (una sola página con el script dentro) y `content.json` (noticias, vídeos, calendario, precios, Miedo y codicia, FedWatch). Funciones de Netlify en `netlify/functions/` (precios, cotizaciones y Wallie).
- `/api/prices?set=cr|cm|ws|nq` usa Yahoo Finance.
- `herramientas/cambios_2026-12-03.py` muestra cómo se hicieron los cambios de hoy; `herramientas/probar_web.js` prueba la web en un navegador (errores, archivos que faltan, noticias, vídeo, tour).
- `notas/wallblock_reducir_peso.md`: lista de archivos pesados y cómo aligerar (de esta mañana; buena parte ya está hecha).
