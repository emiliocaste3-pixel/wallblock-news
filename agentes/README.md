# Los agentes de WallBlock News · quién es quién

Ocho ayudantes con nombre propio. Seis buscan información, uno la revisa y uno construye la web. Trabajan a la vez, cada uno en lo suyo, para que la web esté siempre al día. **Tú decides qué se publica.**

| Agente | Su trabajo | Alimenta en la web | Para pedírselo |
|---|---|---|---|
| **Ticker** | Noticias de Wall Street, empresas y ETFs: cierres, resultados, movimientos. | Noticias (Wall Street, Companies, ETFs) | "Ticker, qué pasa en Wall Street" |
| **Atlas** | Geopolítica y política de EE. UU.: Irán y Ormuz, Rusia y Ucrania, aranceles, Taiwán, Trump y el Congreso. | Noticias (US Politics, Asia) y sección Geopolítica | "Atlas, lo político y geopolítico de hoy" |
| **Hash** | Criptomonedas: Bitcoin, Ether, ETF de cripto, liquidaciones, miedo y codicia, stablecoins; datos del mapa de liquidez y las burbujas. | Noticias (Crypto), mapa de liquidez, Miedo y Codicia, burbujas | "Hash, cripto y liquidaciones" |
| **Radar** | Noticias de macro y materias primas: Fed, inflación, empleo, bonos, dólar, petróleo, oro, OPEP+. | Noticias (Macro, Commodities) y paneles de datos | "Radar, macro y petróleo" |
| **Agenda** | El calendario económico: fechas y horas oficiales (hora de EE. UU. y de España), reuniones de la Fed, resultados de empresas, festivos de mercado. Mantiene el calendario a 6 meses vista. | Pestaña Calendario | "Agenda, el calendario de la semana" |
| **Pulso** | Los números del mercado: índices, bolsas de Asia, acciones, divisas, metales y el mapa de calor de las 100 acciones. | Barra de precios y mapas de calor | "Pulso, actualiza los precios" |
| **Sello** | Redactor jefe y verificador: junta lo de todos, comprueba fechas, cifras y repeticiones, ordena por relevancia y escribe el paquete del día y los textos para X, Telegram y TikTok. | Paquete listo para pegar | "Sello, prepárame la ronda" |
| **Forja** | Construye la web: mete lo que apruebes, la reconstruye y la prueba. No publica. | La web | "Forja, aplica esto" |

## Rondas y horarios (mi recomendación)

Usamos siempre la **hora de España primero**, con la de EE. UU. al lado, porque tu público está aquí y la web ya funciona así. El mercado de EE. UU. abre a las **15:30 de España** (9:30 ET), y los datos importantes salen a las **14:30** (8:30 ET). Durante una o dos semanas al año la diferencia es de 5 horas y no de 6, porque EE. UU. y Europa cambian la hora en fechas distintas: la web ya lo calcula bien.

| Ronda | Cuándo | Qué incluye |
|---|---|---|
| **Buenos días** | Laborables, 8:30 (España) | Cierre de Asia y de EE. UU. de ayer, futuros, cripto y lo que toca hoy en el calendario. |
| **Premercado de Wall Street** | Laborables, 8:40 ET (14:40 en España, justo después de los datos de las 8:30 ET) | Futuros, movimientos antes de la apertura, qué han dicho los datos, lo político que mueve el mercado. |
| **Cierre** (opcional) | 16:30 ET (22:30 en España) | Cierres, lo más importante del día y lo que viene mañana. |
| **Fin de semana** | Sábado por la tarde y domingo por la noche | Resumen de la semana y lo que se viene. |

Cada ronda deja un borrador en `agentes/rondas/` y tú le echas un vistazo y eliges. Yo lo publico en tu enlace cuando me das el visto bueno (tarda un par de minutos). Si prefieres que se publiquen solas las de la mañana, se puede, pero te recomiendo mantener tu visto bueno: un error publicado solo daña la confianza.

## Cómo funciona una ronda

1. Dices **"ronda"** (o llamas a un agente por su nombre).
2. Ticker, Atlas, Hash, Radar, Agenda y Pulso buscan a la vez, cada uno en lo suyo, con fuentes y hora de cada dato.
3. Sello revisa y escribe `agentes/rondas/ronda-AAAA-MM-DD.md`: noticias en inglés y español listas para pegar, calendario, datos, redes y lo descartado con el motivo.
4. **Tú eliges** qué suben y cuál abre la portada.
5. Forja las mete en la web y la prueba; yo la publico cuando dices que sí.

## Reglas comunes a todos

- Ninguna cifra inventada: cada dato lleva su fuente y su hora. Si no se puede confirmar, no sale.
- Solo informan, nunca aconsejan. Frases parafraseadas.
- Nada con más de 48 horas como noticia de hoy. Se comparan con la web para no repetir.
- Formato español: 7.405,2 y −0,82 %. Nombres fijos: Wallie, Bullish, Bearish, WallBlock News.
- Ninguno publica nada por su cuenta.

## Lo que no pueden hacer

- **X (Twitter):** no tengo acceso a sus datos; si quieres que use un post concreto, pégame el texto o el enlace.
- **Precios en directo:** trabajan con consultas de fuentes públicas con su hora, no con un flujo en tiempo real. Para precios que se muevan solos haría falta conectar una fuente de datos (posible cuando la web esté en Netlify).
- Una ronda con seis agentes gasta más que una búsqueda suelta: por eso se usa cuando hay que actualizar de verdad.

## Dónde viven

- Definiciones: `.claude/agents/` (`ticker.md`, `atlas.md`, `hash.md`, `radar.md`, `agenda.md`, `pulso.md`, `sello.md`, `forja.md`). Claude Code las reconoce por su nombre en cualquier sesión abierta en este repositorio.
- Rondas guardadas: `agentes/rondas/`. La primera: `ronda-2026-11-28-tarde.md`.
- `agentes/skill-wallblock-news-nueva.md`: versión actualizada de la skill "wallblock-news" con este equipo. La skill de tu cuenta no la puedo cambiar yo desde aquí: si quieres, pega ese texto en ella.
