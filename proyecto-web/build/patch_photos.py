# Topic photos: a story with no photo of its own gets the picture of the folder fotos/ that matches its topic
# (the earliest keyword in the headline wins, then the summary). A photo uploaded on a story always wins.
# Add topics to TPH (keyword regex + file in site/fotos/, made by build/make_photos.js). Runs after patch_icons.py.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
JS=r'''
/* ===== topic photos (folder fotos/) ===== */
var TPH=[
 {re:/world liberty|wlfi|\busd1\b/i,src:"fotos/wlfi.jpg",alt:"World Liberty"},
 {re:/\b(bitcoin|btc)\b/i,src:"fotos/btc.jpg",alt:"Bitcoin"},
 {re:/\b(ethereum|ether|eth)\b/i,src:"fotos/eth.jpg",alt:"Ether"},
 {re:/stablecoin|\busdt\b|\busdc\b|tether/i,src:"fotos/stablecoin.jpg",alt:"Stablecoins"},
 {re:/\b(fed|fomc|federal reserve|beige book|powell|warsh)\b/i,src:"fotos/fed.jpg",alt:"Federal Reserve"},
 {re:/\b(sec|cftc|ftc)\b/i,src:"fotos/regulator.jpg",alt:"Regulators"},
 {re:/\b(oil|brent|wti|crude|hormuz|jet fuel)\b|opec/i,src:"fotos/oil.jpg",alt:"Oil"},
 {re:/\b(gold|silver)\b/i,src:"fotos/gold.jpg",alt:"Gold"},
 {re:/\b(chips?|nvidia|micron|marvell|semiconductors?|amd|ai)\b/i,src:"fotos/chips.jpg",alt:"Chips and AI"},
 {re:/\b(tariffs?|trade)\b/i,src:"fotos/tariffs.jpg",alt:"Tariffs and trade"},
 {re:/\b(senate|congress|republicans?|democrats?|white house|midterms?)\b/i,src:"fotos/capitol.jpg",alt:"US politics"},
 {re:/\b(china|chinese|hong kong|shanghai|seoul|kospi|nikkei|hang seng|tokyo|japan|boj|asian?)\b/i,src:"fotos/asia.jpg",alt:"Asian markets"},
 {re:/\b(inflation|pce|cpi|gdp|jobs?|payrolls?|unemployment)\b/i,src:"fotos/macro.jpg",alt:"Economy"},
 {re:/\b(iran|russia|ukraine|taiwan|kuwait|houthis?|saudi|gulf|china)\b/i,src:"fotos/geopolitics.jpg",alt:"Geopolitics"},
 {re:/s&p|\b(nasdaq|dow|wall street|stocks?|futures|earnings)\b/i,src:"fotos/stocks.jpg",alt:"Stock markets"}];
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
