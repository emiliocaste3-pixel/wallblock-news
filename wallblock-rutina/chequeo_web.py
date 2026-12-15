#!/usr/bin/env python3
"""WallBlock News - chequeo previo a publicar.

Uso:   python3 chequeo_web.py <carpeta_web> [AAAA-MM-DD] [index_base_4dic.html]
Sin fecha usa la de hoy. Sale con codigo 1 si hay ERRORES (no subir).
Solo LEE la carpeta: no modifica nada.
"""
import json, os, re, sys, datetime, collections

web = sys.argv[1] if len(sys.argv) > 1 else "."
hoy = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
base_idx = sys.argv[3] if len(sys.argv) > 3 else None
err, avi, ok = [], [], []

def E(m): err.append(m)
def W(m): avi.append(m)

def vacio(v): return v is None or (isinstance(v, str) and not v.strip())

# ---------- carga ----------
try:
    c = json.load(open(os.path.join(web, "content.json"), encoding="utf-8"))
except Exception as e:
    print("ERROR GRAVE: no se puede leer content.json:", e); sys.exit(1)
if not os.path.isfile(os.path.join(web, "index.html")): E("Falta index.html en la raiz")

# ---------- 1. Estructura de la pagina (nada quitado ni reordenado) ----------
def ids_html(p):
    t = open(p, encoding="utf-8", errors="ignore").read().split("<body", 1)[-1]
    return re.findall(r'<(?:div|section|header|footer|nav|main|aside|button)\b[^>]*\bid="([^"]+)"', t)
if base_idx and os.path.isfile(base_idx):
    a, b = ids_html(base_idx), ids_html(os.path.join(web, "index.html"))
    quitados = [x for x in a if x not in set(b)]
    nuevos = [x for x in b if x not in set(a)]
    if quitados: E("ESTRUCTURA: elementos de la base que ya NO estan: " + ", ".join(quitados))
    ca = [x for x in a if x in set(b)]; cb = [x for x in b if x in set(a)]
    if ca != cb: E("ESTRUCTURA: los bloques de la base estan en OTRO ORDEN")
    if nuevos: W("ESTRUCTURA: bloques nuevos respecto a la base (confirma que los pediste): " + ", ".join(nuevos))
    if not quitados and ca == cb: ok.append("Estructura: nada quitado ni reordenado respecto a la base")
else:
    W("Estructura: no se paso index base (3er argumento); no se compara")

# ---------- 2. Rutas de ficheros citadas en content.json ----------
rutas = set()
def barrer(x):
    if isinstance(x, dict):
        for v in x.values(): barrer(v)
    elif isinstance(x, list):
        for v in x: barrer(v)
    elif isinstance(x, str):
        s = x.split("?")[0].split("#")[0]
        if re.match(r"^(/)?(assets|fotos|img|news|noticias)/[^\s\"']+\.[A-Za-z0-9]{2,5}$", s): rutas.add(s.lstrip("/"))
barrer(c)
falta = sorted(r for r in rutas if not os.path.isfile(os.path.join(web, r)))
if falta: E("FICHEROS citados en content.json que NO existen (%d): %s" % (len(falta), ", ".join(falta[:12])))
else: ok.append("Todos los ficheros citados en content.json existen (%d)" % len(rutas))

# ---------- 2b. Noticia abierta NO debe repetir el cartel (error del 15 dic: se veia doble) ----------
# La tarjeta lleva el cartel horizontal + "Ver la noticia"; al abrirla solo sale el texto. Sin image_full ni <img class="wbfull">.
_idx = os.path.join(web, "index.html")
if os.path.isfile(_idx) and "wbfull" in open(_idx, encoding="utf-8", errors="ignore").read():
    E("NOTICIA DOBLE: index.html pinta un 2o cartel al abrir la noticia (img.wbfull). Usar el render del 14 dic: foto + leer mas + solo texto")
_conf = [i for i, n in enumerate(c.get("news", []), 1) if n.get("image_full") or n.get("image_full_es")]
if _conf: W("content.json: las noticias %s llevan image_full/image_full_es (cartel vertical). No se usan: quitarlos" % _conf)

# ---------- 3. Carteles: cada noticia con su cartel EN y ES (horizontal) + verticales para redes ----------
# Convencion: <fecha>-cartel-<tema>[-es|-en][-h].webp   (-h = horizontal; sin -h = vertical)
# En la web: news[i].image = cartel EN horizontal, news[i].image_es = cartel ES horizontal.
dn = os.path.join(web, "fotos", "n")
existen = set(os.listdir(dn)) if os.path.isdir(dn) else set()
cuenta = 0
for i, n in enumerate(noticias_ := c.get("news", []), 1):
    t = (n.get("title_es") or n.get("title") or "?")[:45]
    en, es = n.get("image") or "", n.get("image_es") or ""
    if "cartel" not in en and "cartel" not in es: continue          # noticia con foto, no con cartel
    cuenta += 1
    if not es: E("CARTEL noticia %d (%s): falta el cartel en ESPANOL (image_es)" % (i, t))
    if not en: E("CARTEL noticia %d (%s): falta el cartel en INGLES (image)" % (i, t))
    if en and es and en == es: E("CARTEL noticia %d (%s): ES e EN son el MISMO fichero (el ingles no esta hecho)" % (i, t))
    if en and "-en" not in os.path.basename(en): E("CARTEL noticia %d (%s): el cartel EN no lleva '-en' en el nombre: %s" % (i, t, os.path.basename(en)))
    if es and "-en" in os.path.basename(es): E("CARTEL noticia %d (%s): el cartel ES es en realidad uno EN: %s" % (i, t, os.path.basename(es)))
    for r in (en, es):
        b = os.path.basename(r)
        if r and not b.startswith(hoy): W("CARTEL noticia %d (%s): %s no es de hoy (%s)" % (i, t, b, hoy))
    # verticales para redes (ES y EN) del mismo tema
    m = re.match(r"^(\d{4}-\d{2}-\d{2}-cartel-.+?)(-en-h)\.webp$", os.path.basename(en))
    if m:
        base_ = m.group(1)
        faltan = [v for v in (base_ + "-en.webp",) if v not in existen]
        if not any(x in existen for x in (base_ + ".webp", base_ + "-es.webp")): faltan.append(base_ + "(-es).webp")
        if faltan: W("CARTEL noticia %d (%s): faltan verticales para redes: %s" % (i, t, ", ".join(faltan)))
if cuenta == 0: E("Ninguna noticia usa cartel (revisa fotos/n y content.json)")
else: ok.append("Carteles ES/EN revisados en %d noticias" % cuenta)


# ---------- 4. Noticias de hoy: textos ES+EN, imagen, fecha ----------
noticias = c.get("news", [])
if not noticias: E("No hay noticias en content.json")
for i, n in enumerate(noticias, 1):
    t = (n.get("title") or n.get("title_es") or "?")[:50]
    for k in ("title", "text", "body", "meta"):
        if vacio(n.get(k)): E("NOTICIA %d (%s): falta %s (EN)" % (i, t, k))
        if vacio(n.get(k + "_es")): E("NOTICIA %d (%s): falta %s_es (ES)" % (i, t, k))
    if vacio(n.get("image")) and vacio(n.get("image_full")): W("NOTICIA %d (%s): sin imagen" % (i, t))
    if vacio(n.get("image_credit")): W("NOTICIA %d (%s): sin credito de imagen" % (i, t))
old = [x.get("title_es") or x.get("title") for x in c.get("newsOld", [])]
for n in noticias:
    if (n.get("title_es") or n.get("title")) in old: W("NOTICIA repetida en 'newsOld' (de ayer): " + str(n.get("title_es") or n.get("title"))[:60])

# ---------- 5. Bloques que cambian cada dia ----------
ks = c.get("keyStory", {})
for k in ("headline", "headline_es"):
    if vacio(ks.get(k)): E("keyStory.%s vacio (LA NOTICIA CLAVE)" % k)
h = c.get("headline", {})
for k in ("text", "text_es"):
    if vacio(h.get(k)): E("headline.%s vacio (Resumen del dia)" % k)
vd = c.get("videoDay", {})
for k in ("url", "url_es"):
    if vacio(vd.get(k)): E("videoDay.%s vacio (video del dia ES/EN)" % k)
d_es = datetime.date.fromisoformat(hoy)
dia = str(d_es.day)
for campo in ("footer", "footer_es"):
    if dia not in str(c.get(campo, "")): W("%s no menciona el dia %s: revisa la fecha" % (campo, dia))
for ruta, cl in (("fearGreed", "asof"), ("fearGreed", "asof_es"), ("heatCrypto", "asof"), ("metals", "asof"), ("stocks", "asof"), ("bubbles", "asof")):
    v = (c.get(ruta) or {}).get(cl)
    if vacio(v): W("%s.%s vacio" % (ruta, cl))
    elif dia not in str(v): W("%s.%s = %r: no parece de hoy (dia %s)" % (ruta, cl, v, dia))
fw = c.get("fedWatch", {})
if fw and dia not in str(fw.get("asof", "")) and not vacio(fw.get("asof")): W("fedWatch.asof = %r: dato de otro dia, dejar VACIO si no hay nuevo" % fw.get("asof"))

# ---------- 6. Calendario economico de hoy ----------
cal = [e for e in c.get("cal", []) if e.get("date") == hoy]
if not cal: E("CALENDARIO: no hay ningun evento para hoy (%s)" % hoy)
for e in cal:
    if vacio(e.get("title_es")) or vacio(e.get("text_es")): E("CALENDARIO: '%s' sin version en espanol" % e.get("title"))
fuertes = [e for e in cal if e.get("imp") == "high" and e.get("type") in ("Jobs", "Inflation", "Fed", "Growth")]
if fuertes:
    primero = (h.get("text") or "").split("\n")[0]
    if re.search(r"[%$]|\d+[.,]\d", re.sub(r"\d{1,2}:\d{2}", "", primero)) or not re.search(r"\d{1,2}:\d{2}|ET|Spain|Espa", primero):
        W("Hoy hay dato fuerte (%s): el PRIMER punto del Resumen del dia debe ser SOLO la hora, sin cifras. Ahora: %r" % (fuertes[0].get("title"), primero[:80]))
print("== Eventos del calendario de hoy en la web (%s) ==" % hoy)
for e in sorted(cal, key=lambda x: x.get("time", "")): print("   %-12s %-6s %s" % (e.get("time"), e.get("imp"), e.get("title")))

# ---------- 7. Licencias de fotos ----------
lic = os.path.join(web, "fotos", "licencias.csv")
txt = open(lic, encoding="utf-8", errors="ignore").read() if os.path.isfile(lic) else ""
if not txt: W("No existe fotos/licencias.csv")
else:
    sin = [os.path.basename(r) for r in sorted(rutas) if r.startswith("fotos/n/%s" % hoy) and "-cartel-" not in r and os.path.basename(r) not in txt]
    if sin: W("Fotos de hoy sin apuntar en licencias.csv (%d): %s" % (len(sin), ", ".join(sin[:8])))

# ---------- resultado ----------
print()
for m in ok: print("  OK     ", m)
for m in avi: print("  AVISO  ", m)
for m in err: print("  ERROR  ", m)
print("\n%d errores, %d avisos. %s" % (len(err), len(avi), "NO SUBIR hasta corregir los errores." if err else "Se puede subir (revisa los avisos)."))
sys.exit(1 if err else 0)
