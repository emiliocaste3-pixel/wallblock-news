# QR for the Telegram bot. Usage: python3 -I build/make_qr_tg.py [https://t.me/emiwalliebot]
# Writes the QR used on the site (site/assets/telegram-qr.png) and the files for videos (marca/).
import sys,shutil,os
import segno
from PIL import Image, ImageDraw
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
URL=sys.argv[1] if len(sys.argv)>1 else 'https://t.me/emiwalliebot'
OUT=D+'brand/qr_out/'; os.makedirs(OUT,exist_ok=True)
q=segno.make(URL,error='h'); n=len(q.matrix)
plane=Image.open(D+'brand/tg_plane.png').convert('RGBA')
def render(px_total,logo):
    mod=max(1,px_total//(n+8)); size=(n+8)*mod
    im=Image.new('RGB',(size,size),'white'); d=ImageDraw.Draw(im)
    for y,row in enumerate(q.matrix):
        for x,v in enumerate(row):
            if v: d.rectangle([(x+4)*mod,(y+4)*mod,(x+5)*mod-1,(y+5)*mod-1],fill=(10,14,22))
    if logo:
        L=int(size*0.21); pad=int(L*0.12); T=L+2*pad
        bg=Image.new('RGBA',(T,T),(0,0,0,0)); dd=ImageDraw.Draw(bg)
        dd.ellipse([0,0,T-1,T-1],fill=(255,255,255,255))
        dd.ellipse([pad,pad,pad+L-1,pad+L-1],fill=(34,158,217,255))
        g=plane.resize((int(L*0.60),int(L*0.60)),Image.LANCZOS)
        bg.alpha_composite(g,(pad+(L-g.width)//2-int(L*0.03),pad+(L-g.height)//2))
        o=((size-T)//2,(size-T)//2); im=im.convert('RGBA'); im.alpha_composite(bg,o); im=im.convert('RGB')
    return im
render(1024,True).save(OUT+'qr-telegram-wallblock.png')
render(1024,False).save(OUT+'qr-telegram-wallblock-simple.png')
render(420,True).save(D+'brand/telegram-qr.png')
shutil.copy(D+'brand/telegram-qr.png',D+'site/assets/telegram-qr.png')
M=D+'../marca/'; os.makedirs(M,exist_ok=True)
for f in ['qr-telegram-wallblock.png','qr-telegram-wallblock-simple.png']: shutil.copy(OUT+f,M+f)
import cv2
for f in [OUT+'qr-telegram-wallblock.png',OUT+'qr-telegram-wallblock-simple.png',D+'site/assets/telegram-qr.png']:
    v,_,_=cv2.QRCodeDetector().detectAndDecode(cv2.imread(f)); print(os.path.basename(f),'->',repr(v),'OK' if v==URL else 'DOES NOT MATCH')
print('URL encoded:',URL,'| modules:',n)
