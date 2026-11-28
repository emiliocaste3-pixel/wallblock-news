import cv2, numpy as np
SRC='/home/user/wallblock-news/image (1).jpg'
OUT='/tmp/claude-0/-home-user-wallblock-news/5945616f-4bc2-5d5c-bfa0-56aee626f2cf/scratchpad/shots/'
img=cv2.imread(SRC)
h,w=img.shape[:2]
print('size',w,h)

# 1) segment the old robot with GrabCut (rough box + sure-foreground core)
gc=np.full((h,w),cv2.GC_BGD,np.uint8)
gc[62:465,335:700]=cv2.GC_PR_BGD
gc[125:370,425:600]=cv2.GC_FGD          # body/head core
bgd=np.zeros((1,65),np.float64); fgd=np.zeros((1,65),np.float64)
cv2.grabCut(img,gc,None,bgd,fgd,8,cv2.GC_INIT_WITH_MASK)
fg=((gc==cv2.GC_FGD)|(gc==cv2.GC_PR_FGD)).astype(np.uint8)*255
# keep only the biggest blob
n,lab,stats,_=cv2.connectedComponentsWithStats(fg)
big=1+np.argmax(stats[1:,cv2.CC_STAT_AREA]); fg=(lab==big).astype(np.uint8)*255
# fill holes
inv=255-fg; n2,lab2,st2,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n2):
    x,y,ww,hh,a=st2[i]
    if x>0 and y>0 and x+ww<w and y+hh<h: fg[lab2==i]=255
mask=cv2.dilate(fg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
cv2.imwrite(OUT+'wl_mask.png',mask)
ov=img.copy(); ov[mask>0]=(0.5*ov[mask>0]+0.5*np.array([0,0,255])).astype(np.uint8)
cv2.imwrite(OUT+'wl_mask_overlay.png',ov)

# 2) remove the robot: inpaint, then smooth the filled area so it matches the blurred room
out=cv2.inpaint(img,mask,9,cv2.INPAINT_TELEA)
blur=cv2.GaussianBlur(out,(0,0),14)
soft=cv2.GaussianBlur(mask,(0,0),9).astype(np.float32)/255.0
soft=soft[...,None]
res=(out*(1-soft)+blur*soft).astype(np.uint8)
# light grain so the patch does not look plastic
rng=np.random.default_rng(7)
grain=rng.normal(0,2.2,res.shape).astype(np.float32)
res=np.clip(res.astype(np.float32)+grain*soft,0,255).astype(np.uint8)
cv2.imwrite(OUT+'wl_background_only.png',res)
np.save(OUT+'wl_mask.npy',mask)
print('mask px',int((mask>0).sum()),'bbox',cv2.boundingRect(mask))
