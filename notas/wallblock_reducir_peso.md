# WallBlock News · Qué cambiar para que la web pese menos

Preparado el 3 dic 2026. **No se ha cambiado nada en la web.** Esto es la lista para hacerlo todo junto.

## 1. Archivos pesados

| Archivo | Peso ahora | Qué hacer |
|---|---|---|
| `gemini_generated_video_c712e177.mp4` (repositorio) | 5,9 MB, 10 s, 720p | Usar la copia recomprimida (ver abajo). No sale en `index.html`: hay que enlazarlo |
| Vídeo de la portada `/_blob/8803cf2c…` | No lo sé (no está en el repositorio) | Mirar el peso en Netlify y recomprimirlo igual |
| Vídeos de la pestaña "Vídeos del día" | No lo sé | Lo mismo, uno por uno |
| Audio de Wallie (ES y EN) | No lo sé | Comprobar peso y formato (mp3 mono suele bastar) |
| `image (1).jpg` | 69 KB | Borrar. No se usa y es el Wallie antiguo con el logo de la NYSE |
| `index.html` | 27 KB | Está bien |

**Copia ya probada del vídeo del equipo:** 5,9 MB → **0,75 MB** (480p, unas 8 veces menos). No he comprobado cómo se ve; si pierde calidad, se hace una de 720p (rondará 1,5 MB).
Archivo: `video_equipo_480p.mp4`.

## 2. Cambios para aligerar la página

1. **Vídeos sin `autoplay`.** Que no se descarguen solos: solo al pulsar play, con `preload="none"` y una imagen de portada ligera.
2. **Noticias:** 5 fuertes arriba (8 o 10 como máximo en total) y el resto plegado debajo.
3. **Calendario:** solo las próximas 2 o 3 semanas (unos 10 eventos, ahora hay 30) y más abajo.
4. **Pestañas:** quitar "WallBlock AI" (repite "Ask Wallie") y juntar "Pro Chat" con "Plans".
5. **Gráficos de precios:** quitar las series de datos (unas 30) y dejar los enlaces a TradingView y Finviz.
6. **Liquidaciones / mapas de liquidaciones:** quitarlos, si Emilio lo confirma.
7. **Imágenes de avatares:** usar versiones pequeñas (webp, ancho máximo 800 px) y solo las oficiales.

## 3. Voz de Wallie (fallo: suena también una voz de chica)

- Debe sonar **solo** Wallie: una voz en español y una en inglés.
- Sospecha, sin confirmar: la página reproduce el audio de Wallie **y a la vez** la voz del navegador (síntesis de voz), que suele ser una voz de mujer.
- El código de la voz **no está en el repositorio**, está en la página publicada. Hay que abrir esa versión, comprobarlo y quitar la voz del navegador. Así además se gasta menos en el teléfono.

## 4. Cómo gastar menos créditos de Netlify

- Cada publicación de la web gasta créditos. Plan: **2 publicaciones**, una esta noche y otra el viernes. Nada de publicar cada hora.
- Las tareas automáticas **no tocan la web** (solo avisan por email de emergencias), así que no gastan despliegues.
- Cambiar el texto casi no ahorra créditos; recomprimir los vídeos y quitar `autoplay` sí.
- Con los créditos agotados, no sé qué bloquea Netlify. Mirarlo en su panel: https://app.netlify.com/projects/wallblocknews

## 5. Pendiente de decidir

- Cuál es el vídeo "Conoce al equipo" que hay que subir (¿el mp4 del repositorio?).
- Qué noticias van esta noche y cuáles el viernes.
- Si se quitan los mapas de liquidaciones.
- Si hay que trabajar sobre la versión publicada (más nueva) en vez de la copia del repositorio.

## 6. Cosas que no he podido comprobar

- La web publicada (la red de la sesión bloquea ese dominio).
- Cuántos créditos quedan en Netlify ni cuánto límite de uso queda en Claude: ninguna herramienta de aquí lo muestra.
