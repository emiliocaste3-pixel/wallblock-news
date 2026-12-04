# Voces de los avatares (carpeta única)

| Archivo | Qué es | Limpio o con música |
|---|---|---|
| `voz-wallie-es.mp3` | Wallie, frase de 5 s en español | limpio |
| `voz-wallie-en.mp3` | Wallie, frase de 5 s en inglés | limpio |
| `avatares/wallie_intro_es.mp3` | Wallie: «Hola, soy Wallie, tu guía en WallBlock News.» | con la música de la intro de fondo |
| `avatares/bullish_intro_es.mp3` | Bullish: «Soy Bullish. Te enseño las oportunidades del mercado.» | con música de fondo |
| `avatares/bearish_intro_es.mp3` | Bearish: «Y yo soy Bearish. Te aviso de los riesgos.» | con música de fondo |
| `avatares/tres_avatares_intro_es.mp3` | Los tres: «Breaking News, Wall Street, cripto, materias primas y vídeos. Cada día, claro y al momento.» | con música de fondo |
| `wallblock-intro-es.mp4` | La intro completa (24,7 s) de la que salen los cuatro cortes de `avatares/` | con música |
| `wallblock-video-dia-2026-12-04.mp4` | Previsualización **sin voz** del 4 dic (solo referencia de diseño) | sin audio |

Los cortes de `avatares/` salen de los subtítulos de la intro (Wallie 3,3–6,0 s; Bullish 6,9–10,1 s; Bearish 10,9–13,8 s; los tres
14,6–20,1 s) y se comprobó con los fotogramas que cada subtítulo coincide con su avatar. Como la música suena a la vez, son
**referencias de cómo suena cada avatar**, no pistas limpias para montar vídeos.

**Qué falta:** las pistas limpias de Bullish y Bearish (y las de Wallie en el vídeo diario). Esas están en el historial de la
cuenta de ElevenLabs con la que se hicieron, que **no es la que está conectada ahora** (esa es gratuita y está vacía).
En ElevenLabs → Historial se pueden descargar y subirlas aquí.

**Tu cara:** `../../versions/base-2026-12-04/assets/wallblock-equipo.jpg` y `wallblock-equipo.mp4` (8 s, sin voz tuya reconocible:
el audio es ambiente).

## Nota recibida de Emilio (4 dic 2026)
`Voces avatares WallBlock News.md` (zip «Voces_avatares_WallBlock.zip»): contiene **solo texto** (reglas y mezcla de cada voz), **sin audios ni
nombres/IDs de voz**. Resumen: Wallie = «voz de siempre» (ES/EN; en la web es la única voz activa; quizá una voz de chica en cada
idioma más adelante); Bullish = ES 60 % Alex + 40 % Adam, EN Michael; Bearish = voz de siempre, más activa, rápida y con pegada.
Orden Wallie → Bullish → Bearish, cortes de 3–4 s, sin música ni campana, pronunciación cuidada de Bullish, Bearish, Wall Street
y WallBlock News.

**En la web**, la voz de Wallie se genera en el propio navegador (`speechSynthesis` y la función `pickVoice` del `index.html`),
no con ElevenLabs: por eso no hay ningún ID de voz que recuperar de ahí.

**Una mezcla 60/40 de dos voces no se puede hacer con el conector de ElevenLabs** (genera una voz por frase). Candidatas para
probar por separado, sin confirmar: Alex (Colombian Neutral Narrator) `HQ5bXqNBmx4NxyFLSjCA`; Adam (Energetic, Dinamic and Fun, es)
`eJiXLogOvRFCxGd83FGk`; Michael (en) `xFBlc0lDJLcnFIXXtMm2`.

## Voz clonada de Emilio (4 dic 2026)
`emilio/Emilio-voz-clonada.mp3`: 29,7 s, voz masculina (tono medio 161 Hz), banda ancha (15,6 kHz), **limpia, sin música**.
Los metadatos del archivo dicen **`fish.audio`** (`task=17fc5f37cb34460196c59778fadbacd0`): **la clonación de Emilio está en Fish Audio,
no en ElevenLabs.** Por eso no aparece en la cuenta de ElevenLabs conectada. No hay conector de Fish Audio en esta sesión; Emilio genera ahí
el audio y lo sube aquí. Opcional, si quiere que se genere desde aquí: guardar su clave de Fish Audio con el formulario seguro (nunca en
el chat) y pasar el ID de su voz clonada.
No se pudo comprobar qué dice el audio (no hay reconocimiento de voz en español en el contenedor); por duración y ritmo (≈21,5 s de voz)
encaja con el guion de prueba del 4 dic.
`../entregas/WallBlock_prueba-voz-Emilio_2026-12-04.mp4`: ejemplo de extremo a extremo (foto del equipo con Emilio y los avatares, su voz sin
tocar, sin música, onda de voz). Es una prueba, no un vídeo para publicar: la foto es de 540×960 y se amplía al doble.
