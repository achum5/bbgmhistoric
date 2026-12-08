# Big 12 2026 center logo, step 1 of 2 (then b12_26_logo_b.py): from the overhead
# frame rectified to court feet (r2_60.png, 60 px/ft, origin 33,8 ft), the crest and
# banner silhouette, black/white, the players and the video progress bar taken out
# (mirror image / the Big 12 logo), the line paint inpainted; crest bottom and banner
# ends as measured shapes. Writes logo_wf.npy / logo_sf.npy.
# clean center logo: silhouette (symmetric) + black/white by luminance, lines and players fixed
import cv2, numpy as np
from PIL import Image
r=cv2.imread('/tmp/b12/w/r2_60.png'); F=60; ox,oy=33,8
S=120; X0,X1,Y0,Y1=36.6,57.4,15.2,35.0
c=r[int((Y0-oy)*F):int((Y1-oy)*F), int((X0-ox)*F):int((X1-ox)*F)]
c=cv2.resize(c,None,fx=S/F,fy=S/F,interpolation=cv2.INTER_CUBIC)
H,W=c.shape[:2]
lum=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(np.float32)
b,g,rr=[c[...,i].astype(np.float32) for i in range(3)]
red=(rr>150)&(rr-g>60)
yy,xx=np.mgrid[0:H,0:W]; X=X0+(xx+0.5)/S; Y=Y0+(yy+0.5)/S
mx=np.clip(((94-X)-X0)*S-0.5,0,W-1).round().astype(int)
def mirror(a): return a[yy,mx]
def fill_holes(m):
    m=m.astype(np.uint8); h,w=m.shape; ff=m.copy(); mask=np.zeros((h+2,w+2),np.uint8)
    cv2.floodFill(ff,mask,(0,0),1); return (m|(1-ff)).astype(bool)
# progress bar of the video (b12-2 rows 1430-1444)
Hc=np.load('/tmp/b12/w/H2_i2c.npy'); Hi=np.linalg.inv(Hc)
P=np.stack([X,Y,np.ones_like(X)],-1)@Hi.T; iy=P[...,1]/P[...,2]; ix=P[...,0]/P[...,2]
bar=(iy>1424)&(iy<1451)
outside=(iy>1542)|(ix<0)|(ix>2756)|(iy<0)
dark=((lum<70)&~bar&~outside)
dark[:,np.abs(X[0]-47)<0.22]=False
for (x0_,x1_,y0_,y1_) in [(36.6,40.0,15.2,20.3),(53.8,57.4,32.6,35.2)]: dark[(X>=x0_)&(X<x1_)&(Y>=y0_)&(Y<y1_)]=False
dark=cv2.morphologyEx(dark.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)).astype(bool)
BIG=10**6
dh=cv2.dilate(dark.astype(np.uint8),np.ones((1,37),np.uint8)).astype(bool); dv=cv2.dilate(dark.astype(np.uint8),np.ones((37,1),np.uint8)).astype(bool)
anyc=dh.any(0); top=np.where(anyc,dh.argmax(0),BIG); bot=np.where(anyc,H-1-dh[::-1].argmax(0),-1)
anyr=dv.any(1); lft=np.where(anyr,dv.argmax(1),BIG); rgt=np.where(anyr,W-1-dv[:,::-1].argmax(1),-1)
xs=X[0]; mcol=np.clip(((94-xs)-X0)*S-0.5,0,W-1).round().astype(int)
top=np.maximum(top,top[mcol]); bot=np.minimum(bot,bot[mcol])
# rows: left edge vs mirrored right edge
rx=X0+(rgt+0.5)/S; lx=X0+(lft+0.5)/S
lx2=np.maximum(lx,94-rx); 
# fill the half-line columns from their neighbours
cb=np.abs(xs-47)<0.22; c47=int((47.25-X0)*S)
top[cb]=top[c47]; bot[cb]=bot[c47]
colin=(yy>=top[None,:])&(yy<=bot[None,:])
rowin=(X>=lx2[:,None])&(X<=(94-lx2)[:,None])
sil=colin&rowin
# below the banner only the crest's round bottom shows: measured on the overhead as three
# concentric circles (rms 0.01 ft) and the banner's bottom edge as a parabola
DX=X-47; rad=np.hypot(DX,Y-30.715); R1,R2,R3=3.033,3.245,3.459
below=(np.abs(DX)<=6.81)&(Y>32.243+0.01594*DX**2)
sil=np.where(below, rad<R3, sil)
# banner: vertical ends at |dx| 6.81, outline 0.2 ft + white keyline 0.22 ft (right end, clear of the bar)
YBB=32.243+0.01594*DX**2
inB=(np.abs(DX)<=6.81)&(Y<=YBB)&(Y>=30.0)
sil=np.where(inB,True,sil)
sil[(np.abs(DX)>6.81)&(np.abs(DX)<9)&(Y>30.3)]=False
e=np.minimum(6.81-np.abs(DX),YBB-Y)
bOut=inB&(e<0.2); bWk=inB&(e>=0.2)&(e<0.42)
print('sil frac',sil.mean())
np.save('/tmp/b12/w/dbg_dark.npy',dark); np.save('/tmp/b12/w/dbg_sil.npy',sil); np.save('/tmp/b12/w/dbg_lx2.npy',lx2)
# lines painted over the logo: inpaint them out of the luminance first
rad0=np.hypot(X-47,Y-25)
lm=(np.abs(rad0-6.0)<0.09)|((np.abs(X-47)<0.14)&~((Y>30.95)&(Y<31.95)))
lum=cv2.inpaint(np.clip(lum,0,255).astype(np.uint8),lm.astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32)
# black / white
wht=lum>130
# players: in the letter field from the Big 12 logo, elsewhere the mirror
sx,sy,cx,cy=np.load('/tmp/b12/w/conffit.npy')
a=np.array(Image.open('/tmp/dl/b12/big-12.png').convert('RGBA')).astype(int)
A=a[...,3]>128; R_,G_,B_=a[...,0],a[...,1],a[...,2]
cred=(A&(R_>180)&(G_<120)).astype(np.float32); cwh=(A&(R_>235)&(G_>235)&(B_>235)).astype(np.float32)
Uc=((X-cx)/sx+244.5).astype(np.float32); Vc=((Y-cy)/sy+151).astype(np.float32)
rw=cv2.remap(cwh,Uc,Vc,cv2.INTER_LINEAR,borderValue=0); rr2=cv2.remap(cred,Uc,Vc,cv2.INTER_LINEAR,borderValue=0)
inner=cv2.erode(((cred+cwh)>0).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32)
ri=cv2.remap(inner,Uc,Vc,cv2.INTER_LINEAR,borderValue=0)>0.5
occ=np.zeros((H,W),bool)
for (x0,x1,y0,y1) in [(36.6,41.6,15.2,20.9),(47.2,51.0,22.2,25.9),(44.2,47.6,25.4,29.2),(46.3,49.6,28.3,30.6)]:
    occ|=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
occ|=bar
Z=ri.copy()
wht=np.where(Z, rw>=rr2, wht)
rest=occ&~Z&~mirror(occ)
# a black keyline all round the outside
di=cv2.distanceTransform(sil.astype(np.uint8),cv2.DIST_L2,5)/S

wht=np.where(rest, mirror(wht), wht)
wht=np.where(below,(rad>R1)&(rad<R2),wht)
wht=np.where(bOut,False,np.where(bWk,True,wht))
wht[inB&(e>=0.42)&(e<0.6)]=False
# the bar crossed the left end: its interior comes from the right end
li=inB&(DX<-5.5)&(e>=0.42); wht=np.where(li,mirror(wht),wht)
# smooth edges
wht=wht&~(di<0.12)
wf=cv2.GaussianBlur(wht.astype(np.float32),(0,0),1.3)
sf=cv2.GaussianBlur(sil.astype(np.float32),(0,0),1.3)
np.save('/tmp/b12/w/logo_wf.npy',wf); np.save('/tmp/b12/w/logo_sf.npy',sf)
BL=np.array([22,22,24],np.float32); WH=np.array([242,242,242],np.float32)
t=np.clip((wf-0.5)*3+0.5,0,1)[...,None]
rgb=(BL*(1-t)+WH*t).astype(np.uint8)
alpha=(np.clip((sf-0.5)*3+0.5,0,1)*255).astype(np.uint8)
im=Image.fromarray(np.dstack([rgb,alpha]),'RGBA')
# Phillips 66 shield (the company's own art) over its place
import cairosvg, io
svg=open('/tmp/dl/b12/p66-footer.svg').read()
p=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=2400))).convert('RGBA')
pa=np.array(p); ys,xs=np.nonzero(pa[...,3]>20)
# shield only: rows above the tagline (first big empty row gap)
rowsum=(pa[...,3]>20).sum(1); gap=[y for y in range(int(pa.shape[0]*0.5),pa.shape[0]) if rowsum[y]==0]
p=p.crop((0,0,p.width,gap[0])); pa=np.array(p); ys,xs=np.nonzero(pa[...,3]>20); p=p.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
p.save('/tmp/b12/w/p66.png')
print('p66 art',p.size)
pw=5.05; ph=pw*p.height/p.width
pp=p.resize((int(round(pw*S)),int(round(ph*S))),Image.LANCZOS)
im.alpha_composite(pp,(int(round((47-pw/2-X0)*S)),int(round((15.77-Y0)*S))))
im.save('/tmp/b12/w/logo_bw.png')
v=Image.new('RGBA',im.size,(120,116,117,255)); v.alpha_composite(im); v.convert('RGB').resize((W//3,H//3)).save('/tmp/b12/w/logo_bw_v.jpg')
