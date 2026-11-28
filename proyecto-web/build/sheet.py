from PIL import Image, ImageDraw, ImageFont
import glob, os
B='/tmp/claude-0/-home-user-wallblock-news/5945616f-4bc2-5d5c-bfa0-56aee626f2cf/scratchpad/host-site/'
O='/tmp/claude-0/-home-user-wallblock-news/5945616f-4bc2-5d5c-bfa0-56aee626f2cf/scratchpad/shots/'
files=sorted(glob.glob(B+'img/*.png'))
cell=96; cols=10; rows=(len(files)+cols-1)//cols
sh=Image.new('RGB',(cols*cell,rows*(cell+16)),(40,46,54))
d=ImageDraw.Draw(sh)
for i,f in enumerate(files):
    im=Image.open(f).convert('RGBA'); im.thumbnail((cell-16,cell-16))
    x=(i%cols)*cell; y=(i//cols)*(cell+16)
    sh.paste(im,(x+8,y+4),im)
    d.text((x+4,y+cell-6),os.path.basename(f)[:-4],fill=(230,230,230))
sh.save(O+'host_icons.png'); print(len(files),'icons',sh.size)
# banners + avatars + logo
items=[B+'img/bn_banner.webp',B+'img/ws_banner.webp',B+'assets/avatar-wallie.webp',B+'assets/avatar-bullish.webp',B+'assets/avatar-bearish.webp',B+'assets/1398b903bfbd461295a3962cb9373263.png',B+'icon-192.png',B+'apple-touch-icon.png']
ims=[]
for f in items:
    im=Image.open(f).convert('RGBA'); print(os.path.basename(f),im.size)
    im.thumbnail((420,200)); ims.append(im)
W=sum(i.width for i in ims[:2])+30; H=max(i.height for i in ims[:2])+210
sheet=Image.new('RGB',(1000,420),(40,46,54)); x=8
for im in ims[:2]:
    sheet.paste(im,(x,8),im); x+=im.width+8
x=8
for im in ims[2:]:
    im2=im.copy(); im2.thumbnail((150,150)); sheet.paste(im2,(x,230),im2); x+=im2.width+10
sheet.save(O+'host_banners.png')
