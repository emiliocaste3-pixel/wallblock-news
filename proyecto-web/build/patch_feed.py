# Front page: the news as rows with a photo (or a WallBlock mascot tile) on the left, headline, date and category;
# the first story is featured; small videos next to it; owner buttons on each story (photo, make first, edit).
# Runs after patch_theme.py, edits build/host_index_final.html in place (not idempotent on its own).
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:120]); s=s.replace(old,new)

# 1) the small videos live inside the lead section, next to the news
rep('bk.insertAdjacentElement("afterend",el)}\n var va=(S.videos',
    'var ld=document.querySelector(".lead");if(ld)ld.insertAdjacentElement("afterbegin",el);else bk.insertAdjacentElement("afterend",el)}\n var va=(S.videos')
# 2) the Latest news block shows 7 stories and is redrawn by frontRows()
rep('var rows=S.news.slice(0,6).map(function(x,i){','var rows=S.news.slice(0,7).map(function(x,i){')
rep("""h.innerHTML='<div class="wb4-h"><h2>'+escH(V("latest"))+'</h2><button type="button" class="wb4-all">'+escH(V("all"))+' →</button></div><ol>'+rows+'</ol>';""",
    """h.innerHTML='<div class="wb4-h"><h2>'+escH(V("latest"))+'</h2><button type="button" class="wb4-all">'+escH(V("all"))+' →</button></div><ol>'+rows+'</ol>';
  if(typeof frontRows==="function"){try{frontRows(h)}catch(e){}}""")
# 3) editor: choose the mascot used when a story has no photo
rep('+inp(P+"image","Image link (or upload one below)",x.image||"")',
    '+inp(P+"image","Image link (or upload one below)",x.image||"")+sel(P+"mood","Mascot when there is no photo",x.mood||"Auto",["Auto","Wallie","Bullish","Bearish"])')

CSS='''
/* ---- front page: stories with photos, small videos ---- */
.fp{display:block}
.fr{position:relative;--cc:var(--accent)}
.fr+.fr{border-top:1px solid var(--line)}
.fr[data-cat="Wall Street"]{--cc:#e3b341}.fr[data-cat="US Politics"]{--cc:#6aa5ff}.fr[data-cat="Asia"]{--cc:#ff6b81}.fr[data-cat="Crypto"]{--cc:#f7931a}
.fr[data-cat="ETFs"]{--cc:#b48cff}.fr[data-cat="Macro"]{--cc:#35c4c4}.fr[data-cat="Commodities"]{--cc:#d29a5a}.fr[data-cat="Companies"]{--cc:#5ccb8f}
:root[data-p="blue"] .fr[data-cat="Wall Street"],:root[data-p="emerald"] .fr[data-cat="Wall Street"]{--cc:#7a5500}
:root[data-p="blue"] .fr[data-cat="Crypto"],:root[data-p="emerald"] .fr[data-cat="Crypto"]{--cc:#9a4a00}
:root[data-p="blue"] .fr[data-cat="Asia"],:root[data-p="emerald"] .fr[data-cat="Asia"]{--cc:#c0294a}
:root[data-p="blue"] .fr[data-cat="Macro"],:root[data-p="emerald"] .fr[data-cat="Macro"]{--cc:#0d7a7a}
:root[data-p="blue"] .fr[data-cat="Commodities"],:root[data-p="emerald"] .fr[data-cat="Commodities"]{--cc:#8a5a1f}
:root[data-p="blue"] .fr[data-cat="Companies"],:root[data-p="emerald"] .fr[data-cat="Companies"]{--cc:#0a6e45}
:root[data-p="blue"] .fr[data-cat="ETFs"],:root[data-p="emerald"] .fr[data-cat="ETFs"]{--cc:#6b3fd1}
:root[data-p="blue"] .fr[data-cat="US Politics"],:root[data-p="emerald"] .fr[data-cat="US Politics"]{--cc:#1f5bff}
.fp .frl{display:grid;grid-template-columns:minmax(104px,36%) minmax(0,1fr);gap:14px;align-items:center;padding:14px 16px;text-decoration:none;color:var(--text)}
.frt{display:block;aspect-ratio:16/10;border-radius:8px;overflow:hidden;background:var(--bg);min-width:0}
.frt>img{display:block;width:100%;height:100%;object-fit:cover}
.fm{display:grid;place-items:center;width:100%;height:100%;background:radial-gradient(circle at 50% 40%,color-mix(in srgb,var(--accent) 42%,#000) 0,color-mix(in srgb,var(--accent) 12%,#04070b) 72%)}
.frt .fm img{width:52%;height:auto;aspect-ratio:1;object-fit:cover;border-radius:50%;border:2px solid color-mix(in srgb,var(--accent) 75%,#fff);box-shadow:0 10px 26px -10px rgba(0,0,0,.8)}
.frx{display:flex;flex-direction:column;gap:7px;min-width:0}
.frh{font:700 1.08rem/1.28 "Poppins","Poppins Fallback",system-ui,sans-serif;letter-spacing:-.01em;text-wrap:balance}
.fp .frl:hover .frh,.fp .frl:focus-visible .frh{text-decoration:underline;text-underline-offset:4px}
.frm{font:600 .66rem/1.35 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
.frm u{color:var(--cc);text-underline-offset:3px;font-weight:700}
.frk{align-self:flex-start;font-weight:800;font-size:.64rem;letter-spacing:.12em;text-transform:uppercase;color:var(--on);background:var(--accent);border-radius:99px;padding:3px 9px}
.frs{color:var(--muted);font-size:.9rem;line-height:1.5;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.fp .fr.feat .frl{grid-template-columns:minmax(0,38%) minmax(0,1fr);gap:18px;padding:16px}
.fp .fr.feat .frh{font-size:1.4rem;line-height:1.2}
.fp .fr.feat .frt{aspect-ratio:16/10}
@media(max-width:560px){.fp .fr.feat .frl{grid-template-columns:minmax(104px,40%) minmax(0,1fr);gap:12px}.fp .fr.feat .frh{font-size:1.12rem}.fp .fr.feat .frs{-webkit-line-clamp:2;font-size:.82rem}.fp .frh{font-size:.98rem}.fp .frl{gap:12px;padding:12px 14px}}
.frc{display:flex;flex-wrap:wrap;gap:6px;padding:0 16px 12px}
.frc .tab{font-size:.74rem;padding:5px 10px;cursor:pointer}
/* the day headline: tighter */
@media(min-width:700px){.lead .head p{font-size:.98rem;line-height:1.5}.lead .head{padding:14px 16px}}
/* small videos next to the news */
@media(min-width:700px){
 .lead{grid-template-areas:"l t" "l w";grid-template-rows:auto minmax(0,1fr);align-items:start}
 .lead>#topv{grid-area:t;margin:0 0 12px}
}
@media(min-width:1024px){#topv{grid-column:auto;grid-row:auto}.lead{grid-row:3}.dash{grid-row:4}.side,.feed{grid-row:5}#foot{grid-row:6}#sitefoot{grid-row:7}}
.topv{gap:10px;margin:0 0 12px}
.tvc{border-radius:12px}
.tvc figcaption{padding:6px 9px;font-size:.74rem;line-height:1.25}
.tvc.tbk figcaption::before{width:6px;height:6px}
/* phone / installed app: the videos are right at the top, as on the computer, small and swipeable */
@media(max-width:699px){#topv{order:2;margin:0 0 10px}.tvc{flex:0 0 64%}.tvc video{aspect-ratio:16/9}.lead .head p{font-size:.92rem;line-height:1.45}.lead .head{padding:12px 14px}}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== front page rows: photo or mascot tile, headline, date and category; owner tools ===== */
var FRT={en:{top:"Top story"},es:{top:"Noticia principal"},fr:{top:"À la une"},it:{top:"In primo piano"},pt:{top:"Destaque"},zh:{top:"头条"},ko:{top:"주요 뉴스"}};
function frt(k){var d=FRT[typeof LANG!=="undefined"?LANG:"en"]||FRT.en;return d[k]||FRT.en[k]}
var BEARX=/\b(fall|falls|fell|slip|slips|slid|drop|drops|dropped|plunge|plunges|slump|loss|losses|outflow|outflows|fail|fails|failed|kill|kills|killed|attack|crash|miss|misses|worst|decline|declines|tumble|retreat|sell-?off|strike|strikes|drone|war|fear)\b/i;
var BULLX=/\b(rise|rises|rose|jump|jumps|jumped|rally|gain|gains|gained|climb|climbs|climbed|record|surge|surges|beat|beats|bounce|bounced|soar|soars|lead|leads|higher|rebound|rebounds|profit|profits)\b/i;
function moodOf(x){var m=String(x.mood||"").toLowerCase();if(m==="bullish")return"bull";if(m==="bearish")return"bear";if(m==="wallie")return"wallie";
 var t=String(x.title||""),b=t.search(BEARX),u=t.search(BULLX);if(b<0&&u<0){t+=" "+String(x.text||"");b=t.search(BEARX);u=t.search(BULLX)}
 if(b<0&&u<0)return"wallie";if(u<0)return"bear";if(b<0)return"bull";return b<u?"bear":"bull"}
function frThumb(x){var im=safeUrl(x.image);if(im)return '<img src="'+esc(im)+'" alt="'+esc(x.image_alt||"")+'" loading="lazy" decoding="async">';
 var n={bull:"bullish",bear:"bearish",wallie:"wallie"}[moodOf(x)];return '<span class="fm"><img src="assets/avatar-'+n+'.webp" alt="" width="160" height="160" loading="lazy"></span>'}
function frontRows(h){var ol=h.querySelector("ol");if(!ol||typeof S==="undefined"||!S||!S.news)return;
 var ow=typeof canEdit!=="undefined"&&canEdit,ca=ow&&typeof CAP!=="undefined"&&CAP.assets;
 var out=[].slice.call(ol.children).map(function(l,i){var x=S.news[i];if(!x)return"";var a=l.querySelector("a"),href=a?a.getAttribute("href"):"#",d=String(x.meta||"").split(" · ")[0],t=LG(x,"title"),sm=LG(x,"text"),feat=i===0;
  var tools=ow?'<div class="frc">'+(i>0?'<button type="button" class="tab" data-fe="top" data-i="'+i+'">⬆ Make first</button>':'')+(ca?'<label class="tab">🖼 Photo<input type="file" accept="image/png,image/jpeg,image/webp" data-nimg="'+i+'" aria-label="Upload a photo" hidden></label>':'')+'<button type="button" class="tab" data-fe="edit" data-i="'+i+'">✏️ Edit</button></div>':'';
  return '<article class="fr'+(feat?' feat':'')+'" data-cat="'+esc(x.cat)+'"><a class="frl" href="'+esc(href)+'"><span class="frt">'+frThumb(x)+'</span><span class="frx">'+(feat?'<span class="frk">'+esc(frt("top"))+'</span>':'')+'<span class="frh">'+esc(t)+'</span>'+(feat&&sm?'<span class="frs">'+esc(sm)+'</span>':'')+'<span class="frm">'+esc(d)+' • <u>'+esc(x.cat)+'</u></span></span></a>'+tools+'</article>'}).join("");
 var box=document.createElement("div");box.className="fp";box.innerHTML=out;ol.replaceWith(box);
 box.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-fe]");if(!b)return;var i=+b.dataset.i;if(!S.news[i])return;
  if(b.dataset.fe==="top"){var it=S.news.splice(i,1)[0];S.news.unshift(it);setDirty(true);renderAll();toast("Now first on the front page. Press Save & publish to keep it.",5000)}
  else{edTab="News";var ed=$("ed");if(ed&&ed.classList.contains("on"))edRender();else $("edit").click();setTimeout(function(){var f=document.querySelector('#ed [data-k="news.'+i+'.title"]');if(f){f.scrollIntoView({block:"center"});try{f.focus()}catch(_){}}},250)}})}
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('feed patch OK',len(s))
