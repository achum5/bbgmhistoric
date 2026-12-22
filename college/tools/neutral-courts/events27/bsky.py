import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'bsky/'; WD=(112,172,205); W=(246,246,246); BK2=(28,27,27); NV=(122,68,20); LB=(212,192,108); GR=(42,158,72)
img=K.wood(WD,seed=2027,var=.075,grain=.03); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
def ink(f,sel,c):
    """One color of an official file as a mask in ink c."""
    a=np.array(Image.open(f).convert('RGBA')) if isinstance(f,str) else np.array(f); o=np.zeros(a.shape,np.uint8); o[...,:3]=T(c)[:3]; o[...,3]=(np.clip(sel(a[...,:3].astype(np.float32)),0,1)*a[...,3]).astype(np.uint8); o=Image.fromarray(o); return o.crop(o.getbbox())
# center: the arena's mark, straight stripes (redrawn sharp from its file)
m=Image.open(D+'Idaho-Central-Arena-Logo-Primary-White.png').convert('RGBA'); m=m.crop((0,0,268,257)); a=np.array(m)[...,3]; ys,xs=np.where(a>60); bx=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); a=a[bx[1]:bx[3],bx[0]:bx[2]]; k=8; q=cv2.GaussianBlur(cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC),(0,0),k*.45).astype(np.float32); q=np.clip((q-128)*3+128,0,255).astype(np.uint8); g=np.zeros(q.shape+(4,),np.uint8); g[...,:3]=T(GR)[:3]; g[...,3]=q
f_=900/612; P=np.float64([[22,1483],[30,1535],[50,1576],[82,1605],[125,1622],[354,1322],[375,1361],[379,1416]]); G=np.float64([[32.9,28.0],[33.1,32.2],[34.4,35.5],[36.9,37.8],[40.2,39.4],[59.6,14.1],[61.2,17.4],[61.6,21.8]])
P[:,1]-=1275; P/=f_; sx,ox=np.polyfit(P[:,0],G[:,0],1); sy,oy=np.polyfit(P[:,1],G[:,1],1); print('mark',sx,ox,sy,oy,np.abs(np.c_[P[:,0]*sx+ox,P[:,1]*sy+oy]-G).max(0)); img=put(img,Image.fromarray(g),ox+sx*bx[0],oy+sy*bx[1],ox+sx*bx[2],oy+sy*bx[3])
halfline(img,BK2); K.arc(img,47,25,6,0,360,BK2,.17) if hasattr(K,'arc') else center_circle(img,BK2)
out=(X_<0)|(X_>94)|(Y_<0)|(Y_>50); img[out]=BK2
for e in (0,1):
    d=X_ if e==0 else 94-X_; img[(d>=0)&(d<=19)&(abs(Y_-25)<=6)]=BK2
threes(img,BK2); boundary(img,BK2)
for e in (0,1):
    lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,W,e); f=(lambda x:x) if e==0 else (lambda x:94-x)
    for y in np.arange(-6.5,56,2.0): LN((f(-6.75),y),(f(-6.75),y+.9),W,.17)
for x in (28,66): LN((x,-3),(x,0)); LN((x,0),(x,3),BK2); LN((x,50),(x,53)); LN((x,47),(x,50),BK2)
bs=np.array(Image.open(D+'main.png').convert('RGBA')); r=bs[...,:3].astype(int); m1=(r[...,0]<60)&(r[...,2]>140); w1=np.clip((r[...,0]-0)/113.,0,1)
t=bs[...,:3].astype(np.float32); B0,L0=np.float32([0,93,170]),np.float32([113,205,228]); o=t.copy(); a1=np.clip(((t-B0)@(L0-B0))/((L0-B0)@(L0-B0)),0,1); isl=(r[...,0]<150); lo=np.float32(T(NV)[:3])+(np.float32(T(LB)[:3])-np.float32(T(NV)[:3]))*a1[...,None]; o[isl]=lo[isl]; bs[...,:3]=np.clip(o,0,255).astype(np.uint8); bs=Image.fromarray(bs)
for x,y in ((27.35,6.1),(55.75,38.1)): img=put(img,bs,x,y,x+10.95,y+10.95*.765)
# STARCH MADNESS, white with its worn specks and a blue edge
j=cv2.imread(D+'jpg-starch-madness-2025-612x938.jpg')[0:262,50:580]; j=cv2.resize(j,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC).astype(np.float32); bl=np.clip((j[...,0]-j[...,2]-20)/70,0,1)*(j[...,2]<170); 
PL=[[(100,74),(342,74),(296,340),(290,371),(54,371)],[(448,74),(504,74),(514,372),(316,372),(316,350)],[(595,74),(700,74),(745,110),(742,200),(720,300),(680,350),(640,371),(536,369)],[(800,74),(872,74),(814,372),(752,372)],[(800,74),(872,74),(947,372),(868,372)],[(930,74),(996,74),(947,372),(885,372)],[(1042,74),(1100,74),(1060,372),(992,372)],[(1042,74),(1174,74),(1163,133),(1040,133)],[(1030,190),(1137,190),(1126,248),(1030,248)],[(1010,310),(1132,310),(1120,372),(992,372)],[(1215,72),(1345,90),(1338,172),(1280,180),(1330,240),(1322,310),(1290,350),(1240,374),(1180,365),(1163,330),(1168,260),(1225,262),(1195,190),(1190,110)],[(1360,70),(1540,70),(1540,376),(1335,376),(1340,250)]]
pm=np.zeros(bl.shape,np.uint8); pm[:int((120+24.4)*6)]=1
for p in PL: cv2.fillPoly(pm,[np.int32([((a/3-10)*6,(b/3+120)*6) for a,b in p])],1)
bl=bl*pm; n,l,s,_=cv2.connectedComponentsWithStats((bl>.45).astype(np.uint8)); keep=np.zeros(bl.shape,np.uint8)
for i in range(1,n):
    if s[i,4]>9000 and s[i,1]+s[i,3]<250*6 and s[i,3]>300: keep[l==i]=1
n,l,s,_=cv2.connectedComponentsWithStats(1-keep); full=keep.copy()
for i in range(1,n):
    if s[i,4]<5200: full[l==i]=1
full=(cv2.GaussianBlur(full.astype(np.float32),(0,0),5)>.5).astype(np.uint8); ys,xs=np.where(full); pad=40; y0,y1,x0,x1=max(ys.min()-pad,0),ys.max()+pad,max(xs.min()-pad,0),xs.max()+pad; full=np.pad(full,60)[y0+0:y1+120,x0:x1+120]; keep=np.pad(keep,60)[y0:y1+120,x0:x1+120]
sp=((full>0)&(keep==0)).astype(np.float32); el=cv2.getStructuringElement(2,(31,31)); edge=cv2.dilate(full,el); sh=cv2.warpAffine(edge,np.float32([[1,0,14],[0,1,12]]),edge.shape[::-1]); al=cv2.GaussianBlur(np.maximum(edge,sh).astype(np.float32),(0,0),2.5); fw=cv2.GaussianBlur(full.astype(np.float32),(0,0),2.5)[...,None]; sp=cv2.GaussianBlur(sp,(0,0),2)[...,None]
c1=np.float32(T(NV)[:3]); c2=np.float32(T(W)[:3]); c3=np.float32((168,190,222)); col=c1*(1-fw)+(c2*(1-sp)+c3*sp)*fw; sm=Image.fromarray(np.dstack([col.astype(np.uint8),(al*255).astype(np.uint8)])); sm=sm.crop(sm.getbbox()); print('starch',sm.size)
ic=ink(D+'ICCU-logo-2color.png',lambda t:np.ones(t.shape[:2],np.float32),W)
for x,y,xr,yy_ in ((28.35,38.95,36.4,43.45),(56.65,4.1,64.8,8.95)): img=put(img,sm,x,y,x+9.35,y+9.35*sm.height/sm.width); img=put(img,ic,xr-5.7,yy_,xr,yy_+5.7*ic.height/ic.width)
# ends
wide=Image.open(D+'IdahoCentralArena_Logo_ExtraWide-White.png').convert('RGBA'); A=np.array(wide); al=cv2.resize(A[...,3],None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC); al=np.clip((cv2.GaussianBlur(al,(0,0),2.2).astype(np.float32)-128)*3+128,0,255).astype(np.uint8); H_,W_=al.shape
def piece(a0,a1):
    z=al[:,int(a0*W_):int(a1*W_)].copy(); o=np.zeros(z.shape+(4,),np.uint8); o[...,:3]=T(W)[:3]; o[...,3]=z; o=Image.fromarray(o); return o.crop(o.getbbox())
A2=np.array(wide)[...,3]; cs=np.where(A2[:,:].max(0)>90)[0]; idc=np.array(piece(.18,.7425)); n,l,s,_=cv2.connectedComponentsWithStats((idc[...,3]>90).astype(np.uint8))
for i in range(1,n):
    if s[i,4]<s[1:,4].max()*.12: idc[l==i,3]=0
idc=Image.fromarray(idc); idc=idc.crop(idc.getbbox()); ar=piece(.768,1.0)
u=st('BIGSKYCONF.COM','Kreon-Bold.ttf',W,tracking=.035); ST=np.array(sm); fl=Image.fromarray(np.dstack([np.full(full.shape+(3,),246,np.uint8),(cv2.GaussianBlur(full.astype(np.float32),(0,0),2)*255).astype(np.uint8)])); fl=fl.crop(fl.getbbox()); a_=np.array(fl)[...,3]; row=np.argmin((a_>99).sum(1)[int(a_.shape[0]*.45):int(a_.shape[0]*.7)])+int(a_.shape[0]*.45); s1=fl.crop((0,0,fl.width,row)); s2=fl.crop((0,row,fl.width,fl.height)); s1,s2=[z.crop(z.getbbox()) for z in (s1,s2)]
hs=st('#','Anton-Regular.ttf',W,px=400).transform((420,520),Image.AFFINE,(1,.22,-60,0,1,0),Image.BICUBIC); hs=hs.crop(hs.getbbox()); h0=400; tag=Image.new('RGBA',(5200,h0),(246,246,246,0)); x=0
for z,gp in ((hs,30),(s1,20),(s2,0)): z=z.resize((int(z.width*h0/z.height*(.8 if z is hs else .95)),h0),Image.LANCZOS); tag.alpha_composite(z,(x,0)); x+=z.width+gp
tag=tag.crop(tag.getbbox())
def end(img,e,items):
    rt=90 if e==0 else -90
    for im,ya,yb,d0,d1 in items:                   # ya..yb along the end (low..high y), d0..d1 distance from the baseline
        a,b=(-d1,-d0) if e==0 else (94+d0,94+d1); img=put(img,im,a,ya,b,yb,rt)
    return img
img=end(img,1,[(idc,4.3,19.0,4.2,6.05),(ar,9.3,15.2,2.9,3.55),(u,27.4,49.4,4.4,6.05)])
img=end(img,0,[(idc,28.2,42.9,4.2,6.05),(ar,32.0,37.9,2.9,3.55),(tag,4.6,19.6,4.3,6.1)])
done('bsky-2026',img)
