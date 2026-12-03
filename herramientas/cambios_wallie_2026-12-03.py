# Arreglos del panel de Wallie (3 dic 2026, noche). Copia de trabajo: sitio/index.html. NO se ha subido a Netlify.
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'sitio/index.html'
t=open(P,encoding='utf-8').read()
def rep(old,new,tag):
    global t
    n=t.count(old)
    if n!=1: raise SystemExit('ABORT %s: esperaba 1, hay %d'%(tag,n))
    t=t.replace(old,new); print('ok',tag)
# 1) el boton Wallie (barra de abajo y robot) debe dejar a la vista el cuadro de preguntas
rep('navOn();$("feed").scrollIntoView({behavior:"smooth"})};','navOn();wbGo($("list")||$("feed"))};','boton Wallie -> cuadro de preguntas a la vista')
# 2) aviso de voz: en el idioma de la web y sin prometer lo que no hay (las respuestas son por escrito;
#    la voz grabada de Wallie, en espanol e ingles, suena al pulsar el altavoz)
rep('note.textContent=!TTS?"🔇 This view can’t play voices. Open the site in Chrome or Safari to hear Wallie.":(!SR?"🎤 Voice questions aren’t supported here; type instead. Wallie can still talk.":"");',
    'var _es=(typeof LANG!=="undefined"&&LANG==="es");note.setAttribute("data-notr","");note.textContent=SR?(_es?"🎙️ Pregunta por escrito o con tu voz (🎤). Pulsa 🔊 para escuchar a Wallie, en español o en inglés.":"🎙️ Ask in writing or with your voice (🎤). Tap 🔊 to hear Wallie, in Spanish or English."):(_es?"✍️ Pregunta por escrito (las preguntas por voz 🎤 no funcionan en este navegador: abre la web en Chrome o Safari). Pulsa 🔊 para escuchar a Wallie.":"✍️ Ask in writing (voice questions 🎤 don’t work in this browser: open the site in Chrome or Safari). Tap 🔊 to hear Wallie.");',
    'aviso de voz bilingue')
# 2b) altavoz visible: suena SOLO la voz grabada de Wallie (voz-wallie-es.mp3 / voz-wallie-en.mp3); sin voz del navegador
rep('if(!TTS){vt.hidden=true}else{var paint=','if(!TTS){vt.textContent="🔊";vt.title=_es?"Escucha a Wallie":"Hear Wallie";vt.setAttribute("aria-label",vt.title);vt.onclick=function(){wallieClip(_es)}}else{var paint=','altavoz con la voz grabada de Wallie')
# 3) etiqueta en espanol
assert t.count('"Ask Wallie": "')==0
rep('var DICT={"All": "Todo",','var DICT={"Ask Wallie": "Pregunta a Wallie", "All": "Todo",','Ask Wallie -> Pregunta a Wallie')
open(P,'w',encoding='utf-8').write(t); print('guardado',P,len(t))
