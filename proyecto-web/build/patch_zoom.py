# "Enlarge": a ⤢ button on every small video (top strip and videos of the day) and a tap on a news photo
# open it big, over the page. Runs after patch_social.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:120]); s=s.replace(old,new)

CSS='''
/* ---- enlarge videos and photos ---- */
.tvc,.fvc{position:relative}
.vbx{position:absolute;top:8px;right:8px;z-index:3;width:32px;height:32px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:rgba(0,0,0,.55);color:#fff;font:700 16px/1 system-ui,sans-serif;display:grid;place-items:center;cursor:pointer;padding:0;backdrop-filter:blur(4px)}
.vbx:hover,.vbx:focus-visible{background:var(--accent);color:var(--on);border-color:var(--accent)}
img.nimg{cursor:zoom-in}
#bigbox{position:fixed;inset:0;z-index:100000;background:rgba(0,0,0,.96);display:flex;align-items:center;justify-content:center;padding:max(16px,env(safe-area-inset-top)) 12px max(16px,env(safe-area-inset-bottom))}
#bigbox[hidden]{display:none}
#bigbox .bbc{max-width:100%;max-height:100%;display:flex;align-items:center;justify-content:center}
#bigbox video,#bigbox img{max-width:96vw;max-height:86vh;width:auto;height:auto;border-radius:10px;background:#000;display:block}
#bigbox video{min-width:min(96vw,640px)}
#bigbox .bbx{position:absolute;top:max(12px,env(safe-area-inset-top));right:12px;width:42px;height:42px;border-radius:50%;border:1px solid rgba(255,255,255,.4);background:rgba(0,0,0,.6);color:#fff;font:700 20px/1 system-ui,sans-serif;cursor:pointer;display:grid;place-items:center}
#bigbox .bbx:hover,#bigbox .bbx:focus-visible{background:var(--accent);color:var(--on)}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== enlarge videos and photos ===== */
var BGT={en:{en:"Enlarge",cl:"Close"},es:{en:"Ampliar",cl:"Cerrar"},fr:{en:"Agrandir",cl:"Fermer"},it:{en:"Ingrandisci",cl:"Chiudi"},pt:{en:"Ampliar",cl:"Fechar"},zh:{en:"放大",cl:"关闭"},ko:{en:"크게 보기",cl:"닫기"}};
function bgt(k){var d=BGT[typeof LANG!=="undefined"?LANG:"en"]||BGT.en;return d[k]||BGT.en[k]}
var bigFrom=null;
function bigBox(){var b=document.getElementById("bigbox");if(b)return b;b=document.createElement("div");b.id="bigbox";b.hidden=true;b.setAttribute("role","dialog");b.setAttribute("aria-modal","true");
 b.innerHTML='<button type="button" class="bbx" aria-label="Close">✕</button><div class="bbc"></div>';document.body.appendChild(b);
 b.addEventListener("click",function(e){if(e.target===b||e.target.closest(".bbx"))bigClose()});return b}
function bigClose(){var b=document.getElementById("bigbox");if(!b||b.hidden)return;var v=b.querySelector("video");if(v){try{v.pause()}catch(e){}}b.querySelector(".bbc").innerHTML="";b.hidden=true;document.documentElement.style.overflow="";if(bigFrom){try{bigFrom.focus()}catch(e){}bigFrom=null}}
function bigOpen(kind,src,poster,t,from){var b=bigBox();bigFrom=from||null;b.querySelector(".bbx").setAttribute("aria-label",bgt("cl"));var c=b.querySelector(".bbc");
 if(kind==="video"){c.innerHTML='<video controls autoplay playsinline src="'+esc(src)+'"'+(poster?' poster="'+esc(poster)+'"':'')+'></video>';var v=c.firstChild;if(t>0)v.addEventListener("loadedmetadata",function(){try{v.currentTime=t}catch(e){}},{once:true});var pr=v.play();if(pr&&pr.catch)pr.catch(function(){})}
 else c.innerHTML='<img src="'+esc(src)+'" alt="">';
 b.hidden=false;document.documentElement.style.overflow="hidden";b.querySelector(".bbx").focus()}
function bigSync(){document.querySelectorAll(".tvc,.fvc").forEach(function(f){if(f.querySelector(".vbx"))return;var v=f.querySelector("video");if(!v)return;
  var x=document.createElement("button");x.type="button";x.className="vbx";x.textContent="⤢";x.setAttribute("aria-label",bgt("en"));x.title=bgt("en");f.appendChild(x)});
 document.querySelectorAll(".vbx").forEach(function(x){x.setAttribute("aria-label",bgt("en"));x.title=bgt("en")})}
document.addEventListener("click",function(e){var x=e.target.closest&&e.target.closest(".vbx");
 if(x){var f=x.closest("figure,.fvc,.tvc"),v=f&&f.querySelector("video");if(v){var s=v.currentSrc||v.getAttribute("src"),t=v.currentTime||0;try{v.pause()}catch(_){}bigOpen("video",s,v.getAttribute("poster"),t,x)}return}
 var im=e.target.closest&&e.target.closest("img.nimg");if(im&&im.getAttribute("src")){bigOpen("img",im.getAttribute("src"),null,0,im)}},true);
document.addEventListener("keydown",function(e){if(e.key==="Escape")bigClose()});
(function(){var tmr=0,mo=new MutationObserver(function(){clearTimeout(tmr);tmr=setTimeout(bigSync,120)});mo.observe(document.body,{childList:true,subtree:true});bigSync()})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('zoom patch OK',len(s))
