# WallBlock News · TRASPASO (estado a 17 dic 2026)

Para pegar o subir a cualquier otra conversación de Claude. Resume todo lo hecho el 15-17 dic, los problemas que hubo al subir la web y lo que queda pendiente.

## 1. Quién y cómo
- **Emilio** es el dueño de **WallBlock News** (https://wallblocknews.com), web de noticias financieras en español e inglés. La construye a mano cada día (le llevaba ~2 horas) y está muy cansado de repetir los mismos errores.
- Responder **siempre en español, corto y claro**. No pedirle instrucciones: Claude debe llegar con todo preparado (sobre todo el **calendario económico**).
- Solo informar, **nunca aconsejar comprar o vender**.
- Todo va en **ES y EN** (noticias, carteles, vídeos, calendario).
- **No cambiar la estructura de la página.** Solo cambia el contenido del día. Si hace falta un bloque nuevo, se propone y se espera.

## 2. Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Web en producción | https://wallblocknews.com (Netlify) |
| Sitio Netlify | nombre `wallblocknews` · site id `d9c5e527-f945-4636-9293-9115d3125a85` · panel https://app.netlify.com/projects/wallblocknews · **no está conectado a Git**: se sube a mano / por API |
| La "web reformada" | Artifact privado **«WallBlock News · Base 4 dic 2026»**, slug `457415c7-ebed-4cc8-a97e-50594603cd15` (343 archivos). Es la **base del 4 dic con lo del 15 dic**; **no se actualiza sola cada día**. La web real del día es la carpeta que Emilio sube a Netlify |
| Rutina, comprobador y archivos de despliegue | GitHub `emiliocaste3-pixel/wallblock-news`, rama `claude/trusting-edison-g0nkoy`, carpeta `wallblock-rutina/` (y este ZIP) |
| Skill de estructura | `wallblock-estructura-web` (en la cuenta de Emilio): estructura fija y qué no tocar |
| Tarea programada | «WallBlock preparación diaria», id `trig_01JyrKi1XP1SXM8YjjXhqkpi`, lunes a viernes 07:33 (Madrid). Última ejecución: 17 dic 06:33 UTC, correcta. Próxima: 18 dic. Texto en `06_tarea_programada_prompt.txt` |

## 3. Qué se hizo (cronología)
**15 dic**
1. Emilio preguntó dónde estaba "la web reformada": es el artifact de arriba.
2. Se montó el sitio completo a partir del artifact (343 archivos, comprobados por hash) + el ZIP parcial de Emilio por encima (59 páginas de noticias y los 2 vídeos del 15 dic) → ZIP de 335 archivos.
3. Se subió a Netlify (deploy `6b21324366b2a0f1071f6ef3`, 12:28 UTC) **con** las 3 funciones y `netlify.toml` (ver problema 1).
4. Emilio vio las noticias **duplicadas**. Se corrigió y se subió de nuevo (deploy `6b2137526de1c4806ee357c1`, 12:49 UTC). Detalle en el problema 4.
5. Se escribió la rutina diaria, un comprobador automático y se programó la tarea de preparación diaria.

**16 dic** · Se publicó otro deploy `6b227327e2f276c06ef594e6` (11:16 UTC, 56 archivos nuevos, noticias del 16 dic, 3 funciones, 2 reglas de cabeceras). **Ese lo subió Emilio u otra sesión, no esta.** A 17 dic es el que está en producción.

## 4. Problemas que hubo y cómo se resolvieron
1. **Subir solo el ZIP rompe la web.** Una subida a Netlify **sustituye el sitio entero**. El sitio en producción tiene 3 funciones (`/api/prices`, `/api/quotes`, `/api/wallie`) y 2 reglas de cabeceras (`netlify.toml`) que el ZIP de contenido no trae. Sin ellas se rompen los precios y Wallie. Solución: subir siempre la carpeta COMPLETA (`despliegue/` + web). Las ~5.000 "files scanned" de Netlify son `node_modules` por `package.json`, no páginas.
2. **`prices.mjs` de `despliegue/` está desfasada.** Es la del 3 dic (sacada de git). La de producción se modificó el 10 dic. El deploy del 15 dic la sobrescribió con la vieja; el del 16 dic ya lleva la buena (huella `0d949c7e…`). **No usar la de este ZIP** para subir: coger la que hay en producción (panel de Netlify → Functions) o la carpeta local de Emilio.
3. **Vídeos grandes.** El conector del artifact solo deja bajar archivos de hasta 4 MB. Los vídeos diarios del 8-11 dic (5-9 MB) no se pudieron recuperar. Emilio dijo que los de los días 8 y 9 se podían dejar fuera. **Pero `content.json` cita los del 10 y 11 dic** (`assets/video-2026-12-10-{en,es}.mp4` y `assets/video-2026-12-11-{en,es}.mp4`): sin esos archivos salen reproductores rotos. Pendiente (ver sección 6).
4. **Noticia doble al abrirla (ordenador y pantalla grande).** Causa: el `index.html` del 15 dic pintaba un **segundo cartel vertical** (`image_full` / `image_full_es`) dentro del texto de cada noticia. El del 14 dic no lo hacía. Arreglo en `index.html`, función que pinta `#wbcart details`:
   - antes: `<div class="txt">'+((es&&x.image_full_es||x.image_full)?'<img class="wbfull" src="'+esc(es&&x.image_full_es||x.image_full)+'" alt="'+esc(t)+'">':'')+'<h3>'`
   - después: `<div class="txt"><h3>'`
   - y se quitó la regla CSS `#wbcart img.wbfull{...}`.
   Resultado: tarjeta = foto (cartel horizontal) + "Ver la noticia" + texto debajo. Probado en navegador a 1100, 1440, 1920 y 2560 px y en móvil, ES y EN; Emilio confirmó "ya no se duplica". `content.json` aún trae `image_full`/`image_full_es` en las noticias del 15 dic: es dato muerto, pero el comprobador lo avisa. Una copia del `index.html` arreglado está en `referencia_15dic_arreglada/`.
5. **Calendario económico sin dar.** El 15 dic Emilio tuvo que pedirlo. Raspar Trading Economics o Yahoo no sirve (cargan con JavaScript) e Investing devuelve 403. Se usa búsqueda web (modo extendido) contrastando 2 fuentes. Horas de España = hora de Nueva York + 6 h.
6. **Estructura cambiada, carteles EN que faltaban, datos de días anteriores.** Solución: la rutina (`01_RUTINA_DIARIA.md`) y el comprobador (`02_chequeo_web.py`).
7. **Desde el entorno de Claude en la nube no se puede abrir wallblocknews.com** ni `*.netlify.app`. Las pruebas visuales se hacen en local (servidor + navegador de prueba). Hay que decirlo claro: "probado en local, no visto en tu dominio".

## 5. Cómo se sube a Netlify (sin credenciales)
1. Preparar una carpeta con: `index.html`, `content.json`, `assets/`, `fotos/`, `img/`, `news/`, `noticias/`, `sw.js`, `manifest.webmanifest`, etc., más `netlify.toml`, `package.json` y `netlify/functions/{prices,quotes,wallie}.mjs` (la buena de `prices`).
2. Pasar el comprobador: `python3 -I 02_chequeo_web.py <carpeta> AAAA-MM-DD <index_base_4dic.html>`. Cualquier ERROR = no se publica.
3. Con el conector de Netlify: operación `deploy-site` con el `siteId` → devuelve un comando `npx -y @netlify/mcp@latest --site-id … --proxy-path "<URL de un solo uso>"` que se ejecuta **dentro de la carpeta**. Esa URL es secreta: no pegarla en chats ni commits. Para otro deploy hay que pedir otra.
4. Verificar el deploy: estado `ready`, **3 funciones**, **2 reglas de cabeceras**, y que "new files" sea lo esperado.
5. Si algo sale mal: **no restaurar ni hacer rollback de deploys**; corregir y subir de nuevo (arreglar hacia delante).

## 6. Pendiente
- **Vídeos 10 y 11 dic** (4 archivos): o se suben a `assets/`, o se quitan esas 2 entradas de la lista `videos` de `content.json`. No comprobado tras el deploy del 16 dic.
- Cambiar `prices.mjs` de `despliegue/` por la de producción.
- Comprobar que la web de cada día **no vuelve a traer** `image_full` ni `wbfull` (el comprobador lo marca).
- Paneles con fecha antigua (mapa de calor cripto, acciones, burbujas con "4 dic") y 11 fotos del 15 dic sin apuntar en `fotos/licencias.csv`: avisos del comprobador, no errores.
- La tarea programada compara el calendario con el `content.json` **del artifact** (base 15 dic), que ya está desactualizado. Cambiar a la copia viva o actualizar el artifact. Además se creó **sin conectores guardados**: si no puede leer el artifact, lo dice en una línea y sigue. Para añadir conectores: https://claude.ai/code/routines/trig_01JyrKi1XP1SXM8YjjXhqkpi
- Calendario de la semana a vigilar (hora de España): ventas minoristas EE. UU. 16 dic 14:30 · BoE 17 dic 13:00 · BCE 17 dic 14:15 · BoJ 18 dic.

## 6b. Reglas de oro (resumen de la rutina)
1. La estructura no se toca.  2. Todo en ES y EN.  3. Claude pregunta UNA vez, al principio, con lista cerrada.  4. No se publica con ERRORES del comprobador.  5. Se sube la carpeta COMPLETA (web + funciones + `netlify.toml`).  6. Noticia abierta = sin cartel repetido.  7. Sin dato nuevo en un panel = vacío, nunca el de ayer.

## 7. Contenido de este ZIP
- `00_LEEME_PRIMERO.md` · este resumen
- `01_RUTINA_DIARIA.md` · checklist completa del día (A-F) y estructura fija
- `02_chequeo_web.py` · comprobador previo a publicar (sale con código 1 si hay errores)
- `despliegue/` · `netlify.toml`, `package.json`, `netlify/functions/*.mjs` (**`prices.mjs` desfasada**, ver problema 2)
- `referencia_15dic_arreglada/` · `index.html` y `content.json` del 15 dic con la noticia ya sin duplicar
- `05_FALTAN_VIDEOS.txt` · lista de vídeos que no están en la copia de trabajo
- `06_tarea_programada_prompt.txt` · texto de la tarea programada diaria
- `07_PROMPT_PARA_PEGAR.txt` · mensaje corto para pegar en el otro Claude
