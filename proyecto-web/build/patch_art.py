# "Videos of the day" shelf + articles (image, full text, source link) + owner quick-add (runs after patch_sub.py, edits host_index_final.html in place)
import re
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:100]); s=s.replace(old,new)

# 1) labels: "Featured videos" -> "Videos of the day"; the shelf shows the newest 6
rep('fv:{en:"Featured videos",es:"Vídeos destacados",fr:"Vidéos à la une",it:"Video in evidenza",pt:"Vídeos em destaque",zh:"精选视频",ko:"추천 영상"}',
    'fv:{en:"Videos of the day",es:"Vídeos del día",fr:"Vidéos du jour",it:"Video del giorno",pt:"Vídeos do dia",zh:"今日视频",ko:"오늘의 영상"}')
m=re.search(r'fv_up:\{[^}]*\}',s); assert m
blk=m.group(0); blk2=re.sub(r'(?<![\d.])3(?![\d.])','6',blk)
print('fv_up digits changed:',blk!=blk2); s=s.replace(blk,blk2)
rep('.slice(0,3-vp.length))','.slice(0,6-vp.length))')

# 2) shelf CSS
CSS='''
/* ---- videos of the day: one shelf, every card the same height ---- */
.fv2,.fv2:has(> .fvc:only-child){display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;padding:2px 2px 8px;align-items:flex-start;grid-template-columns:none}
.fvc{flex:0 0 auto;width:auto;max-width:100%;scroll-snap-align:start;display:flex;flex-direction:column}
.fvc video,.fvc.vp video,.fvc video.vp{height:250px;width:auto;max-width:none;aspect-ratio:16/9;object-fit:cover}
.fvc.vp video,.fvc video.vp{aspect-ratio:9/16;object-fit:contain}
.fvc figcaption{width:0;min-width:100%;overflow-wrap:anywhere}
@media(max-width:700px){.fvc video,.fvc.vp video,.fvc video.vp{height:190px}}
/* ---- articles ---- */
.nbody{margin-top:8px}.nbody summary{cursor:pointer;font-weight:700;color:var(--accent);list-style:none}.nbody summary::-webkit-details-marker{display:none}
.nbody summary::after{content:" ▾"}.nbody[open] summary::after{content:" ▴"}
.nbody .nbt{margin-top:8px;display:grid;gap:10px}.nbody .nbt p{margin:0;line-height:1.65;color:var(--text);font-size:.95rem}
.nsrc{display:inline-block;margin-top:8px;font-size:.82rem;color:var(--muted);text-underline-offset:3px}
/* ---- owner quick add ---- */
.qadd{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 12px;padding:10px 12px;border:1px dashed var(--line);border-radius:14px}
.qadd small{color:var(--muted);flex:1 1 200px}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

# 3) news cards: optional full article and source link
m=re.search(r"\+'</p></div>'\}\);\s*var el=\$\(\"list\"\);el\.innerHTML=n\?h:",s)
assert m and len(re.findall(r"\+'</p></div>'\}\);\s*var el=\$\(\"list\"\);el\.innerHTML=n\?h:",s))==1
ADD="""+'</p>'+(x.body?'<details class="nbody"><summary>'+esc(nat("rd"))+'</summary><div class="nbt">'+String(LG(x,"body")).split(/\\n{2,}/).map(function(t){return '<p>'+esc(t.trim())+'</p>'}).join("")+'</div></details>':"")+(safeUrl(x.url)&&/^https:/i.test(x.url)?'<a class="nsrc" href="'+esc(x.url)+'" target="_blank" rel="noopener noreferrer">'+esc(nat("sr"))+' ↗</a>':"")+'</div>'});\n var el=$("list");el.innerHTML=n?h:"""
s=s[:m.start()]+ADD+s[m.end():]

# 4) editor: News tab gets image, source link and full article
rep('inp("news."+i+".text","Summary",x.text,"area")+acts("news",i,S.news.length)',
    'inp("news."+i+".text","Summary",x.text,"area")+newsExtra(i,x)+acts("news",i,S.news.length)')

JS=r'''
/* ===== articles + videos of the day: owner tools ===== */
var NAT={en:{rd:"Read the full article",sr:"Source"},es:{rd:"Leer el artículo completo",sr:"Fuente"},fr:{rd:"Lire l’article complet",sr:"Source"},it:{rd:"Leggi l’articolo completo",sr:"Fonte"},pt:{rd:"Ler o artigo completo",sr:"Fonte"},zh:{rd:"阅读全文",sr:"来源"},ko:{rd:"기사 전문 보기",sr:"출처"}};
function nat(k){var d=NAT[typeof LANG!=="undefined"?LANG:"en"]||NAT.en;return d[k]||NAT.en[k]}
function newsExtra(i,x){var P="news."+i+".",img=safeUrl(x.image);
 return inp(P+"title_es","Title in Spanish (optional)",x.title_es||"")+inp(P+"text_es","Summary in Spanish (optional)",x.text_es||"","area")
  +inp(P+"url","Source link (optional, https://…)",x.url||"")
  +inp(P+"body","Full article (optional). Leave a blank line between paragraphs.",x.body||"","area")
  +inp(P+"image","Image link (or upload one below)",x.image||"")
  +(CAP.assets?'<label>Upload an image</label><input type="file" accept="image/png,image/jpeg,image/webp" data-nimg="'+i+'" aria-label="Upload an image">':'<p class="hint" style="margin:4px 0 0">Uploading is not available in this view. You can still paste an image link.</p>')
  +(img?'<img class="thumb" src="'+esc(img)+'" alt="" style="max-width:220px;border-radius:10px;margin-top:8px">':'')
  +(x.image?inp(P+"image_alt","Image description (for screen readers)",x.image_alt||"")+inp(P+"image_credit","Image credit (e.g. photographer or agency)",x.image_credit||""):"")}
document.addEventListener("change",async function(e){var f=e.target;if(!f||!f.matches||!f.matches("[data-nimg]"))return;var i=+f.dataset.nimg,file=f.files&&f.files[0];if(!file||!CAP.assets||!S.news[i])return;
 if(file.size>8*1024*1024){toast("That image is over 8 MB. Please use a smaller one.",5000);return}
 try{var r=await CAP.assets.upload(file);S.news[i].image=r.url;setDirty(true);edRender();renderAll();toast("Image added. Press Save & publish to keep it.",4500)}catch(err){toast("Upload failed"+(err&&err.message?": "+err.message:"")+".",5000)}},true);
/* quick add bar above the news list (owner only) */
function qaddMount(){var tabs=$("tabs");if(!tabs||$("qadd"))return;var d=document.createElement("div");d.id="qadd";d.className="qadd";d.hidden=true;
 d.innerHTML='<button type="button" class="tab pri" data-qa="story">＋ Add a story</button><button type="button" class="tab" data-qa="video">＋ Add a video of the day</button><small>Only you see this. Stories go to the top of the news list; videos go to the shelf above.</small>';
 tabs.parentNode.insertBefore(d,tabs);
 d.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-qa]");if(!b)return;
  if(b.dataset.qa==="story"){var dt=new Date().toLocaleDateString("en-US",{month:"short",day:"numeric",year:"numeric"});S.news.unshift({cat:"Wall Street",meta:dt+" · Source name",title:"New story",text:""});setDirty(true);edTab="News";renderAll();$("edit").click();toast("A blank story is at the top. Fill it in, then Save & publish.",5000)}
  else{var el=document.querySelector(".fvb label[for=vup2]");if(el){el.scrollIntoView({block:"center"});el.click()}else{edTab="Videos";$("edit").click()}}})}
function qaddSync(){qaddMount();var q=$("qadd");if(q)q.hidden=!(typeof canEdit!=="undefined"&&canEdit)}
/* canEdit is answered after the first paint: draw once more when it turns true so the owner tools appear */
(function(){var n=0,a=false,b=false,t=setInterval(function(){n++;var ce=typeof canEdit!=="undefined"&&canEdit;
 if(ce&&!a){a=true;qaddSync();try{renderAll()}catch(e){}}
 if(ce&&!b&&typeof CAP!=="undefined"&&CAP.assets){b=true;try{renderAll()}catch(e){}}
 if(n>60||(a&&b))clearInterval(t)},400)})();
(function(){try{if(typeof renderAll==="function"){var _raA=renderAll;renderAll=function(){var r=_raA.apply(this,arguments);qaddSync();return r}}}catch(e){}})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('articles patch OK',len(s))
