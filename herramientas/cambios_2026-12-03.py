# WallBlock News · script de cambios del 3 dic 2026 (referencia).
# Lee los archivos ORIGINALES de la web (antes del 3 dic) y escribe index.html y content.json nuevos.
# Las rutas SP/SRC/B son de la sesión de ese día y ya no existen: sirve para ver QUE se hizo y COMO.
# La web resultante, completa, esta en ../sitio-2026-12-03/ (es lo que Emilio subio a Netlify).
import json,re,os,shutil
SP='/tmp/claude-0/-home-user-wallblock-news/885d09e3-9bb1-5705-98b9-56af71a9ccad/scratchpad'
SRC=SP+'/artifact-files/02f04223-3e6b-4782-8f7e-2238366866ac'; B=SP+'/build'
t=open(SRC+'/index.html',encoding='utf-8').read(); n0=len(t)
log=[]
def rep(old,new,count=1,must=True,tag=''):
    global t
    n=t.count(old)
    if n!=count:
        if must: raise SystemExit('ABORT %s: expected %d found %d: %s'%(tag,count,n,old[:80]))
        log.append('SKIP '+tag+' (found %d)'%n); return
    t=t.replace(old,new); log.append('ok   '+tag)
# 1 favicon
t,n=re.subn(r'<link rel="icon" type="image/png" href="data:image/png;base64,[^"]*">','<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="favicon-48.png"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">',t,count=1); log.append('favicon subs=%d'%n)
# 2 only Wallie's recorded voice: browser TTS (the girl voice) off
rep('TTS=("speechSynthesis" in window)','TTS=false',tag='tts off')
rep('toast("This browser can’t read answers aloud.")','toast(LANG==="es"?"La voz de Wallie para esta noticia llegará pronto.":"Wallie’s voice for this story is coming soon.")',tag='tts toast')
# 3 Finviz calendar links out
rep(',["Finviz · calendario","https://finviz.com/calendar.ashx"]','',count=2,tag='finviz calendar')
# 4 tour icons
em=lambda *c:''.join(chr(x) for x in c)
keys={em(0x1F4C8):'img/tb_idx.png',em(0x1F550):'img/tb_asia.png',em(0x1F5C2):'img/tb_all.png',em(0x1F3AC):'img/tb_videos.png',em(0x1F50E):'img/tb_search.png',em(0x2B50):'img/tb_fav.png',em(0x1F916):'assets/avatar-wallie.webp',em(0x1F514):'img/ic_breaking.png',em(0x1F4F1):'assets/logo-wallblock.png',em(0x1F5D3):'img/ic_cal.png',em(0x1F4B9):'img/ic_ws.png'}
tic='var TIC='+json.dumps(keys,ensure_ascii=False)+';function TI(e){var u=TIC[String(e).replace(/\\uFE0F/g,"")];return u?\'<img class="\'+(/avatar|logo/.test(u)?"rnd":"")+\'" src="\'+u+\'" alt="" width="88" height="88">\':e}\n'
rep('function showStep(){',tic+'function showStep(){',tag='tour TI')
rep("<span>'+s[0]+'</span>","<span>'+TI(s[0])+'</span>",tag='tour demo')
rep('Wallie answers out loud; tap 🎤 to ask with your voice.','Tap 🎤 to ask with your voice.',must=False,tag='tour EN voice text')
m=re.search(r'Wallie responde en voz alta; ',t); 
if m: t=t.replace('Wallie responde en voz alta; ','',1); log.append('ok   tour ES voice text')
else: log.append('SKIP tour ES voice text')
# 5 asset chip next to the category badge
old=[x for x in re.findall(r'function tagChip\(x\)\{.*?\}\n?',t)][:1]
i=t.index('function tagChip(x){'); j=t.index('\n',i)+1
t=t[:i]+'function tagChip(x){var t=String(x&&x.tag||"").toLowerCase(),k=t==="breaking"?"b":t==="exclusive"?"e":t==="analysis"?"a":"",o="";if(k){var d=TGL[typeof LANG!=="undefined"?LANG:"en"]||TGL.en;o=\'<span class="tg tg-\'+k+\'" data-notr>\'+esc(d[k])+\'</span>\'}if(x&&x.asset)o+=\'<span class="tg tg-x" data-notr>\'+esc(x.asset)+\'</span>\';return o}\n'+t[j:]; log.append('ok   tagChip')
# 6 crypto heat bubbles: show the price
rep("""<small>'+esc(L2(S.heatCrypto,"asof"))+'</small></span><b class=\"'""","""<small>'+esc(L2(S.heatCrypto,"asof"))+'</small></span><span class="mwp" data-sym="'+esc(x.name)+'">'+(function(n){var c=((S.bubbles||{}).coins||[]).filter(function(y){return y.s===n})[0];return c&&c.p!=null?"$"+c.p.toLocaleString("en-US",{maximumFractionDigits:c.p<1?4:2}):""})(x.name)+'</span><b class=\"'""",tag='heat price')
live='''<script>(function(){var C={t:0,m:null};function fmt(p){return "$"+p.toLocaleString("en-US",{maximumFractionDigits:p<1?4:2})}
function setT(e,v){if(e&&e.textContent!==v)e.textContent=v}
function apply(m){document.querySelectorAll(".mwp[data-sym]").forEach(function(el){var c=m[el.getAttribute("data-sym")];if(!c||c.p==null)return;setT(el,fmt(c.p));var a=el.parentNode,b=a.querySelector("b.up,b.down");if(b&&c.d1!=null){var cl=c.d1>=0?"up":"down";if(b.className!==cl)b.className=cl;setT(b,(c.d1>=0?"+":"")+c.d1.toFixed(2)+"%")}setT(a.querySelector(".mwn small"),(typeof LANG!=="undefined"&&LANG==="es")?"en directo":"live")})}
function run(){if(!document.querySelector(".mwp[data-sym]"))return;if(C.m&&Date.now()-C.t<100000){apply(C.m);return}fetch("/api/prices?set=cr").then(function(r){return r.ok?r.json():null}).then(function(j){if(!j||!j.data)return;var m={};j.data.forEach(function(c){m[c.s]=c});C.m=m;C.t=Date.now();apply(m)}).catch(function(){})}
var q=0;new MutationObserver(function(){clearTimeout(q);q=setTimeout(run,150)}).observe(document.body,{childList:true,subtree:true});run()})()</script>
'''
k=t.rindex('</body>'); t=t[:k]+live+t[k:]; log.append('ok   live heat script')
# 7 videos never preload
rep("""src="'+esc(u)+'" controls playsinline'+vposter(u)""","""src="'+esc(u)+'" controls playsinline preload="none"'+vposter(u)""",must=False,tag='preload a')
rep("""src="'+esc(vsrc(safeUrl(v.url)))+'" controls playsinline'+vposter(safeUrl(v.url))""","""src="'+esc(vsrc(safeUrl(v.url)))+'" controls playsinline preload="none"'+vposter(safeUrl(v.url))""",must=False,tag='preload b')
# 8 top videos strip: team video first, the rest under an arrow
rep('if(Lv)c.push([safeUrl(Lv.url),LG(Lv,"title"),"tbk"]);','if(Lv)c.push([safeUrl(Lv.url),LG(Lv,"title"),"tbk"+(Lv.portrait?" tp":"")]);',tag='topv pin')
rep('var sig=c.map(function(x){return x.join("|")}).join("~");','va.forEach(function(v){var u=safeUrl(v.url);if(!c.some(function(x){return x[0]===u}))c.push([u,LG(v,"title"),"tbk"+(v.portrait?" tp":"")])});var sig=c.map(function(x){return x.join("|")}).join("~");',tag='topv all videos')
rep("""el.innerHTML=c.map(function(x){return '<figure class="tvc '+x[2]+'"><video src="'+esc(vsrc(x[0]))+'" controls playsinline'+vposter(x[0])+' aria-label="'+esc(x[1])+'"></video><figcaption>'+esc(x[1])+'</figcaption></figure>'}).join("")}""",
"""function tvi(x){return '<div class="tvi"><video src="'+esc(vsrc(x[0]))+'" controls playsinline preload="none"'+vposter(x[0])+' aria-label="'+esc(x[1])+'"></video><span>'+esc(x[1])+'</span></div>'}
  var rest=c.slice(1),more=rest.length?'<details class="morev"><summary>'+(LANG==="es"?"▾ Más vídeos":"▾ More videos")+'</summary><div class="mvl">'+rest.map(tvi).join("")+'</div></details>':"";
  el.innerHTML=c.length?'<figure class="tvc '+c[0][2]+'"><video src="'+esc(vsrc(c[0][0]))+'" controls playsinline preload="none"'+vposter(c[0][0])+' aria-label="'+esc(c[0][1])+'"></video><figcaption>'+esc(c[0][1])+'</figcaption>'+more+'</figure>':""}""",tag='topv render')
# 9 CSS
css='''
/* 3 Dec 2026: lead banner, news cards, tour icons, more videos, heat prices */
.lead #head{background:linear-gradient(135deg,var(--accent),color-mix(in srgb,var(--accent) 68%,#000))!important;color:var(--on,#111)!important;border:0!important;border-radius:16px!important;padding:16px 18px!important;box-shadow:0 8px 24px color-mix(in srgb,var(--accent) 28%,transparent)!important}
.lead #head b{display:inline-block;background:#111;color:#fff;border-radius:999px;padding:3px 12px;font:800 .72rem/1.5 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px}
.lead #head p{color:inherit!important;font:700 1.02rem/1.45 Georgia,"Times New Roman",serif;white-space:pre-line;margin:0}
.card.news{margin:0 0 14px!important;padding:16px!important;border:1px solid var(--line)!important;border-radius:14px!important;background:var(--card)!important;box-shadow:0 2px 10px rgba(0,0,0,.12)!important}
.card.news:first-child{border-top:1px solid var(--line)!important}
.card.news h2{font-family:Georgia,"Times New Roman",serif!important;letter-spacing:-.01em!important}
.tg-x{display:inline-block;margin-left:6px;padding:2px 8px;border-radius:6px;background:var(--cc,var(--accent));color:#111;font-weight:800;font-size:.68rem;letter-spacing:.06em;text-transform:uppercase}
.demo img{width:88px;height:88px;object-fit:contain;border-radius:20px}.demo img.rnd{border-radius:50%}
.bk2{border-color:color-mix(in srgb,var(--accent) 60%,var(--line))!important;background:linear-gradient(90deg,color-mix(in srgb,var(--accent) 18%,var(--card)),var(--card))!important}
.bk2 .lb{background:var(--accent)!important;color:#111!important}.bk2 .lb i{background:#111!important}
.tvc.tbk{border-color:var(--accent)!important}.tvc.tbk figcaption::before{background:var(--accent)!important}.lead #head::before,.lead #head::after{display:none!important}
.tvc.tp video{aspect-ratio:9/16;max-height:60vh;width:auto;max-width:100%;margin:0 auto;object-fit:contain}
.morev{margin:0;padding:0 9px 9px}.morev summary{cursor:pointer;font-weight:700;font-size:.8rem;padding:6px 12px;border:1px solid var(--line);border-radius:999px;display:inline-block;list-style:none;background:var(--card)}
.morev summary::-webkit-details-marker{display:none}.morev[open] summary{background:var(--accent);color:#111;border-color:transparent}
.mvl{display:grid;gap:10px;margin-top:10px}.tvi video{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:#000;display:block}.tvi span{display:block;font-size:.74rem;color:var(--muted);margin-top:3px}
.mwr .mwp{font-weight:700;margin:0 10px;white-space:nowrap;font-variant-numeric:tabular-nums}
'''
k=t.rindex('</style>'); t=t[:k]+css+t[k:]; log.append('ok   css')
open(B+'/index.html','w',encoding='utf-8').write(t)
# ---------------- content.json
d=json.load(open(SRC+'/content.json',encoding='utf-8'))
def img_credit(path):
    for x in d['news']:
        if x.get('image')==path and x.get('image_credit'): return x['image_credit'],x.get('image_alt','')
    return 'WallBlock News library',''
cc1=img_credit('fotos/n/btc-moneda.webp'); cc2=img_credit('fotos/n/pantalla-graficos.webp')
ANTH={"cat":"Crypto","asset":"ANTHROPIC","meta":"Dec 3, 2026 · The Next Web, BetaNews, CSO Online, Interesting Engineering",
 "title":"Anthropic publishes four theoretical lattice-cryptography papers; reviewers call the attack ‘galactic’ and say it has no practical impact today",
 "title_es":"Anthropic publica cuatro artículos teóricos sobre criptografía de retículos; los revisores hablan de un ataque «galáctico» sin impacto práctico hoy",
 "text":"On Monday, November 30, Anthropic published four theoretical papers on lattice-based cryptography, the math behind the new post-quantum standards ML-KEM and ML-DSA. One describes a quantum algorithm that would speed up attacks on those schemes, but by the papers' own account the speedup is not practical for the key sizes the standards actually use. The Cryptography Incident Review Group, a 21-member panel of academic and industry cryptographers that assessed the papers before release, called the attack “galactic”: by its estimate, even 2^1000 quantum operations would not cover its cost against the lightest settings, ML-KEM-512 and ML-DSA-44. Anthropic says the results have no practical consequences for today's security systems; its other three papers found no improved classical attacks on widely used lattice schemes. Both Anthropic and the panel urge continuing the migration to post-quantum cryptography. The work concerns lattice schemes, not the signatures Bitcoin uses today. Crypto markets sold off sharply on Thursday amid fears about AI and encryption (see the Bitcoin story). For reference, Anthropic’s shares (ANT, Nasdaq) were at $121.95 at 3:42 pm ET (20:42 UTC), per a TradingView chart.",
 "text_es":"El lunes 30 de noviembre, Anthropic publicó cuatro artículos teóricos sobre criptografía basada en retículos, las matemáticas de los nuevos estándares poscuánticos ML-KEM y ML-DSA. Uno describe un algoritmo cuántico que aceleraría los ataques a esos esquemas, pero, según los propios artículos, la aceleración no es práctica con los tamaños de clave que usan realmente los estándares. El Cryptography Incident Review Group, un panel de 21 criptógrafos del mundo académico y de la industria que evaluó los artículos antes de su publicación, calificó el ataque de «galáctico»: según su estimación, ni siquiera 2^1000 operaciones cuánticas cubrirían su coste contra las configuraciones más ligeras, ML-KEM-512 y ML-DSA-44. Anthropic afirma que los resultados no tienen consecuencias prácticas para los sistemas de seguridad actuales; sus otros tres artículos no encontraron ataques clásicos mejorados contra esquemas de retículos muy usados. Anthropic y el panel piden seguir con la migración a la criptografía poscuántica. El trabajo trata de esquemas de retículos, no de las firmas que usa hoy el bitcoin. Los mercados cripto se desplomaron este jueves por el temor a la IA y al cifrado (ver la noticia del bitcoin). Como referencia, las acciones de Anthropic (ANT, Nasdaq) estaban en 121,95 $ a las 15:42 ET (20:42 UTC), según un gráfico de TradingView.",
 "url":"https://thenextweb.com/news/anthropic-claude-theoretical-attack-post-quantum-encryption","image":"fotos/n/pantalla-calle.webp","image_alt":"Street screen with market charts","image_credit":"WallBlock News library"}
new=[
{"cat":"Crypto","tag":"breaking","asset":"BITCOIN","meta":"Dec 3, 2026 · CryptoBriefing, The Coin Republic, TheStreet, FXStreet",
 "title":"Bitcoin plunges about 14% to its lowest since August 2024 as a US encryption warning rattles crypto",
 "title_es":"El bitcoin se desploma cerca de un 14 % hasta su nivel más bajo desde agosto de 2024 tras una advertencia de EE. UU. sobre el cifrado",
 "text":"Bitcoin fell as much as about 14% on Thursday, December 3, hitting reported lows between roughly $51,000 and $52,900 depending on the source ($52,859 per CryptoBriefing, $51,375 per TheStreet, $51,061 per The Coin Republic), its lowest level since August 2024. The total crypto market dropped below $2 trillion, and Ether, Solana and Dogecoin fell too. Coverage links the sell-off to a warning from Washington and some large US tech companies that advances in AI affect the security of some of the encryption in use today; crypto leaders say there is no immediate quantum threat to Bitcoin. Spot Bitcoin ETFs had also logged ten sessions of withdrawals. Between 20:41 and 20:43 UTC (21:41–21:43 European time), TradingView 4-hour charts showed Bitcoin at $52,120.61, Ether at $1,604.13 and the total crypto market cap at about $1.85 trillion. Figures differ by source and change fast, so check a live price. Not financial advice.",
 "text_es":"El bitcoin cayó hasta un 14 % aproximadamente este jueves 3 de diciembre y tocó mínimos de entre unos 51.000 y 52.900 $ según la fuente (52.859 $ según CryptoBriefing, 51.375 $ según TheStreet y 51.061 $ según The Coin Republic), su nivel más bajo desde agosto de 2024. La capitalización total de las criptomonedas bajó de los 2 billones de dólares, y ether, Solana y dogecoin también cayeron. La prensa lo relaciona con una advertencia de Washington y de algunas grandes tecnológicas de EE. UU. de que los avances de la IA afectan a la seguridad de parte del cifrado actual; líderes del sector cripto dicen que no hay una amenaza cuántica inmediata para el bitcoin. Los ETF de bitcoin al contado acumulaban además diez sesiones de salidas. Entre las 20:41 y las 20:43 UTC (21:41–21:43 hora europea), gráficos de 4 horas de TradingView mostraban el bitcoin en 52.120,61 $, el ether en 1.604,13 $ y la capitalización total del mercado cripto en unos 1,85 billones de dólares. Las cifras varían según la fuente y cambian rápido: consulta un precio en directo. No es asesoramiento financiero.",
 "url":"https://cryptobriefing.com/bitcoin-plunges-lowest-since-august-2024/","image":"fotos/n/btc-moneda.webp","image_alt":cc1[1] or "Bitcoin coin","image_credit":cc1[0]},
{"cat":"Companies","asset":"NVIDIA","meta":"Dec 3, 2026 · CNBC, NPR, NBC News, The Washington Post",
 "title":"Huang tells the Senate that computers with Nvidia chips are being smuggled into China, and denies his company is responsible",
 "title_es":"Huang dice al Senado que se están colando en China equipos con chips de Nvidia y niega que su empresa sea responsable",
 "text":"Nvidia CEO Jensen Huang testified in public before the Senate Banking Committee on Thursday, December 3, at a hearing on U.S. export controls. He said that computers with Nvidia chips are being smuggled into China — \"Regretfully, I do believe that computers are being smuggled with our chips in it\" — and that no company alone can stop it, but denied that Nvidia is directly responsible. In his written statement he said he did not believe the Singapore-based firm MegaSpeed was diverting chips to China. Senators also pressed him about his ties to Alice Huang and MegaSpeed; he told the committee he never gave her sensitive or confidential information and does not believe she was a Chinese intelligence asset. Senator Elizabeth Warren accused him of repeatedly misleading the public, investors and possibly regulators, and lawmakers from both parties questioned him sharply. The hearing followed closed-door interviews with House committees earlier this week. Nvidia shares were at $149.73 at 3:43 pm ET (20:43 UTC), per a TradingView chart. These are statements made at the hearing, not findings of an investigation.",
 "text_es":"Jensen Huang, consejero delegado de Nvidia, declaró en público ante el Comité Bancario del Senado este jueves 3 de diciembre, en una audiencia sobre los controles a las exportaciones de EE. UU. Dijo que se están colando en China equipos con chips de Nvidia («Lamentablemente, creo que se están contrabandeando ordenadores con nuestros chips») y que ninguna empresa puede frenarlo por sí sola, pero negó que Nvidia sea directamente responsable. En su declaración escrita afirmó que no creía que la firma con sede en Singapur MegaSpeed desviara chips a China. Los senadores le preguntaron también por su relación con Alice Huang y MegaSpeed; dijo al comité que nunca le dio información sensible ni confidencial y que no cree que fuera un activo de inteligencia chino. La senadora Elizabeth Warren le acusó de engañar repetidamente al público, a los inversores y posiblemente a los reguladores, y legisladores de ambos partidos lo interrogaron con dureza. La audiencia siguió a las entrevistas a puerta cerrada con comités de la Cámara de esta semana. Las acciones de Nvidia estaban en 149,73 $ a las 15:43 ET (20:43 UTC), según un gráfico de TradingView. Son declaraciones hechas en la audiencia, no conclusiones de una investigación.",
 "url":"https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html","image":"fotos/n/pantalla-graficos.webp","image_alt":cc2[1] or "Market screens with charts","image_credit":cc2[0]},
]
keep_idx=[0,1,3,7]   # Fed repo, Buffett, Oil/Hormuz, Saylor STRC
assets={0:'FED',1:'BUFFETT',3:'OIL',7:'STRATEGY'}
old_news=[]
for i in keep_idx:
    x=dict(d['news'][i]); x['asset']=assets[i]; old_news.append(x)
removed=[d['news'][i]['title'][:60] for i in range(len(d['news'])) if i not in keep_idx]
d['news']=[new[0],ANTH,new[1]]+old_news
d['liquidity']={}
h=d['headline']
for k_ in [k for k in h if re.search(r'_(fr|it|pt|zh|ko)$',k)]: del h[k_]
h['label']='🚨 Thu Dec 3 · Crypto sell-off & Huang hearing'; h['label_es']='🚨 Jue 3 dic · Desplome cripto y comparecencia de Huang'
h['text']='• Bitcoin plunged as much as about 14% on Thursday, to reported lows near $51,000–52,900 depending on the source, its lowest since August 2024; the whole crypto market fell below $2 trillion.\n• Coverage ties the drop to a warning from Washington and some large US tech companies about AI and encryption; Anthropic’s four theoretical lattice-cryptography papers (Nov 30) were rated “galactic” by reviewers, with no practical impact today, and crypto leaders see no immediate quantum threat to Bitcoin.\n• Nvidia CEO Jensen Huang told the Senate Banking Committee that computers with Nvidia chips are being smuggled into China, while denying his company is responsible.'
h['text_es']='• El bitcoin se desplomó hasta cerca de un 14 % este jueves, con mínimos de entre unos 51.000 y 52.900 $ según la fuente, su nivel más bajo desde agosto de 2024; todo el mercado cripto cayó por debajo de los 2 billones de dólares.\n• La prensa lo relaciona con una advertencia de Washington y de algunas grandes tecnológicas de EE. UU. sobre la IA y el cifrado; los cuatro artículos teóricos de Anthropic sobre criptografía de retículos (30 nov) fueron calificados de «galácticos» por los revisores, sin impacto práctico hoy, y líderes cripto no ven una amenaza cuántica inmediata para el bitcoin.\n• Jensen Huang, de Nvidia, dijo al Comité Bancario del Senado que se están colando en China equipos con chips de Nvidia, y negó que su empresa sea responsable.'
d['footer']='Stories updated Thu Dec 3, 2026 (evening, European time); each price shows its own source and time. Not financial advice.'
d['footer_es']='Noticias actualizadas el jue 3 dic 2026 (tarde, hora europea); cada precio muestra su fuente y su hora. No es asesoramiento financiero.'
for k_ in ['footer_fr','footer_it','footer_pt','footer_zh','footer_ko']: d.pop(k_,None)
# videos: team video on top, the rest under the arrow
team=[dict(v,pin=True) for v in d['videos'] if v.get('url')=='assets/wallblock-equipo.mp4']
rest=[{k_:v_ for k_,v_ in v.items() if k_!='pin'} for v in d['videos'] if v.get('url')!='assets/wallblock-equipo.mp4']
d['videos']=team+rest
# calendar: drop events from before December
n_cal=len(d['cal']); d['cal']=[e for e in d['cal'] if e.get('date','9999')>='2026-12-01']
_n=len(d['links']); d['links']=[l for l in d['links'] if 'finviz.com/calendar' not in l.get('url','')]; log.append('links finviz calendar %d->%d'%(_n,len(d['links'])))
json.dump(d,open(B+'/content.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('\n'.join(log)); print('index.html',n0,'->',len(t.encode('utf-8')),'| content.json',os.path.getsize(SRC+'/content.json'),'->',os.path.getsize(B+'/content.json'),'| cal',n_cal,'->',len(d['cal']))
print('removed news:',removed); print('credits:',cc1,cc2)
print('team video entry in old list:',len(team))
