# Social icons (official brand glyphs, simple-icons, CC0): footer pills and the TikTok card get symbols; X added;
# YouTube and Facebook stay on stand by (not shown). Runs after patch_feed.py.
import re,json
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:120]); s=s.replace(old,new)
PATHS={}
for n,k in [('TikTok','tiktok'),('X','x'),('Telegram','telegram'),('Instagram','instagram'),('YouTube','youtube'),('Facebook','facebook')]:
    svg=open(D+'icons_dl/package/icons/%s.svg'%k,encoding='utf8').read()
    PATHS[n]=re.search(r'<path d="([^"]+)"',svg).group(1)

# footer: pills with symbol; YouTube/Facebook out, X in
rep('var P=[["TikTok","#111;border:1px solid #25f4ee"],["Instagram","linear-gradient(45deg,#f9a825,#e1306c,#833ab4)"],["YouTube","#e62117"],["Telegram","#1479b0"],["Facebook","#1877f2"]];',
    'var P=[["TikTok","#111;border:1px solid #25f4ee"],["X","#000;border:1px solid #6b7280"],["Telegram","#1479b0"],["Instagram","linear-gradient(45deg,#f9a825,#e1306c,#833ab4)"]];')
rep("""rel="noopener noreferrer" referrerpolicy="no-referrer">'+p[0]+'</a>':''});""",
    """rel="noopener noreferrer" referrerpolicy="no-referrer" aria-label="'+p[0]+'">'+(typeof soIcon==="function"?soIcon(p[0]):"")+'<span>'+p[0]+'</span></a>':''});""")
# the TikTok card: symbol on the button + round buttons for the other networks
rep("""rel="noopener noreferrer">'+esc(qrt("tb"))+'</a></div>'\n""",
    """rel="noopener noreferrer">'+(typeof soIcon==="function"?soIcon("TikTok"):"")+esc(qrt("tb"))+'</a>'+(typeof soRow==="function"?soRow():"")+'</div>'\n""")
rep('var sig=(typeof LANG!=="undefined"?LANG:"en");if(el.dataset.sig===sig)return;el.dataset.sig=sig;\n el.innerHTML=\'<div class="qrc">',
    'var sig=(typeof LANG!=="undefined"?LANG:"en")+(typeof soRow==="function"?soRow():"");if(el.dataset.sig===sig)return;el.dataset.sig=sig;\n el.innerHTML=\'<div class="qrc">')

CSS='''
/* ---- social symbols ---- */
.soc2 a{display:inline-flex;align-items:center;gap:7px}
.soc2 a svg,.qrc a.tab svg{width:15px;height:15px;flex:0 0 auto;fill:currentColor}
.soc2 a span{padding:0;opacity:1;font:inherit;color:inherit}
.qrc a.tab{gap:7px;align-items:center}
.sob{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}
.sob a{width:34px;height:34px;border-radius:50%;display:inline-grid;place-items:center;border:1px solid var(--line);background:var(--bg);color:var(--text);text-decoration:none}
.sob a:hover,.sob a:focus-visible{border-color:var(--accent);color:var(--accent)}
.sob a svg{width:16px;height:16px;fill:currentColor}
@media(max-width:1023px){.qrc .sob{display:none}}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS='''
/* ===== social symbols ===== */
var SOP=%s;
function soIcon(n){var d=SOP[n];return d?'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="'+d+'"/></svg>':''}
function soRow(){var L=((typeof S!=="undefined"&&S&&S.site&&S.site.socials)||[]),o="";
 ["X","Instagram"].forEach(function(n){var u=L.filter(function(x){return String(x.label).toLowerCase()===n.toLowerCase()&&safeUrl(x.url)})[0];
  if(u)o+='<a href="'+esc(safeUrl(u.url))+'" target="_blank" rel="noopener noreferrer" aria-label="'+n+'" title="'+n+'">'+soIcon(n)+'</a>'});
 return o?'<div class="sob">'+o+'</div>':""}
''' % json.dumps(PATHS)
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('social patch OK',len(s))
