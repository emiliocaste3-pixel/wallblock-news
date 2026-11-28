# Los agentes de WallBlock News · quién es quién

Nueve ayudantes con nombre propio. Siete buscan información, uno la revisa y uno construye la web. Trabajan a la vez, cada uno en lo suyo, para que la web esté siempre al día. **Tú decides qué se publica.**

| Agente | Su trabajo | Alimenta en la web | Para pedírselo |
|---|---|---|---|
| **Ticker** | Noticias de Wall Street, empresas y ETFs: cierres, resultados, movimientos. | Noticias (Wall Street, Companies, ETFs) | "Ticker, qué pasa en Wall Street" |
| **Atlas** | Geopolítica y política de EE. UU.: Irán y Ormuz, Rusia y Ucrania, aranceles, Taiwán, Trump y el Congreso. | Noticias (US Politics, Asia) y sección Geopolítica | "Atlas, lo político y geopolítico de hoy" |
| **Hash** | Criptomonedas, 24 horas: Bitcoin, Ether, ETF de cripto, liquidaciones, miedo y codicia, stablecoins; datos del mapa de liquidez y las burbujas. | Noticias (Crypto), mapa de liquidez, Miedo y Codicia, burbujas | "Hash, qué pasa en cripto" |
| **Radar** | Macro y materias primas: Fed, inflación, empleo, bonos, dólar, petróleo, oro, OPEP+. | Noticias (Macro, Commodities) y paneles de datos | "Radar, macro y petróleo" |
| **Agenda** | El calendario económico: fechas y horas oficiales (hora de EE. UU. y de España), reuniones de la Fed, resultados de empresas, festivos de mercado. | Pestaña Calendario | "Agenda, el calendario de la semana" |
| **Pulso** | Los números del mercado: índices, bolsas de Asia, acciones, divisas, metales y el mapa de calor. | Barra de precios y mapas de calor | "Pulso, actualiza los precios" |
| **Codex** | Las instituciones y sus documentos: FED, FOMC (actas, comunicados), SEC, CFTC, FTC y las que añadas (Libro Beige, normas, sanciones, informes). Lee primero el documento oficial. | Sección **Oficial** | "Codex, lo nuevo de la Fed y la SEC" |
| **Sello** | Redactor jefe y verificador: junta lo de todos, comprueba fechas, cifras y repeticiones, ordena por relevancia y escribe el paquete del día y los textos para X, Telegram y TikTok. | Paquete listo para pegar | "Sello, prepárame la ronda" |
| **Forja** | Construye la web: mete lo que apruebes, la reconstruye y la prueba. No publica. | La web | "Forja, aplica esto" |

## Orden de trabajo (de 1 a 9)

Cada agente tiene su carpeta con sus tareas (`LEEME.md`) y su memoria corta (`estado.md`), para no repetir búsquedas y gastar menos.

| Puesto | Agente | Área | Carpeta |
|---|---|---|---|
| 1 | **Pulso** | Números del mercado | `pulso/` |
| 2 | **Agenda** | Calendario económico | `agenda/` |
| 3 | **Ticker** | Wall Street, empresas y ETFs | `ticker/` |
| 4 | **Atlas** | Geopolítica y política de EE. UU. | `atlas/` |
| 5 | **Hash** | Criptomonedas, 24 horas | `hash/` |
| 6 | **Radar** | Macro y materias primas | `radar/` |
| 7 | **Codex** | Fed, FOMC, SEC, CFTC, FTC | `codex/` |
| 8 | **Sello** | Redactor jefe y verificador | `sello/` |
| 9 | **Forja** | Constructor de la web | `forja/` |

Del 1 al 7 buscan; el 8 revisa y prepara el paquete; el 9 construye. No se lanzan los siete a la vez: se escalonan de dos en dos o tres en tres para no gastar de más.

## Cuándo se actualiza (propuesta)

Siempre **hora de España primero**, con la de EE. UU. al lado. Wall Street abre a las **15:30 de España** (9:30 ET) y los datos importantes salen a las **14:30** (8:30 ET). Una o dos semanas al año la diferencia es de 5 horas y no de 6, porque EE. UU. y Europa cambian la hora en fechas distintas: la web ya lo calcula bien.

| Ronda | Cuándo | Qué hace |
|---|---|---|
| **Cripto** | A cualquier hora, 24/7 | Si sale algo relevante (caída o subida fuerte del bitcoin, un ETF, una decisión de la SEC, una gran liquidación), Hash lo prepara. |
| **Buenos días** | Laborables, 8:30 España | Cierre de Asia y de EE. UU. de ayer, futuros, cripto y qué toca hoy. |
| **Premercado de Wall Street** | Laborables, 8:40 ET (14:40 España) | Futuros, movimientos antes de la apertura, qué han dicho los datos de las 8:30 ET. |
| **Apertura** | Laborables, 9:35 ET (15:35 España) | Cómo abre el mercado y las primeras noticias. |
| **Sesión** | Mientras está abierto, 10:00–16:00 ET (16:00–22:00 España) | Solo si sale algo que merezca subirse: noticias, datos, política, Fed. |
| **Cierre y resultados** | Laborables, 16:30 ET (22:30 España) y 17:30 ET | Cierres, lo más importante del día y los **resultados de empresas** (que salen después del cierre), con el informe de cada una. |
| **Oficial** | Cuando se publique algo de la Fed, la SEC, la CFTC o la FTC | Codex lee el documento y deja la noticia. |
| **Fin de semana** | Sábado por la tarde y domingo por la noche | Resumen de la semana y lo que se viene. |

**Mi recomendación para empezar:** programar solo lo esencial, para no gastar de más: *Buenos días*, *Premercado*, *Cierre y resultados* y dos comprobaciones de cripto (mañana y noche). El resto, cuando me lo pidas ("actualiza", "ronda", "qué hay en cripto") o cuando veamos cuánto uso nos queda. Hoy mismo, al lanzar cinco agentes a la vez, llegamos al límite de uso de cinco horas y uno se paró; por eso conviene escalonar.

Cada ronda deja un borrador en `agentes/rondas/` y tú le echas un vistazo y eliges. Yo lo publico en tu enlace cuando me das el visto bueno (un par de minutos). Si prefieres que las de la mañana se publiquen solas, se puede, pero te recomiendo mantener tu visto bueno: un error publicado solo daña la confianza.

## Cómo funciona una ronda

1. Dices **"ronda"** (o llamas a un agente por su nombre) o salta una ronda programada.
2. Los agentes que toquen buscan a la vez, cada uno en lo suyo, con fuentes y hora de cada dato.
3. Sello revisa y escribe `agentes/rondas/ronda-AAAA-MM-DD.md`: noticias en inglés y español listas para pegar, calendario, datos, redes y lo descartado con el motivo.
4. **Tú eliges** qué suben y cuál abre la portada.
5. Forja las mete en la web y la prueba; yo la publico cuando dices que sí.

## Reglas comunes a todos

- Ninguna cifra inventada: cada dato lleva su fuente y su hora. Si no se puede confirmar, no sale.
- Solo informan, nunca aconsejan. Frases parafraseadas.
- Nada con más de 48 horas como noticia de hoy (los documentos oficiales recurrentes, su última edición). Se comparan con la web para no repetir.
- Formato español: 7.405,2 y −0,82 %. Nombres fijos: Wallie, Bullish, Bearish, WallBlock News.
- Ninguno publica nada por su cuenta.

## Lo que no pueden hacer

- **X (Twitter):** no tengo acceso a sus datos; si quieres que use un post concreto, pégame el texto o el enlace.
- **Precios en directo:** trabajan con consultas de fuentes públicas con su hora, no con un flujo en tiempo real. Para precios que se muevan solos haría falta conectar una fuente de datos (posible cuando la web esté en Netlify).
- Una ronda con muchos agentes gasta más que una búsqueda suelta: por eso se escalonan.

## Dónde viven

- Definiciones: `.claude/agents/` (`ticker.md`, `atlas.md`, `hash.md`, `radar.md`, `agenda.md`, `pulso.md`, `codex.md`, `sello.md`, `forja.md`). Claude Code las reconoce por su nombre en cualquier sesión abierta en este repositorio.
- Rondas guardadas: `agentes/rondas/`. La primera: `ronda-2026-11-28-tarde.md`.
- `agentes/skill-wallblock-news-nueva.md`: versión actualizada de la skill "wallblock-news" con este equipo. La skill de tu cuenta no la puedo cambiar yo desde aquí: si quieres, pega ese texto en ella.
