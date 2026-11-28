import json
SRC='/root/.claude/projects/-home-user-wallblock-news/5945616f-4bc2-5d5c-bfa0-56aee626f2cf/tool-results/artifact-02f04223-1795815757-f19f.html'
s=open(SRC,encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:90])
    s=s.replace(old,new)

# ---------- 1. DEF = new content (no flash of old content) ----------
content=json.load(open('build/content.json',encoding='utf8'))
lines=s.split('\n')
idx=[i for i,l in enumerate(lines) if l.startswith('var DEF=')]
assert len(idx)==1
j=json.dumps(content,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
lines[idx[0]]='var DEF='+j+';'
s='\n'.join(lines)

# ---------- 2. chart series: real closes (Yahoo Finance), 18-27 Nov ----------
a=s.index('var SERIES={'); b=s.index('\nvar CL=')
SER='''var SERIES={
"S&P 500":{pre:"",pts:[["18 Nov",7323.63],["19 Nov",7175.83],["20 Nov",6910.39],["23 Nov",7237.17],["24 Nov",7201.09],["25 Nov",7182.78],["27 Nov",7297.49]],src:"Yahoo Finance (daily closes, Nov 27 early close)"},
"Nasdaq":{pre:"",pts:[["18 Nov",24429.88],["19 Nov",23879.20],["20 Nov",22617.73],["23 Nov",24089.56],["24 Nov",23733.54],["25 Nov",23585.80],["27 Nov",24129.50]],src:"Yahoo Finance (Nasdaq Composite, daily closes)"},
"Dow Jones":{pre:"",pts:[["18 Nov",50198.17],["19 Nov",49097.06],["20 Nov",48147.33],["23 Nov",49595.31],["24 Nov",50018.70],["25 Nov",50182.95],["27 Nov",50774.94]],src:"Yahoo Finance (daily closes)"},
"Gold":{pts:[["18 Nov",3741.9],["19 Nov",3685.5],["20 Nov",3515.4],["23 Nov",3651.4],["24 Nov",3561.9],["25 Nov",3535.8],["27 Nov",3639.6]],src:"Yahoo Finance (COMEX gold futures, daily closes; the price bar shows spot)"},
"WTI Oil":{pts:[["18 Nov",83.26],["19 Nov",83.21],["20 Nov",83.98],["23 Nov",80.17],["24 Nov",82.05],["25 Nov",83.68],["27 Nov",83.08]],src:"Yahoo Finance (NYMEX crude futures, daily settles)"},
"Bitcoin":{pts:[["22 Nov",61161.91],["23 Nov",61210.98],["24 Nov",59747.77],["25 Nov",60378.20],["26 Nov",60494.71],["27 Nov",59866.37],["28 Nov",59253.58]],src:"Yahoo Finance (BTC-USD, UTC daily closes; last point Sat Nov 28, 7:16 am ET)"}};'''
s=s[:a]+SER+s[b:]

# ---------- 3. Nasdaq 100 -> Nasdaq in the metals/indices sub-title (it is the Composite) ----------
n0=s.count('Nasdaq 100')
for old,new in [('S&amp;P 500, Nasdaq 100 and Dow','S&amp;P 500, Nasdaq and Dow'),('S&P 500, Nasdaq 100 and Dow','S&P 500, Nasdaq and Dow'),
                ('el Nasdaq 100 y el Dow','el Nasdaq y el Dow'),('du Nasdaq 100 et du Dow','du Nasdaq et du Dow'),('Nasdaq 100 e Dow','Nasdaq e Dow'),
                ('纳指 100 和道指','纳指和道指'),('나스닥 100, 다우를','나스닥, 다우를')]:
    s=s.replace(old,new)
print('Nasdaq 100 mentions before/after subtitle fix:',n0,s.count('Nasdaq 100'))

# ---------- 4. CSS ----------
rep('.tmc div{display:flex;flex-direction:column}}\n</style>','''.tmc div{display:flex;flex-direction:column}}
.lyhide{display:none!important}
.lead.single{grid-template-columns:minmax(0,1fr)!important}
.feed.fx{display:flex;flex-direction:column}.feed.fx>*{min-width:0}
@media (min-width:1024px){.wrap.nosides{grid-template-columns:minmax(0,1fr)}.wrap.nosides .feed{grid-column:1}}
.dh{touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}
.row.dragging{position:relative;z-index:6;box-shadow:0 14px 30px -10px rgba(0,0,0,.6);border-color:var(--accent);opacity:.95}
.row.dropt{outline:2px dashed var(--accent);outline-offset:3px}
.hmta{min-height:200px;max-height:340px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.78rem;white-space:pre;overflow:auto}
.row label.lyl{display:flex;align-items:center;gap:10px;text-transform:none;letter-spacing:0;font-size:.92rem;font-weight:500;color:var(--text);margin:4px 0;padding:6px 0}
.row .lyl input{width:auto}
</style>''')

# ---------- 5. editor: tabs, drag handle, helpers ----------
rep('var ETABS=["Headline","Prices","News","Videos","Calendar","Links","Plans","Site info","Footer"];',
    'var ETABS=["Headline","Prices","News","Videos","Calendar","Heat map","Layout","Links","Plans","Site info","Footer"];')
rep('''return '<div class="acts"><button class="tab" data-a="up"''','''return '<div class="acts"><button class="tab dh" data-dh="'+col+'" data-i="'+i+'" aria-label="Drag to reorder" title="Drag to reorder">⠿ Drag</button><button class="tab" data-a="up"''')
rep('''<p class="hint">Upload a video (MP4 or WebM, up to 20 MB) and it appears in the Videos tab. “Use as top video” puts it at the top of the site.</p>'+(CAP.assets''',
    '''<p class="hint">Upload a video (MP4 or WebM, up to 20 MB) and it appears in the Videos tab. “Use as top video” puts it at the top of the site.</p>'+topVid()+(CAP.assets''')

HELPERS=r'''
/* ---- editor helpers: heat map data, layout, drag to reorder ---- */
function num(v){v=String(v==null?"":v).trim().replace(/\u2212/g,"-").replace(/[%$€\s]/g,"");if(/^-?\d{1,3}(\.\d{3})+,\d+$/.test(v))v=v.replace(/\./g,"").replace(",",".");else if(/^-?\d+,\d{1,2}$/.test(v))v=v.replace(",",".");else v=v.replace(/,/g,"");return v===""?NaN:parseFloat(v)}
function topVid(){return '<div class="row"><label>Top video link (the video at the very top of the site)</label><input aria-label="Top video link" data-k="heroVideo" value="'+esc(S.heroVideo||"")+'"><p class="hint" style="margin:6px 0 0">Paste a link, or press “Use as top video” on any video below. Empty means no top video.</p></div>'}
var HM={bubbles:{t:"₿ Crypto bubbles",cols:"symbol, name, price, 24h %, market cap, 1h %, 7d %, stablecoin (1 or 0)"},stocks:{t:"🏛️ Wall Street bubbles (S&P 500, top 100)",cols:"symbol, name, price, 1-day %, S&P 500 weight %"},metals:{t:"🥇 Metals & indices bubbles",cols:""}};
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
 S[key].coins=out;setDirty(true);edRender();toast("Applied "+out.length+" rows"+(bad?" ("+bad+" skipped)":"")+". Check the map, then Save & publish.",5500)}
var LY_BLOCKS=[["head","Top story banner"],["video","Top video"],["team","Meet the team (Wallie, Bullish, Bearish)"],["markets","Markets panel (clocks, prices, heat map button)"]];
function lyGet(){S.layout=S.layout||{};S.layout.hide=S.layout.hide||[];return S.layout}
function layoutTab(){var LY=lyGet(),h='<p class="hint">Show or hide blocks of the home page and change their order. You see the change right away behind this window; press Save &amp; publish to keep it. To reorder stories, videos, prices or events use the ⠿ Drag button or ↑ ↓ in each tab.</p><div class="row">';
 LY_BLOCKS.forEach(function(b){h+='<label class="lyl"><input type="checkbox" data-ly="'+b[0]+'"'+(LY.hide.indexOf(b[0])<0?' checked':'')+'> '+b[1]+'</label>'});
 h+='</div><div class="row"><label>Top of the page</label><select aria-label="Top of the page" data-lysel="top"><option>Story banner first, then video</option><option'+(LY.videoFirst?' selected':'')+'>Video first, then story banner</option></select><label>Meet the team block</label><select aria-label="Meet the team block" data-lysel="team"><option>Above the news</option><option'+(LY.teamBottom?' selected':'')+'>Below the news</option></select></div>';return h}
function wireLayout(b){b.querySelectorAll("[data-ly]").forEach(function(e){e.onchange=function(){var LY=lyGet(),k=e.dataset.ly,i=LY.hide.indexOf(k);if(e.checked&&i>=0)LY.hide.splice(i,1);if(!e.checked&&i<0)LY.hide.push(k);setDirty(true);renderAll()}});
 var t=b.querySelector("[data-lysel=top]"),m=b.querySelector("[data-lysel=team]");
 if(t)t.onchange=function(){lyGet().videoFirst=t.selectedIndex===1;setDirty(true);renderAll()};
 if(m)m.onchange=function(){lyGet().teamBottom=m.selectedIndex===1;setDirty(true);renderAll()}}
function applyLayout(){var LY=S.layout||{},hide=LY.hide||[],has=function(k){return hide.indexOf(k)>=0},set=function(id,off){var e=$(id);if(e)e.classList.toggle("lyhide",off)};
 set("head",has("head"));set("herov",has("video"));set("team",has("team"));set("side",has("markets"));
 var lead=document.querySelector(".lead"),wrap=document.querySelector(".wrap"),feed=$("feed");
 if($("head"))$("head").style.order=LY.videoFirst?"2":"";if($("herov"))$("herov").style.order=LY.videoFirst?"1":"";if($("team"))$("team").style.order=LY.teamBottom?"9":"";
 if(feed)feed.classList.toggle("fx",!!LY.teamBottom);
 if(lead){lead.classList.toggle("single",has("head")||has("video")||$("herov").hidden);lead.classList.toggle("lyhide",has("head")&&has("video"))}
 if(wrap)wrap.classList.toggle("nosides",has("markets"))}
function edMove(col,from,to){var L=col==="socials"?((S.site=S.site||{}).socials=(S.site.socials||[])):S[col];if(!L||from===to)return;var x=L.splice(from,1)[0];L.splice(to,0,x);S.index.forEach(function(i){i.pct=pct(i.pct)});setDirty(true);edRender();renderAll()}
function wireDrag(root){root.querySelectorAll(".dh").forEach(function(hd){hd.addEventListener("pointerdown",function(e){if(e.pointerType==="mouse"&&e.button!==0)return;e.preventDefault();
 var col=hd.dataset.dh,row=hd.closest(".row"),par=row.parentNode,sc=root.parentNode,
 rows=[].slice.call(par.children).filter(function(r){return r.classList&&r.classList.contains("row")&&r.querySelector('.dh[data-dh="'+col+'"]')}),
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
rep('if(edTab==="Links"){','if(edTab==="Heat map"){h=\'<p class="hint">The bubble map (the 🔥 Heat map button under the price bar). Edit the “data as of” text so visitors know how fresh it is. For crypto and stocks, edit the table here or paste a new one from a spreadsheet, then press “Apply table”. Percent is a number (use a minus for drops). Metals and indices are edited line by line.</p>\'+hmBlock("bubbles")+hmBlock("stocks")+hmBlock("metals")}\nif(edTab==="Layout"){h=layoutTab()}\nif(edTab==="Links"){')
rep('var b=$("edb");b.innerHTML=h;','var b=$("edb");b.innerHTML=h;wireDrag(b);wireLayout(b);')
rep('o[last]=(last==="pct")?v:v;setDirty(true);renderAll()}','o[last]=v;if(/^(bubbles|stocks|metals)\\.(asof|period)$/.test(p))["es","fr","it","pt","zh","ko"].forEach(function(l){o[last+"_"+l]=v});if(/\\.coins\\.\\d+\\.(p|d1|h1|w1|mc|w)$/.test(p)){var nv=num(v);o[last]=isNaN(nv)?null:nv}setDirty(true);renderAll()}')
rep('function edAct(a,col,i,top){var L=','function edAct(a,col,i,top){if(a==="hmapply"){hmApply(col);return}var L=')
rep('  tick();tabs();list();tape();navOn();\n}','  tick();tabs();list();tape();navOn();applyLayout();\n}')

open('work/index.html','w',encoding='utf8').write(s)
print('patched OK, size',len(s))
