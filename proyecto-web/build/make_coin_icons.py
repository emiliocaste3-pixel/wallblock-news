from PIL import Image, ImageDraw, ImageFont
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
FONT='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
BG=(20,27,33,255)
def mix(c,t,a): return tuple(int(c[i]+(t[i]-c[i])*a) for i in range(3))+(255,)
def coin(name,label,col):
    S=4; W=96*S
    im=Image.new('RGBA',(W,W),BG); d=ImageDraw.Draw(im)
    top=mix(col,(255,255,255),.28)
    d.ellipse((2*S,2*S,W-2*S,W-2*S),fill=top)                       # lighter rim on the top edge
    d.ellipse((2*S,4*S,W-2*S,W-2*S),fill=col+(255,))               # main disc, 2px lower
    size=27*S
    while True:
        f=ImageFont.truetype(FONT,size)
        w=d.textlength(label,font=f)
        if w<=62*S: break
        size-=S
    bb=d.textbbox((0,0),label,font=f)
    x=(W-w)/2; y=(W-(bb[3]-bb[1]))/2-bb[1]+2*S
    d.text((x,y),label,font=f,fill=(255,255,255,255))
    im=im.resize((96,96),Image.LANCZOS)
    im.save(D+'site/img/%s.png'%name,optimize=True)
    print(name,im.size)
coin('co_doge','DOGE',(194,166,51))
coin('co_trx','TRX',(235,0,41))
coin('co_ada','ADA',(0,51,173))
coin('co_avax','AVAX',(232,65,66))
# preview next to the originals
row=['co_btc','co_eth','co_bnb','co_doge','co_trx','co_ada','co_avax']
sh=Image.new('RGBA',(len(row)*130,130),(30,36,44,255))
for i,n in enumerate(row):
    p=D+('site/img/' if n in('co_doge','co_trx','co_ada','co_avax') else 'host-site/img/')+n+'.png'
    im=Image.open(p).convert('RGBA').resize((120,120),Image.LANCZOS); sh.paste(im,(i*130+5,5),im)
sh.save(D+'shots/coins_new.png')
