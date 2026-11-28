# Los agentes de WallBlock News

Seis ayudantes con nombre propio. Cuatro buscan información, uno la revisa y uno construye la web. Trabajan en paralelo para que cada ronda de noticias sea más rápida y más fiable. Tú decides qué se publica.

| Agente | Qué hace | Para qué lo llamas |
|---|---|---|
| **Ticker** | Wall Street, empresas y ETFs: cierres, resultados, movimientos, qué vigilar la semana que viene. | "Ticker, qué ha pasado en Wall Street." |
| **Atlas** | Geopolítica y política de EE. UU.: Irán y Ormuz, Rusia y Ucrania, aranceles, Taiwán, sanciones. | "Atlas, lo geopolítico de hoy." |
| **Hash** | Criptomonedas: Bitcoin, Ether, flujos de ETF, liquidaciones, miedo y codicia, datos para el mapa de liquidez. | "Hash, cripto y liquidaciones." |
| **Radar** | Macro, calendario económico (hora de EE. UU. y de España), materias primas, tipos y dólar. | "Radar, el calendario de la semana y petróleo y oro." |
| **Sello** | Redactor jefe y verificador: junta lo anterior, comprueba fechas, cifras y repeticiones, ordena por relevancia y deja el paquete del día y los textos para X, Telegram y TikTok. | "Sello, prepárame la ronda." |
| **Forja** | Construye la web: mete las noticias que apruebes, la reconstruye y la prueba. No publica. | "Forja, aplica estas noticias." |

## Cómo se trabaja una ronda

1. Dices **"ronda"** (o llamas a un agente por su nombre).
2. Ticker, Atlas, Hash y Radar buscan a la vez, cada uno en lo suyo, con fuentes y hora de cada dato.
3. Sello lo revisa y escribe `agentes/rondas/ronda-AAAA-MM-DD.md`: noticias en inglés y español listas para pegar, calendario, datos, redes y lo descartado con el motivo.
4. **Tú eliges** qué noticias suben (tú decides cuál es la portada).
5. Forja las mete en la web y la prueba; yo la publico en tu enlace cuando me das el visto bueno.

## Reglas comunes a todos

- Ninguna cifra inventada: cada dato lleva su fuente y su hora. Si no se puede confirmar, no sale.
- Solo informan, nunca aconsejan. Frases parafraseadas.
- Nada con más de 48 horas como noticia de hoy. Se comparan las noticias con las que ya están en la web para no repetir.
- Formato español: 7.405,2 y −0,82 %. Nombres fijos: Wallie, Bullish, Bearish, WallBlock News.
- Ninguno publica nada por su cuenta.

## Lo que no pueden hacer

- **X (Twitter):** no tengo acceso a sus datos; si quieres que use un post o un hilo concreto, pégame el enlace o el texto.
- **Precios en directo:** trabajan con consultas de fuentes públicas con su hora, no con un flujo en tiempo real. Para tener precios que se actualicen solos haría falta una fuente de datos conectada a la web (se puede hacer cuando esté en Netlify).
- Cada ronda con cuatro agentes gasta más que una búsqueda suelta; por eso se usa cuando de verdad hay que actualizar.

## Dónde viven

- Las definiciones reales están en `.claude/agents/` (`ticker.md`, `atlas.md`, `hash.md`, `radar.md`, `sello.md`, `forja.md`). Claude Code las reconoce por su nombre en cualquier sesión abierta en este repositorio.
- Las rondas guardadas, en `agentes/rondas/`.
- `agentes/skill-wallblock-news-nueva.md` es la versión actualizada de la skill "wallblock-news" con este equipo incluido. La skill que tienes en tu cuenta no la puedo cambiar yo desde aquí: si quieres, pega ese texto en ella (o dime y te guío).
