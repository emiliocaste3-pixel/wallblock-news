import cv2, numpy as np
from PIL import Image, ImageFilter, ImageDraw
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
SRC='/home/user/wallblock-news/image (1).jpg'
CUT=D+'artifact-files/02f04223-3e6b-4782-8f7e-2238366866ac/7e162415b40a703a2bdb38c0721f7f6f.png'   # official new Wallie, no background
img=cv2.imread(SRC); h,w=img.shape[:2]
mask=np.load(D+'shots/wl_mask.npy')

# also remove the old thruster beam on the floor (cone below the robot)
beam=np.zeros((h,w),np.uint8)
cv2.fillPoly(beam,[np.array([[462,392],[566,392],[598,482],[430,482]],np.int32)],255)
mask2=cv2.bitwise_or(mask,cv2.dilate(beam,np.ones((9,9),np.uint8)))
out=cv2.inpaint(img,mask2,11,cv2.INPAINT_TELEA)
blur=cv2.GaussianBlur(out,(0,0),16)
soft=(cv2.GaussianBlur(mask2,(0,0),10).astype(np.float32)/255.0)[...,None]
res=(out*(1-soft)+blur*soft).astype(np.uint8)
rng=np.random.default_rng(7)
res=np.clip(res.astype(np.float32)+rng.normal(0,2.2,res.shape).astype(np.float32)*soft,0,255).astype(np.uint8)
cv2.imwrite(D+'shots/wallie_fondo_limpio.png',res)

# composite the new Wallie
bg=Image.fromarray(cv2.cvtColor(res,cv2.COLOR_BGR2RGB)).convert('RGBA')
wal=Image.open(CUT).convert('RGBA')
H=352; W=round(wal.width*H/wal.height)
wal=wal.resize((W,H),Image.LANCZOS)
cx=512; left=round(cx-0.41*W); top=58
# glow + shadow under Wallie
lay=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
d.ellipse((cx-92,top+H-6,cx+92,top+H+24),fill=(70,225,235,120))
lay=lay.filter(ImageFilter.GaussianBlur(14)); bg=Image.alpha_composite(bg,lay)
sh=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
d.ellipse((cx-70,top+H+14,cx+70,top+H+30),fill=(5,25,40,110))
sh=sh.filter(ImageFilter.GaussianBlur(7)); bg=Image.alpha_composite(bg,sh)
# soft halo behind Wallie so it separates from the room
halo=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(halo)
d.ellipse((cx-190,top-10,cx+190,top+H+10),fill=(180,245,235,38))
halo=halo.filter(ImageFilter.GaussianBlur(40)); bg=Image.alpha_composite(bg,halo)
bg.alpha_composite(wal,(left,top))
bg.convert('RGB').save(D+'shots/wallie_nuevo.png')
print('placed at',left,top,'size',W,H)
