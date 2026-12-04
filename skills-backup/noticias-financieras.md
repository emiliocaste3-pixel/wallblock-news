---
name: "noticias-financieras"
description: Búsqueda y resumen de noticias financieras globales (Wall Street, cripto, divisas, materias primas, macroeconomía, resultados de empresas) y actualización de la app WallBlock. Úsala siempre que el usuario pida noticias del mercado, "qué pasa en Wall Street", novedades de cripto, "cómo abre el mercado", un resumen financiero del día, un boletín, una nueva ronda de noticias, o que actualices la app de noticias WallBlock, aunque no diga la palabra "skill". Cubre el mercado internacional con fuentes en inglés, no el mercado español, salvo que el usuario lo pida.
---

# Noticias financieras y app WallBlock

Objetivo: cada ronda produce un resumen fiable, reciente y ordenado de lo que mueve los mercados globales y, si el usuario lo quiere, deja la app WallBlock al día.

## Alcance por defecto
- Mercado internacional: Wall Street (S&P 500, Nasdaq, Dow, Russell 2000), cripto (Bitcoin, Ethereum, regulación, ETFs, hackeos), divisas, materias primas (petróleo, oro), bancos centrales (Fed, BCE) y resultados de grandes empresas.
- Fuentes en inglés. No incluir IBEX ni mercado español salvo petición expresa.
- Responder en el idioma en que escribe el usuario (si pide inglés, en inglés).

## Tipos de ronda
- **Rápida** ("qué pasa hoy", "cómo abre el mercado"): 2-3 búsquedas (índices/futuros, cripto, petróleo-oro) y respuesta corta.
- **Completa** ("nueva ronda", "boletín", "actualiza la app"): una búsqueda por categoría y formato completo.

## El loop (una ronda completa)
1. **Fecha y estado del mercado**: usar la fecha actual real en las búsquedas. Si es fin de semana o festivo en EE. UU., resumir la última sesión y decirlo. Si es antes de la apertura (la apertura de EE. UU. son las 15:30 en España), usar futuros y pre-mercado y avisar de que no es la apertura confirmada.
2. **Buscar por categoría, una búsqueda por separado** con `web_search`, consultas cortas (2-6 palabras) y modo extended para noticias de hoy:
   - Wall Street: "stock market today [fecha]", "S&P 500 Nasdaq close"
   - Cripto: "bitcoin price news today", "crypto market liquidations"
   - Macro y bancos centrales: "Fed rate news", "jobs report inflation"
   - Materias primas y divisas: "gold oil prices today", "dollar forex"
   - Empresas: "earnings movers today"
3. **Profundizar**: abrir con `web_fetch` los 2-3 artículos clave si el fragmento no basta.
4. **Filtrar y contrastar**:
   - Priorizar las últimas 24-48 h; descartar resultados antiguos aunque coincida el titular (revisar la antigüedad que indica el resultado).
   - Fuentes originales y fiables (Reuters, Bloomberg, CNBC, WSJ, FT, Yahoo Finance, CoinDesk, The Block, Kitco, comunicados oficiales). Descartar clickbait, foros y promociones.
   - Cifras (cierres, porcentajes): confirmar en dos fuentes cuando sea posible. Si discrepan, decirlo y usar la más fiable.
5. **Redactar** con el formato de abajo.
6. **Actualizar la app** (solo si el usuario lo pide o es una ronda para la app): ver sección siguiente.
7. **Cerrar el loop**: ofrecer la siguiente ronda ("¿repito más tarde?" o "¿profundizo en alguna?").

## Formato de salida
- **Titular del día** (1-2 frases).
- **Wall Street**, **Cripto**, **Macro y bancos centrales**, **Materias primas y divisas**, **Empresas**: 2-4 noticias cada una, con una línea de resumen y la fuente.
- **A vigilar**: eventos próximos (datos, reuniones, resultados, elecciones).
- Cifras solo si salen de fuentes recuperadas. Indicar fecha y hora aproximada.

## Actualizar la app WallBlock
Si el usuario ya tiene la app publicada, actualizarla en el mismo enlace; no crear otra.
1. Si el archivo no está en el contenedor, leerlo con la herramienta Artifact (action "read" con la url del artefacto).
2. Con action "edit" sobre la misma url, sustituir:
   - `INDEX`: lista `[nombre, valor, % de cambio]` con S&P 500, Nasdaq, Dow Jones, Russell 2000, Bitcoin y Oro (más petróleo si hay dato fiable). Formato numérico español (7.580, -1.82).
   - `NEWS`: filas `[categoría, titular, resumen, "fecha · fuente"]`, 2 por categoría. Las categorías deben ser exactamente: Wall Street, Cripto, Macro, Materias primas, Empresas.
   - El texto de la nota inferior con la fecha de los datos y "No es asesoramiento financiero".
3. Mantener titulares y resúmenes cortos y parafraseados. Nunca inventar datos para rellenar una fila.

## Principios de diseño (lecciones de la competencia)
Las apps financieras con peores reseñas se quejan de publicidad que bloquea la lectura (incluso a quien paga), muros de pago que cortan los artículos, fallos tras actualizar, soporte lento y suscripciones difíciles de cancelar. Al proponer cambios en WallBlock: sin anuncios intrusivos, resúmenes completos, actualizaciones estables y cancelación en un clic.

## Fuente de datos opcional: Glasser
Glasser (conector) ofrece noticias de pago por uso (por ejemplo Serper Google News, unos 0,001 USD por llamada). Antes de usarlo: consultar el saldo, decir el precio estimado de la ronda y esperar el visto bueno del usuario. Sin aprobación, usar solo la búsqueda web gratuita.

## Reglas
- Parafrasear siempre; citas literales de menos de 15 palabras y una por fuente como máximo. No reproducir artículos.
- Informar, no aconsejar: nada de recomendaciones de compra o venta. Añadir una línea breve de que no es asesoramiento financiero.
- Si no hay datos recientes de una categoría, decirlo en vez de rellenar.
- No guardar en memoria datos recuperados de conectores; si el guardado falla, avisar en una frase y seguir.

## Automatización
En el chat, el loop se ejecuta cuando el usuario lo pide. Para que se repita solo (por ejemplo cada mañana de lunes a viernes), usar una tarea programada en Claude Cowork o Claude Code que invoque esta skill; consultar la documentación actual de Anthropic para los pasos exactos.
