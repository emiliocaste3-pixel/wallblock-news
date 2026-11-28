# Copies the new logo files into site/ and swaps the old blue "WB" logo in the sub-pages (idempotent).
import re,shutil,os
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
B=D+'brand/'; S=D+'site/'
shutil.copy(B+'header-logo.png',S+'assets/logo-wallblock.png')
shutil.copy(B+'tiktok-qr.png',S+'assets/tiktok-qr.png')
if os.path.exists(B+'telegram-qr.png'): shutil.copy(B+'telegram-qr.png',S+'assets/telegram-qr.png')
for f in ['icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png','favicon.ico']: shutil.copy(B+f,S+f)
# the old blue-square asset is no longer used
import os
old=S+'assets/1398b903bfbd461295a3962cb9373263.png'
if os.path.exists(old): os.remove(old)
# Breaking News video with the QR and the new logo on the phone
# (the source clips are not kept in the repo: the finished video and poster already live in site/assets)
if os.path.exists(D+'bn/breaking-news-v3.mp4'): shutil.copy(D+'bn/breaking-news-v3.mp4',S+'assets/breaking-news-v3.mp4')
if os.path.exists(D+'newvid/poster_breaking.jpg'): shutil.copy(D+'newvid/poster_breaking.jpg',S+'assets/breaking-news-v3.jpg')
for f in ['breaking-news-v2.mp4','breaking-news-v2.jpg']:
    p=S+'assets/'+f
    if os.path.exists(p): os.remove(p)
for p in ['registro','pago','app','links']:
    fp=S+p+'.html'; t=open(fp,encoding='utf8').read()
    t2,n=re.subn(r'<svg[^>]*class="logo"[^>]*>.*?</svg>','<img class="logo" src="assets/logo-wallblock.png" alt="WallBlock News" width="36" height="36">',t,flags=re.S)
    t2=t2.replace('.logo{width:36px;height:36px;border-radius:10px;flex:0 0 auto}','.logo{width:36px;height:36px;border-radius:50%;flex:0 0 auto}')
    open(fp,'w',encoding='utf8').write(t2); print(p,'logo swapped:',n)
