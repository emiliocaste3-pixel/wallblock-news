# Sub-pages (registro, pago, app, links) and the app manifest use the Neon palette (black + fluorescent green),
# the same default as the home page. Idempotent: running it twice changes nothing the second time.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/site/'
OLD='--bg:#1b2229;--card:#242d36;--text:#f1eee6;--muted:#a4adb5;--line:#36424d;--accent:#e3b341;--up:#5ccb8f;--on:#14161a'
NEW='--bg:#030605;--card:#0a110d;--text:#eafff1;--muted:#8db39d;--line:#15321f;--accent:#39ff14;--up:#2ee6a6;--on:#021004'
for p in ['registro','pago','app','links']:
    fp=D+p+'.html'
    t=open(fp,encoding='utf8').read()
    n1=t.count(OLD); t=t.replace(OLD,NEW)
    n2=t.count('<meta name="theme-color" content="#1b2229">'); t=t.replace('<meta name="theme-color" content="#1b2229">','<meta name="theme-color" content="#030605">')
    open(fp,'w',encoding='utf8').write(t)
    print(p,'palette',n1,'meta',n2)
mp=D+'manifest.webmanifest'
m=open(mp,encoding='utf8').read()
n=m.count('#1b2229'); m=m.replace('#1b2229','#030605')
open(mp,'w',encoding='utf8').write(m)
print('manifest colours changed:',n)
