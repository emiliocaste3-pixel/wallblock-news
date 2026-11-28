# Topic photos: a story about Bitcoin or Ether that has no photo of its own gets site/fotos/btc.jpg or eth.jpg as its picture.
# Add more topics to TPH (keyword regex + file in site/fotos/). A photo uploaded on a story always wins.
# Runs after patch_icons.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
JS=r'''
/* ===== topic photos (folder fotos/) ===== */
var TPH=[{re:/\b(bitcoin|btc)\b/i,src:"fotos/btc.jpg",alt:"Bitcoin"},{re:/\b(ethereum|ether|eth)\b/i,src:"fotos/eth.jpg",alt:"Ether"}];
function topicPhoto(x){var t=String(x&&x.title||""),best=null,bi=1e9;
 TPH.forEach(function(p){var m=t.search(p.re);if(m>=0&&m<bi){bi=m;best=p}});
 if(!best){var u=t+" "+String(x&&x.text||"");TPH.forEach(function(p){var m=u.search(p.re);if(m>=0&&m<bi){bi=m;best=p}})}
 return best}
var _frThumbP=frThumb;
frThumb=function(x){if(safeUrl(x.image))return _frThumbP(x);var p=topicPhoto(x);return p?'<img src="'+p.src+'" alt="'+esc(p.alt)+'" loading="lazy" decoding="async">':_frThumbP(x)};
'''
assert s.count('</body></html>')==1 and 'topicPhoto' not in s
s=s.replace('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('photos patch OK',len(s))
