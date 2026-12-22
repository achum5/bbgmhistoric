import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
A='mwc/'; WD=(112,178,216); BK2=(38,30,32); W=(250,250,250); PU=(150,42,84); SNOW=(246,246,247); SKY=(214,228,238)
S=40
img=K.wood(WD,seed=2614,var=.05,grain=.024); wood=img.copy()
m=lambda P: poly_mask([(float(x),float(y)) for x,y in P])
# the far side: sky down to the ridge, snow below it, bare mountains showing through (traced from the flattened title-game and semifinal frames)
low=[(-.6,9.9),(3,9.9),(6.7,9.8),(8,8.7),(9.75,7.6),(9.5,9.2),(12.05,7.0),(12.7,9.7),(15.9,10.1),(15.1,12.8),(17.6,11.7),(20.4,10.9),(22.1,10.6),(24.4,9.4),(25.65,8.85),(21.8,9.2),(25.5,8.4),(26.8,7.5),(28.5,6.65),(30.2,5.95),(32,5.1),(33.5,4.2),(35.7,2.5),(37.5,1.8),(37.8,2.9),(40.3,4.75),(39.4,4.95),(42.2,6.9),(44.1,6.5),(47.6,8.1),(46.2,8.4),(43.9,8.2),(45.4,9.85),(41.75,8),(39.2,7.3),(35.4,5.3),(34,6.4),(31.3,7.55),(28.8,9.0),(26.3,10.6),(30,9.25),(32.4,8.3),(34.9,7.8),(38.8,10.35),(35.3,9.7),(39.9,12.75),(42.7,12.6),(45.4,14.05),(41.3,10.4),(44.6,11.7),(48.8,13.2),(50.1,11.8),(53.5,12.9),(58.4,13.0),(54.9,11.5),(50.5,9.1),(54.9,9.6),(51.5,7.6),(53.7,6.5),(59.4,6.4),(63.3,7.8),(60.8,9),(56.8,11.1),(60,10.2),(62.8,9.2),(67.7,10.35),(67.8,9.5),(72,11),(78,12.0),(72,9.8),(70.6,8.7),(69.8,8.1),(72.4,6.2),(74.8,5.1),(76.7,4.2),(74.3,7.3),(76.9,5.4),(78.8,4.2),(78.2,5.4),(80.1,4.0),(80.4,3.3),(83,1.7),(85.4,.2),(85,1.9),(83.7,4.5),(79.8,8.2),(83.5,5.5),(83.4,7.4),(80.3,11),(83.6,9.2),(86.2,7.2),(88.9,5.4),(92.1,3.8),(92.1,7),(93.2,7.1),(90.5,10.4),(94.6,8.6)]
white=m([(-.6,-.6),(94.6,-.6)]+low[::-1])
for h in ([(-.5,3.8),(2,3.65),(5.4,3.7),(4.5,4.7),(1.5,5.5),(-.5,6.2)],[(.3,3.3),(1.5,2.3),(3.4,1.0),(3.6,2.3),(2,3)],[(6.1,5),(7.7,4),(8.5,2.8),(9.1,3.3),(10,4),(10.6,4.75),(8.8,4.25)],[(.9,7.7),(2.2,6.6),(2.0,7.2)],
 [(15.6,5.2),(18,4.4),(20.15,2.8),(19.7,4.85),(18.2,6.9),(20.3,6.05),(19,7.95),(18.2,9.25),(16.8,8.55),(16.1,7.2)],[(22.2,7.2),(24.4,4.6),(26.8,5.1),(24.5,5.75)],[(14,6.1),(15.7,6),(15.1,6.6)],[(89.7,1.4),(90.1,2.3),(89.5,3.5),(88.2,4.7),(89.1,2.5)]): white&=~m(h)
ridge=[(-.6,1.2),(1.5,.7),(3.2,-.6),(6.7,.2),(9.6,1.55),(11.2,3.3),(13,4.1),(15,4),(17,3.3),(19.4,1.7),(20.1,1.1),(22.5,2.2),(24.4,3.6),(25.9,4.1),(28.9,5.5),(30.4,4.5),(34,3.0),(37.6,.3),(38.2,-.2),(41.75,2.5),(43.6,3.2),(46.5,5.1),(50,6.4),(52,5.6),(55.5,4.0),(58.4,1.9),(59.1,2.2),(62,4.1),(64.6,6),(67.7,6.6),(70,5.6),(72,4.9),(74.3,4.0),(77.5,2.2),(81,.2),(83,-.6),(88,-.6),(90,-.2),(94.6,1.6)]
sky=m([(-.6,-.6),(94.6,-.6)]+ridge[::-1])
# the near side: the streaks as they lie on the flattened pictures, the parts under TV graphics and people drawn on from both sides
def near(n,x0,x1,wdy):
    a=flat('MWC',n,0,94,34,51,20).astype(np.float32); q=cv2.GaussianBlur(a[...,0]/np.maximum(a[...,2],1),(0,0),1.6); wd=np.median(q[int(2*20):int(4.4*20),int(x0*20):int(x1*20)]); y=q[8*20:16*20,int(x0*20):int(x1*20)]; wh=np.percentile(y[y<1.05],88); print(n,wd,wh); return cv2.resize((q-wd)/(wh-wd),(94*S,17*S),interpolation=cv2.INTER_CUBIC)
a,b=near('L1',2,20,0),near('W1',36,90,0); X=np.arange(94*S)[None]/S; t=np.clip((X-31)/3,0,1); q=a*(1-t)+b*t
nr=np.zeros(img.shape[:2],bool); oy,ox=int((8+34)*S),int(12*S); nr[oy:oy+17*S,ox:ox+94*S]=q>.52; nr&=~m([(-1,30),(95,30),(95,38.1),(-1,38.1)])
WHT=[[(12.5,37),(16,37),(17,47),(14,47)]]
fixes=[(0,[(10.5,37.5),(17.3,37.5),(17.3,42),(10.5,42)]),(1,[(10,42.2),(17.5,42.0),(17.5,42.8),(10,42.9)]),(1,[(-1,48.2),(8,47.6),(20,46),(34,45.6),(34,51),(-1,51)]),(1,[(16,44),(31,42.6),(36,44.8),(36,46.2),(20,47),(14,46.2)]),
 (0,[(2,47.7),(10,46.9),(18,46.4),(26,46.2),(34,46.7),(39,47.0),(33,47.35),(25,47.0),(16,47.1),(8,47.7)]),(0,[(20,49.0),(28,48.7),(33,49.3),(37,50.4),(18,50.4)]),(0,[(15,43.2),(24,42.4),(29,42.2),(34,42.4),(41,42.6),(41,44.3),(34,44.9),(27,44.6),(19,44.9),(25,43.8)]),(1,[(30,43.2),(37,43.0),(43.3,43.5),(38,43.95),(30,43.95)])]
fixes.insert(0,(0,[(25.3,38),(29.5,38),(29.5,42.6),(25.3,42.6)]))
for v,P in fixes: k=m(P); nr[k]=bool(v)
def soft(k,s=2.2): return cv2.GaussianBlur(k.astype(np.float32),(0,0),s)[...,None]
nk=cv2.GaussianBlur(nr.astype(np.float32),(0,0),5)>.5
g=(wood.astype(np.float32)-np.float32(WD))*.28
def lay(img,k,c): t=soft(k); return (img*(1-t)+(np.float32(c)+g)*t).clip(0,255).astype(np.uint8)
img=lay(img,white|nk,SNOW); img=lay(img,sky&white,SKY)
for p,q_ in zip(ridge[5:-6],ridge[6:-5]): K.line(img,p,q_,(188,196,204),.09)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]; out=(xx<12*S)|(xx>106*S)|(yy<8*S)|(yy>58*S); img[out]=PU
boundary(img,BK2); halfline(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2); x28(img,BK2)
for x in (-5.9,99.9):
    for y in np.arange(-7.5,57,1.8): K.line(img,(x,y),(x,y+.85),W,.13)
mw=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/mw.png').convert('RGBA')); pur=(mw[...,2].astype(int)-mw[...,1]>40)&(mw[...,3]>90)
big=lambda k,s=6: np.clip((cv2.GaussianBlur(cv2.resize((k*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC),(0,0),s*.7).astype(np.float32)-128)*3+128,0,255).astype(np.uint8)
P_,F_=big(pur),big(mw[...,3]>90)
def mwlogo(cp,cf,edge=None,ew=0):
    pad=80; f=np.pad(F_,pad); p=np.pad(P_,pad); o=np.zeros(f.shape+(4,),np.float32); al=f
    if edge: al=np.maximum(f,cv2.GaussianBlur(cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(ew,ew))),(0,0),2)); o[...,:3]=T(edge)[:3]
    for k,c in ((f,cf),(p,cp)):
        t=k[...,None]/255.
        if c is not None: o[...,:3]=o[...,:3]*(1-t)+np.float32(T(c)[:3])*t
    o[...,3]=al if cf is not None else np.maximum(p,cv2.GaussianBlur(cv2.dilate(f,np.ones((ew,ew)))-f,(0,0),1.5)); o=Image.fromarray(o.clip(0,255).astype(np.uint8)); return o.crop(o.getbbox())
img=put(img,mwlogo((140,36,80),(232,220,212),W,84),36.5,14.3,57.5,35.9)
lm=mwlogo(BK2,None,BK2,34)
for e in (0,1): img=put(img,lm,(12.0,76.8)[e],22.0,(17.2,82.0)[e],27.2,(90,-90)[e])
cu=np.array(raster('cu1/long.svg',2200)); cu[...,:3]=T(BK2)[:3]; cu=Image.fromarray(cu); cu=cu.crop(cu.getbbox()); com=wt('cu1.com','Montserrat[wght].ttf',BK2,600)
for x,y in ((53.5,4.85),(30.3,42.95)): img=put(img,cu,x,y,x+9.95,y+1.17); img=put(img,com,x+3.1,y+1.45,x+6.8,y+2.15)
def shear(im,s=.22):
    w,h=im.size; o=im.transform((int(w+s*h),h),Image.AFFINE,(1,s,-s*h,0,1,0),Image.BICUBIC); return o.crop(o.getbbox())
img=put(img,shear(wt('MOUNTAIN WEST','LibreFranklin[wght].ttf',W,880)),33.5,-4.0,60.4,-1.0)
pal=wt('PALMS','JosefinSans[wght].ttf',W,700,tracking=.02,stroke=5); ps=wt('CASINO RESORT • LAS VEGAS','JosefinSans[wght].ttf',W,700,tracking=.04)
for x,y in ((8.4,-3.8),(77.1,51.2)): img=put(img,pal,x,y,x+8.1,y+2.25); img=put(img,ps,x+.05,y+2.5,x+8.05,y+2.86)
ot=np.array(Image.open(EV+A+'ot.png').convert('RGBA')); wt_=(ot[...,:3].min(-1)>150)&(ot[...,3]>120); o=np.full(ot.shape,255,np.uint8); o[...,3]=cv2.GaussianBlur((wt_*255).astype(np.uint8),(0,0),1.2); o=Image.fromarray(o); o=o.crop(o.getbbox()); img=put(img,o,73.5,-3.35,76.3,-1.15)
for s,y in (('OLD TRAPPER',-3.2),('BEEF JERKY',-2.1)): img=put(img,wt(s,AR,W,800,100),76.6,y,83.3,y+.88)
ac=np.array(Image.open(EV+A+'aacer.png').convert('RGBA')); h=ac.shape[0]; k=ac[...,3]>0; gy=k&(ac[...,:3].max(-1)<190)&(ac[...,0]<170); ac[gy,:3]=255; ac[:int(h*.6),int(ac.shape[1]*.975):,3]=0; ac=Image.fromarray(ac); ac=ac.crop(ac.getbbox())
img=put(img,ac,95.75,34.5,98.95,45.9,-90); img=put(img,ac,-4.95,4.1,-1.75,15.5,90)
# Las Vegas: the script itself, lifted off two frames (each hides a piece)
def scr(n,box,rot):
    i=flat('MWC',n,*box,60); i=cv2.rotate(i,{90:0,-90:2}[rot]).astype(np.float32); i=cv2.GaussianBlur(i,(0,0),2.2); v=i[...,1]; return np.clip((v-128)/45,0,1)
l=scr('L1',(-5.75,-.75,31.4,45.7),90); r=scr('R1',(94.35,99.15,3.6,18.05),-90); h,w=280,int(280*14.3/4.9); l=cv2.resize(l,(w,h)); r=cv2.resize(r,(w,h)); cv2.imwrite('/tmp/p/scr.png',(np.vstack([l,r])*255).astype(np.uint8)); np.save('/tmp/p/scr.npy',np.stack([l,r]))
import os
if os.path.exists(EV+A+'vegas.png'):
    v=Image.open(EV+A+'vegas.png').convert('RGBA'); img=put(img,v,94.65,3.7,99.2,17.95,-90); img=put(img,v,-5.3,31.8,-.75,46.05,90)
done('mwc-2026',img)
