# Fear & Greed gets compact (gauge + values in one small card) and shares its row with a CME FedWatch card
# (probabilities for the next FOMC meeting). Both are driven by content.json (fearGreed, fedWatch) and editable in the
# editor's "Fear & Greed" tab. Runs after patch_polish.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:100]); s=s.replace(old,new)

CSS='''
/* ---- compact fear & greed + CME FedWatch ---- */
.fgrow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;align-items:stretch}
.fgrow.one{grid-template-columns:minmax(0,640px)}
@media(max-width:899px){.fgrow,.fgrow.one{grid-template-columns:minmax(0,1fr)}}
.fgc.cmp{padding:12px 14px;display:flex;flex-direction:column;gap:8px}
.fgc.cmp h3{margin:0;font-size:.9rem}
.fgcm{display:grid;grid-template-columns:128px minmax(0,1fr);gap:6px 14px;align-items:center}
@media(max-width:440px){.fgcm{grid-template-columns:minmax(0,1fr)}}
.fgcm .fgg svg{max-width:128px;margin:0 auto}
.fgcm .fgg .lab{font-size:17px}
.fgcm .fgr{padding:4px 0;gap:8px}
.fgcm .fgr>span{font-size:.76rem}
.fgcm .fgr>span small{font-size:.68rem}
.fgcm .fgp{padding:3px 10px;font-size:.68rem}
.fgc.cmp .fgs{margin-top:auto;padding-top:2px}
.fwh{display:flex;justify-content:space-between;align-items:baseline;gap:4px 10px;flex-wrap:wrap}
.fwh .m{font-weight:800;font-size:.92rem}
.fwh .t{color:var(--muted);font-size:.76rem}
.fwr{display:grid;gap:3px;padding:2px 0}
.fwl{display:flex;justify-content:space-between;align-items:baseline;gap:8px;font-size:.82rem}
.fwl em{font-style:normal;color:var(--muted);font-size:.74rem;margin-left:4px}
.fwl b{font:800 1.05rem "Poppins","Poppins Fallback",system-ui,sans-serif;font-variant-numeric:tabular-nums}
.fwbar{height:10px;border-radius:99px;background:color-mix(in srgb,var(--line) 75%,transparent);overflow:hidden}
.fwbar i{display:block;height:100%;border-radius:99px;background:var(--accent)}
.fwr.lo .fwbar i{background:var(--muted)}
.fwr.lo .fwl b{color:var(--muted)}
.fwp{color:var(--muted);font-size:.7rem;font-variant-numeric:tabular-nums}
.fwn{color:var(--muted);font-size:.7rem;line-height:1.4}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== compact Fear & Greed + CME FedWatch ===== */
var FWT={
en:{sec:"Market mood and Fed rate odds",t:"CME FedWatch · Fed rate odds",meet:"Fed meeting",tgt:"Target range now",hold:"No change",up25:"Hike 25 bp",up50:"Hike 50 bp",dn25:"Cut 25 bp",dn50:"Cut 50 bp",src:"Source"},
es:{sec:"Ánimo del mercado y tipos de la Fed",t:"CME FedWatch · Probabilidad de tipos de la Fed",meet:"Reunión de la Fed",tgt:"Rango objetivo actual",hold:"Sin cambios",up25:"Subida de 25 pb",up50:"Subida de 50 pb",dn25:"Bajada de 25 pb",dn50:"Bajada de 50 pb",src:"Fuente"},
fr:{sec:"Humeur du marché et taux de la Fed",t:"CME FedWatch · Probabilités de taux de la Fed",meet:"Réunion de la Fed",tgt:"Fourchette cible actuelle",hold:"Statu quo",up25:"Hausse de 25 pb",up50:"Hausse de 50 pb",dn25:"Baisse de 25 pb",dn50:"Baisse de 50 pb",src:"Source"},
it:{sec:"Umore del mercato e tassi Fed",t:"CME FedWatch · Probabilità sui tassi Fed",meet:"Riunione della Fed",tgt:"Intervallo obiettivo attuale",hold:"Nessun cambiamento",up25:"Rialzo di 25 pb",up50:"Rialzo di 50 pb",dn25:"Taglio di 25 pb",dn50:"Taglio di 50 pb",src:"Fonte"},
pt:{sec:"Humor do mercado e juros da Fed",t:"CME FedWatch · Probabilidades dos juros da Fed",meet:"Reunião da Fed",tgt:"Faixa-alvo atual",hold:"Sem mudança",up25:"Alta de 25 pb",up50:"Alta de 50 pb",dn25:"Corte de 25 pb",dn50:"Corte de 50 pb",src:"Fonte"},
zh:{sec:"市场情绪与美联储利率概率",t:"CME FedWatch · 美联储利率概率",meet:"美联储会议",tgt:"当前目标区间",hold:"维持不变",up25:"加息25个基点",up50:"加息50个基点",dn25:"降息25个基点",dn50:"降息50个基点",src:"来源"},
ko:{sec:"시장 심리와 연준 금리 확률",t:"CME FedWatch · 연준 금리 확률",meet:"연준 회의",tgt:"현재 목표 범위",hold:"동결",up25:"25bp 인상",up50:"50bp 인상",dn25:"25bp 인하",dn50:"50bp 인하",src:"출처"}};
var FWK=["dn50","dn25","hold","up25","up50"];
function fwt(k){var d=FWT[typeof LANG!=="undefined"?LANG:"en"]||FWT.en;return d[k]||FWT.en[k]}
function fwLoc(){return LANG==="en"?"en-US":LOC()}
function fwNb(){return LANG==="es"||LANG==="fr"}
function fwPct(n){return (Math.round(+n*10)/10).toLocaleString(fwLoc(),{minimumFractionDigits:1,maximumFractionDigits:1})+(fwNb()?" %":"%")}
function fwRange(r){var t=String(r||"").trim();if(!t)return "";if(LANG!=="en"&&LANG!=="zh"&&LANG!=="ko")t=t.replace(/\./g,",");return t+(fwNb()?" %":"%")}
function fwHas(v){return v!=null&&v!==""&&!isNaN(+v)}
window.WB_fg=function(){var f=S.fearGreed,w=S.fedWatch,fo=!!(f&&fwHas(f.value)),wk=FWK.filter(function(k){return w&&w.p&&w.p[k]&&fwHas(w.p[k].now)}),wo=wk.length>0,cards="";
 if(!fo&&!wo)return "";
 if(fo){var v=Math.max(0,Math.min(100,+f.value)),k=fgKey(v),cols=["#ea3943","#ea8c00","#f3d42f","#93d900","#16c784"],seg="",i;
  for(i=0;i<5;i++)seg+='<path d="'+fgArc(100,92,70,-120+48*i+8,-120+48*(i+1)-8)+'" stroke="'+cols[i]+'"/>';
  var ang=(-120+240*v/100)*Math.PI/180,mx=100+70*Math.sin(ang),my=92-70*Math.cos(ang),hi=f.high||{},lo=f.low||{},as=LG(f,"asof");
  var svg='<svg viewBox="0 0 200 132" role="img" aria-label="'+esc(fgt("t1"))+': '+v+', '+esc(fgt(k))+'"><g fill="none" stroke-width="13" stroke-linecap="round">'+seg+'</g><circle cx="'+mx.toFixed(2)+'" cy="'+my.toFixed(2)+'" r="7.5" fill="#fff" stroke="var(--card)" stroke-width="3.5"/><text class="num" x="100" y="99" text-anchor="middle">'+(Math.round(v*10)/10)+'</text><text class="lab" x="100" y="123" text-anchor="middle">'+esc(fgt(k))+'</text></svg>';
  var rows="";[[fgt("yd"),f.yesterday],[fgt("wk"),f.week],[fgt("mo"),f.month],[fgt("hi"),hi.value,fgDate(hi.date)],[fgt("lo"),lo.value,fgDate(lo.date)]].forEach(function(r){if(!fwHas(r[1]))return;rows+='<div class="fgr"><span>'+esc(r[0])+(r[2]?'<small>'+esc(r[2])+'</small>':'')+'</span>'+fgPill(r[1])+'</div>'});
  cards+='<div class="fgc cmp"><h3>'+esc(fgt("t1"))+'</h3><div class="fgcm"><div class="fgg">'+svg+'</div><div>'+rows+'</div></div>'+(f.src?'<div class="fgs">'+esc(fgt("src"))+': '+esc(f.src)+(as?' · '+esc(as):'')+'</div>':'')+'</div>'}
 if(wo){var top=Math.max.apply(null,wk.map(function(k){return +w.p[k].now})),pl=LG(w,"prevLabel"),as2=LG(w,"asof"),note=LG(w,"note"),
   rh=wk.map(function(k){var q=w.p[k],n=+q.now;return '<div class="fwr'+(n<top?' lo':'')+'"><div class="fwl"><span>'+esc(fwt(k))+(q.r?'<em>'+esc(fwRange(q.r))+'</em>':'')+'</span><b>'+esc(fwPct(n))+'</b></div><div class="fwbar" role="img" aria-label="'+esc(fwt(k))+' '+esc(fwPct(n))+'"><i style="width:'+(n<=0?0:Math.max(.8,Math.min(100,n)))+'%"></i></div>'+(fwHas(q.prev)?'<div class="fwp">'+esc(pl||"")+(pl?': ':'')+esc(fwPct(q.prev))+'</div>':'')+'</div>'}).join(""),
   md=w.meeting?fgDate(w.meeting):"";
  cards+='<div class="fgc cmp"><h3>'+esc(fwt("t"))+'</h3><div class="fwh"><span class="m">'+esc(fwt("meet"))+(md?' · '+esc(md):'')+'</span>'+(w.target?'<span class="t">'+esc(fwt("tgt"))+': '+esc(fwRange(w.target))+'</span>':'')+'</div>'+rh+(note?'<div class="fwn">'+esc(note)+'</div>':'')+((w.src||as2)?'<div class="fgs">'+esc(fwt("src"))+': '+esc(w.src||"")+(as2?' · '+esc(as2):'')+'</div>':'')+'</div>'}
 return '<h2 class="dh">'+esc(fo&&wo?fwt("sec"):fo?fgt("sec"):fwt("t"))+'</h2><div class="fgw"><div class="fgrow'+(fo&&wo?'':' one')+'">'+cards+'</div></div>'};
/* editor fields (tab "Fear & Greed") */
function fwEd(){var f=S.fedWatch=S.fedWatch||{};f.p=f.p||{};FWK.forEach(function(k){f.p[k]=f.p[k]||{}});var nv=function(x){return x==null?"":x};
 var h='<h3 style="margin:22px 0 6px">CME FedWatch · Fed rate odds</h3><p class="hint">Probabilities for the next Fed meeting, shown next to Fear &amp; Greed. Type only what CME FedWatch (or a report quoting it) shows, and write the source and the date. A row with no “Now” value stays hidden.</p>'
 +'<div class="row"><div class="g2"><div>'+inp("fedWatch.meeting","Meeting date (YYYY-MM-DD)",nv(f.meeting))+'</div><div>'+inp("fedWatch.target","Target range now, in % (e.g. 3.75–4.00)",nv(f.target))+'</div></div><div class="g2"><div>'+inp("fedWatch.asof","Data as of",nv(f.asof))+'</div><div>'+inp("fedWatch.prevLabel","Date of the earlier reading (e.g. Nov 25)",nv(f.prevLabel))+'</div></div>'+inp("fedWatch.src","Source",nv(f.src))+'</div>';
 FWK.forEach(function(k){var q=f.p[k];h+='<div class="row"><b>'+esc(FWT.en[k])+'</b><div class="g2"><div>'+inp("fedWatch.p."+k+".r","Rate range after it, in %",nv(q.r))+'</div><div>'+inp("fedWatch.p."+k+".now","Now (%)",nv(q.now),"num")+'</div></div><div class="g2"><div>'+inp("fedWatch.p."+k+".prev","Earlier reading (%)",nv(q.prev),"num")+'</div></div></div>'});
 return h+'<div class="row">'+inp("fedWatch.note","Note under the bars",nv(f.note),"area")+'</div>'}
var _fgTab0=fgTab;fgTab=function(){return _fgTab0.apply(this,arguments)+fwEd()};
var _setPath0=setPath;setPath=function(p,v){
 if(/^fedWatch\.p\.[a-z0-9]+\.(now|prev)$/.test(p)){var n=num(v);v=(String(v==null?"":v).trim()===""||isNaN(n))?null:Math.max(0,Math.min(100,n))}
 var m=/^fedWatch\.(asof|prevLabel|note)$/.exec(p);if(m&&S.fedWatch)["es","fr","it","pt","zh","ko"].forEach(function(l){S.fedWatch[m[1]+"_"+l]=v});
 return _setPath0.call(this,p,v)};
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('fed patch OK',len(s))
