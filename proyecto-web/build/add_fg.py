# Adds the CoinMarketCap-style Fear & Greed section to the Hostinger build scripts.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'

# ------------------------------------------------------------------ data
p=D+'build/make_host_data.py'
s=open(p,encoding='utf8').read()
marker="# ---- numbers formatted per language"
assert s.count(marker)==1
APPLIED="H['fearGreed']=fg" in s
FGDATA='''# ---- Fear & Greed: own section (replaces the small gauge panel) ----
P['items']=[i for i in P['items'] if i['title']!='Crypto fear & greed']
fg={"value":9,"yesterday":9,"week":8,"month":46,"high":{"value":82,"date":"2026-08-27"},"low":{"value":5,"date":"2026-02-06"},"src":"CoinMarketCap"}
loc(fg,'asof',["Nov 28, 2026","28 nov 2026","28 nov. 2026","28 nov 2026","28 nov 2026","2026年11月28日","2026년 11월 28일"])
H['fearGreed']=fg

'''
if not APPLIED: s=s.replace(marker,FGDATA+marker)
# the code below referenced the removed panel item 'g' -> keep variable but guard
s=s.replace("g=by['Crypto fear & greed']; g['value']=9\nloc(g,'label',[\"Extreme fear\",\"Miedo extremo\",\"Peur extrême\",\"Paura estrema\",\"Medo extremo\",\"极度恐惧\",\"극단적 공포\"]); g['src']=\"CoinMarketCap · 28 Nov\"\n","")
open(p,'w',encoding='utf8').write(s)

# ------------------------------------------------------------------ page patch
p=D+'build/patch_host.py'
s=open(p,encoding='utf8').read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:90])
    s=s.replace(old,new)

def rep1(old,new):
    global s
    assert s.count(old)>=1,old[:80]
    s=s.replace(old,new,1)
# tab list
rep('"Calendar","Heat map","Links","Plans","Site info","Footer"];','"Calendar","Fear & Greed","Heat map","Links","Plans","Site info","Footer"];')

# dash hook: render the section right before the heat map
rep("""h+='<h2 class="dh">'+T("heat")+'</h2><div class="bmount" id="bmount"></div>';""",
    """h+=(window.WB_fg?window.WB_fg():"");
 h+='<h2 class="dh">'+T("heat")+'</h2><div class="bmount" id="bmount"></div>';""")

# CSS
rep1("/* ---- owner tools: floating bar (keeps the header clean) ---- */",
'''/* ---- fear & greed section ---- */
.fgw{grid-column:1/-1;min-width:0}
.fg3{display:grid;grid-template-columns:1.15fr 1fr 1fr;gap:12px}
.fgc{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;min-width:0}
.fgc h3{margin:0 0 12px;font:800 1rem "Poppins","Poppins Fallback",system-ui,sans-serif;letter-spacing:-.005em;color:var(--text)}
.fgg svg{display:block;margin:2px auto 0;width:100%;max-width:270px;height:auto}
.fgg .num{font:800 46px "Poppins","Poppins Fallback",system-ui,sans-serif;fill:var(--text);font-variant-numeric:tabular-nums}
.fgg .lab{font:600 13px system-ui,-apple-system,"Segoe UI",sans-serif;fill:var(--muted)}
.fgr{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:9px 0}
.fgr+.fgr{border-top:1px solid color-mix(in srgb,var(--line) 70%,transparent)}
.fgr>span{color:var(--muted);font-size:.9rem;line-height:1.3;min-width:0}
.fgr>span small{display:block;font-size:.76rem;opacity:.9}
.fgp{display:inline-block;border-radius:999px;padding:6px 14px;font:700 .8rem system-ui,-apple-system,"Segoe UI",sans-serif;white-space:nowrap;color:#fff;font-variant-numeric:tabular-nums}
.fgp.xf{background:#e5303b}.fgp.f{background:#c96a00}.fgp.n{background:#f6efc4;color:#6a6540}.fgp.g{background:#93d900;color:#1b2c00}.fgp.xg{background:#0e9f6e}
.fgs{margin-top:8px;font-size:.68rem;color:var(--muted);opacity:.85}
@media(min-width:1024px){.pn2{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:1023px){.pn2 .pc:last-child{grid-column:auto}.fg3{grid-template-columns:minmax(0,1fr)}}
/* ---- owner tools: floating bar (keeps the header clean) ---- */''')

# editor: numeric inputs + asof twins for fearGreed
rep('if(/^(bubbles|stocks|metals)\\\\.(asof|period)$/.test(p))','if(/^(bubbles|stocks|metals|fearGreed)\\\\.(asof|period)$/.test(p))')
rep('setDirty(true);renderAll()}\')','if(/^fearGreed\\\\.(value|yesterday|week|month|high\\\\.value|low\\\\.value)$/.test(p)){var n2=num(v);o[last]=isNaN(n2)?null:Math.max(0,Math.min(100,n2))}setDirty(true);renderAll()}\')')

# editor tab + helpers
rep("function edMove(col,from,to){",
r'''function fgTab(){var f=S.fearGreed=S.fearGreed||{};f.high=f.high||{};f.low=f.low||{};
 var d=function(path,label,val){return '<label>'+label+'</label><input type="date" aria-label="'+label+'" data-k="'+path+'" value="'+esc(val||"")+'">'};
 return '<p class="hint">The Fear &amp; Greed section under the data panels (the CoinMarketCap index, 0 to 100). Type the numbers; the name (Extreme Fear, Fear, Neutral, Greed, Extreme Greed) is set automatically.</p><div class="row"><div class="g2"><div>'+inp("fearGreed.asof","Data as of",f.asof||"")+'</div><div>'+inp("fearGreed.src","Source",f.src||"")+'</div></div></div>'
 +'<div class="row"><div class="g2"><div>'+inp("fearGreed.value","Now",f.value,"num")+'</div><div>'+inp("fearGreed.yesterday","Yesterday",f.yesterday,"num")+'</div></div><div class="g2"><div>'+inp("fearGreed.week","Last week",f.week,"num")+'</div><div>'+inp("fearGreed.month","Last month",f.month,"num")+'</div></div></div>'
 +'<div class="row"><div class="g2"><div>'+inp("fearGreed.high.value","Yearly high",f.high.value,"num")+'</div><div>'+d("fearGreed.high.date","Date of the yearly high",f.high.date)+'</div></div><div class="g2"><div>'+inp("fearGreed.low.value","Yearly low",f.low.value,"num")+'</div><div>'+d("fearGreed.low.date","Date of the yearly low",f.low.date)+'</div></div></div>'}
function edMove(col,from,to){''')
rep1('if(edTab==="Heat map"){','if(edTab==="Fear & Greed"){h=fgTab()}\nif(edTab==="Heat map"){')

# render function (public page)
FGJS=r'''
/* ---- Fear & Greed section (CoinMarketCap style) ---- */
var FGT={
en:{sec:"Crypto fear & greed",t1:"Crypto Fear & Greed Index",t2:"Historical Values",t3:"Yearly High and Low",yd:"Yesterday",wk:"Last week",mo:"Last month",hi:"Yearly high",lo:"Yearly low",xf:"Extreme Fear",f:"Fear",n:"Neutral",g:"Greed",xg:"Extreme Greed",src:"Source"},
es:{sec:"Miedo y codicia cripto",t1:"Índice de miedo y codicia cripto",t2:"Valores históricos",t3:"Máximo y mínimo del año",yd:"Ayer",wk:"Hace una semana",mo:"Hace un mes",hi:"Máximo del año",lo:"Mínimo del año",xf:"Miedo extremo",f:"Miedo",n:"Neutral",g:"Codicia",xg:"Codicia extrema",src:"Fuente"},
fr:{sec:"Peur et cupidité crypto",t1:"Indice de peur et de cupidité crypto",t2:"Valeurs historiques",t3:"Plus haut et plus bas de l’année",yd:"Hier",wk:"Il y a une semaine",mo:"Il y a un mois",hi:"Plus haut annuel",lo:"Plus bas annuel",xf:"Peur extrême",f:"Peur",n:"Neutre",g:"Cupidité",xg:"Cupidité extrême",src:"Source"},
it:{sec:"Paura e avidità cripto",t1:"Indice di paura e avidità cripto",t2:"Valori storici",t3:"Massimo e minimo dell’anno",yd:"Ieri",wk:"Una settimana fa",mo:"Un mese fa",hi:"Massimo annuale",lo:"Minimo annuale",xf:"Paura estrema",f:"Paura",n:"Neutrale",g:"Avidità",xg:"Avidità estrema",src:"Fonte"},
pt:{sec:"Medo e ganância cripto",t1:"Índice de medo e ganância cripto",t2:"Valores históricos",t3:"Máximo e mínimo do ano",yd:"Ontem",wk:"Há uma semana",mo:"Há um mês",hi:"Máximo do ano",lo:"Mínimo do ano",xf:"Medo extremo",f:"Medo",n:"Neutro",g:"Ganância",xg:"Ganância extrema",src:"Fonte"},
zh:{sec:"加密货币恐惧与贪婪指数",t1:"加密货币恐惧与贪婪指数",t2:"历史数值",t3:"年度最高与最低",yd:"昨天",wk:"一周前",mo:"一个月前",hi:"年内最高",lo:"年内最低",xf:"极度恐惧",f:"恐惧",n:"中性",g:"贪婪",xg:"极度贪婪",src:"来源"},
ko:{sec:"암호화폐 공포·탐욕 지수",t1:"암호화폐 공포·탐욕 지수",t2:"과거 수치",t3:"연간 최고·최저",yd:"어제",wk:"1주 전",mo:"1개월 전",hi:"연중 최고",lo:"연중 최저",xf:"극단적 공포",f:"공포",n:"중립",g:"탐욕",xg:"극단적 탐욕",src:"출처"}};
function fgt(k){var d=FGT[typeof LANG!=="undefined"?LANG:"en"]||FGT.en;return d[k]||FGT.en[k]}
function fgKey(v){v=+v;return v<25?"xf":v<45?"f":v<=55?"n":v<=75?"g":"xg"}
function fgDate(s){var m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s||"");if(!m)return s||"";try{return new Date(Date.UTC(+m[1],+m[2]-1,+m[3])).toLocaleDateString(LANG==="en"?"en-US":LOC(),{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"})}catch(e){return s}}
function fgArc(cx,cy,r,a0,a1){var p=function(a){var t=a*Math.PI/180;return [cx+r*Math.sin(t),cy-r*Math.cos(t)]},s=p(a0),e=p(a1);return "M"+s[0].toFixed(2)+" "+s[1].toFixed(2)+" A"+r+" "+r+" 0 0 1 "+e[0].toFixed(2)+" "+e[1].toFixed(2)}
function fgPill(v){return '<b class="fgp '+fgKey(v)+'">'+esc(fgt(fgKey(v)))+' - '+(Math.round(+v*10)/10)+'</b>'}
window.WB_fg=function(){var f=S.fearGreed;if(!f||f.value==null||f.value===""||isNaN(+f.value))return "";
 var v=Math.max(0,Math.min(100,+f.value)),k=fgKey(v),cols=["#ea3943","#ea8c00","#f3d42f","#93d900","#16c784"],seg="",i;
 for(i=0;i<5;i++)seg+='<path d="'+fgArc(100,92,70,-120+48*i+8,-120+48*(i+1)-8)+'" stroke="'+cols[i]+'"/>';
 var ang=(-120+240*v/100)*Math.PI/180,mx=100+70*Math.sin(ang),my=92-70*Math.cos(ang);
 var g='<div class="fgc fgg"><h3>'+esc(fgt("t1"))+'</h3><svg viewBox="0 0 200 140" role="img" aria-label="'+esc(fgt("t1"))+': '+v+', '+esc(fgt(k))+'"><g fill="none" stroke-width="13" stroke-linecap="round">'+seg+'</g><circle cx="'+mx.toFixed(2)+'" cy="'+my.toFixed(2)+'" r="7.5" fill="#fff" stroke="var(--card)" stroke-width="3.5"/><text class="num" x="100" y="99" text-anchor="middle">'+(Math.round(v*10)/10)+'</text><text class="lab" x="100" y="121" text-anchor="middle">'+esc(fgt(k))+'</text></svg></div>';
 var rows=function(a){var h="";a.forEach(function(r){if(r[1]==null||r[1]===""||isNaN(+r[1]))return;h+='<div class="fgr"><span>'+esc(r[0])+(r[2]?'<small>'+esc(r[2])+'</small>':'')+'</span>'+fgPill(r[1])+'</div>'});return h};
 var hi=f.high||{},lo=f.low||{};
 var c2='<div class="fgc"><h3>'+esc(fgt("t2"))+'</h3>'+rows([[fgt("yd"),f.yesterday],[fgt("wk"),f.week],[fgt("mo"),f.month]])+'</div>';
 var c3='<div class="fgc"><h3>'+esc(fgt("t3"))+'</h3>'+rows([[fgt("hi"),hi.value,fgDate(hi.date)],[fgt("lo"),lo.value,fgDate(lo.date)]])+'</div>';
 var as=LG(f,"asof");
 return '<h2 class="dh">'+esc(fgt("sec"))+(as?' <small>'+esc(as)+'</small>':'')+'</h2><div class="fgw"><div class="fg3">'+g+c2+c3+'</div>'+(f.src?'<div class="fgs">'+esc(fgt("src"))+': '+esc(f.src)+(as?' · '+esc(as):'')+'</div>':'')+'</div>'};
'''
# append the render code to the bubble script (before the renderAll wrapper)
rep("js+='''\n(function(){try{if(typeof renderAll===\"function\")","js+=r'''"+FGJS+"'''\njs+='''\n(function(){try{if(typeof renderAll===\"function\")")
open(p,'w',encoding='utf8').write(s)
print('scripts updated')
