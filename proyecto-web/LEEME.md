# Proyecto web · WallBlock News

Aquí está todo lo necesario para seguir tocando la web en otra sesión. Estado al guardar: **versión 205 publicada** en https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs (siempre se actualiza ese mismo enlace; no se crea otro).

## Qué hay en la carpeta

| Carpeta | Para qué |
|---|---|
| `site/` | La web tal cual está publicada (`index.html`, `content.json`, páginas de registro/pago/app/enlaces, iconos, vídeos, QR). Es lo que se sube. |
| `build/` | Scripts que construyen la web (`build_all.sh` y los `patch_*.py`), datos de base y pruebas (`test_*.js`). |
| `host-site/`, `work/` | Página original de Hostinger (el diseño que te gusta) sobre la que se aplican los parches. |
| `brand/` | Logo, iconos y QR originales. |
| `icons_dl/` | Símbolos oficiales de redes (simple-icons, dominio público). |

Los vídeos terminados están en `site/assets/`. Los clips de origen no se guardan aquí.

## Cómo reconstruir y publicar (en una sesión nueva)

1. **Lee primero el `content.json` en vivo** (la web publicada). Lo edita el propietario con ✏️ Edit site, así que es la verdad. Cópialo sobre `build/user_content_v181.json` (el nombre es histórico: es la base del contenido).
2. Desde esta carpeta: `bash build/build_all.sh && python3 -I build/merge_user.py`. Volver a fusionar el contenido en vivo no cambia nada que ya esté (se comprobó el 28 nov).
3. Pruebas: servir `site/` con `python3 -m http.server 8767 --directory site` y ejecutar `node build/test_host_all.js` (hace falta Playwright).
4. Publicar con Artifact en el mismo enlace: `index.html` y `content.json` (más los archivos que hayan cambiado). Si rechaza la publicación por una "versión más nueva", leer antes lo publicado (`content.json` y los archivos que nombre) y volver a publicar.
5. Guardar: `git add -A`, commit y push a la rama de trabajo.

Para subir a un alojamiento normal (Netlify, Cloudflare Pages): `python3 -I build/make_deploy.py https://la-direccion.com` crea `deploy/` con la tarjeta de vista previa (`site/og-image.jpg`, hecha con `node build/make_og.js`), dirección canónica, datos estructurados, `robots.txt`, `sitemap.xml`, `_headers` y `404.html`. Se sube `deploy/`, no `site/`.

Los QR se rehacen con `python3 -I build/make_qr.py <dirección>` y `python3 -I build/make_qr_tg.py <enlace de Telegram>` (necesitan `segno`, `Pillow` y `opencv`).

## Qué hace cada parche

`make_host_data` → datos base · `lq_data` → mapas de liquidez · `add_geo` → geopolítica · `fix_plans` → planes · `patch_host` → página de Hostinger · `patch_lq` → mapa de liquidez · `patch_vid` → vídeos verticales · `patch_sub` → registro por email · `patch_art` → artículos y vídeos del día + herramientas del propietario · `patch_top` → franja Breaking News y vídeos de arriba · `patch_wallie` → Wallie IA en Premium · `patch_brand` → logo y tarjetas QR · `patch_theme` → colores (negro y verde por defecto) · `patch_feed` → portada con fotos · `patch_social` → símbolos de redes · `patch_zoom` → botón ⤢ para ampliar vídeos y fotos · `patch_tags` → etiquetas Breaking, Exclusive y Analysis · `patch_official` → sección Oficial (Fed, FOMC, SEC, CFTC, FTC) · `make_og.js`, `make_deploy.py` → tarjeta de vista previa y carpeta para subir · `brand_assets` → copia logos y QR a `site/`.
`patch_photos` → una ilustración propia por noticia (tema, nombre y colores; la foto que subas manda) · `patch_hero` → hueco de la noticia principal y vídeos pequeños · `patch_polish` → iconos morados a negro con verde, imágenes altas enteras y borrador de fotos del propietario · `patch_fed` → Miedo y codicia compacto + tarjeta CME FedWatch (`fed_data.py` trae las cifras con fuente y hora) · `patch_contact` → botón «Preguntas y sugerencias» del pie (formulario que prepara un borrador de correo a wallblocknews@gmail.com, en 7 idiomas).
`merge_user.py` aplica sobre el contenido en vivo los cambios del día (`refresh_data.py` trae las noticias y los mapas de liquidez de la fecha).

## Actualizar cada día en 3 pasos

1. Lee el `content.json` publicado (lo edita el propietario) y cópialo sobre `build/user_content_v181.json`.
2. `bash build/ronda.sh agentes/rondas/ronda-AAAA-MM-DD.json` (el paquete que escribe Sello: `stories`, `calendar` y, si hace falta, `data` con `fearGreed`, `fedWatch`, `headline`, `footer*`, `index`). Mete las noticias arriba en ese orden, sin duplicar, reconstruye y prueba. No publica.
3. Si dice `READY`, publica `site/index.html` y `site/content.json` en el mismo enlace.

## Reglas fijas (de Emilio)

- Solo los avatares nuevos: Wallie (blanco y dorado), Bullish, Bearish. Nunca el Wallie antiguo del logo NYSE.
- Nunca inventar cifras: todo dato lleva su fuente. Informar, no aconsejar. Frases parafraseadas.
- Formato español: 7.405,2 y −0,82 %. La web está en 7 idiomas (en, es, fr, it, pt, zh, ko).
- No pegar precios en Premium: los escribe él en el editor.
- No se crea ningún pull request salvo que él lo pida. Rama de trabajo: `claude/zen-clarke-wqqg5p`.

## Pendiente

- Subir la web a internet con dominio propio (ver `../guia-publicar-web.md`). Netlify ya está conectado a su cuenta.
- Enlace de registro de Brevo en ✏️ Edit site → Signup (hasta entonces el registro no se ve a los visitantes).
- Telegram: el bot (`@emiwalliebot`) está quitado de la web. Chat nuevo `@wallblocknew` (QR recibido el 30 nov, no se pudo leer con escáner: confirmar enlace); él dijo «espera, hay más cambios»: activar cuando confirme (añadir en Site info → socials, tarjeta QR con `build/make_qr_tg.py`).
- Correo de contacto de la web: wallblocknews@gmail.com (ya en el pie y en el formulario).
- Cambiar el usuario de X cuando pueda (`@CastellotPerez`) y actualizar el enlace.
- Página de blog de referencia (la enviará él) y frase sobre Wallie que quedó cortada.
- Preguntar si prepara noticias cada mañana y si borrar `gemini_generated_video_c712e177.mp4` de la raíz.
