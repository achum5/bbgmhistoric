from PIL import Image
import numpy as np, cv2
im=cv2.imread('/tmp/refs/ff26-HDiLvVwWwAAk2L8.jpg')
c=im[560:1150,260:820].copy()
h,w=c.shape[:2]
mask=np.zeros((h+2,w+2),np.uint8)
flags=4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE
for seed in [(2,2),(w-3,2),(2,h-3),(w-3,h-3),(w//2,2)]:
    cv2.floodFill(c,mask,seed,0,(6,6,6),(6,6,6),flags)
bg=mask[1:-1,1:-1]>0
# the text line above (white text) is not part of the logo: keep only the biggest component
fg=(~bg).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(fg,8)
big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); fg=(lab==big).astype(np.uint8)
# fill holes
ff=fg.copy(); m2=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,m2,(0,0),1); fg=fg|(1-ff)
fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
x,y,ww,hh=cv2.boundingRect(fg)
print(x,y,ww,hh)
# a smooth outline: the mask blurred and cut again, then its outer 3 px
# painted the logo's own dark rim (no background fringe)
sm=cv2.GaussianBlur(fg.astype(np.float32)*255,(0,0),2.0)>127
fg=sm.astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(fg,8); fg=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))|cv2.erode(fg,np.ones((3,3),np.uint8),iterations=6)
dist=cv2.distanceTransform(fg,cv2.DIST_L2,3)
rim=(dist>0)&(dist<4)
c[rim]=(34,22,10)
a=cv2.GaussianBlur(fg.astype(np.float32),(0,0),0.7)
rgba=np.dstack([cv2.cvtColor(c,cv2.COLOR_BGR2RGB),(np.clip(a,0,1)*255).astype(np.uint8)])[y:y+hh,x:x+ww]
Image.fromarray(rgba).save('logo.png')
prev=Image.new('RGBA',(ww,hh),(230,200,160,255)); prev.alpha_composite(Image.fromarray(rgba)); prev.save('logo-prev.png')
