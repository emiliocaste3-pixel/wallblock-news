# (1) Plans: Free / Pro "free for now" / Premium without a price.  (2) Top of the page: small Breaking News strip, then the Breaking News video
# next to the avatars' presentation (with voice).  Runs after patch_art.py and edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:110]); s=s.replace(old,new)

# ---------- plans ----------
PRICE_OLD="""(String(p.price||"").trim()?esc(p.price)+'<small style="font-size:.8rem;color:var(--muted)"> /month</small>':'<span style="font-size:1.1rem">Paid plan</span><small style="font-size:.8rem;color:var(--muted)"> · price to be announced</small>')"""
rep(PRICE_OLD,'planPrice(p," /month")')
PRICE_OLD2="""(String(p.price||"").trim()?esc(p.price)+'<small style="font-size:.8rem;color:var(--muted)"> /month at launch</small>':'<span style="font-size:1.1rem">Paid plan</span><small style="font-size:.8rem;color:var(--muted)"> · price to be announced</small>')"""
rep(PRICE_OLD2,'planPrice(p," /month at launch")')
rep("""(isFree(p)?'<button class="tab cta" data-free="1">Start free</button>':'<button class="tab pri cta" data-pay="'+ix+'">'+esc(p.name)+' · Coming soon</button>')""",
    """(isFree(p)?'<button class="tab cta" data-free="1">'+esc(pfn("startfree"))+'</button>':isFreeNow(p)?'<button class="tab pri cta" data-proemail="1">'+esc(pfn("get"))+'</button>':'<button class="tab pri cta" data-pay="'+ix+'">'+esc(p.name)+' · '+esc(pfn("soon"))+'</button>')""")
rep('''L.querySelectorAll("[data-pay]").forEach(function(b){b.onclick=function(){checkout(+b.dataset.pay)}});''',
    '''L.querySelectorAll("[data-pay]").forEach(function(b){b.onclick=function(){checkout(+b.dataset.pay)}});L.querySelectorAll("[data-proemail]").forEach(function(b){b.onclick=goSignup});''')
rep('''var al=p.name==="Premium"?"Instant alerts by Telegram or WhatsApp, the moment the news breaks":p.name==="Pro"?"WallBlock Chat and email alerts":"";''',
    '''var al=p.name==="Premium"?pfn("alp"):p.name==="Pro"?pfn("alr"):"";''')
rep('''<a class="tab pri" style="text-decoration:none" href="pago.html?plan='+esc(String(p.name).toLowerCase())+'">Open checkout →</a>''',
    '''<button class="tab pri" id="gopro">'+esc(pfn("get"))+'</button>''')
rep('''$("back").onclick=function(){cat="Plans";list()};''','''$("back").onclick=function(){cat="Plans";list()};if($("gopro"))$("gopro").onclick=goSignup;''')
rep("""h+='<p class="note">Prices per month in US dollars. Paid plans are coming soon; nothing can be bought yet. WallBlock News informs only and gives no investment advice.</p>';""",
    """h+='<p class="note">'+esc(pfn("note"))+'</p>';""")
# table cell "Free for now" in the user's language
rep("""function cell(v){if(v==="yes")""","""function cell(v){if(/^free for now$/i.test(v))return esc(pfn("free")+" "+pfn("now"));if(v==="yes")""")

# the pinned Breaking News video now lives at the top of the page: the shelf below shows the other videos
rep("""vp=va.filter(function(v){return v.pin}).slice(0,1),vv=vp.concat(va.filter(function(v){return !v.pin}).slice(0,6-vp.length));""","""vp=[],vv=va.filter(function(v){return !v.pin}).slice(0,6);""")


# editor: Footer tab with one box per language (a language left empty shows the English note)
rep("""inp("footer","Footer note",S.footer,"area")""","footInputs()")
rep("""The note at the bottom: data date and “Not financial advice”.""","""The note at the bottom: the day’s key news, where the data comes from and “Not financial advice”. Write it in each language; a language left empty shows the English note.""")
# ---------- css ----------
CSS='''
/* ---- top of the page: small Breaking News strip, then the videos ---- */
.bk2{border-radius:9px;margin:0 0 8px}
.bk2 .lb{font-size:.62rem;padding:0 10px;gap:6px}.bk2 .lb i{width:6px;height:6px}
.bk2 .run>div{padding:5px 0 5px 14px;gap:30px}.bk2 button{font-size:.8rem}.bk2 button em{font-size:.68rem;margin-right:6px}
#herov{display:none!important}
@media(min-width:700px){.lead{grid-template-areas:"l w"}}
.topv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:0 0 16px}
.topv:has(> .tvc:only-child){grid-template-columns:minmax(0,640px)}
.tvc{margin:0;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;min-width:0;box-shadow:0 14px 34px -24px rgba(0,0,0,.7)}
.tvc.tbk{border-color:color-mix(in srgb,#d3172b 60%,var(--line))}
.tvc video{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#000}
.tvc figcaption{padding:9px 12px;font-weight:700;font-size:.86rem;line-height:1.3;display:flex;gap:8px;align-items:center}
.tvc.tbk figcaption::before{content:"";width:8px;height:8px;border-radius:50%;background:#d3172b;flex:0 0 auto}
@media(max-width:700px){.topv{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;padding-bottom:4px}.tvc{flex:0 0 86%;scroll-snap-align:start}}
@media(max-width:1023px){#topv{order:2}}
@media(min-width:1024px){#topv{grid-column:1/-1;grid-row:3}.lead{grid-row:4}.dash{grid-row:5}.side,.feed{grid-row:6}#foot{grid-row:7}#sitefoot{grid-row:8}}
html.wb-loading #topv{visibility:hidden}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

# ---------- script ----------
JS=r'''
/* ===== plans wording + top videos ===== */
var FOOTL=[["","English"],["_es","Spanish"],["_fr","French"],["_it","Italian"],["_pt","Portuguese"],["_zh","Chinese"],["_ko","Korean"]];
function footInputs(){return FOOTL.map(function(x){return inp("footer"+x[0],"Footer note ("+x[1]+")",S["footer"+x[0]]||"","area")}).join("")}

var PFN={
en:{free:"Free",now:"for now",paid:"Paid plan",tba:"price to be announced",get:"Get Pro free",soon:"Coming soon",startfree:"Start free",nosign:"Email sign-up opens very soon.",note:"Premium is coming soon and nothing can be bought yet. WallBlock News informs only and gives no investment advice.",alp:"Breaking news on Telegram",alr:"Information and breaking news by email"},
es:{free:"Gratis",now:"por ahora",paid:"Plan de pago",tba:"precio por anunciar",get:"Consigue Pro gratis",soon:"Próximamente",startfree:"Empezar gratis",nosign:"El registro por email se abre muy pronto.",note:"Premium llegará pronto y todavía no se puede comprar nada. WallBlock News solo informa y no da asesoramiento de inversión.",alp:"Noticias de última hora por Telegram",alr:"Información y noticias de última hora por email"},
fr:{free:"Gratuit",now:"pour l’instant",paid:"Offre payante",tba:"prix à annoncer",get:"Obtenir Pro gratuitement",soon:"Bientôt",startfree:"Commencer gratuitement",nosign:"L’inscription par e-mail ouvre très bientôt.",note:"Premium arrive bientôt et rien ne peut encore être acheté. WallBlock News informe uniquement et ne donne aucun conseil en investissement.",alp:"Actualités de dernière minute sur Telegram",alr:"Informations et actualités de dernière minute par e-mail"},
it:{free:"Gratis",now:"per ora",paid:"Piano a pagamento",tba:"prezzo da annunciare",get:"Ottieni Pro gratis",soon:"In arrivo",startfree:"Inizia gratis",nosign:"L’iscrizione via email apre a breve.",note:"Premium arriverà presto e per ora non si può acquistare nulla. WallBlock News informa soltanto e non fornisce consulenza di investimento.",alp:"Notizie dell’ultima ora su Telegram",alr:"Informazioni e notizie dell’ultima ora via email"},
pt:{free:"Grátis",now:"por agora",paid:"Plano pago",tba:"preço a anunciar",get:"Obtenha o Pro grátis",soon:"Em breve",startfree:"Começar grátis",nosign:"A inscrição por email abre muito em breve.",note:"O Premium chega em breve e ainda não é possível comprar nada. A WallBlock News apenas informa e não dá aconselhamento de investimento.",alp:"Notícias de última hora no Telegram",alr:"Informação e notícias de última hora por email"},
zh:{free:"免费",now:"目前",paid:"付费方案",tba:"价格待公布",get:"免费获取 Pro",soon:"即将推出",startfree:"免费开始",nosign:"邮件订阅即将开放。",note:"Premium 即将推出，目前无法购买。WallBlock News 仅提供信息，不提供投资建议。",alp:"通过 Telegram 获取突发新闻",alr:"通过邮件获取资讯和突发新闻"},
ko:{free:"무료",now:"현재",paid:"유료 요금제",tba:"가격 추후 공지",get:"Pro 무료로 받기",soon:"곧 출시",startfree:"무료로 시작",nosign:"이메일 가입이 곧 열립니다.",note:"Premium은 곧 출시되며 아직 구매할 수 없습니다. WallBlock News는 정보만 제공하며 투자 조언을 하지 않습니다.",alp:"텔레그램으로 받는 속보",alr:"이메일로 받는 정보와 속보"}};
function pfn(k){var d=PFN[typeof LANG!=="undefined"?LANG:"en"]||PFN.en;return d[k]||PFN.en[k]}
function isFreeNow(p){return /^free for now$/i.test(String(p.price||"").trim())}
function planPrice(p,sfx){var v=String(p.price||"").trim(),sm='<small style="font-size:.8rem;color:var(--muted)">';
 if(isFreeNow(p))return '<span style="font-size:1.5rem">'+esc(pfn("free"))+'</span>'+sm+' '+esc(pfn("now"))+'</small>';
 if(v)return esc(v)+(/^[$€£]?\s?\d+([.,]\d+)?$/.test(v)?sm+sfx+'</small>':'');
 return '<span style="font-size:1.1rem">'+esc(pfn("paid"))+'</span>'+sm+' · '+esc(pfn("tba"))+'</small>'}
function goSignup(){cat="All";tabs();list();setTimeout(function(){var e=document.querySelector(".sgn:not(.own)");if(e)e.scrollIntoView({behavior:"smooth",block:"center"});else toast(pfn("nosign"),4500)},250)}
var TVT={en:{tm:"Meet Wallie, Bullish and Bearish"},es:{tm:"Wallie, Bullish y Bearish se presentan"},fr:{tm:"Wallie, Bullish et Bearish se présentent"},it:{tm:"Wallie, Bullish e Bearish si presentano"},pt:{tm:"Wallie, Bullish e Bearish apresentam-se"},zh:{tm:"Wallie、Bullish 和 Bearish 自我介绍"},ko:{tm:"Wallie, Bullish, Bearish를 소개합니다"}};
function tvt(k){var d=TVT[typeof LANG!=="undefined"?LANG:"en"]||TVT.en;return d[k]||TVT.en[k]}
function topvSync(){var bk=$("bk2");if(!bk)return;var el=$("topv");
 if(!el){el=document.createElement("section");el.id="topv";el.className="topv";el.setAttribute("aria-label","Videos");bk.insertAdjacentElement("afterend",el)}
 var va=(S.videos||[]).filter(function(v){return safeUrl(v.url)}),Lv=va.filter(function(v){return v.pin})[0]||null,ru=safeUrl(S["heroVideo_"+LANG]||S.heroVideo),c=[];
 if(Lv)c.push([safeUrl(Lv.url),LG(Lv,"title"),"tbk"]);
 if(ru&&(!Lv||ru!==safeUrl(Lv.url)))c.push([ru,tvt("tm"),"tav"]);
 var sig=c.map(function(x){return x.join("|")}).join("~");if(el.dataset.sig===sig)return;el.dataset.sig=sig;el.hidden=!c.length;
 el.innerHTML=c.map(function(x){return '<figure class="tvc '+x[2]+'"><video src="'+esc(vsrc(x[0]))+'" controls playsinline'+vposter(x[0])+' aria-label="'+esc(x[1])+'"></video><figcaption>'+esc(x[1])+'</figcaption></figure>'}).join("")}
(function(){try{if(typeof renderAll==="function"){var _raT=renderAll;renderAll=function(){var r=_raT.apply(this,arguments);try{topvSync()}catch(e){}return r}}}catch(e){}
 var n=0,t=setInterval(function(){n++;try{topvSync()}catch(e){}if(n>30||$("topv"))clearInterval(t)},200)})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('top + plans patch OK',len(s))
