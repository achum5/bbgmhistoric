import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
D=EV+'bso/'; S=40; WD=(134,180,214); NV=(58,38,26); BL=(222,196,164); OR=(34,92,214); W=(244,246,246); BK2=(44,32,26); C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
img=K.wood(WD,seed=2026,var=.045,grain=.024); LN=lambda a,b,c=BK2,w=.15: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
# the picture collage, read off four stills (players taken out), as how much it darkens the paint
m=np.load(D+'lane.npy').astype(np.float32); s=60; t=m[int(1.15*s):int(12.75*s),int(5.12*s):int(19.9*s)]
b,g,r=t[...,0],t[...,1],t[...,2]; bad=((b-r<22)|(b<112)).astype(np.uint8); bad=cv2.dilate(bad,np.ones((9,9)))
xs,ys=np.meshgrid(np.arange(t.shape[1])/s+5.12+74,np.arange(t.shape[0])/s+1.15+18); d=np.hypot(xs-88.75,ys-25); bad[(abs(d-4.05)<.28)&(xs<90.6)]=1; bad[(xs>=88.4)&(xs<90.6)&(abs(abs(ys-25)-4.35)<.3)]=1
t=cv2.inpaint(np.clip(t,0,255).astype(np.uint8),bad,9,cv2.INPAINT_TELEA).astype(np.float32); 
cx=[int((v-307)) for v in (310,462,614,766,918,1070)]; ry=lambda j:int(62-69+105*j)
def cell(dst,src):
    (i,j),(k,l)=dst,src; h_=104; w_=148; y0_,yl=max(ry(j),0),max(ry(l),0); q=t[yl:yl+h_,cx[k]:cx[k]+w_]; q=q[:max(0,min(h_,t.shape[0]-y0_))]; ww_=min(q.shape[1],t.shape[1]-cx[i]); t[y0_:y0_+q.shape[0],cx[i]:cx[i]+ww_]=q[:,:ww_]
for d_,s_ in (((0,6),(3,6)),((1,0),(3,0)),((1,1),(3,1)),((1,2),(3,2)),((1,3),(4,3)),((2,0),(4,0)),((2,1),(4,2)),((2,2),(3,1)),((2,4),(3,4)),((2,5),(0,5)),((1,5),(4,5)),((5,0),(3,0)),((5,2),(4,2)),((2,6),(1,6)),((4,6),(5,6)),((1,5),(3,5)),((2,5),(3,5))): cell(d_,s_)
base=np.percentile(t.reshape(-1,3),88,0); T_=1-(1-np.clip(t/base,.72,1.03))*.85; T_=cv2.resize(T_,(int(15*S),int(12*S)),interpolation=3)
def rep(h,w,k=0,oy=0,ox=0):
    a=np.rot90(T_,k); a=np.tile(a,(h//a.shape[0]+2,w//a.shape[1]+2,1)); return a[oy:oy+h,ox:ox+w]
H_,W_=img.shape[:2]; paint=np.zeros_like(img,dtype=np.float32); 
z=np.zeros((H_,W_),np.uint8)  # 0 blue, 1 white, 2 orange
wob=lambda v,a,f,p: a*np.sin(v*f+p)+a*.5*np.sin(v*f*2.7+p*2)
z[(X_<0)&(Y_>12.2-.35*(X_)*.6)]=1; z[(X_<0)&(Y_>27.0+wob(X_,.12,2.1,.4))]=2
z[(X_>94)&(Y_>-3.2-(X_-94)*.12)]=1; z[(X_>90)&(X_<=94)&(Y_<0)&(Y_>-.25-(X_-90)*.72)]=1; z[(X_>94)&(Y_>21.35+wob(X_,.08,2.4,1.))]=2; z[(Y_>50)]=2
for i,c in enumerate((BL,W,OR)): paint[z==i]=c
tx=np.ones((H_,W_,3),np.float32); y0,y1,x0,x1=C2(0,0)[1],C2(0,50)[1],C2(0,0)[0],C2(94,0)[0]
tx[:y0]=rep(y0,W_,1,60,0); tx[y1:]=rep(H_-y1,W_,1,0,200); tx[y0:y1,:x0]=rep(y1-y0,x0,2,0,60); tx[y0:y1,x1:]=rep(y1-y0,W_-x1,0,0,0)
st_=np.where(z[...,None]==0,1.,np.where(z[...,None]==1,.38,.55)).astype(np.float32); paint=paint*(1-(1-tx)*st_)
out=(X_<0)|(X_>94)|(Y_<0)|(Y_>50); img[out]=np.clip(paint,0,255).astype(np.uint8)[out]
for e in (0,1):
    a=np.empty((12*S,19*S,3),np.float32); a[:]=BL; a[:,4*S:]*=T_; a=np.clip(a,0,255).astype(np.uint8)
    if e==0: a=cv2.rotate(a,cv2.ROTATE_180)
    x=C2(0 if e==0 else 75,19)[0]; y=C2(0,19)[1]; img[y:y+a.shape[0],x:x+a.shape[1]]=a
halfline(img,BK2); threes(img,BK2); boundary(img,W)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
LN((0,0),(0,50),W); LN((94,0),(94,50),W)
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
u=cv2.imread(D+'up-c.png'); k=6; u=cv2.resize(u,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); u8=cv2.bilateralFilter(u,9,22,7); f=u8.astype(int)
nv=(f.max(2)<118)&(f[...,1]<f[...,0]+6); nv=nv.astype(np.uint8); n_,l_,s_,_=cv2.connectedComponentsWithStats(nv); big=(l_==1+s_[1:,4].argmax()).astype(np.uint8); big=cv2.morphologyEx(big,cv2.MORPH_CLOSE,np.ones((5,5)))
c_,_=cv2.findContours(big,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); al=np.zeros(big.shape,np.uint8); cv2.drawContours(al,[max(c_,key=cv2.contourArea)],-1,255,-1); al=cv2.GaussianBlur(al,(0,0),3); ys,xs=np.where(al>128); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); print('logo',box)
sh=np.clip(u8.astype(np.float32)*1.6-cv2.GaussianBlur(u8,(0,0),7).astype(np.float32)*.6,0,255).astype(np.uint8); lg=Image.fromarray(np.dstack([sh[...,::-1],al])).crop(box); w=31.9; h=w*lg.height/lg.width; img=put(img,lg,47-w/2,25.2-h/2,47+w/2,25.2+h/2)
for x in (46.92,47.08): K.line(img,(x,25.2-h/2),(x,25.2+h/2),(150,190,214),.03)
bs=Image.open('/home/user/bbgmhistoric/college/conferences/big-south.png').convert('RGBA'); a=np.array(bs); blu=(a[...,2].astype(int)-a[...,0]>60); wb=a.copy(); wb[blu,:3]=250; wh=Image.fromarray(wb); wh=wh.resize((wh.width*4,wh.height*4),3)
img=put(img,wh,75.75,19.9,78.35,30.2,-90); img=put(img,wh,15.65,19.8,18.25,30.1,90)
q=int(500*.18); sx=a[:,:q].copy(); sx[~blu[:,:q],3]=0; sx=Image.fromarray(sx); sx=sx.crop(sx.getbbox()); sx=sx.resize((sx.width*4,sx.height*4),3); img=put(img,sx,-4.7,-3.55,-2.2,-.5)
bx=a[:,85:212].copy(); bx[blu[:,85:212],3]=0; bx=Image.fromarray(bx); bx=bx.crop(bx.getbbox()); bx=bx.resize((bx.width*4,bx.height*4),3); img=put(img,bx,-5.5,-3.0,-3.9,-1.4)
bg=wt('BIG SOUTH','Montserrat[wght].ttf',NV,800,tracking=.02); cf=wt('CONFERENCE','Montserrat[wght].ttf',(120,90,80),600,tracking=.62)
img=put(img,bg,-4.35,16.4,-2.35,33.6,90); img=put(img,cf,-1.75,16.6,-1.15,33.4,90)
f1,f2=wt('FREED','Anton-Regular.ttf',NV,400) if 0 else st('FREED','Anton-Regular.ttf',NV,.01,2),st('M HALL','Anton-Regular.ttf',NV,.01,2)
img=put(img,f1,95.9,17.35,98.2,23.4,-90); img=put(img,f2,95.9,25.75,98.2,33.7,-90)
def disc(cx,cy,R):
    cv2.circle(img,C2(cx,cy),int(R*S),NV,-1,cv2.LINE_AA); cv2.circle(img,C2(cx,cy),int(R*.86*S),W,int(.12*S),cv2.LINE_AA)
    for a0 in (150,270,30):
        c=np.array([cx+.46*R*np.cos(np.radians(a0+14)),cy+.46*R*np.sin(np.radians(a0+14))]); p=[]
        for i in range(10): q=np.radians(a0+36*i); rr=(.36 if i%2==0 else .145)*R; p.append(C2(c[0]+rr*np.cos(q),c[1]+rr*np.sin(q)))
        cv2.fillPoly(img,[np.int32(p)],W,cv2.LINE_AA)
disc(97.05,24.6,1.25)
jc=wt('JOHNSON CITY, TENNESSEE','Montserrat[wght].ttf',(80,60,70),600,tracking=.34); img=put(img,jc,94.85,17.4,95.4,33.7,-90)
j1=st('JOHNSON CITY','Anton-Regular.ttf',BK2,.05); j2=wt('TENNESSEE','Montserrat[wght].ttf',BK2,800,tracking=.5); img=put(img,j1,96.4,-3.75,100.1,-2.95); img=put(img,j2,96.4,-2.75,100.1,-2.4)
M=np.array(Image.open('/tmp/p/afr.png').convert('RGBA')); al=np.clip((M[...,:3].min(-1).astype(np.float32)-90)*2.2,0,255).astype(np.uint8); n_,l_,s_,_=cv2.connectedComponentsWithStats((al>60).astype(np.uint8)); hh,ww=al.shape
for i in range(1,n_):
    x_,y_,w_,h_,_a=s_[i]
    if y_+h_>=hh-1 or x_<=0 or x_+w_>=ww-1: al[cv2.dilate((l_==i).astype(np.uint8),np.ones((7,7)))>0]=0
o=np.zeros(M.shape,np.uint8); o[...,:3]=T(BK2)[:3]; o[...,3]=al; o=Image.fromarray(o); c=int(o.width*.305); wing=o.crop((0,0,c,o.height)); wing=wing.crop(wing.getbbox()); tx_=o.crop((c,0,o.width,o.height)); tx_=tx_.crop(tx_.getbbox())
for x,y in ((28.7,3.2),(54.9,38.6)): img=put(img,wing,x+2.9,y,x+7.5,y+4.1); img=put(img,tx_,x,y+4.9,x+10.3,y+7.25)
done('bso-2026',img)
