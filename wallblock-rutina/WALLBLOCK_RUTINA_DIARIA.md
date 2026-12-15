# WallBlock News · Rutina diaria (para Claude y para Emilio)

Objetivo: la web del día en **menos de 30 minutos**, sin tocar la estructura y sin sorpresas.
Emilio pone: fotos, información, ES y EN. Claude pone: calendario, comprobaciones y avisos.

## 0. Reglas de oro
1. **La estructura no se toca.** Solo cambia el contenido. Si Claude cree que hace falta un bloque nuevo, lo propone y espera.
2. **Todo en ES y EN**: noticias, carteles, vídeos, calendario. Nunca uno solo.
3. **Claude pregunta UNA vez, al principio**, todo lo que falta (lista cerrada). No a mitad de trabajo.
4. **No se publica con ERRORES** del chequeo (`chequeo_web.py`). Los avisos se enseñan a Emilio.
5. **Se sube la carpeta COMPLETA de despliegue** (web + `netlify.toml` + `package.json` + `netlify/functions`), nunca solo el ZIP de contenido: si no, se rompen `/api/prices`, `/api/quotes` y Wallie.

## 1. Estructura fija de la página (de arriba abajo)
1. Caja "Medios financieros" (ES/EN), fija arriba.
2. Barra de precios.
3. LA NOTICIA CLAVE DEL MERCADO (`keyStory`).
4. Resumen del día (`headline`). **Día de dato fuerte** (IPC, empleo, Fed, PPI…): el primer punto es SOLO la hora, sin cifras.
5. Panel de burbujas (Cripto, Wall Street, Nasdaq, Materias primas).
6. Breaking News y vídeos del día (ES y EN, el del día primero).
7. Noticias (`news`): solo las de hoy, con foto, fuente y crédito.
8. Paneles de datos: Fear & Greed, mapa de calor, liquidaciones, calendario, FedWatch. **Sin dato nuevo = vacío, nunca el de ayer.**
9. Pie, planes (solo Free y Premium), formulario de email. Botón de Wallie abajo a la izquierda.

**No se cambia nunca sin que Emilio lo pida:** cabecera, botón de instalar, texto de la caja intro, planes, QR (siempre a wallblocknews.com), estructura de burbujas, Wallie, selector de idioma, sitemap.

## 2. Lo que cambia cada día
`news` (quitar las de ayer) · `keyStory` · `headline` · `videoDay` (ES y EN) · Fear & Greed (valor y fecha) · FedWatch (vacío si no hay novedad) · paneles con fecha (índices, metales, liquidaciones, mapa de calor, burbujas) con la fecha del dato · calendario · pie con la fecha.

## 3. Checklist paso a paso

### A. Antes de tocar nada (Claude lo hace solo, sin pedir permiso)
- [ ] Fecha y hora reales en España y Nueva York.
- [ ] **Calendario económico del día**: buscarlo y **enseñárselo a Emilio** con la hora de España, importancia y previsión/anterior. Marcar si es **día de dato fuerte**. Comparar con `cal` de `content.json` y avisar de lo que falta.
- [ ] Leer el `content.json` vivo (nunca partir de una copia vieja).
- [ ] Pasar `chequeo_web.py` al estado de partida (mide qué está desactualizado: paneles de días anteriores, etc.).
- [ ] Mirar las noticias del día (Wall Street, Trump/EE. UU., cripto, ETF, materias primas, Asia, Fed) y **proponer** los temas a Emilio.

### B. Claude pide UNA lista cerrada a Emilio
Para cada noticia: titular ES/EN · texto ES/EN · foto o gráfico · fuente/crédito · **cartel EN y ES, horizontal y vertical** (4 ficheros). Claude contesta con una tabla "recibido / falta" y no avanza con huecos sin avisar.

### C. Aplicar solo los cambios del día
Solo los campos de la sección 2. Si Emilio da una captura de un panel, se sustituye exactamente ese panel y nada más.

### D. Chequeo automático (obligatorio)
```bash
python3 chequeo_web.py <carpeta_web> AAAA-MM-DD <index_base_4dic.html>
```
Comprueba: nada quitado ni reordenado · ficheros citados que no existen · cartel **EN y ES distintos** en cada noticia · textos `_es` completos · calendario de hoy con versión ES · primer punto del resumen en día de dato fuerte · paneles con fecha de otro día · fotos sin licencia apuntada.
**Cualquier ERROR = no se publica.** Los AVISOS se enseñan a Emilio.

### E. Prueba visual
Navegador, ES y EN, móvil (390 px) y escritorio, con capturas.

### F. Entrega
Claude entrega **a la vez**:
1. La carpeta/ZIP de despliegue completo.
2. Resumen de 5 líneas: qué cambió · qué NO se tocó · avisos del chequeo · calendario del día · vídeos o ficheros que falten.
3. Capturas.
Después de que Emilio diga "súbela", Claude publica en Netlify y verifica que el deploy tiene las 3 funciones y las 2 reglas de cabeceras.

## 4. Convenciones de ficheros
- Carteles: `fotos/n/AAAA-MM-DD-cartel-<tema>[-es|-en][-h].webp` · `-h` = horizontal (el de la web) · sin `-h` = vertical (redes).
- `news[i].image` = cartel **EN** horizontal · `news[i].image_es` = cartel **ES** horizontal. Nunca el mismo fichero para los dos.
- Vídeos: `assets/video-AAAA-MM-DD-es.mp4` y `-en.mp4` (+ `.jpg` de portada).
- Fotos: apuntadas en `fotos/licencias.csv`. Nada de fotos de personajes públicos descargadas; imágenes IA = "imagen generada por IA".

## 5. Lecciones del 15 dic 2026
- Se tardaron 2 horas por cambios de estructura, carteles EN que faltaban y un calendario sin revisar. Esta rutina existe para evitarlo.
- Una subida a Netlify **sustituye el sitio entero**: sin `netlify/functions` y `netlify.toml` se rompen los precios y Wallie.
- Los vídeos de días anteriores (8-11 dic) no están en la copia de trabajo: si `content.json` los cita, hay que tenerlos en la carpeta.
- La función `prices.mjs` de `despliegue/` es la del 3 dic; la que estaba en producción el 14 dic se había modificado el 10 dic. Conviene guardar la versión de producción como la buena.
- **La noticia abierta no repite el cartel.** La tarjeta = foto (cartel horizontal) + "Ver la noticia" + texto debajo. El 15 dic se añadió un 2º cartel vertical (`image_full`) dentro del texto y la noticia se veía doble. No usar `image_full` / `image_full_es` ni `<img class="wbfull">`; el comprobador lo marca como error.
