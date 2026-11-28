# QR codes for the web address. Usage: python3 -I build/make_qr.py [https://your-domain.com]
# Writes the QR used on the site (site/assets/qr-web.png) and the files for videos (marca/).
import sys,shutil,os
import segno
from PIL import Image, ImageDraw
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
URL=sys.argv[1] if len(sys.argv)>1 else 'https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs'
OUT=D+'brand/qr_out/'; os.makedirs(OUT,exist_ok=True)
q=segno.make(URL,error='h'); n=len(q.matrix)
def render(px_total,logo):
    mod=max(1,px_total//(n+8)); size=(n+8)*mod
    im=Image.new('RGB',(size,size),'white'); d=ImageDraw.Draw(im)
    for y,row in enumerate(q.matrix):
        for x,v in enumerate(row):
            if v: d.rectangle([(x+4)*mod,(y+4)*mod,(x+5)*mod-1,(y+5)*mod-1],fill=(10,14,22))
    if logo:
        lg=Image.open(D+'brand/logo_circle_512.png').convert('RGBA'); L=int(size*0.20)
        lg=lg.resize((L,L),Image.LANCZOS); pad=int(L*0.10)
        bg=Image.new('RGBA',(L+2*pad,L+2*pad),(0,0,0,0)); ImageDraw.Draw(bg).ellipse([0,0,L+2*pad-1,L+2*pad-1],fill=(255,255,255,255))
        o=((size-bg.width)//2,(size-bg.height)//2); im=im.convert('RGBA'); im.alpha_composite(bg,o); im.alpha_composite(lg,(o[0]+pad,o[1]+pad)); im=im.convert('RGB')
    return im
render(1024,True).save(OUT+'qr-web-wallblock.png')
render(1024,False).save(OUT+'qr-web-wallblock-simple.png')
q.save(OUT+'qr-web-wallblock.svg',scale=10,border=4,dark='#0a0e16')
render(420,True).save(D+'site/assets/qr-web.png')
M=D+'../marca/'; os.makedirs(M,exist_ok=True)
for f in ['qr-web-wallblock.png','qr-web-wallblock-simple.png','qr-web-wallblock.svg']: shutil.copy(OUT+f,M+f)
import cv2
for f in [OUT+'qr-web-wallblock.png',OUT+'qr-web-wallblock-simple.png',D+'site/assets/qr-web.png']:
    v,_,_=cv2.QRCodeDetector().detectAndDecode(cv2.imread(f)); print(os.path.basename(f),'->',repr(v), 'OK' if v==URL else 'DOES NOT MATCH')
print('URL encoded:',URL,'| modules:',n)
