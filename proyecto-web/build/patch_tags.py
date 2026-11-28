# Story labels (idea taken from news sites that mark "exclusive", "breaking", "analysis"): a small chip above the headline
# on the front page and in the full cards. Field `tag` of a story: None | Breaking | Exclusive | Analysis (editor: News tab).
# Runs after patch_zoom.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:120]); s=s.replace(old,new)

# front page rows
rep("""(feat?'<span class="frk">'+esc(frt("top"))+'</span>':'')+'<span class="frh">'""",
    """(feat?'<span class="frk">'+esc(frt("top"))+'</span>':'')+tagChip(x)+'<span class="frh">'""")
# full cards
rep("""<div class="meta"><span><span class="badge">'+esc(x.cat)+'</span> · '+esc(x.meta)+'</span>""",
    """<div class="meta"><span><span class="badge">'+esc(x.cat)+'</span>'+tagChip(x)+' · '+esc(x.meta)+'</span>""")
# editor
rep("""+sel(P+"mood","Mascot when there is no photo",x.mood||"Auto",["Auto","Wallie","Bullish","Bearish"])""",
    """+sel(P+"mood","Mascot when there is no photo",x.mood||"Auto",["Auto","Wallie","Bullish","Bearish"])+sel(P+"tag","Label above the headline",x.tag||"None",["None","Breaking","Exclusive","Analysis"])""")

CSS='''
/* ---- story labels ---- */
.tg{display:inline-block;font:800 .6rem/1 system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;border-radius:99px;padding:4px 9px;margin-left:8px;vertical-align:middle;white-space:nowrap}
.tg-b{background:#d3172b;color:#fff}
.tg-e{border:1px solid var(--accent);color:var(--accent)}
.tg-a{border:1px solid #35c4c4;color:#35c4c4}
.frx>.tg{align-self:flex-start;margin:0}
.frx>.frk+.tg{margin-top:-2px}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== story labels ===== */
var TGL={en:{b:"Breaking",e:"Exclusive",a:"Analysis"},es:{b:"Última hora",e:"Exclusiva",a:"Análisis"},fr:{b:"Dernière minute",e:"Exclusif",a:"Analyse"},it:{b:"Ultima ora",e:"Esclusiva",a:"Analisi"},pt:{b:"Última hora",e:"Exclusivo",a:"Análise"},zh:{b:"突发",e:"独家",a:"分析"},ko:{b:"속보",e:"단독",a:"분석"}};
function tagChip(x){var t=String(x&&x.tag||"").toLowerCase(),k=t==="breaking"?"b":t==="exclusive"?"e":t==="analysis"?"a":"";if(!k)return"";var d=TGL[typeof LANG!=="undefined"?LANG:"en"]||TGL.en;return '<span class="tg tg-'+k+'" data-notr>'+esc(d[k])+'</span>'}
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('tags patch OK',len(s))
