# Vertical video support (runs after patch_lq.py, edits build/host_index_final.html in place)
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:90]); s=s.replace(old,new)
CSS='''
/* ---- vertical videos keep their shape (no cropping of faces) ---- */
.fv2{align-items:start}
.fvc.vp video,.fvc video.vp{aspect-ratio:9/16;height:min(62vh,440px);width:auto;max-width:100%;margin:0 auto;object-fit:contain;background:#000}
.fvc.vp{background:#000}.fvc.vp figcaption{background:var(--card)}
.card video.vp{aspect-ratio:9/16;height:min(72vh,640px);width:auto;max-width:100%;margin:0 auto 8px;object-fit:contain}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')
rep('''h+='<figure class="fvc'+(v.pin?' pin':'')+'"><video src="''','''h+='<figure class="fvc'+(v.pin?' pin':'')+(v.portrait?' vp':'')+'"><video src="''')
rep('''h+='<div class="card"><video src="''','''h+='<div class="card"><video'+(v.portrait?' class="vp"':'')+' src="''')
JS='''<script>/* any video that turns out to be vertical gets the vertical layout, even one uploaded from the editor */
document.addEventListener("loadedmetadata",function(e){var v=e.target;if(!v||v.tagName!=="VIDEO"||!(v.videoHeight>v.videoWidth*1.1))return;if(v.id==="herov")return;v.classList.add("vp");var f=v.closest&&v.closest(".fvc");if(f)f.classList.add("vp")},true);
</script>
'''
rep('</body></html>',JS+'</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('video patch OK')
