# Checkout page: no prices (Pro free for now, Premium price to be announced), Telegram only. Also copies the three other sub-pages into site/ so the backup is complete.
import re,shutil
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
A=D+'artifact-files/02f04223-3e6b-4782-8f7e-2238366866ac/'
t=open(A+'pago.html',encoding='utf8').read()
def rep(old,new,n=1):
    global t
    c=t.count(old); assert c==n,(c,n,old[:100]); t=t.replace(old,new)

rep('<span class="price">$29.99<small data-t="mo"> /month</small></span>','<span class="price"><span data-t="fnow">Free for now</span></span>')
rep('<span class="price">$49.99<small data-t="mo"> /month</small></span>','<span class="price"><span data-t="tba">Price to be announced</span></span>')
for k in ['p1','p3','q2','q4']:
    t,n=re.subn(r'<li data-t="%s">[^<]*</li>'%k,'',t); assert n==1,k
rep('<li data-t="p2">Email alerts for breaking news and key data</li>','<li data-t="p2">Information and breaking news by email</li>')
rep('<li data-t="q3">Instant alerts on Telegram or WhatsApp</li>','<li data-t="q3">Breaking news on Telegram</li>')
rep('<span id="sPrice">$49.99</span>','<span id="sPrice">Price to be announced</span>')
rep('var P={pro:["Pro","$29.99"],premium:["Premium","$49.99"]};','var P={pro:["Pro","fnow","Free for now"],premium:["Premium","tba","Price to be announced"]};')
rep('document.getElementById("sPrice").textContent=P[v][1]','document.getElementById("sPrice").textContent=((T[lang]&&T[lang][P[v][1]])||P[v][2])')
rep('document.documentElement.lang=lang;apply()}','document.documentElement.lang=lang;apply();upd()}')


# prices come from the editor (content.json -> plans) so the checkout page can never disagree with the Plans view
FETCH_OLD='fetch("content.json",{cache:"no-store"}).then(function(r){return r.ok?r.json():null}).then(function(d){PAY=(d&&d.payments)||{};payOn()}).catch(function(){});'
FETCH_NEW='fetch("content.json",{cache:"no-store"}).then(function(r){return r.ok?r.json():null}).then(function(d){PAY=(d&&d.payments)||{};try{((d&&d.plans)||[]).forEach(function(p){var k=String(p.name||"").toLowerCase();if(!P[k])return;var v=String(p.price||"").trim(),inp=document.querySelector(\'input[name=plan][value="\'+k+\'"]\'),lb=inp&&inp.closest?inp.closest("label"):null,sp=lb?lb.querySelector(".price"):null,kk=/^free for now$/i.test(v)?"fnow":(v?"":"tba");P[k][1]=kk;P[k][2]=v||"Price to be announced";if(sp){if(kk)sp.innerHTML=\'<span data-t="\'+kk+\'">\'+(kk==="fnow"?"Free for now":"Price to be announced")+\'</span>\';else sp.textContent=v}});apply();upd()}catch(e){}payOn()}).catch(function(){});'
rep(FETCH_OLD,FETCH_NEW)
I18={'es':("Gratis por ahora","Precio por anunciar","Información y noticias de última hora por email","Noticias de última hora por Telegram"),
 'fr':("Gratuit pour l’instant","Prix à annoncer","Informations et actualités de dernière minute par e-mail","Actualités de dernière minute sur Telegram"),
 'it':("Gratis per ora","Prezzo da annunciare","Informazioni e notizie dell’ultima ora via email","Notizie dell’ultima ora su Telegram"),
 'pt':("Grátis por agora","Preço a anunciar","Informação e notícias de última hora por email","Notícias de última hora no Telegram"),
 'zh':("目前免费","价格待公布","通过邮件获取资讯和突发新闻","通过 Telegram 获取突发新闻"),
 'ko':("현재 무료","가격 추후 공지","이메일로 받는 정보와 속보","텔레그램으로 받는 속보")}
i0=t.index('var T={')
for l,(fn,tb,p2,q3) in I18.items():
    m=re.search(r'\n'+l+r':\{',t[i0:]); assert m,l
    a=i0+m.end()
    # block ends at the next language block or at the end of the dictionary
    nxt=re.search(r'\n[a-z]{2}:\{|\}\};',t[a:]); b=a+(nxt.start() if nxt else 0)
    blk=t[a:b]
    blk,n1=re.subn(r'\bp2:"[^"]*"','p2:"%s"'%p2,blk); blk,n2=re.subn(r'\bq3:"[^"]*"','q3:"%s"'%q3,blk)
    assert n1==1 and n2==1,(l,n1,n2)
    blk='fnow:"%s",tba:"%s",'%(fn,tb)+blk
    t=t[:a]+blk+t[b:]
open(D+'site/pago.html','w',encoding='utf8').write(t)
for f in ['registro','app','links']: shutil.copy(A+f+'.html',D+'site/'+f+'.html')
print('pago.html patched; sub-pages copied into site/')
