# wallblock-news
Wallblock News is an AI-powered global financial news platform and mobile app designed for investors and traders. It focuses on real-time markets across Wall Street, Asian bourses, and cryptocurrencies.  Key features include:  Live Market Data: Institutional grade tickers world clocks  commodities (Gold, Silver, Oil), ETFs and an economic calendar.

## La web / The site

**Una sola web / One site:** https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs

- `index.html` de este repositorio ya no es una web aparte: solo envía a la web única. / `index.html` here is only a pointer to the one site.
- El diseño es el de la versión "WallBlock Hostinger" (tus iconos `img/tb_*`, `ic_*`, `co_*`, `cm_*`), con los datos del 27-28 nov y el mapa de calor en burbujas.
- Para mover o actualizar cosas: abre la web, pulsa **✏️ Edit site** (barra flotante abajo a la izquierda) y usa las pestañas (Headline, Prices, News, Videos, Calendar, **Heat map**…). Arrastra con **⠿ Drag** o usa ↑ ↓ para ordenar; pulsa **Save & publish** para guardar.
- Mapa de burbujas (**Heat map**): edita la fecha del dato y pega la tabla nueva (cripto, 100 acciones del S&P 500, metales e índices).
- **Fear & Greed** (miedo y codicia cripto, estilo CoinMarketCap): pestaña *Fear & Greed* del editor (valor, ayer, semana, mes, máximo y mínimo del año).
- **Mapa de liquidez** (BTC, ETH, SOL; estimación de niveles de liquidación, inspirado en CoinGlass): pestaña *Liquidity* del editor. Cada mercado = moneda + bolsa; pega los niveles (precio, tamaño en M$) y pulsa *Apply levels*. Son estimaciones de proveedores públicos, no consejo financiero.
- **Vídeos del día** (estantería en la home, hasta 6; el vídeo vertical del equipo se ve entero) y **artículos** (pestaña *News* del editor: imagen, texto completo opcional y enlace a la fuente). El propietario ve en la web los botones *＋ Add a story* y *＋ Add a video of the day*.
- **Registro por email** (*Signup* en el editor): gratis ahora (información y noticias de última hora por email); Premium (de pago, sin precio todavía) con noticias de última hora por Telegram, marcado como próximamente. La web no puede guardar datos de visitantes: el botón abre la página de registro de un servicio de email (Brevo, MailerLite, Buttondown…) que se pega en *Signup*. Con `{name}` y `{email}` en el enlace, las casillas de nombre y email se rellenan solas. Hasta que haya enlace, los visitantes no ven la sección.
- **Logo nuevo** (círculo dorado con Bullish, Wallie y Bearish): cabecera de la web, iconos de la app, páginas de registro/pago/app/enlaces y el móvil del final del vídeo de Breaking News. Copias en `marca/`.
- **Final del vídeo de Breaking News:** en lugar de las insignias de App Store y Google Play lleva un QR que abre la web gratis (móvil u ordenador).
- **QR y TikTok:** bajo *Meet the team* hay tres tarjetas: el QR de la web (en ordenador; en móvil un botón *Instalar en el móvil*), el QR del perfil de TikTok @wallblock.wallie y el QR del bot de Telegram @emiwalliebot. Los QR (web y Telegram, con logo y simples, y SVG de la web) están en `marca/`.
- **Portada:** las noticias salen como filas con miniatura a la izquierda, titular, fecha y categoría; la primera es la principal (etiqueta *Top story*). Sin foto, la miniatura usa Wallie, Bullish o Bearish según el tono de la noticia (en el editor, *Mascot when there is no photo*). Los dos vídeos (Breaking News y equipo) van pequeños junto a las noticias.
- **Cambiar la portada tú mismo:** al entrar como propietario, cada noticia de la portada tiene los botones **⬆ Make first** (la pone la primera), **🖼 Photo** (sube su foto) y **✏️ Edit** (abre el editor en esa noticia). Después pulsa *Save & publish*.
- **Redes:** símbolos oficiales en el pie y en la tarjeta de TikTok. TikTok, Telegram y X (https://x.com/castellotperez); para cambiar un enlace: ✏️ Edit site → Site info → redes. YouTube y Facebook quedan en pausa.
- **Ampliar:** cada vídeo pequeño (franja de arriba y *Vídeos del día*) tiene un botón ⤢ que lo abre grande sobre la página; las fotos de las noticias se amplían al tocarlas. Se cierra con ✕, con Esc o tocando fuera.
- **Oficial (Fed, FOMC, SEC, CFTC, FTC):** pestaña *Oficial*, enlace en el menú de arriba y un bloque en la portada con un botón por institución (símbolo y siglas). Cada noticia puede llevar una institución (editor, pestaña *News*, campo *Institution*): sale en la sección y con su etiqueta en la portada. Incluye *Próximas publicaciones* (sacadas del calendario) y enlaces a las webs oficiales. La lista de instituciones se amplía diciéndomelo. Los símbolos son iconos propios, no los sellos oficiales.
- **Etiquetas de noticia:** en el editor (pestaña *News*, "Label above the headline") una noticia puede llevar *Breaking*, *Exclusive* o *Analysis*; sale como una etiqueta pequeña sobre el titular, en la portada y en la tarjeta, en los 7 idiomas.
- **Colores:** selector 🎨 de la cabecera. Por defecto la web se abre en *Neon green & black* (negro con verde fluorescente), también las páginas de registro, pago y enlaces y el color de la app; *Midnight navy* (azul marino con dorado) y los colores anteriores siguen disponibles.
- **Publicar en internet y dominio:** `guia-publicar-web.md` (redirección hoy, alojamiento propio después, QR y lista antes de anunciar).
- **Wallie IA** (Ask Wallie y WallBlock Chat) es ahora una función de Premium; el propietario puede seguir probándolo.
- **Parte alta de la home:** rótulo pequeño de Breaking News y debajo dos vídeos: el de Breaking News (contigo dentro) y la presentación de los avatares con voz (la versión en español). Los demás vídeos van en la estantería *Vídeos del día*.
- **Pie de página:** lleva las noticias clave del día en los 7 idiomas. En el editor, pestaña *Footer*, hay una casilla por idioma.
- **Noticias:** en el editor, pestaña *News*, cada noticia admite título y resumen en español, imagen, texto completo y enlace a la fuente. `noticias-para-subir-2026-11-28.md` trae la ronda del día lista para pegar.
- **Planes:** los precios los escribes tú en el editor (pestaña *Plans*); la página de pago los lee de ahí.
- **Guía del registro por email con Brevo:** `guia-registro-email.md` (pasos, textos de consentimiento y plantilla de política de privacidad).
- Geopolítica: noticias del 27-28 nov (bloqueo de Irán y Ormuz, elecciones en Taiwán, Zelenski) en la sección *Geopolitics*.
- Avatares oficiales: Wallie (blanco y dorado), Bullish y Bearish. No usar el Wallie antiguo (el del logo NYSE).
- `wallie-nuevo.png`: foto de Wallie nuevo sobre el fondo de la sala. `wallie-fondo-sin-wallie.png`: el mismo fondo sin ningún Wallie.
- **Agentes:** `agentes/README.md` (quién es quién y horarios). Ticker (Wall Street), Atlas (geopolítica y política de EE. UU.), Hash (cripto, 24 h), Radar (macro y materias primas), Agenda (calendario), Pulso (precios y mapas de calor), Codex (Fed, FOMC, SEC, CFTC, FTC), Sello (redactor jefe y verificador) y Forja (construye la web). Definidos en `.claude/agents/`. Primera ronda en `agentes/rondas/ronda-2026-11-28-tarde.md` (12 noticias en inglés y español, calendario, datos y redes; sin publicar).
- **Proyecto completo para seguir trabajando:** `proyecto-web/` (la web publicada en `site/`, los scripts para reconstruirla, el diseño de Hostinger y los logos y QR originales). Empieza por `proyecto-web/LEEME.md`. Es la copia al día (versión 198); el zip de abajo es solo una instantánea.
- `wallblock-web-copia-28nov.zip`: copia de seguridad de la web publicada (versión 196). No es otra web; sirve para recuperarla.
