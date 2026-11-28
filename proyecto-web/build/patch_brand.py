# New logo in the header + QR row under "Meet the team" (web QR and TikTok QR on computers; buttons on phones).
# Runs after patch_wallie.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:110]); s=s.replace(old,new)

# header logo: the gold circle replaces the blue "WB" square
rep('<img src="assets/1398b903bfbd461295a3962cb9373263.png" alt="" width="44" height="44" style="border-radius:10px;flex:0 0 auto">',
    '<img src="assets/logo-wallblock.png" alt="WallBlock News" width="54" height="54" style="border-radius:50%;flex:0 0 auto">')
rep('header.top img{width:34px!important;height:34px!important}','header.top img{width:42px!important;height:42px!important}')

CSS='''
/* ---- new logo, footer blocks and the QR row ---- */
header.top img{width:62px!important;height:62px!important;border-radius:50%!important;box-shadow:0 6px 18px -8px rgba(0,0,0,.7)!important}
@media(max-width:560px){header.top img{width:46px!important;height:46px!important}}
@media(min-width:1024px){#foot,#sitefoot{grid-column:1}}
.qrr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0 0 14px}
.qrc{display:grid;grid-template-columns:minmax(0,1fr);gap:5px;justify-items:start;align-content:start;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;min-width:0;box-shadow:0 14px 34px -26px rgba(0,0,0,.7)}
.qrc img{width:96px;height:96px;border-radius:10px;background:#fff;padding:5px;display:block;margin-bottom:4px}
.qrc h3{margin:0;font:800 .98rem/1.25 "Poppins","Poppins Fallback",system-ui,sans-serif}
.qrc .th{color:var(--accent);font-weight:800;font-size:.84rem;margin:0}
.qrc p{margin:0;color:var(--muted);font-size:.78rem;line-height:1.4}
.qrc .tab{text-decoration:none;display:inline-flex;justify-self:start;margin-top:4px;font-size:.82rem}
@media(max-width:1023px){.qrc{padding:10px 12px}.qrc img,.qrc p{display:none}.qrc .th{display:none}.qrc h3{font-size:.86rem}}
@media(max-width:700px){.qrr{grid-template-columns:1fr}}
html.wb-loading #qrrow{visibility:hidden}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== QR row: take the web with you + TikTok ===== */
var QRT={
en:{wh:"Take WallBlock with you",wp:"Scan the code with your phone to open the free web, then add it to your home screen.",wb:"📱 Install on your phone",ih:"Install WallBlock",it:"iPhone: tap Share, then Add to Home Screen. Android: open the browser menu (⋮), then Install app or Add to Home screen. Computer: use the install icon in the address bar of Chrome or Edge.",th:"Follow us on TikTok",tp:"Scan the code with your phone or open the profile.",tb:"Open TikTok ↗",gh:"Find us on Telegram",gb:"Open Telegram ↗",cl:"Close"},
es:{wh:"Llévate WallBlock contigo",wp:"Escanea el código con tu móvil para abrir la web gratis y añádela a tu pantalla de inicio.",wb:"📱 Instalar en el móvil",ih:"Instalar WallBlock",it:"iPhone: toca Compartir y luego Añadir a pantalla de inicio. Android: abre el menú del navegador (⋮) y elige Instalar app o Añadir a pantalla de inicio. Ordenador: usa el icono de instalar en la barra de direcciones de Chrome o Edge.",th:"Síguenos en TikTok",tp:"Escanea el código con tu móvil o abre el perfil.",tb:"Abrir TikTok ↗",gh:"Encuéntranos en Telegram",gb:"Abrir Telegram ↗",cl:"Cerrar"},
fr:{wh:"Emportez WallBlock avec vous",wp:"Scannez le code avec votre téléphone pour ouvrir le site gratuit, puis ajoutez-le à l’écran d’accueil.",wb:"📱 Installer sur le téléphone",ih:"Installer WallBlock",it:"iPhone : touchez Partager puis Sur l’écran d’accueil. Android : ouvrez le menu du navigateur (⋮) puis Installer l’application ou Ajouter à l’écran d’accueil. Ordinateur : utilisez l’icône d’installation dans la barre d’adresse de Chrome ou Edge.",th:"Suivez-nous sur TikTok",tp:"Scannez le code avec votre téléphone ou ouvrez le profil.",tb:"Ouvrir TikTok ↗",gh:"Retrouvez-nous sur Telegram",gb:"Ouvrir Telegram ↗",cl:"Fermer"},
it:{wh:"Porta WallBlock con te",wp:"Inquadra il codice con il telefono per aprire il sito gratuito, poi aggiungilo alla schermata Home.",wb:"📱 Installa sul telefono",ih:"Installa WallBlock",it:"iPhone: tocca Condividi, poi Aggiungi alla schermata Home. Android: apri il menu del browser (⋮), poi Installa app o Aggiungi a schermata Home. Computer: usa l’icona di installazione nella barra degli indirizzi di Chrome o Edge.",th:"Seguici su TikTok",tp:"Inquadra il codice con il telefono o apri il profilo.",tb:"Apri TikTok ↗",gh:"Trovaci su Telegram",gb:"Apri Telegram ↗",cl:"Chiudi"},
pt:{wh:"Leve a WallBlock consigo",wp:"Leia o código com o telemóvel para abrir o site gratuito e adicione-o ao ecrã principal.",wb:"📱 Instalar no telemóvel",ih:"Instalar a WallBlock",it:"iPhone: toque em Partilhar e depois em Adicionar ao ecrã principal. Android: abra o menu do navegador (⋮) e escolha Instalar app ou Adicionar ao ecrã principal. Computador: use o ícone de instalação na barra de endereços do Chrome ou do Edge.",th:"Siga-nos no TikTok",tp:"Leia o código com o telemóvel ou abra o perfil.",tb:"Abrir o TikTok ↗",gh:"Encontre-nos no Telegram",gb:"Abrir o Telegram ↗",cl:"Fechar"},
zh:{wh:"随身携带 WallBlock",wp:"用手机扫描二维码打开免费网站，再添加到主屏幕。",wb:"📱 安装到手机",ih:"安装 WallBlock",it:"iPhone：点按“分享”，再选“添加到主屏幕”。安卓：打开浏览器菜单（⋮），选择“安装应用”或“添加到主屏幕”。电脑：使用 Chrome 或 Edge 地址栏中的安装图标。",th:"在 TikTok 关注我们",tp:"用手机扫描二维码，或直接打开主页。",tb:"打开 TikTok ↗",gh:"在 Telegram 上找到我们",gb:"打开 Telegram ↗",cl:"关闭"},
ko:{wh:"WallBlock을 가지고 다니세요",wp:"휴대폰으로 코드를 스캔해 무료 웹사이트를 열고 홈 화면에 추가하세요.",wb:"📱 휴대폰에 설치",ih:"WallBlock 설치",it:"iPhone: 공유를 누른 뒤 홈 화면에 추가를 선택하세요. 안드로이드: 브라우저 메뉴(⋮)에서 앱 설치 또는 홈 화면에 추가를 선택하세요. 컴퓨터: Chrome이나 Edge 주소창의 설치 아이콘을 사용하세요.",th:"TikTok에서 팔로우하세요",tp:"휴대폰으로 코드를 스캔하거나 프로필을 여세요.",tb:"TikTok 열기 ↗",gh:"Telegram에서 만나요",gb:"Telegram 열기 ↗",cl:"닫기"}};
function qrt(k){var d=QRT[typeof LANG!=="undefined"?LANG:"en"]||QRT.en;return d[k]||QRT.en[k]}
function qrSync(){var t=$("team");if(!t)return;var el=$("qrrow");if(!el){el=document.createElement("section");el.id="qrrow";el.className="qrr";el.setAttribute("aria-label","QR");t.insertAdjacentElement("afterend",el)}
 var sig=(typeof LANG!=="undefined"?LANG:"en");if(el.dataset.sig===sig)return;el.dataset.sig=sig;
 el.innerHTML='<div class="qrc"><img src="assets/qr-web.png" alt="QR" width="104" height="104" loading="lazy"><h3>'+esc(qrt("wh"))+'</h3><p>'+esc(qrt("wp"))+'</p><button type="button" class="tab pri" id="qrinst">'+esc(qrt("wb"))+'</button></div>'
  +'<div class="qrc"><img src="assets/tiktok-qr.png" alt="TikTok @wallblock.wallie" width="104" height="104" loading="lazy"><h3>'+esc(qrt("th"))+'</h3><p class="th">@wallblock.wallie</p><a class="tab pri" href="https://www.tiktok.com/@wallblock.wallie" target="_blank" rel="noopener noreferrer">'+esc(qrt("tb"))+'</a></div>'
  +'<div class="qrc"><img src="assets/telegram-qr.png" alt="Telegram @emiwalliebot" width="96" height="96" loading="lazy"><h3>'+esc(qrt("gh"))+'</h3><p class="th">@emiwalliebot</p><a class="tab pri" href="https://t.me/emiwalliebot" target="_blank" rel="noopener noreferrer">'+(typeof soIcon==="function"?soIcon("Telegram"):"")+esc(qrt("gb"))+'</a></div>';
 var b=$("qrinst");if(b)b.onclick=function(){$("tour").innerHTML='<div class="legal"><h2>'+esc(qrt("ih"))+'</h2><p>'+esc(qrt("it"))+'</p></div><button class="tab" id="skip" style="margin-top:12px">'+esc(qrt("cl"))+'</button>';$("skip").onclick=closeTour;clearInterval(tm);ovOpen()}}
(function(){try{if(typeof renderAll==="function"){var _raQ=renderAll;renderAll=function(){var r=_raQ.apply(this,arguments);try{qrSync()}catch(e){}return r}}}catch(e){}
 var n=0,t=setInterval(function(){n++;try{qrSync()}catch(e){}if(n>30||$("qrrow"))clearInterval(t)},200)})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('brand + qr patch OK',len(s))
