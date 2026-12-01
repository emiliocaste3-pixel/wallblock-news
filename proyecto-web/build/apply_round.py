# Puts a day's pack (agentes/rondas/ronda-*.json, written by Sello) into the site's base content, without publishing.
# Pack format: {"date":"YYYY-MM-DD","round":"...","stories":[{cat,meta,title,text,title_es,text_es,(tag,org,url,image,...)}],
#               "calendar":[{date,time,title,text,type,imp,title_es,text_es,(title_fr...)}],
#               "data":{"fearGreed":{...},"fedWatch":{...},"headline":{...},"footer":"...","footer_es":"...","index":[...]}}   (data is optional)
# Stories go to the top of the news in the pack's order (the first one opens the front page). Existing stories and calendar rows are never
# duplicated (same title / same date+title) and nothing the owner edited is removed. Usage: python3 -I build/apply_round.py <pack.json>
import json, os, sys, re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
BASE=D+'build/user_content_v181.json'
if len(sys.argv)<2: sys.exit('usage: apply_round.py <pack.json>')
pack=json.load(open(sys.argv[1],encoding='utf8'))
base=json.load(open(BASE,encoding='utf8'))
CATS={'Wall Street','US Politics','Asia','Crypto','ETFs','Macro','Commodities','Companies','Official'}
TYPES={'Jobs','Inflation','Fed','Growth','Earnings','Holiday','Other'}
norm=lambda t: re.sub(r'[^a-z0-9]+',' ',str(t).lower()).strip()
warn=[]
news=base.setdefault('news',[])
have={norm(n.get('title','')) for n in news}
new=[]
for x in pack.get('stories',[]):
    t=norm(x.get('title',''))
    if not t or t in have: warn.append('skipped (already there): '+str(x.get('title'))[:70]); continue
    for k in ('cat','title','text','meta'):
        if not str(x.get(k,'')).strip(): warn.append('missing %s: %s'%(k,str(x.get('title'))[:60]))
    if x.get('cat') not in CATS: warn.append('unknown category %r: %s'%(x.get('cat'),str(x.get('title'))[:50]))
    if not x.get('title_es') or not x.get('text_es'): warn.append('no Spanish version: '+str(x.get('title'))[:60])
    new.append(x); have.add(t)
# official items go to the end (as official_data does), the rest to the top in the pack's order
top=[x for x in new if x.get('cat')!='Official']; off=[x for x in new if x.get('cat')=='Official']
news[:0]=top; news.extend(off)
cal=base.setdefault('cal',[])
ck={(c.get('date'),norm(c.get('title',''))) for c in cal}
ncal=0
for c in pack.get('calendar',[]):
    k=(c.get('date'),norm(c.get('title','')))
    if k in ck: continue
    if not re.match(r'^\d{4}-\d{2}-\d{2}$',str(c.get('date',''))): warn.append('bad calendar date: '+str(c)[:60]); continue
    if c.get('type') not in TYPES: warn.append('unknown calendar type %r: %s'%(c.get('type'),str(c.get('title'))[:50]))
    cal.append(c); ck.add(k); ncal+=1
cal.sort(key=lambda c:(c.get('date',''),c.get('time','')))
dat=pack.get('data') or {}
for k,v in dat.items():
    if k in ('fearGreed','fedWatch','headline') and isinstance(v,dict):
        base.setdefault(k,{}).update(v)
    elif k=='index' and isinstance(v,list) and v:
        base['index']=v
    elif k=='footer' or (k.startswith('footer_') and k!='footer_head'):
        base[k]=v
    elif k=='footer_head' and isinstance(v,dict):
        # new summary of the day + the fixed tail of the existing footer, per language
        TAIL={'footer':'Each story names','footer_es':'Cada noticia indica','footer_fr':'Chaque article cite','footer_it':'Ogni notizia indica','footer_pt':'Cada notícia indica','footer_zh':'每条新闻均注明','footer_ko':'각 기사에는'}
        for fk,head in v.items():
            old=str(base.get(fk,'')); i=old.find(TAIL.get(fk,'\0'))
            base[fk]=head+(old[i:] if i>=0 else '')
            if i<0: warn.append('footer tail not found for '+fk+' (kept head only)')
    else: warn.append('data key not applied: '+k)
json.dump(base,open(BASE,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('stories added:',len(new),'| calendar rows added:',ncal,'| data keys:',[k for k in dat if k in ('fearGreed','fedWatch','headline','index') or k.startswith('footer')])
for w in warn: print('  !',w)
