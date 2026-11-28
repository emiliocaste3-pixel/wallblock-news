import json, re
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'host-site/index.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:100])
    s=s.replace(old,new)

# ---------------- 1. title ----------------
rep('<title>WallBlock Hostinger</title>','<title>WallBlock News</title>')

# ---------------- 2. chart series: real closes ----------------
a=s.index('var SERIES={')
lines=s[a:].split('\n')
end=None
for i,l in enumerate(lines):
    if i>0 and l.startswith('var '): end=i;break
assert end and end<40,end
old_block='\n'.join(lines[:end])
assert "S&P 500" in old_block and "Bitcoin" in old_block and 'var CL=' not in old_block
SER='''var SERIES={
"S&P 500":{pre:"",pts:[["18 Nov",7323.63],["19 Nov",7175.83],["20 Nov",6910.39],["23 Nov",7237.17],["24 Nov",7201.09],["25 Nov",7182.78],["27 Nov",7297.49]],src:"Yahoo Finance (daily closes, Nov 27 early close)"},
"Nasdaq":{pre:"",pts:[["18 Nov",24429.88],["19 Nov",23879.20],["20 Nov",22617.73],["23 Nov",24089.56],["24 Nov",23733.54],["25 Nov",23585.80],["27 Nov",24129.50]],src:"Yahoo Finance (Nasdaq Composite, daily closes)"},
"Dow Jones":{pre:"",pts:[["18 Nov",50198.17],["19 Nov",49097.06],["20 Nov",48147.33],["23 Nov",49595.31],["24 Nov",50018.70],["25 Nov",50182.95],["27 Nov",50774.94]],src:"Yahoo Finance (daily closes)"},
"Gold":{pts:[["18 Nov",3741.9],["19 Nov",3685.5],["20 Nov",3515.4],["23 Nov",3651.4],["24 Nov",3561.9],["25 Nov",3535.8],["27 Nov",3639.6]],src:"Yahoo Finance (COMEX gold futures, daily closes; the price bar shows spot)"},
"WTI Oil":{pts:[["18 Nov",83.26],["19 Nov",83.21],["20 Nov",83.98],["23 Nov",80.17],["24 Nov",82.05],["25 Nov",83.68],["27 Nov",83.08]],src:"Yahoo Finance (NYMEX crude futures, daily settles)"},
"Bitcoin":{pts:[["22 Nov",61161.91],["23 Nov",61210.98],["24 Nov",59747.77],["25 Nov",60378.20],["26 Nov",60494.71],["27 Nov",59866.37],["28 Nov",59253.58]],src:"Yahoo Finance (BTC-USD, UTC daily closes; last point Sat Nov 28, 7:16 am ET)"}};'''
s=s.replace(old_block,SER,1)

# ---------------- 3. heat map: rectangles -> bubbles ----------------
a=s.index(' /* heat maps */'); marker=' d.innerHTML=h;'; b=s.index(marker,a)+len(marker)
assert b-a<2600,(b-a)
s=s[:a]+''' /* heat map: bubbles (see the bubble script at the end of the page) */
 h+=(window.WB_fg?window.WB_fg():"");
 h+='<h2 class="dh">'+T("heat")+'</h2><div class="bmount" id="bmount"></div>';
 if(window.WB_park)window.WB_park();
 d.innerHTML=h;
 if(window.WB_mount)window.WB_mount($("bmount"));'''+s[b:]

# ---------------- 4. CSS + overlay markup ----------------
w=open(D+'work/index.html',encoding='utf8').read()
i0=w.index('.bubbtn{'); i1=w.index('</style>',i0)
BASECSS=w[i0:i1]
CSS='''<style id="wbx">
'''+BASECSS+'''
/* ---- bubble heat map: inline card in the dashboard ---- */
.bmount{grid-column:1/-1;min-width:0}
.bov.inl{position:relative;inset:auto;z-index:1;display:flex;flex-direction:column;border:1px solid var(--line);border-radius:18px;overflow:hidden;background:var(--card);box-shadow:0 18px 40px -26px rgba(0,0,0,.7)}
.bov.inl .bstage{flex:none;height:clamp(440px,62vw,600px)}
.bov.inl #bttl{display:none}
.bov.inl .bhd{padding:12px 132px 12px 14px;background:transparent;border-bottom:1px solid var(--line)}
.bov.inl #bclose{display:none}
.bov.inl .bsub{font-size:.78rem}
#bfull{position:absolute;top:10px;right:12px;display:none}
.bov.inl #bfull{display:inline-flex}
.bov.inl.on{position:fixed;inset:0;z-index:60;border:0;border-radius:0;box-shadow:none}
.bov.inl.on .bstage{flex:1 1 auto;height:auto}
.bov.inl.on #bttl{display:block}.bov.inl.on #bclose{display:inline-flex}.bov.inl.on #bfull{display:none}
.bov.inl.on .bhd{padding:10px 56px 10px 14px;background:var(--card)}
.bseg button{display:inline-flex;align-items:center;gap:6px}
.bseg button img{width:20px;height:20px;border-radius:6px;object-fit:cover;flex:0 0 auto}
.blg{display:inline-flex;align-items:center;gap:8px;font-size:.72rem;color:var(--muted);font-variant-numeric:tabular-nums}
.blg i{width:120px;height:8px;border-radius:99px;background:linear-gradient(90deg,var(--down),color-mix(in srgb,var(--muted) 55%,var(--card)),var(--up))}
@media(max-width:700px){.bov.inl .bhd{padding-right:14px}#bfull{position:static;order:2;margin-left:auto}.bov.inl .bstage{height:clamp(420px,118vw,560px)}.blg i{width:80px}}
/* ---- fear & greed section ---- */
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
/* ---- owner tools: floating bar (keeps the header clean) ---- */
.ownbar{position:fixed;left:max(12px,env(safe-area-inset-left,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:47;display:none;align-items:center;gap:8px;padding:6px;border-radius:999px;background:color-mix(in srgb,var(--bg) 84%,transparent);border:1px solid var(--line);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:0 12px 30px -14px rgba(0,0,0,.7)}
.ownbar.on{display:flex}
.ownbar .tab{margin:0;min-height:0}
@media(max-width:820px){.ownbar{bottom:calc(92px + env(safe-area-inset-bottom,0px))}}
/* ---- editor: drag handle, heat map tables ---- */
.dh2{touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}
.row.dragging{position:relative;z-index:6;box-shadow:0 14px 30px -10px rgba(0,0,0,.6);border-color:var(--accent);opacity:.95}
.row.dropt{outline:2px dashed var(--accent);outline-offset:3px}
.hmta{min-height:200px;max-height:340px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.78rem;white-space:pre;overflow:auto}
</style>
<div class="bov" id="bov" role="dialog" aria-modal="true" aria-labelledby="bttl">
  <div class="bhd">
    <h2 id="bttl">🔥 Heat map</h2>
    <button class="tab" id="bfull" aria-label="Full screen" type="button">⛶ Full screen</button>
    <button class="tab" id="bclose" aria-label="Close" type="button">✕</button>
    <div class="bctl">
      <div class="bseg" id="bds" role="group" aria-label="Market"><button data-ds="crypto" class="on" type="button"><img src="img/ic_crypto.png" alt="" width="20" height="20"><span>Crypto</span></button><button data-ds="stocks" type="button"><img src="img/ic_ws.png" alt="" width="20" height="20"><span>Wall Street</span></button><button data-ds="metals" type="button"><img src="img/cm_oro.png" alt="" width="20" height="20"><span>Metals &amp; indices</span></button></div>
      <div class="bseg" id="btf" role="group" aria-label="Time frame"><button data-tf="h1" type="button">1h</button><button data-tf="d1" class="on" type="button">24h</button><button data-tf="w1" type="button">7d</button></div>
      <div class="bseg" id="btop" role="group" aria-label="Number of coins"><button data-n="50" type="button">Top 50</button><button data-n="100" class="on" type="button">Top 100</button></div>
      <div class="bseg" id="bsize" role="group" aria-label="Bubble size"><button data-sz="move" class="on" type="button">Size: move</button><button data-sz="cap" type="button">Size: market cap</button></div>
      <span class="bper" id="bper" hidden></span><label class="bchk" id="bstabl"><input type="checkbox" id="bstab" checked> Hide stablecoins</label>
    </div>
    <p class="bsub" id="bsubc">Top cryptos by market cap. Green is up, red is down; the bigger the bubble, the bigger the move. Drag the bubbles and tap one for details.</p><p class="bsub" id="bsubm" hidden>Gold, silver, platinum and palladium next to the S&amp;P 500, Nasdaq and Dow. Green is up, red is down; the bigger the bubble, the bigger the move. Tap one for details.</p><p class="bsub" id="bsubs" hidden>The 100 largest S&amp;P 500 stocks. Green is up, red is down; the bigger the bubble, the bigger the move. Drag the bubbles and tap one for details.</p>
  </div>
  <div class="bstage" id="bstage"><canvas id="bcv" aria-label="Bubble heat map of price changes" role="img"></canvas><div class="bempty" id="bempty" hidden>No crypto data yet.</div>
    <div class="binfo" id="binfo" role="status" aria-live="polite"></div></div>
  <div class="bft"><span class="blive"><i class="bdot" id="bdot"></i><span id="bsrc"></span></span><span class="blg"><span id="blgl">−8%</span><i></i><span id="blgr">+8%</span></span><span>Not financial advice.</span></div>
</div>
'''
rep('<div class="ov" id="ov">',CSS+'<div class="ov" id="ov">')

# ---------------- 5. bubble script (inline mode) ----------------
js=open(D+'work/_s1.js',encoding='utf8').read()
def jrep(old,new):
    global js
    assert js.count(old)==1,(js.count(old),old[:90])
    js=js.replace(old,new)
jrep('var st={ds:"crypto",tf:"d1",n:100,sz:"move",hide:true},coins=[],live=null,bub=[],W=0,H=0,DPR=1,raf=0,running=false,drag=null,sel=null,lastF=null;',
     'var st={ds:"crypto",tf:"d1",n:100,sz:"move",hide:true},coins=[],live=null,bub=[],W=0,H=0,DPR=1,raf=0,running=false,drag=null,sel=null,lastF=null,inl=false,io=null,ro=null,vis=false,sig="";')
jrep('function dsUi0(){if(ov.classList.contains("on"))dsUi()}','function dsUi0(){if(ov.classList.contains("on")||inl)dsUi()}')
jrep('hideInfo();setSrc()}','hideInfo();setSrc();legend()}')
# open / close
a=js.index('function open(ds){'); b=js.index('$b("bclose").onclick=close;')
NEWOC='''function open(ds){if(ds==="stocks"||ds==="crypto"||ds==="metals"){st.ds=ds;$b("bds").querySelectorAll("button").forEach(function(x){x.classList.toggle("on",x.dataset.ds===ds)})}lastF=document.activeElement;ov.classList.add("on");document.documentElement.style.overflow="hidden";running=true;cancelAnimationFrame(raf);size();build();loop();tryLive();setTimeout(function(){$b("bclose").focus()},30);if(typeof trSoon==="function")trSoon()}
function close(){ov.classList.remove("on");document.documentElement.style.overflow="";hideInfo();if(/^#(bubbles|heatmap)$/.test(location.hash))try{history.replaceState(null,"",location.pathname+location.search)}catch(e){}if(inl&&vis){size();build()}else{running=false;cancelAnimationFrame(raf)}if(lastF&&lastF.focus)try{lastF.focus()}catch(e){}}
function legend(){var sc=st.ds==="stocks"?3:st.ds==="metals"?2:st.tf==="w1"?15:st.tf==="h1"?2:8,l=$b("blgl"),r=$b("blgr");if(l)l.textContent="\\u2212"+sc+"%";if(r)r.textContent="+"+sc+"%"}
function start(){if(running)return;running=true;size();build();cancelAnimationFrame(raf);loop();tryLive()}
function stop(){running=false;cancelAnimationFrame(raf)}
function watch(){if(io)return;if(!window.IntersectionObserver){vis=true;start();return}io=new IntersectionObserver(function(es){vis=es[es.length-1].isIntersecting;if(vis)start();else if(!ov.classList.contains("on"))stop()},{rootMargin:"160px 0px"});io.observe(ov)}
function dataSig(){var o=[];["bubbles","stocks","metals"].forEach(function(k){var c=(typeof S!=="undefined"&&S[k]&&S[k].coins)||[],a=0,p=0;c.forEach(function(x){a+=+x.d1||0;p+=+x.p||0});o.push(k+":"+c.length+":"+a.toFixed(3)+":"+p.toFixed(3)+":"+(S[k]&&S[k].asof||""))});return o.join("|")}
window.WB_park=function(){if(ov.parentNode!==document.body){document.body.appendChild(ov);ov.classList.remove("inl")}};
window.WB_mount=function(host){if(!host)return;host.appendChild(ov);ov.classList.add("inl");inl=true;if(!ro&&window.ResizeObserver){ro=new ResizeObserver(function(){if(running){size();build()}});ro.observe(stage)}watch();sig=dataSig();if(vis){size();build()}};
window.WB_refresh=function(){if(!inl&&!ov.classList.contains("on"))return;var g=dataSig();if(g===sig)return;sig=g;if(running){build()}};
'''
js=js[:a]+NEWOC+js[b:]
jrep('$b("bclose").onclick=close;','$b("bclose").onclick=close;$b("bfull").onclick=function(){open()};')
# extra translations for the new labels
MORE='''var more={es:{"Metals & indices":"Metales e índices","⛶ Full screen":"⛶ Pantalla completa"},fr:{"Metals & indices":"Métaux et indices","⛶ Full screen":"⛶ Plein écran"},it:{"Metals & indices":"Metalli e indici","⛶ Full screen":"⛶ Schermo intero"},pt:{"Metals & indices":"Metais e índices","⛶ Full screen":"⛶ Ecrã inteiro"},zh:{"Metals & indices":"金属与指数","⛶ Full screen":"⛶ 全屏"},ko:{"Metals & indices":"금속·지수","⛶ Full screen":"⛶ 전체 화면"}};Object.keys(more).forEach(function(l){add[l]=add[l]||{};Object.keys(more[l]).forEach(function(k){add[l][k]=more[l][k]})});
'''
jrep('try{Object.keys(add).forEach(function(l){var t=l==="es"?',MORE+'try{Object.keys(add).forEach(function(l){var t=l==="es"?')
# keep refreshing when the page re-renders (editor changes etc.)
js+='''
(function(){var ed=document.getElementById("edit"),pl=document.getElementById("plan");if(!ed)return;var bar=document.createElement("div");bar.id="ownbar";bar.className="ownbar";bar.setAttribute("role","toolbar");bar.setAttribute("aria-label","Owner tools");document.body.appendChild(bar);bar.appendChild(ed);if(pl)bar.appendChild(pl);function sync(){bar.classList.toggle("on",!ed.hidden||!!(pl&&!pl.hidden))}sync();if(window.MutationObserver){var mo=new MutationObserver(sync);mo.observe(ed,{attributes:true,attributeFilter:["hidden"]});if(pl)mo.observe(pl,{attributes:true,attributeFilter:["hidden"]})}})();
'''
js+=r'''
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
js+='''
(function(){try{if(typeof renderAll==="function"){var _raB=renderAll;renderAll=function(){var r=_raB.apply(this,arguments);if(window.WB_refresh)window.WB_refresh();return r}}}catch(e){}})();
'''
rep('</body></html>','<script>'+js+'</script>\n</body></html>')

# ---------------- 6. editor: drag, heat map tables, top video ----------------
rep('var ETABS=["Headline","Prices","News","Videos","Calendar","Links","Plans","Site info","Footer"];',
    'var ETABS=["Headline","Prices","News","Videos","Calendar","Fear & Greed","Heat map","Links","Plans","Site info","Footer"];')
rep('''function acts(col,i,len){return '<div class="acts"><button class="tab" data-a="up"''',
    '''function acts(col,i,len){return '<div class="acts"><button class="tab dh2" data-dh="'+col+'" data-i="'+i+'" aria-label="Drag to reorder" title="Drag to reorder">⠿ Drag</button><button class="tab" data-a="up"''')
rep('''puts it at the top of the site.</p>'+''','''puts it at the top of the site.</p>'+topVid()+''')
HELPERS=r'''
/* ---- editor helpers: heat map data, drag to reorder ---- */
function num(v){v=String(v==null?"":v).trim().replace(/−/g,"-").replace(/[%$€\s]/g,"");if(/^-?\d{1,3}(\.\d{3})+,\d+$/.test(v))v=v.replace(/\./g,"").replace(",",".");else if(/^-?\d+,\d{1,2}$/.test(v))v=v.replace(",",".");else v=v.replace(/,/g,"");return v===""?NaN:parseFloat(v)}
function topVid(){return '<div class="row"><label>Top video link (the video at the very top of the site)</label><input aria-label="Top video link" data-k="heroVideo" value="'+esc(S.heroVideo||"")+'"><p class="hint" style="margin:6px 0 0">Paste a link, or press “Use as top video” on any video below. Empty means no top video.</p></div>'}
var HM={bubbles:{t:"🪙 Crypto bubbles",cols:"symbol, name, price, 24h %, market cap, 1h %, 7d %, stablecoin (1 or 0)"},stocks:{t:"📊 Wall Street bubbles (S&P 500, top 100)",cols:"symbol, name, price, 1-day %, S&P 500 weight %"},metals:{t:"🥇 Metals & indices bubbles",cols:""}};
function csvEsc(v){v=String(v==null?"":v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}
function csvLine(l){if(l.indexOf("\t")>=0)return l.split("\t");var o=[],c="",q=false;for(var i=0;i<l.length;i++){var ch=l[i];if(q){if(ch==='"'){if(l[i+1]==='"'){c+='"';i++}else q=false}else c+=ch}else if(ch==='"')q=true;else if(ch===","){o.push(c);c=""}else c+=ch}o.push(c);return o}
function hmCsv(key){var c=(S[key]&&S[key].coins)||[];return c.map(function(x){return (key==="bubbles"?[x.s,x.n,x.p,x.d1,x.mc,x.h1,x.w1,x.st?1:0]:[x.s,x.n,x.p,x.d1,x.w]).map(csvEsc).join(",")}).join("\n")}
function hmBlock(key){var b=S[key]=S[key]||{coins:[]},c=b.coins||[],h='<h2 class="mh">'+HM[key].t+'</h2><div class="row"><div class="g2"><div>'+inp(key+".asof","Data as of (shown on the map)",b.asof||"")+'</div><div>'+inp(key+".source","Source",b.source||"")+'</div></div>'+(key!=="bubbles"?inp(key+".period","Period note",b.period||""):"");
 if(key==="metals"){c.forEach(function(x,i){h+='<div class="g3" style="align-items:end"><div><label>'+esc(x.s)+'</label><div style="padding:8px 0">'+esc(x.n)+'</div></div><div>'+inp(key+".coins."+i+".p","Price",x.p,"num")+'</div><div>'+inp(key+".coins."+i+".d1","Change %",x.d1,"num")+'</div></div>'})}
 else{h+='<label>Table, one line per row: '+esc(HM[key].cols)+'</label><textarea id="hm_'+key+'" class="hmta" spellcheck="false" aria-label="'+esc(HM[key].t)+' table">'+esc(hmCsv(key))+'</textarea><div class="acts" style="justify-content:flex-start"><button class="tab pri" data-a="hmapply" data-c="'+key+'">Apply table</button><span class="stat">'+c.length+' rows now</span></div>'}
 return h+'</div>'}
function hmApply(key){var ta=$("hm_"+key);if(!ta)return;var out=[],bad=0;
 ta.value.split(/\r?\n/).map(function(l){return l.trim()}).filter(Boolean).forEach(function(l){var f=csvLine(l);if(f.length<4)return bad++;if(/^symbol$/i.test(f[0].trim())&&isNaN(num(f[2])))return;var sy=f[0].trim(),p=num(f[2]),d=num(f[3]);if(!sy||isNaN(p)||isNaN(d))return bad++;
  var c={r:out.length+1,s:sy,n:(f[1]||sy).trim(),p:p,d1:d};
  if(key==="bubbles"){var mc=num(f[4]),h1=num(f[5]),w1=num(f[6]);if(!isNaN(mc))c.mc=mc;if(!isNaN(h1))c.h1=h1;if(!isNaN(w1))c.w1=w1;if(num(f[7])===1)c.st=1}else{var w=num(f[4]);if(!isNaN(w))c.w=w}
  out.push(c)});
 if(!out.length){toast("No valid rows. Use: "+HM[key].cols,5000);return}
 S[key].coins=out;setDirty(true);edRender();renderAll();toast("Applied "+out.length+" rows"+(bad?" ("+bad+" skipped)":"")+". Check the map, then Save & publish.",5500)}
function fgTab(){var f=S.fearGreed=S.fearGreed||{};f.high=f.high||{};f.low=f.low||{};
 var d=function(path,label,val){return '<label>'+label+'</label><input type="date" aria-label="'+label+'" data-k="'+path+'" value="'+esc(val||"")+'">'};
 return '<p class="hint">The Fear &amp; Greed section under the data panels (the CoinMarketCap index, 0 to 100). Type the numbers; the name (Extreme Fear, Fear, Neutral, Greed, Extreme Greed) is set automatically.</p><div class="row"><div class="g2"><div>'+inp("fearGreed.asof","Data as of",f.asof||"")+'</div><div>'+inp("fearGreed.src","Source",f.src||"")+'</div></div></div>'
 +'<div class="row"><div class="g2"><div>'+inp("fearGreed.value","Now",f.value,"num")+'</div><div>'+inp("fearGreed.yesterday","Yesterday",f.yesterday,"num")+'</div></div><div class="g2"><div>'+inp("fearGreed.week","Last week",f.week,"num")+'</div><div>'+inp("fearGreed.month","Last month",f.month,"num")+'</div></div></div>'
 +'<div class="row"><div class="g2"><div>'+inp("fearGreed.high.value","Yearly high",f.high.value,"num")+'</div><div>'+d("fearGreed.high.date","Date of the yearly high",f.high.date)+'</div></div><div class="g2"><div>'+inp("fearGreed.low.value","Yearly low",f.low.value,"num")+'</div><div>'+d("fearGreed.low.date","Date of the yearly low",f.low.date)+'</div></div></div>'}
function edMove(col,from,to){var L=col==="socials"?((S.site=S.site||{}).socials=(S.site.socials||[])):S[col];if(!L||from===to)return;var x=L.splice(from,1)[0];L.splice(to,0,x);S.index.forEach(function(i){i.pct=pct(i.pct)});setDirty(true);edRender();renderAll()}
function wireDrag(root){root.querySelectorAll(".dh2").forEach(function(hd){hd.addEventListener("pointerdown",function(e){if(e.pointerType==="mouse"&&e.button!==0)return;e.preventDefault();
 var col=hd.dataset.dh,row=hd.closest(".row"),par=row.parentNode,sc=root.parentNode,
 rows=[].slice.call(par.children).filter(function(r){return r.classList&&r.classList.contains("row")&&r.querySelector('.dh2[data-dh="'+col+'"]')}),
 from=rows.indexOf(row),s0=sc.scrollTop,st=sc.getBoundingClientRect().top,y0=e.clientY,last=e.clientY,to=from,raf=0,
 tops=rows.map(function(r){var b=r.getBoundingClientRect();return {t:b.top-st+s0,h:b.height}});
 row.classList.add("dragging");try{hd.setPointerCapture(e.pointerId)}catch(_){}
 function place(){raf=0;row.style.transform="translateY("+(last-y0+(sc.scrollTop-s0))+"px)";var cy=last-st+sc.scrollTop,t=from;
  if(cy<tops[0].t)t=0;else if(cy>=tops[tops.length-1].t)t=tops.length-1;else for(var k=0;k<tops.length;k++)if(cy>=tops[k].t&&cy<tops[k].t+tops[k].h){t=k;break}
  if(t!==to){rows[to].classList.remove("dropt");to=t;if(to!==from)rows[to].classList.add("dropt")}}
 function mv(ev){last=ev.clientY;var r=sc.getBoundingClientRect();if(last<r.top+70)sc.scrollTop-=16;else if(last>r.bottom-70)sc.scrollTop+=16;if(!raf)raf=requestAnimationFrame(place)}
 function up(){hd.removeEventListener("pointermove",mv);hd.removeEventListener("pointerup",up);hd.removeEventListener("pointercancel",up);cancelAnimationFrame(raf);row.classList.remove("dragging");row.style.transform="";rows.forEach(function(r){r.classList.remove("dropt")});if(to!==from)edMove(col,from,to)}
 hd.addEventListener("pointermove",mv);hd.addEventListener("pointerup",up);hd.addEventListener("pointercancel",up);place()})})}
'''
rep('function setPath(p,v){',HELPERS+'function setPath(p,v){')
rep('if(edTab==="Links"){','if(edTab==="Fear & Greed"){h=fgTab()}\nif(edTab==="Heat map"){h=\'<p class="hint">The bubble heat map in the home page. Edit the “data as of” text so visitors know how fresh it is. For crypto and Wall Street, edit the table here or paste a new one from a spreadsheet, then press “Apply table”. Percent is a number (use a minus for drops). Metals and indices are edited line by line.</p>\'+hmBlock("bubbles")+hmBlock("stocks")+hmBlock("metals")}\nif(edTab==="Links"){')
rep('var b=$("edb");b.innerHTML=h;','var b=$("edb");b.innerHTML=h;wireDrag(b);')
rep('o[last]=(last==="pct")?v:v;setDirty(true);renderAll()}','o[last]=v;if(/^(bubbles|stocks|metals|fearGreed)\\.(asof|period)$/.test(p))["es","fr","it","pt","zh","ko"].forEach(function(l){o[last+"_"+l]=v});if(/\\.coins\\.\\d+\\.(p|d1|h1|w1|mc|w)$/.test(p)){var nv=num(v);o[last]=isNaN(nv)?null:nv}if(/^fearGreed\\.(value|yesterday|week|month|high\\.value|low\\.value)$/.test(p)){var n2=num(v);o[last]=isNaN(n2)?null:Math.max(0,Math.min(100,n2))}setDirty(true);renderAll()}')
rep('function edAct(a,col,i,top){var L=','function edAct(a,col,i,top){if(a==="hmapply"){hmApply(col);return}var L=')

# ---------------- 7. small polish ----------------
rep('"natural gas":"cm_gas"}','"natural gas":"cm_gas","doge":"co_doge","dogecoin":"co_doge","trx":"co_trx","tron":"co_trx","ada":"co_ada","cardano":"co_ada","avax":"co_avax","avalanche":"co_avax"}')
rep('/* ---- owner tools: floating bar (keeps the header clean) ---- */','/* ---- a single featured video gets a proper size ---- */\n.fv2:has(> .fvc:only-child){grid-template-columns:minmax(0,600px)}\n/* ---- owner tools: floating bar (keeps the header clean) ---- */')

open(D+'build/host_index.html','w',encoding='utf8').write(s)
print('patched OK',len(s))
