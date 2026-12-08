# Big 12 2026 center logo, step 2 of 2 (after b12_26_logo_a.py): the image-based crest/banner
# from the logo's own shapes, keylines measured on the floor, the company's P66 shield
import cv2, numpy as np
from PIL import Image
S=120; X0,X1,Y0,Y1=36.6,57.4,15.2,35.0
wf=np.load('/tmp/b12/w/logo_wf.npy'); sf=np.load('/tmp/b12/w/logo_sf.npy')
H,W=wf.shape
sx,sy,cx,cy=np.load('/tmp/b12/w/conffit.npy'); cx=47.0
a=np.array(Image.open('/tmp/dl/b12/big-12.png').convert('RGBA')).astype(int)
# soft (anti-aliasing aware) layer fractions: each pixel = red + white + gray stroke
al=a[...,3]/255.0; Cm=a[...,:3]*al[...,None]
M=np.array([[254.9,255,193.0],[68.3,255,196.9],[56.3,255,199.9]])
Minv=np.linalg.pinv(np.vstack([M,np.ones((1,3))*255]))
rhs=np.concatenate([Cm.reshape(-1,3),(al*255).reshape(-1,1)],1)
fr=np.clip(rhs@Minv.T,0,1).reshape(a.shape[0],a.shape[1],3)
cred=fr[...,0]; cwh=fr[...,1]
UP=8
def polys(mask):
    m=cv2.resize(mask.astype(np.float32),None,fx=UP,fy=UP,interpolation=cv2.INTER_LINEAR)
    m=cv2.GaussianBlur(m,(0,0),UP*0.35)
    b=(m>0.5).astype(np.uint8)
    cs,hier=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=[]
    for i,c in enumerate(cs):
        c=cv2.approxPolyDP(c,UP*0.15,True)[:,0,:].astype(np.float64)
        u=(c[:,0]+0.5)/UP-0.5; v=(c[:,1]+0.5)/UP-0.5
        Xf=cx+(u-244.5)*sx; Yf=cy+(v-151)*sy
        out.append((np.stack([(Xf-X0)*S,(Yf-Y0)*S],1), hier[0][i][3]>=0))
    return out
def raster(pl):
    can=np.zeros((H,W),np.uint8)
    for p,hole in sorted(pl,key=lambda t:t[1]):
        pts=np.round(p*16).astype(np.int32)
        cv2.fillPoly(can,[pts],0 if hole else 255,lineType=cv2.LINE_AA,shift=4)
    return can.astype(np.float32)/255
frame=raster(polys(cred+cwh)); field=raster(polys(cwh))
d=cv2.distanceTransform((frame<0.5).astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
WKW,BKW=0.21,0.19
cov_bk=np.clip((WKW+BKW)*S-d+0.5,0,1); cov_wk=np.clip(WKW*S-d+0.5,0,1)
# composite: start from the image-based logo
col=np.clip((wf-0.5)*3+0.5,0,1)        # 1 white, 0 black
alp=np.clip((sf-0.5)*3+0.5,0,1)
def over(cov,val):
    global col,alp
    col=col*(1-cov)+val*cov; alp=np.maximum(alp,cov)
# the image-based layer only stands for the crest (top) and banner/crest (bottom): beside the frame
# nothing shows past the drawn keylines
yy,xx=np.mgrid[0:H,0:W]; Xg=X0+(xx+0.5)/S; Yg=Y0+(yy+0.5)/S
keep=(d<=(WKW+BKW)*S+0.5)|((np.abs(Xg-47)<6.9)&((Yg<21.5)|(Yg>30.0)))
alp=alp*keep
over(cov_bk,0.0)
# the banner's end keylines run up to the frame's white keyline (T join)
yy,xx=np.mgrid[0:H,0:W]; Xg=X0+(xx+0.5)/S; Yg=Y0+(yy+0.5)/S; DXg=np.abs(Xg-47)
endWk=((DXg>=6.39)&(DXg<6.61)&(Yg<=32.243+0.01594*DXg**2-0.2)&(Yg>29.5)).astype(np.float32)
endWk=cv2.GaussianBlur(endWk,(0,0),0.7)
over(endWk*(alp>0.5),1.0)
over(cov_wk,1.0); over(frame,0.0); over(field,1.0)
BL=np.array([22,22,24],np.float32); WH=np.array([242,242,242],np.float32)
rgb=(BL*(1-col[...,None])+WH*col[...,None]).astype(np.uint8)
im=Image.fromarray(np.dstack([rgb,(alp*255).astype(np.uint8)]),'RGBA')
p=Image.open('/tmp/b12/w/p66.png')
pw=5.05; ph=pw*p.height/p.width
pp=p.resize((int(round(pw*S)),int(round(ph*S))),Image.LANCZOS)
im.alpha_composite(pp,(int(round((47-pw/2-X0)*S)),int(round((15.77-Y0)*S))))
ys,xs=np.nonzero(np.array(im)[...,3]>8)
print('logo extent ft x',X0+xs.min()/S,X0+(xs.max()+1)/S,'y',Y0+ys.min()/S,Y0+(ys.max()+1)/S)
im.save('/tmp/b12/w/b12-center-logo.png')
open('/tmp/b12/w/b12-center-logo.txt','w').write('canvas origin ft %.3f %.3f, %d px/ft, size %dx%d\n'%(X0,Y0,S,W,H))
v=Image.new('RGBA',im.size,(134,128,124,255)); v.alpha_composite(im); v.convert('RGB').resize((W//3,H//3),Image.LANCZOS).save('/tmp/b12/w/logo_final_v.jpg')
v.convert('RGB').crop((0,int(4.5*S),int(8*S),int(11*S))).save('/tmp/b12/w/logo_final_z.jpg')
