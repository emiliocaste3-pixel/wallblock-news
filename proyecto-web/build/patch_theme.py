# Two new palettes: "Midnight" (deep navy + brand gold, the new default) and "Neon" (fluorescent green on black).
# Runs after patch_brand.py, edits build/host_index_final.html in place (not idempotent on its own).
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:110]); s=s.replace(old,new)

CSS='''
/* ---- palettes: Midnight (default) and Neon ---- */
:root[data-p="navy"]{--bg:#0a1120;--card:#111b30;--text:#eef2f9;--muted:#9aa9c2;--line:#1f2d49;--accent:#e6b94a;--up:#3fd18f;--down:#f2706b;--on:#0a1120;color-scheme:dark}
:root[data-p="navy"] body{background:radial-gradient(1100px 520px at 88% -12%,rgba(230,185,74,.10),transparent 62%),radial-gradient(900px 520px at -8% 6%,rgba(72,110,200,.14),transparent 60%),var(--bg)}
:root[data-p="navy"] .card,:root[data-p="navy"] .qrc{box-shadow:0 18px 40px -30px rgba(0,0,0,.85)}
:root[data-p="neon"]{--bg:#030605;--card:#0a110d;--text:#eafff1;--muted:#8db39d;--line:#15321f;--accent:#39ff14;--up:#2ee6a6;--down:#ff3d6e;--on:#021004;color-scheme:dark}
:root[data-p="neon"] body{background:radial-gradient(900px 480px at 90% -10%,rgba(57,255,20,.13),transparent 62%),radial-gradient(700px 420px at -6% 14%,rgba(46,230,166,.07),transparent 60%),var(--bg)}
:root[data-p="neon"] .tab.pri,:root[data-p="neon"] button.pri{box-shadow:0 0 0 1px rgba(57,255,20,.55),0 0 18px -4px rgba(57,255,20,.55)}
:root[data-p="neon"] header.top{border-bottom:1px solid rgba(57,255,20,.35);box-shadow:0 10px 30px -22px rgba(57,255,20,.6)}
:root[data-p="neon"] .card,:root[data-p="neon"] .qrc,:root[data-p="neon"] .sgn{border-color:#15321f;box-shadow:0 0 0 1px rgba(57,255,20,.05),0 16px 36px -28px rgba(57,255,20,.35)}
:root[data-p="neon"] .card:hover{border-color:rgba(57,255,20,.5)}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

# the palette list: Neon (black + fluorescent green) first and the default for everyone who opens the site, then Midnight, then the older ones
rep('var PAL=["gold","violet","blue","cobalt","fuchsia","emerald","orange"],LB={gold:"Slate & gold",',
    'var PAL=["neon","navy","gold","violet","blue","cobalt","fuchsia","emerald","orange"],LB={neon:"Neon green & black",navy:"Midnight navy",gold:"Slate & gold",')
rep('PAL.indexOf(localStorage.getItem("pal")||"gold")','PAL.indexOf(localStorage.getItem("pal")||"neon")')

# paint the right palette before the first frame (no flash of gold)
rep('<meta name="theme-color" content="#1b2229">',
    '<meta name="theme-color" content="#030605">\n<script>try{document.documentElement.setAttribute("data-p",localStorage.getItem("pal")||"neon")}catch(e){document.documentElement.setAttribute("data-p","neon")}</script>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('theme patch OK',len(s))
