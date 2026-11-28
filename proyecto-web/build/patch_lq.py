import re
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old)
    assert c==n,(c,n,old[:90])
    s=s.replace(old,new)

# ---------------- CSS ----------------
CSS=r'''
/* ---- liquidity map ---- */
.lqw{grid-column:1/-1;min-width:0}
.lqc{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;box-shadow:0 18px 40px -26px rgba(0,0,0,.7)}
.lqh{padding:14px 16px 12px;border-bottom:1px solid var(--line);display:flex;flex-direction:column;gap:10px}
.lqrow{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}
.lqrow .sp{flex:1 1 auto}
.lqseg{border-radius:14px;max-width:100%;flex-wrap:wrap}
.lqseg button{padding:6px 12px;display:inline-flex;align-items:center;gap:6px}
.lqseg button img{width:20px;height:20px;border-radius:50%;flex:0 0 auto}
.lqsub{margin:0;font-size:.8rem;color:var(--muted);line-height:1.5}
.lqst{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;padding:14px 16px 10px}
.lqt{background:color-mix(in srgb,var(--bg) 55%,var(--card));border:1px solid var(--line);border-radius:12px;padding:10px 12px;min-width:0}
.lqt small{display:block;color:var(--muted);font:700 .64rem system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px}
.lqt b{display:block;font:800 1.12rem/1.15 "Poppins","Poppins Fallback",system-ui,sans-serif;font-variant-numeric:tabular-nums}
.lqt b.up{color:var(--up)}.lqt b.down{color:var(--down)}
.lqt span{display:block;color:var(--muted);font-size:.72rem;margin-top:3px;font-variant-numeric:tabular-nums}
.lqbal{padding:2px 16px 12px}
.lqbal .lb{display:flex;justify-content:space-between;gap:10px;font-size:.74rem;color:var(--muted);margin-bottom:6px;font-variant-numeric:tabular-nums}
.lqbal .lb b.up{color:var(--up)}.lqbal .lb b.down{color:var(--down)}
.lqbal .bar{height:10px;border-radius:99px;display:flex;overflow:hidden;background:var(--line)}
.lqbal .bar i{display:block;height:100%}
.lqchart{position:relative;padding:2px 10px 0}
.lqchart svg{display:block;width:100%;height:auto;overflow:visible}
.lqs text{fill:var(--muted);font:600 11px system-ui,-apple-system,"Segoe UI",sans-serif;font-variant-numeric:tabular-nums}
.lqs .fu{fill:var(--up)}.lqs .fd{fill:var(--down)}
.lqs .kl{font-weight:800;font-size:11.5px}
.lqs .tg{fill:#1b1500;font-weight:800}
.lqs .lqhit{cursor:crosshair}
.lqtip{position:absolute;z-index:3;pointer-events:none;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:7px 10px;font-size:.78rem;line-height:1.4;box-shadow:0 10px 26px rgba(0,0,0,.4);white-space:nowrap;font-variant-numeric:tabular-nums}
.lqtip b{display:block}
.lqlg{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;padding:6px 16px 12px;font-size:.72rem;color:var(--muted)}
.lqlg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.lqlg .hm{display:inline-block;width:86px;height:8px;border-radius:99px;vertical-align:middle;margin:0 6px;background:linear-gradient(90deg,rgb(42,20,88),rgb(75,42,153),rgb(31,143,180),rgb(47,208,138),rgb(246,230,74))}
.lqnone{padding:28px;text-align:center;color:var(--muted)}
.lqlad{padding:4px 10px 12px}
.lqr{display:grid;grid-template-columns:88px 62px minmax(0,1fr) 78px;align-items:center;gap:10px;padding:4px 8px;border-radius:9px;font-variant-numeric:tabular-nums}
.lqr .pr{font-weight:700;font-size:.9rem;color:var(--text);font-family:inherit}
.lqr .ds{color:var(--muted);font-size:.78rem}
.lqr .bx{height:22px;display:flex;align-items:center;min-width:0}
.lqr .bx i{display:block;height:100%;border-radius:7px;min-width:4px;flex:0 0 auto}
.lqr .bx em{font-style:normal;font-size:.8rem;font-weight:700;margin-left:8px;white-space:nowrap}
.lqr .cm{color:var(--muted);font-size:.76rem;text-align:right}
.lqr.s .bx i{background:var(--up)}.lqr.l .bx i{background:var(--down)}
.lqr.s .bx em{color:var(--up)}.lqr.l .bx em{color:var(--down)}
.lqr.hd{font:700 .64rem system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding-bottom:6px}
.lqr.hd .cm{font:inherit}
.lqr.cur{background:color-mix(in srgb,var(--accent) 13%,transparent);border:1px solid color-mix(in srgb,var(--accent) 55%,transparent);margin:6px 0;padding:7px 8px}
.lqr.cur .pr{color:var(--accent)}
.lqr.cur .bx em{margin-left:0;color:var(--text);font-weight:700}
.lqft{display:flex;justify-content:space-between;gap:6px 14px;flex-wrap:wrap;padding:10px 16px;border-top:1px solid var(--line);font-size:.72rem;color:var(--muted);line-height:1.45}
@media(max-width:700px){.lqst{grid-template-columns:repeat(2,minmax(0,1fr))}.lqr{grid-template-columns:72px 48px minmax(0,1fr) 62px;gap:6px;padding:4px 4px}.lqr .ds{font-size:.7rem}.lqr .pr{font-size:.84rem}.lqr .bx em{font-size:.72rem;margin-left:5px}.lqr .cm{font-size:.7rem}.lqchart{padding:2px 4px 0}}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

# ---------------- dash hooks ----------------
rep('''h+='<h2 class="dh">'+T("heat")+'</h2><div class="bmount" id="bmount"></div>';''',
    '''h+='<h2 class="dh">'+T("heat")+'</h2><div class="bmount" id="bmount"></div>';
 h+=(window.WB_lq?window.WB_lq():"");''')
rep('if(window.WB_mount)window.WB_mount($("bmount"));','if(window.WB_mount)window.WB_mount($("bmount"));\n if(window.WB_lqBind)window.WB_lqBind(d);')

# ---------------- editor hooks ----------------
rep('"Fear & Greed","Heat map","Links"','"Fear & Greed","Heat map","Liquidity","Links"')
rep('if(edTab==="Links"){','if(edTab==="Liquidity"){h=lqTab()}\nif(edTab==="Links"){')
rep('if(a==="hmapply"){hmApply(col);return}','if(a==="hmapply"){hmApply(col);return}if(a.indexOf("lq")===0){lqAct(a,i);return}')
rep('if(/^(bubbles|stocks|metals|fearGreed)\\.(asof|period)$/.test(p))','if(/^((bubbles|stocks|metals|fearGreed)\\.(asof|period)|liquidity\\.markets\\.\\d+\\.asof)$/.test(p))')
rep('var n2=num(v);o[last]=isNaN(n2)?null:Math.max(0,Math.min(100,n2))}','var n2=num(v);o[last]=isNaN(n2)?null:Math.max(0,Math.min(100,n2))}if(/^liquidity\\.markets\\.\\d+\\.(price|totals\\.short|totals\\.long)$/.test(p)){var n3=num(v);o[last]=isNaN(n3)?null:n3}')
# confirm() is blocked in the published viewer: use a two-step button press instead
rep('if(!confirm("Delete this item?"))return;','if(!armDel(col+":"+i,"Press Delete again to confirm."))return;')
rep('if(!confirm("Discard all unsaved changes?"))return;','if(!armDel("revert","Press Discard again to confirm."))return;')

# ---------------- script ----------------
JS=r'''
/* ===== Liquidity map: heat strip + liquidation profile (inspired by CoinGlass) ===== */
var LQT={
en:{sec:"Liquidity map",sub:"Estimated liquidation levels around the current price. Above the price: shorts that would be forced to buy if it rises (green). Below: longs that would be forced to sell if it falls (red). Brighter heat and longer bars mean bigger clusters.",sa:"Shorts above",lb:"Longs below",la:"Largest above",ll:"Largest below",pr:"Price",fr:"From price",sz:"Size",cu:"Cumulative",cur:"Current price",within:"within",tot:"source total",lst:"listed levels",sh:"Shorts",lo:"Longs",disc:"Estimates modelled from open interest. Providers' models differ, so compare shapes rather than exact sizes. Not financial advice.",src:"Source",asof:"Data as of",map:"Map",tb:"Table",kl:"Key levels",sm:"Smaller",bg:"Larger",nolv:"No levels yet."},
es:{sec:"Mapa de liquidez",sub:"Niveles de liquidación estimados alrededor del precio actual. Por encima: cortos que se verían obligados a comprar si sube (verde). Por debajo: largos que se verían obligados a vender si baja (rojo). Más calor y barras más largas indican concentraciones mayores.",sa:"Cortos por encima",lb:"Largos por debajo",la:"Mayor nivel arriba",ll:"Mayor nivel abajo",pr:"Precio",fr:"Desde el precio",sz:"Tamaño",cu:"Acumulado",cur:"Precio actual",within:"dentro de",tot:"total de la fuente",lst:"niveles listados",sh:"Cortos",lo:"Largos",disc:"Estimaciones modeladas a partir del interés abierto. Los modelos de cada proveedor difieren: compara formas, no tamaños exactos. No es asesoramiento financiero.",src:"Fuente",asof:"Datos a",map:"Mapa",tb:"Tabla",kl:"Niveles clave",sm:"Menor",bg:"Mayor",nolv:"Aún no hay niveles."},
fr:{sec:"Carte de liquidité",sub:"Niveaux de liquidation estimés autour du prix actuel. Au-dessus : positions vendeuses qui devraient racheter si le prix monte (vert). En dessous : positions acheteuses qui devraient vendre s’il baisse (rouge). Plus la chaleur et les barres sont fortes, plus le regroupement est important.",sa:"Vendeurs au-dessus",lb:"Acheteurs en dessous",la:"Plus gros niveau au-dessus",ll:"Plus gros niveau en dessous",pr:"Prix",fr:"Écart au prix",sz:"Taille",cu:"Cumulé",cur:"Prix actuel",within:"dans",tot:"total de la source",lst:"niveaux listés",sh:"Vendeurs",lo:"Acheteurs",disc:"Estimations modélisées à partir de l’intérêt ouvert. Les modèles des fournisseurs diffèrent : comparez les formes plutôt que les tailles exactes. Ceci n’est pas un conseil financier.",src:"Source",asof:"Données au",map:"Carte",tb:"Tableau",kl:"Niveaux clés",sm:"Plus petit",bg:"Plus grand",nolv:"Aucun niveau pour l’instant."},
it:{sec:"Mappa di liquidità",sub:"Livelli di liquidazione stimati intorno al prezzo attuale. Sopra: posizioni corte costrette a comprare se sale (verde). Sotto: posizioni lunghe costrette a vendere se scende (rosso). Più calore e barre più lunghe indicano cluster più grandi.",sa:"Corti sopra",lb:"Lunghi sotto",la:"Livello maggiore sopra",ll:"Livello maggiore sotto",pr:"Prezzo",fr:"Dal prezzo",sz:"Dimensione",cu:"Cumulato",cur:"Prezzo attuale",within:"entro",tot:"totale della fonte",lst:"livelli elencati",sh:"Corti",lo:"Lunghi",disc:"Stime modellate sull’open interest. I modelli dei fornitori differiscono: confronta le forme, non le dimensioni esatte. Non è consulenza finanziaria.",src:"Fonte",asof:"Dati al",map:"Mappa",tb:"Tabella",kl:"Livelli chiave",sm:"Più piccolo",bg:"Più grande",nolv:"Nessun livello al momento."},
pt:{sec:"Mapa de liquidez",sub:"Níveis de liquidação estimados em torno do preço atual. Acima: posições vendidas obrigadas a comprar se subir (verde). Abaixo: posições compradas obrigadas a vender se descer (vermelho). Mais calor e barras mais longas indicam aglomerados maiores.",sa:"Vendidos acima",lb:"Comprados abaixo",la:"Maior nível acima",ll:"Maior nível abaixo",pr:"Preço",fr:"Desde o preço",sz:"Tamanho",cu:"Acumulado",cur:"Preço atual",within:"dentro de",tot:"total da fonte",lst:"níveis listados",sh:"Vendidos",lo:"Comprados",disc:"Estimativas modeladas a partir do interesse em aberto. Os modelos dos fornecedores diferem: compare formas, não tamanhos exatos. Não é aconselhamento financeiro.",src:"Fonte",asof:"Dados a",map:"Mapa",tb:"Tabela",kl:"Níveis-chave",sm:"Menor",bg:"Maior",nolv:"Ainda sem níveis."},
zh:{sec:"流动性地图",sub:"围绕当前价格的预估爆仓价位。价格上方：若上涨将被迫买入平仓的空头（绿色）；价格下方：若下跌将被迫卖出平仓的多头（红色）。热度越亮、条越长，集中度越高。",sa:"上方空头",lb:"下方多头",la:"上方最大价位",ll:"下方最大价位",pr:"价格",fr:"距现价",sz:"规模",cu:"累计",cur:"当前价格",within:"范围",tot:"来源合计",lst:"已列价位",sh:"空头",lo:"多头",disc:"根据未平仓合约量建模的估算值。各数据商模型不同，请比较形态而非具体数值。不构成投资建议。",src:"来源",asof:"数据截至",map:"图表",tb:"表格",kl:"关键价位",sm:"较小",bg:"较大",nolv:"暂无价位。"},
ko:{sec:"유동성 지도",sub:"현재 가격 주변의 추정 청산 구간입니다. 가격 위: 상승 시 강제로 매수해야 하는 숏(초록). 가격 아래: 하락 시 강제로 매도해야 하는 롱(빨강). 열이 밝고 막대가 길수록 물량이 큽니다.",sa:"위쪽 숏",lb:"아래쪽 롱",la:"위쪽 최대 구간",ll:"아래쪽 최대 구간",pr:"가격",fr:"현재가 대비",sz:"규모",cu:"누적",cur:"현재 가격",within:"범위",tot:"출처 합계",lst:"표시된 구간",sh:"숏",lo:"롱",disc:"미결제약정을 바탕으로 한 추정치입니다. 제공처마다 모델이 달라 정확한 규모보다 형태를 비교하세요. 투자 조언이 아닙니다.",src:"출처",asof:"기준",map:"지도",tb:"표",kl:"핵심 구간",sm:"작음",bg:"큼",nolv:"아직 구간이 없습니다."}};
function lqt(k){var d=LQT[typeof LANG!=="undefined"?LANG:"en"]||LQT.en;return d[k]||LQT.en[k]}
var LQSEL=0,LQVIEW="map",LQK=true,LQC=true,LQRO=null,LQRAF=0,LQI={BTC:"co_btc",ETH:"co_eth",SOL:"co_sol",XRP:"co_xrp",BNB:"co_bnb",HYPE:"co_hype",DOGE:"co_doge",TRX:"co_trx",ADA:"co_ada",AVAX:"co_avax"};
function lqLoc(){return LANG==="en"?"en-US":LOC()}
function lqP(p){p=+p;return p.toLocaleString(lqLoc(),p<10?{minimumFractionDigits:2,maximumFractionDigits:4}:p<1000?{minimumFractionDigits:1,maximumFractionDigits:2}:{maximumFractionDigits:0})}
function lqM(v){v=+v;var l=lqLoc(),eu=LANG==="es"||LANG==="fr"||LANG==="it"||LANG==="pt";
 if(eu){if(v<1)return Math.round(v*1000).toLocaleString(l)+" k$";return v.toLocaleString(l,{maximumFractionDigits:v<100?1:0})+" M$"}
 if(v>=1000)return "$"+(v/1000).toLocaleString(l,{maximumFractionDigits:2})+"B";if(v<1)return "$"+Math.round(v*1000).toLocaleString(l)+"K";return "$"+v.toLocaleString(l,{maximumFractionDigits:v<100?1:0})+"M"}
function lqD(p,pr){var d=(p/pr-1)*100;return (d>0?"+":d<0?"−":"")+Math.abs(d).toLocaleString(lqLoc(),{minimumFractionDigits:1,maximumFractionDigits:1})+"%"}
function lqName(m){return m.venue?(m.asset+" · "+m.venue):(m.label||m.asset||"")}
function lqHeat(r){var st=[[0,[42,20,88]],[.3,[75,42,153]],[.55,[31,143,180]],[.8,[47,208,138]],[1,[246,230,74]]];r=Math.max(0,Math.min(1,r));for(var i=1;i<st.length;i++){if(r<=st[i][0]){var a=st[i-1],b=st[i],t=(r-a[0])/(b[0]-a[0]);return "rgb("+[0,1,2].map(function(k){return Math.round(a[1][k]+(b[1][k]-a[1][k])*t)}).join(",")+")"}}return "rgb(246,230,74)"}
function lqNice(step){var e=Math.pow(10,Math.floor(Math.log(step)/Math.LN10)),f=step/e;return (f<1.5?1:f<3.5?2:f<7.5?5:10)*e}
function lqModel(m){var pr=+m.price,lv=(m.levels||[]).map(function(x){var p=+x[0],v=+x[1],sd=x[2]?String(x[2]).toUpperCase():(p>pr?"S":"L");return {p:p,v:v,s:sd}}).filter(function(x){return isFinite(x.p)&&isFinite(x.v)&&x.v>0});
 var upA=lv.filter(function(x){return x.s==="S"}).sort(function(a,b){return a.p-b.p}),dn=lv.filter(function(x){return x.s==="L"}).sort(function(a,b){return b.p-a.p}),c=0,mx=0,sS=0,sL=0,bS=null,bL=null;
 upA.forEach(function(x){c+=x.v;x.c=c;sS+=x.v;if(!bS||x.v>bS.v)bS=x;if(x.v>mx)mx=x.v});c=0;
 dn.forEach(function(x){c+=x.v;x.c=c;sL+=x.v;if(!bL||x.v>bL.v)bL=x;if(x.v>mx)mx=x.v});
 return {pr:pr,upA:upA,up:upA.slice().reverse(),dn:dn,max:mx||1,sS:sS,sL:sL,bS:bS,bL:bL}}
function lqRow(x,m,cls){var r=x.v/m.max,tint=Math.round(4+12*r);return '<div class="lqr '+cls+'" style="background:color-mix(in srgb,var(--'+(cls==="s"?"up":"down")+') '+tint+'%,transparent)" title="'+esc(lqP(x.p)+" · "+lqD(x.p,m.pr)+" · "+lqM(x.v))+'"><span class="pr">'+esc(lqP(x.p))+'</span><span class="ds">'+esc(lqD(x.p,m.pr))+'</span><span class="bx"><i style="width:calc((100% - 70px)*'+r.toFixed(3)+');opacity:'+(.4+.6*r).toFixed(2)+'"></i><em>'+esc(lqM(x.v))+'</em></span><span class="cm">'+esc(lqM(x.c))+'</span></div>'}
function lqCard(){var mk=(S.liquidity&&S.liquidity.markets)||[];if(!mk.length)return "";if(LQSEL>=mk.length)LQSEL=0;var mkt=mk[LQSEL],m=lqModel(mkt),tt=mkt.totals||{},hasT=tt.short!=null&&tt.short!==""&&tt.long!=null&&tt.long!=="",
 ts=hasT?+tt.short:m.sS,tl=hasT?+tt.long:m.sL,sub=hasT?(tt.range?lqt("within")+" "+tt.range:lqt("tot")):lqt("lst"),tot=(ts+tl)||1,ps=Math.round(ts/tot*100);
 var assets=[];mk.forEach(function(x){if(assets.indexOf(x.asset)<0)assets.push(x.asset)});
 var aseg='<div class="bseg lqseg" role="group" aria-label="Asset">';assets.forEach(function(a){var on=a===mkt.asset,ic=LQI[String(a).toUpperCase()];aseg+='<button type="button" data-lqa="'+esc(a)+'" class="'+(on?"on":"")+'" aria-pressed="'+on+'">'+(ic?'<img src="img/'+ic+'.png" alt="" width="20" height="20">':'')+'<span>'+esc(a)+'</span></button>'});aseg+='</div>';
 var vs=mk.map(function(x,i){return [x,i]}).filter(function(p){return p[0].asset===mkt.asset}),vseg="";
 if(vs.length>1||vs[0][0].venue){vseg='<div class="bseg lqseg" role="group" aria-label="Exchange">';vs.forEach(function(p){vseg+='<button type="button" data-lqm="'+p[1]+'" class="'+(p[1]===LQSEL?"on":"")+'" aria-pressed="'+(p[1]===LQSEL)+'">'+esc(p[0].venue||p[0].label||"")+'</button>'});vseg+='</div>'}
 var view='<div class="bseg lqseg" role="group" aria-label="View"><button type="button" data-lqv="map" class="'+(LQVIEW==="map"?"on":"")+'">'+esc(lqt("map"))+'</button><button type="button" data-lqv="table" class="'+(LQVIEW==="table"?"on":"")+'">'+esc(lqt("tb"))+'</button></div>';
 var chk=LQVIEW==="map"?'<label class="bchk"><input type="checkbox" data-lqk'+(LQK?" checked":"")+'> '+esc(lqt("kl"))+'</label><label class="bchk"><input type="checkbox" data-lqc'+(LQC?" checked":"")+'> '+esc(lqt("cu"))+'</label>':"";
 var tile=function(k,v,s,c){return '<div class="lqt"><small>'+esc(lqt(k))+'</small><b'+(c?' class="'+c+'"':'')+'>'+esc(v)+'</b><span>'+esc(s)+'</span></div>'};
 var bs=m.bS,bl=m.bL;
 var tiles=tile("sa",lqM(ts),sub,"up")+tile("lb",lqM(tl),sub,"down")+tile("la",bs?lqP(bs.p):"–",bs?lqM(bs.v)+" · "+lqD(bs.p,m.pr):"")+tile("ll",bl?lqP(bl.p):"–",bl?lqM(bl.v)+" · "+lqD(bl.p,m.pr):"");
 var bal='<div class="lqbal"><div class="lb"><span><b class="up">'+esc(lqt("sh"))+' '+ps+'%</b></span><span><b class="down">'+(100-ps)+'% '+esc(lqt("lo"))+'</b></span></div><div class="bar" role="img" aria-label="'+esc(lqt("sh")+" "+ps+"% / "+lqt("lo")+" "+(100-ps)+"%")+'"><i style="width:'+ps+'%;background:var(--up)"></i><i style="width:'+(100-ps)+'%;background:var(--down)"></i></div></div>';
 var body;
 if(LQVIEW==="map"){body='<div class="lqchart" id="lqch"></div><div class="lqlg"><span><i style="background:var(--up)"></i>'+esc(lqt("sa"))+'</span><span><i style="background:var(--down)"></i>'+esc(lqt("lb"))+'</span><span>'+esc(lqt("sm"))+'<span class="hm"></span>'+esc(lqt("bg"))+'</span></div>'}
 else{var lad='<div class="lqlad" role="list"><div class="lqr hd"><span>'+esc(lqt("pr"))+'</span><span>'+esc(lqt("fr"))+'</span><span>'+esc(lqt("sz"))+'</span><span class="cm">'+esc(lqt("cu"))+'</span></div>';
  m.up.forEach(function(x){lad+=lqRow(x,m,"s")});
  lad+='<div class="lqr cur"><span class="pr">'+esc(lqP(m.pr))+'</span><span class="ds">'+esc(mkt.asset||"")+'</span><span class="bx"><em>'+esc(lqt("cur"))+'</em></span><span class="cm"></span></div>';
  m.dn.forEach(function(x){lad+=lqRow(x,m,"l")});body=lad+'</div>'}
 var as=LG(mkt,"asof");
 return '<div class="lqc"><div class="lqh"><div class="lqrow">'+aseg+vseg+'<span class="sp"></span>'+view+chk+'</div><p class="lqsub">'+esc(lqt("sub"))+'</p></div><div class="lqst">'+tiles+'</div>'+bal+body+'<div class="lqft"><span>'+esc(lqt("src"))+': '+esc(mkt.source||"")+(as?' · '+esc(lqt("asof"))+' '+esc(as):'')+'</span><span>'+esc(lqt("disc"))+'</span></div></div>'}
function lqDraw(){var host=document.getElementById("lqch");if(!host)return;var mk=(S.liquidity&&S.liquidity.markets)||[],mkt=mk[LQSEL];if(!mkt)return;var m=lqModel(mkt),all=m.upA.concat(m.dn);
 if(!all.length){host.innerHTML='<div class="lqnone">'+esc(lqt("nolv"))+'</div>';return}
 var W=Math.max(300,Math.floor(host.clientWidth)||640),nar=W<560,pT=28,pB=12,pL=nar?50:66,pR=nar?6:14,H=nar?460:540,ph=H-pT-pB;
 var lo=Math.min(m.pr,all.reduce(function(a,x){return Math.min(a,x.p)},Infinity)),hi=Math.max(m.pr,all.reduce(function(a,x){return Math.max(a,x.p)},-Infinity)),sp=(hi-lo)||m.pr*.02,lo2=lo-sp*.08,hi2=hi+sp*.08;
 var Y=function(p){return pT+(hi2-p)/(hi2-lo2)*ph},x0=pL,x1=W-pR,iw=x1-x0,hw=Math.round(iw*(nar?.2:.22)),gx=x0+hw,bx0=gx+(nar?8:14),bw=Math.max(60,x1-bx0-(nar?50:64));
 var maxC=Math.max(m.sS,m.sL)||1,rowH=Math.max(4,Math.min(9,ph/all.length*.5)),bh=Math.max(7,Math.min(22,(m.pr*.0025)/(hi2-lo2)*ph)),cx=function(c){return bx0+bw*c/maxC*.98};
 var s='<svg class="lqs" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" role="img" aria-label="'+esc(lqName(mkt)+" - "+lqt("sec"))+'">';
 s+='<defs><linearGradient id="lqfade" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".15"/><stop offset=".55" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="lqmask" maskUnits="userSpaceOnUse" x="'+x0+'" y="'+pT+'" width="'+hw+'" height="'+ph+'"><rect x="'+x0+'" y="'+pT+'" width="'+hw+'" height="'+ph+'" fill="url(#lqfade)"/></mask><filter id="lqblur" x="-5%" y="-40%" width="110%" height="180%"><feGaussianBlur stdDeviation="2.4"/></filter><clipPath id="lqclip"><rect x="'+x0+'" y="'+pT+'" width="'+hw+'" height="'+ph+'" rx="8"/></clipPath></defs>';
 s+='<rect x="'+x0+'" y="'+pT+'" width="'+hw+'" height="'+ph+'" rx="8" fill="color-mix(in srgb,var(--bg) 70%,var(--card))" stroke="var(--line)"/>';
 var st=lqNice((hi2-lo2)/6),t0=Math.ceil(lo2/st)*st;for(var tv=t0;tv<=hi2+1e-9;tv+=st){var ty=Y(tv);s+='<line x1="'+x0+'" x2="'+x1+'" y1="'+ty.toFixed(1)+'" y2="'+ty.toFixed(1)+'" stroke="var(--line)" stroke-opacity=".55" stroke-dasharray="2 5"/><text x="'+(pL-8)+'" y="'+(ty+4).toFixed(1)+'" text-anchor="end">'+esc(lqP(tv))+'</text>'}
 s+='<g mask="url(#lqmask)" clip-path="url(#lqclip)"><g filter="url(#lqblur)">';
 all.slice().sort(function(a,b){return a.v-b.v}).forEach(function(x){var r=Math.pow(x.v/m.max,.8);s+='<rect x="'+x0+'" y="'+(Y(x.p)-bh/2).toFixed(1)+'" width="'+hw+'" height="'+bh.toFixed(1)+'" fill="'+lqHeat(r)+'" opacity="'+(.55+.45*r).toFixed(2)+'"/>'});
 s+='</g></g>';
 if(LQC){var cur=function(arr,col){if(!arr.length)return "";var pts=[bx0+","+Y(m.pr).toFixed(1)];arr.forEach(function(x){pts.push(cx(x.c).toFixed(1)+","+Y(x.p).toFixed(1))});var last=arr[arr.length-1];return '<polygon points="'+pts.join(" ")+" "+bx0+","+Y(last.p).toFixed(1)+'" fill="var(--'+col+')" fill-opacity=".07"/><polyline points="'+pts.join(" ")+'" fill="none" stroke="var(--'+col+')" stroke-width="1.6" stroke-opacity=".9"/><circle cx="'+cx(last.c).toFixed(1)+'" cy="'+Y(last.p).toFixed(1)+'" r="3" fill="var(--'+col+')"/>'};
  s+=cur(m.upA,"up")+cur(m.dn,"down")+'<text x="'+x1+'" y="16" text-anchor="end">Σ '+esc(lqt("cu"))+'</text>'}
 all.forEach(function(x){var r=x.v/m.max,y=Y(x.p),w=Math.max(3,bw*r);s+='<rect x="'+bx0+'" y="'+(y-rowH/2).toFixed(1)+'" width="'+w.toFixed(1)+'" height="'+rowH.toFixed(1)+'" rx="'+(rowH/2).toFixed(1)+'" fill="var(--'+(x.s==="S"?"up":"down")+')" fill-opacity="'+(.45+.55*r).toFixed(2)+'"/>'});
 if(LQK){[[m.bS,"fu"],[m.bL,"fd"]].forEach(function(k){var x=k[0];if(!x)return;var y=Y(x.p),w=Math.max(3,bw*x.v/m.max);s+='<line x1="'+gx+'" x2="'+(bx0+w).toFixed(1)+'" y1="'+y.toFixed(1)+'" y2="'+y.toFixed(1)+'" stroke="var(--'+(k[1]==="fu"?"up":"down")+')" stroke-dasharray="3 3" stroke-opacity=".75"/><text class="kl '+k[1]+'" x="'+(bx0+w+6).toFixed(1)+'" y="'+(y+(k[1]==="fu"?-6:14)).toFixed(1)+'">'+esc(lqM(x.v))+'</text>'})}
 var py=Y(m.pr);s+='<line x1="'+x0+'" x2="'+x1+'" y1="'+py.toFixed(1)+'" y2="'+py.toFixed(1)+'" stroke="var(--accent)" stroke-width="1.4" stroke-dasharray="6 4"/><rect x="1" y="'+(py-9).toFixed(1)+'" width="'+(pL-4)+'" height="18" rx="5" fill="var(--accent)"/><text class="tg" x="'+(1+(pL-4)/2)+'" y="'+(py+4).toFixed(1)+'" text-anchor="middle">'+esc(lqP(m.pr))+'</text>';
 all.forEach(function(x,i){s+='<rect class="lqhit" data-i="'+i+'" x="'+x0+'" y="'+(Y(x.p)-8).toFixed(1)+'" width="'+iw+'" height="16" fill="transparent"><title>'+esc(lqP(x.p)+" · "+lqD(x.p,m.pr)+" · "+lqM(x.v))+'</title></rect>'});
 host.innerHTML=s+'</svg><div class="lqtip" id="lqtip" hidden></div>';
 host.onmousemove=host.onclick=function(e){var tip=document.getElementById("lqtip"),h=e.target.closest&&e.target.closest(".lqhit");if(!tip)return;if(!h){if(e.type==="click")tip.hidden=true;return}var x=all[+h.getAttribute("data-i")];if(!x)return;var r=host.getBoundingClientRect();tip.innerHTML='<b>'+esc(lqP(x.p))+' · '+esc(lqD(x.p,m.pr))+'</b>'+esc(lqt(x.s==="S"?"sh":"lo"))+' '+esc(lqM(x.v))+'<br>'+esc(lqt("cu"))+' '+esc(lqM(x.c));tip.hidden=false;tip.style.left=Math.min(Math.max(6,e.clientX-r.left+14),Math.max(6,r.width-tip.offsetWidth-6))+"px";tip.style.top=Math.max(4,e.clientY-r.top-tip.offsetHeight-8)+"px"};
 host.onmouseleave=function(){var t=document.getElementById("lqtip");if(t)t.hidden=true}}
function lqPaint(){if(LQVIEW==="map")lqDraw()}
function lqWire(){var w=document.getElementById("lqw");if(!w)return;
 var re=function(){w.innerHTML=lqCard();lqWire();lqPaint();if(typeof trSoon==="function")trSoon()};
 w.querySelectorAll("[data-lqa]").forEach(function(b){b.onclick=function(){var a=b.dataset.lqa,mk=S.liquidity.markets,cur=mk[LQSEL],j=-1,i;for(i=0;i<mk.length;i++)if(mk[i].asset===a&&cur&&mk[i].venue===cur.venue){j=i;break}if(j<0)for(i=0;i<mk.length;i++)if(mk[i].asset===a){j=i;break}if(j>=0)LQSEL=j;re()}});
 w.querySelectorAll("[data-lqm]").forEach(function(b){b.onclick=function(){LQSEL=+b.dataset.lqm;re()}});
 w.querySelectorAll("[data-lqv]").forEach(function(b){b.onclick=function(){LQVIEW=b.dataset.lqv;re()}});
 var k=w.querySelector("[data-lqk]"),c=w.querySelector("[data-lqc]");if(k)k.onchange=function(){LQK=k.checked;lqDraw()};if(c)c.onchange=function(){LQC=c.checked;lqDraw()};
 if(window.ResizeObserver){if(!LQRO)LQRO=new ResizeObserver(function(){if(LQVIEW==="map"){cancelAnimationFrame(LQRAF);LQRAF=requestAnimationFrame(lqDraw)}});LQRO.disconnect();LQRO.observe(w)}}
window.WB_lq=function(){var h=lqCard();if(!h)return "";return '<h2 class="dh">'+esc(lqt("sec"))+'</h2><div class="lqw" id="lqw">'+h+'</div>'};
window.WB_lqBind=function(){lqWire();lqPaint()};
window.WB_lqRefresh=function(){var w=document.getElementById("lqw");if(w){w.innerHTML=lqCard();lqWire();lqPaint()}};

/* ---- editor: Liquidity tab ---- */
var _armT=0,_armK="";
function armDel(k,msg){var n=Date.now();if(_armK===k&&n-_armT<4000){_armK="";return true}_armK=k;_armT=n;toast(msg,3500);return false}
function lqCsv(m){return (m.levels||[]).map(function(l){return l.join(",")}).join("\n")}
function lqTab(){var mk=(S.liquidity=S.liquidity||{markets:[]}).markets=S.liquidity.markets||[],P="liquidity.markets.";
 var h='<p class="hint">The liquidity map under the heat map. Each market is one coin on one exchange. Paste the levels from your data provider, one per line: price, size in millions of dollars. Levels above the current price are shorts and levels below are longs; add L or S as a third column to force a side. Totals are optional and come from the provider.</p><div class="acts" style="justify-content:flex-start;margin:0 0 12px"><button class="tab pri" data-a="lqadd">＋ Add market</button></div>';
 mk.forEach(function(m,i){m.totals=m.totals||{};h+='<div class="row"><div class="g2"><div>'+inp(P+i+".asset","Coin (BTC, ETH, SOL…)",m.asset||"")+'</div><div>'+inp(P+i+".venue","Exchange (Binance, OKX, All exchanges…)",m.venue||"")+'</div></div><div class="g2"><div>'+inp(P+i+".price","Current price",m.price,"num")+'</div><div>'+inp(P+i+".asof","Data as of",m.asof||"")+'</div></div>'+inp(P+i+".source","Source",m.source||"")
  +'<div class="g3"><div>'+inp(P+i+".totals.range","Range of the totals (e.g. ±5%)",m.totals.range||"")+'</div><div>'+inp(P+i+".totals.short","Shorts above, M$",m.totals.short,"num")+'</div><div>'+inp(P+i+".totals.long","Longs below, M$",m.totals.long,"num")+'</div></div>'
  +'<label>Levels: price, size in M$ [, L or S]</label><textarea id="lq_'+i+'" class="hmta" spellcheck="false" aria-label="Levels">'+esc(lqCsv(m))+'</textarea><div class="acts"><button class="tab pri" data-a="lqapply" data-i="'+i+'">Apply levels</button><button class="tab" data-a="lqup" data-i="'+i+'"'+(i===0?" disabled":"")+' aria-label="Move up">↑</button><button class="tab" data-a="lqdn" data-i="'+i+'"'+(i===mk.length-1?" disabled":"")+' aria-label="Move down">↓</button><button class="tab" data-a="lqdel" data-i="'+i+'">🗑 Delete</button></div></div>'});
 return h}
function lqApply(i){var m=S.liquidity.markets[i],ta=$("lq_"+i);if(!m||!ta)return;var out=[],bad=0;
 ta.value.split(/\r?\n/).map(function(l){return l.trim()}).filter(Boolean).forEach(function(l){var f=csvLine(l);if(f.length<2)return bad++;var p=num(f[0]),v=num(f[1]);if(/^price$/i.test(f[0].trim())&&isNaN(p))return;if(isNaN(p)||isNaN(v)||v<=0)return bad++;var sd=(f[2]||"").trim().toUpperCase();out.push(sd==="L"||sd==="S"?[p,v,sd]:[p,v])});
 if(!out.length){toast("No valid rows. Use: price, size in M$ [, L or S]",5000);return}
 m.levels=out;setDirty(true);edRender();renderAll();toast("Applied "+out.length+" levels"+(bad?" ("+bad+" skipped)":"")+". Check the map, then Save & publish.",5500)}
function lqAct(a,i){var mk=((S.liquidity=S.liquidity||{markets:[]}).markets=S.liquidity.markets||[]);
 if(a==="lqapply"){lqApply(i);return}
 if(a==="lqadd")mk.push({id:"m"+Date.now(),asset:"BTC",venue:"Binance",price:0,asof:"",source:"",totals:{},levels:[]});
 if(a==="lqdel"){if(!armDel("lq:"+i,"Press Delete again to confirm."))return;mk.splice(i,1);if(LQSEL>=mk.length)LQSEL=0}
 if(a==="lqup"&&i>0){var x=mk[i];mk[i]=mk[i-1];mk[i-1]=x}
 if(a==="lqdn"&&i<mk.length-1){var y=mk[i];mk[i]=mk[i+1];mk[i+1]=y}
 setDirty(true);edRender();renderAll()}
(function(){try{if(typeof renderAll==="function"){var _raL=renderAll;renderAll=function(){var r=_raL.apply(this,arguments);if(window.WB_lqRefresh)window.WB_lqRefresh();return r}}}catch(e){}})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')

open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('liquidity patch OK',len(s))
