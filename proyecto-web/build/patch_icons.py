# Header controls (Plans, How to use, Colors) get line icons in the theme's accent colour (fluorescent green in Neon)
# instead of emoji. The text stays translatable: dictionary entries without the emoji prefix are added before the first translation.
# Runs after patch_official.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:120]); s=s.replace(old,new)

DIA='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 3h12l4 6-10 12L2 9l4-6Zm1.2 2L4.6 8.6 12 17.6l7.4-9L16.8 5H7.2Z"/></svg>'
PLAY='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M8 5v14l11-7L8 5Z"/></svg>'
PAL='<svg class="ic tsi" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3a9 9 0 0 0 0 18c1.2 0 2-.8 2-1.8 0-.5-.2-.9-.5-1.2-.3-.3-.5-.7-.5-1.2 0-1 .8-1.8 1.8-1.8H17a4 4 0 0 0 4-4c0-4.4-4-8-9-8Zm-5.5 9a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm3-4a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm5 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm3.5 4a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Z"/></svg>'
rep('<button class="tab" id="plansbtn">💎 Plans</button><button class="tab" id="how">▶ How to use</button>',
    '<button class="tab" id="plansbtn">'+DIA+' Plans</button><button class="tab" id="how">'+PLAY+' How to use</button>')
rep('<select class="tab" id="theme" aria-label="Colors"></select>',
    '<span class="tsel">'+PAL+'<select class="tab" id="theme" aria-label="Colors"></select></span>')
rep('PAL.forEach(function(p){th.add(new Option("🎨 "+LB[p],p))});','PAL.forEach(function(p){th.add(new Option(LB[p],p))});')
# translations without the emoji prefix (the dictionaries only had "💎 Plans" and "▶ How to use")
rep('setPal();clock();setInterval(clock,30000);if(LANG!=="en"){trDom(document.body)',
    'try{[DICT].concat(Object.keys(I18N).map(function(k){return I18N[k].d})).forEach(function(d){["▶ ","💎 "].forEach(function(p){Object.keys(d).forEach(function(k){if(k.indexOf(p)===0&&String(d[k]).indexOf(p)===0&&!((k.slice(p.length)) in d))d[k.slice(p.length)]=String(d[k]).slice(p.length)})})})}catch(e){}\nsetPal();clock();setInterval(clock,30000);if(LANG!=="en"){trDom(document.body)')

CSS='''
/* ---- header icons in the accent colour ---- */
.ctl .ic{width:16px;height:16px;fill:var(--accent);flex:0 0 auto;margin-right:6px;vertical-align:-3px}
.ctl button.tab{display:inline-flex;align-items:center}
.tsel{position:relative;display:inline-flex;align-items:center}
.tsel .tsi{position:absolute;left:12px;margin:0;pointer-events:none;z-index:1}
.ctl .tsel select#theme{padding-left:38px!important}
/* same green outline as the language button */
.ctl #plansbtn,.ctl #how,.ctl select#theme{border:2px solid var(--accent)!important;font-weight:700}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('icons patch OK',len(s))
