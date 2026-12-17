---
name: wallblock-titulares-google
description: Cada día, en la web de WallBlock News, poner 1 o 2 noticias clave arriba como titular (h2) para que Google las lea, y ajustar título, descripción, enlaces y sitemap para ganar visibilidad. Úsalo SIEMPRE que se actualice la web o se cambien noticias, aunque Emilio no lo pida.
---

# Titulares para Google (regla fija de Emilio, 16 dic 2026)

Emilio: "Poner una o dos noticias en la parte de arriba… búscate la manera para cambiar lo que sea para que Google nos dé visibilidad y la gente vaya buscando nuestras noticias." Es muy importante. Responde en español y corto.

## Qué hacer cada día
1. **Elegir 1 o 2 noticias clave** (las más buscadas hoy en España y EE. UU.; una de mercado global y una que toque a España: euro, hipotecas, Euríbor, BCE, IBEX). No hay acceso a Google Trends ni a Search Console desde la nube: razona la elección y dile a Emilio que la verifique en trends.google.com. Si Emilio dice cuál, esa manda.
2. **Arriba de todo, sin cartel**: título + una frase gancho (máx. ~140 caracteres) de cada una. Va justo debajo de la franja de última hora y **encima de los carteles y las burbujas**, en ordenador y en móvil.
3. **El titular debe ser `<h2>` con enlace** a la página de la noticia (no `<p>`). Debe estar en el **HTML estático** (no solo pintado por JavaScript), en español, y también en `content.json` (`keyStory.items[]` con `headline`, `headline_es`, `hook`, `hook_es`, `url`, `url_es`) para el inglés. Etiqueta con fecha: «LAS NOTICIAS CLAVE DEL MERCADO · 16 DIC».
4. **Un solo `<h1>`** (la marca). No lo cambies.
5. **Cabecera del `index.html`** (dentro de `<head>`, nunca en el `<body>`): `<title>` = «WallBlock News · <titular corto 1> y <titular corto 2>» (≤ 62 caracteres); `meta description`, `og:title`, `og:description`, `twitter:*` con los titulares del día (≤ 165 caracteres); `og:image`; `canonical`; `hreflang`; `robots`. Añadir un JSON-LD `ItemList` con las noticias del día.
6. **Cada noticia** tiene su página estática en `/noticias/` y `/news/` con h1, canonical, hreflang, JSON-LD NewsArticle, y entra en: hub `/noticias/` y `/news/`, bloque `<!--seo-->` del index y `sitemap.xml` (con `lastmod` de hoy, y también la portada y los hubs).
7. **Usar el mismo formato de URL que la web real**: `.html` (canónicas, sitemap, enlaces). Antes de tocarlo, comprobar con `curl` que https://wallblocknews.com/ responde 200, el sitemap y robots.txt, y qué fecha tiene el `lastmod`.
8. **Probar** (Playwright): ES/EN, ordenador/móvil, sin errores JS, sin desbordamiento horizontal, titulares como `h2` en el HTML crudo, sitemap XML válido y sin URLs sin archivo.

## Trampas técnicas (ya resueltas una vez)
- En ordenador `.wrap` es un grid con filas fijas: para que `#keystory` salga arriba hay que darle `grid-row:3` y renumerar `#wbcart` 4, `#pxmap` 5, `section.lead` 6, `#dash2` 7, `#side/#feed` 8, `#foot` 9, `#wbform` 10, `#sitefoot` 11, con `html .wrap>…!important` dentro de `@media(min-width:1024px)`. En móvil es flex con `order` y ya sale primero.
- El JS `place()` debe dejar `#wbcart` justo después de `#keystory`.
- El renderizador de `keyStory` debe pintar `items[]` con `<h2 class="ks-h">`.

## Después de publicar (lo hace Emilio)
Subir a Netlify solo cuando él lo apruebe; en Search Console: inspeccionar la portada y las 2 noticias clave → «Solicitar indexación», y reenviar el sitemap. No prometer posiciones ni «salir en Google Trends»: Trends mide lo que busca la gente; nuestro trabajo es tener la noticia clara, rápida y bien marcada para que Google la encuentre.
