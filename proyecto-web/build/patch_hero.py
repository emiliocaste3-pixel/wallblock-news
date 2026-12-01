# A slot for the photo of the most important story (the first one): it shows the `image` of the first story, big, with its headline;
# visitors see it only when the photo exists; the owner sees a dashed "upload" slot and a change-photo button.
# The two top videos (Breaking News and the team) become small. Runs after patch_lq2.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:100]); s=s.replace(old,new)

rep(r'function safeUrl(u){u=String(u||"").trim();return /^(https?:\/\/|\/_blob\/|assets\/)/i.test(u)?u:""}',r'function safeUrl(u){u=String(u||"").trim();return /^(https?:\/\/|\/_blob\/|assets\/|fotos\/)/i.test(u)?u:""}')
CSS='''
/* ---- top story photo slot; small top videos ---- */
.topph{margin:0 0 10px}
.topph[hidden]{display:none}
.tph{display:block;position:relative;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:var(--card);text-decoration:none;color:var(--text);margin:0}
.tph img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.tphart{aspect-ratio:16/9;background:#03090a}
.tphart svg{display:block;width:100%;height:100%}
.tph figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 14px 12px;background:linear-gradient(0deg,rgba(0,0,0,.88),rgba(0,0,0,0));font:700 1rem/1.25 "Poppins","Poppins Fallback",system-ui,sans-serif;color:#fff}
.tph figcaption .frk{display:inline-block;margin:0 0 6px;font-size:.62rem}
.tph.ph{display:grid;place-items:center;align-content:center;gap:6px;text-align:center;aspect-ratio:16/9;border:2px dashed var(--accent);color:var(--accent);cursor:pointer;font:700 .9rem/1.3 system-ui,sans-serif;padding:14px}
.tph.ph small{color:var(--muted);font-weight:600}
.tphc{position:absolute;top:8px;right:8px;z-index:3;cursor:pointer}
@media(min-width:700px){
 .lead{grid-template-areas:"l p" "l t" "l w";grid-template-rows:auto auto minmax(0,1fr)}
 .lead>#topph{grid-area:p}
 .topv{grid-template-columns:repeat(2,minmax(0,168px));justify-content:start}
}
@media(max-width:699px){#topph{order:2}.tvc{flex:0 0 46%}}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== top story photo slot ===== */
var HRT={en:{u:"Upload the photo of the top story",h:"It appears here, big, with the headline",c:"Change photo",n:"No image storage in this view: paste an image link in the story"},es:{u:"Sube la foto de la noticia principal",h:"Aparecerá aquí, grande, con el titular",c:"Cambiar foto",n:"Aquí no se pueden subir imágenes: pega un enlace de imagen en la noticia"},fr:{u:"Ajoutez la photo de l’actualité principale",h:"Elle s’affichera ici, en grand, avec le titre",c:"Changer la photo",n:"Pas de téléversement ici : collez un lien d’image dans l’actualité"},it:{u:"Carica la foto della notizia principale",h:"Apparirà qui, grande, con il titolo",c:"Cambia foto",n:"Qui non si possono caricare immagini: incolla un link nella notizia"},pt:{u:"Carregue a foto da notícia principal",h:"Aparecerá aqui, grande, com o título",c:"Mudar foto",n:"Aqui não se podem carregar imagens: cole um link de imagem na notícia"},zh:{u:"上传头条新闻的照片",h:"将在此处以大图和标题显示",c:"更换照片",n:"此视图不能上传图片：请在新闻中粘贴图片链接"},ko:{u:"주요 뉴스 사진 올리기",h:"제목과 함께 여기에 크게 표시됩니다",c:"사진 변경",n:"여기서는 업로드할 수 없습니다. 기사에 이미지 링크를 붙여 넣으세요"}};
function hrt(k){var d=HRT[typeof LANG!=="undefined"?LANG:"en"]||HRT.en;return d[k]||HRT.en[k]}
function heroSync(){var ld=document.querySelector(".lead");if(!ld||typeof S==="undefined"||!S||!S.news||!S.news.length)return;
 var el=document.getElementById("topph");if(!el){el=document.createElement("section");el.id="topph";el.className="topph";ld.insertAdjacentElement("afterbegin",el)}
 var x=S.news[0],im=safeUrl(x.image),ow=typeof canEdit!=="undefined"&&canEdit,ca=ow&&typeof CAP!=="undefined"&&CAP.assets;
 var sig=(typeof LANG!=="undefined"?LANG:"en")+"|"+(im||"")+"|"+ow+"|"+ca+"|"+LG(x,"title");if(el.dataset.sig===sig)return;el.dataset.sig=sig;
 var up=ca?'<input type="file" accept="image/png,image/jpeg,image/webp" data-nimg="0" aria-label="'+esc(hrt("u"))+'" hidden>':'';
 var sl=typeof slugOf==="function"?slugOf(0):"",pic=im?'<img src="'+esc(im)+'" alt="'+esc(x.image_alt||"")+'" loading="eager" decoding="async">':(typeof storyArt==="function"?'<div class="tphart">'+storyArt(x,"h")+'</div>':"");
 if(pic){el.hidden=false;el.innerHTML='<figure class="tph"><a href="#n-'+esc(sl)+'" style="display:block;color:inherit;text-decoration:none">'+pic+'<figcaption><span class="frk">'+esc(frt("top"))+'</span><br>'+esc(LG(x,"title"))+'</figcaption></a>'+(ca?'<label class="tab tphc">🖼 '+esc(hrt("c"))+up+'</label>':'')+'</figure>'}
 else if(ow){el.hidden=false;el.innerHTML=ca?'<label class="tph ph"><span>🖼 '+esc(hrt("u"))+'</span><small>'+esc(hrt("h"))+'</small>'+up+'</label>':'<div class="tph ph"><span>🖼 '+esc(hrt("u"))+'</span><small>'+esc(hrt("n"))+'</small></div>'}
 else{el.hidden=true;el.innerHTML=""}}
(function(){try{if(typeof renderAll==="function"){var _raH=renderAll;renderAll=function(){var r=_raH.apply(this,arguments);try{heroSync()}catch(e){}return r}}}catch(e){}
 var n=0,t=setInterval(function(){n++;try{heroSync()}catch(e){}if(n>40||document.getElementById("topph"))clearInterval(t)},200)})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('hero patch OK',len(s))
