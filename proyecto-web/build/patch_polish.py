# 1) Purple/violet icons and tags become black with fluorescent green (the Neon line of the site).
# 2) Tall images (infographics) are shown whole instead of cropped.
# 3) Safety net for the owner: photos added in the editor are kept as a draft in the browser; if the page reloads before
#    "Save & publish" (for example after a conflict), a Restore button brings them back.
# Runs after patch_hero.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:100]); s=s.replace(old,new)

G='#39ff14'
# ETFs label colour (cards and front rows), incl. the blue/emerald overrides
rep('.card[data-cat="ETFs"]{--cc:#b48cff}','.card[data-cat="ETFs"]{--cc:'+G+'}')
rep('.fr[data-cat="ETFs"]{--cc:#b48cff}','.fr[data-cat="ETFs"]{--cc:'+G+'}')
rep('{--cc:#6b3fd1}','{--cc:'+G+'}',2)
# Official chips: FOMC was violet, and the fallback colour
rep('c:"#9b8cff"','c:"'+G+'"')
rep('o.c||"#b48cff"','o.c||"'+G+'"',3)
# calendar: Fed type dot (violet) and Growth (green would clash) ; date tile black with green
rep('Fed:"#a855f7"','Fed:"'+G+'"')
rep('Growth:"#22c55e"','Growth:"#facc15"')
rep('background:linear-gradient(160deg,#8b5cf6,#5b21b6);color:#fff;padding:5px 0','background:#02070a;border:2px solid var(--accent);color:var(--accent);padding:3px 0;box-shadow:0 0 12px -5px var(--accent)')

CSS='''
/* ---- tall images shown whole; draft bar ---- */
.frt img.tall,.tph img.tall{object-fit:contain!important;background:#02070a}
.draftbar{position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:70;display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:center;max-width:calc(100vw - 24px);padding:8px 12px;border-radius:12px;background:var(--card);border:2px solid var(--accent);color:var(--text);font:600 .84rem system-ui,sans-serif;box-shadow:0 12px 30px -10px rgba(0,0,0,.7)}
.draftbar .tab{margin:0}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== tall images whole; owner photo draft ===== */
document.addEventListener("load",function(e){var t=e.target;if(t&&t.tagName==="IMG"&&t.naturalHeight>t.naturalWidth*1.1&&t.closest&&t.closest(".frt,.tph"))t.classList.add("tall")},true);
(function(){var K="wb_draft_imgs";
 function snap(){try{if(typeof S==="undefined"||!S||!S.news)return;var a=[];S.news.forEach(function(n){if(n.image&&String(n.image).indexOf("/_blob/")===0)a.push([n.title,n.image,n.image_alt||"",n.image_credit||""])});if(a.length)localStorage.setItem(K,JSON.stringify({t:Date.now(),a:a}));else localStorage.removeItem(K)}catch(e){}}
 try{var _sd=setDirty;setDirty=function(v){var r=_sd.apply(this,arguments);if(v)snap();return r}}catch(e){}
 function offer(){var raw,d;try{raw=localStorage.getItem(K);if(!raw)return;d=JSON.parse(raw)}catch(e){return}
  var m=(d.a||[]).filter(function(r){return S.news.some(function(n){return n.title===r[0]&&!n.image})});if(!m.length)return;
  var b=document.createElement("div");b.className="draftbar";b.setAttribute("role","alert");
  b.innerHTML='<span>🖼 '+m.length+(m.length===1?' photo':' photos')+' from your last unsaved edit can be restored.</span><button class="tab pri" type="button">Restore</button><button class="tab" type="button">Dismiss</button>';
  var bt=b.querySelectorAll("button");
  bt[0].onclick=function(){m.forEach(function(r){S.news.forEach(function(n){if(n.title===r[0]&&!n.image){n.image=r[1];if(r[2])n.image_alt=r[2];if(r[3])n.image_credit=r[3]}})});setDirty(true);try{renderAll();if(document.getElementById("ed").classList.contains("on"))edRender()}catch(e){}toast("Photos restored. Press Save & publish to keep them.",6000);b.remove()};
  bt[1].onclick=function(){try{localStorage.removeItem(K)}catch(e){}b.remove()};
  document.body.appendChild(b)}
 var n=0,t=setInterval(function(){n++;if(typeof canEdit!=="undefined"&&canEdit&&typeof S!=="undefined"&&S&&S.news&&S.news.length){clearInterval(t);offer()}else if(n>60)clearInterval(t)},500)})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('polish patch OK',len(s))
