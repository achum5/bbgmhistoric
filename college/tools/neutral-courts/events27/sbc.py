import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
TAN=(124,164,196); PALE=(176,200,218); NV=(62,26,16); W=(246,246,246); BK2=(44,28,26); GD=(66,176,236); S=40
img=K.wood(TAN,seed=1976,var=.05,grain=.028); pale=K.wood(PALE,seed=77,var=.045,grain=.022); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w); C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]; X_,Y_=xx/S-12,yy/S-8
for e in (0,1):
    d=X_ if e==0 else 94-X_; ins=(d>=0)&(((d-5.25)**2+(Y_-25)**2<22.146**2)&(Y_>3.34)&(Y_<46.66)|((d<9.86)&(Y_>3.34)&(Y_<46.66))); img[ins]=pale[ins]
    rect(img,*((0.25,19,18.8,31) if e==0 else (75.2,19,93.75,31)),NV)
out=(X_<0)|(X_>94)|(Y_<0)|(Y_>50); img[out]=NV
halfline(img,BK2); threes(img,BK2); boundary(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,(214,226,234),e)
for x in (-.32,94.32): LN((x,-3.2),(x,50.2),W,.1)
for x in (28,66): LN((x,-3),(x,0)); LN((x,0),(x,3),BK2); LN((x,50),(x,53)); LN((x,47),(x,50),BK2)
for x in (38,56): LN((x,-2),(x,0)); LN((x,50),(x,52))
for x,s,y0,y1 in ((-6.1,-1,-.5,17),(100.1,1,33,50.5)):
    for y in np.arange(-6.4,56,2.35):
        if not (y0-1.3<y<y1): LN((x,y),(x,y+1.25),W,.14)
    LN((x,y0),(x,y1),W,.14)
    for y in np.arange(y0,y1+.1,2.5): LN((x,y),(x+s*4.2,y),W,.12)
a=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/sun-belt.png').convert('RGBA')); on=a[...,3]>90; r,g,b=(a[...,i].astype(int) for i in range(3)); gold=on&(r>200)&(b<110); navy=on&(r<90); wh=on&~gold&~navy
big=lambda k,s=8: np.clip((cv2.GaussianBlur(cv2.resize((np.pad(k,3)*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC),(0,0),s*.95).astype(np.float32)-128)*3.2+128,0,255).astype(np.uint8)
t=slice(0,168)  # the letters; the floor has the league's two colors the other way round
A,G,N=big(on[t]),big(gold[t]),big(navy[t]); o=np.zeros(A.shape+(4,),np.float32); o[...,:3]=T(W)[:3]
for k,c in ((G,NV),(N,GD)): q=k[...,None]/255.; o[...,:3]=o[...,:3]*(1-q)+np.float32(T(c)[:3])*q
o[...,3]=A; o=Image.fromarray(o.astype(np.uint8)); o=o.crop(o.getbbox()); print(o.size); img=put(img,o,29.1,25.2-35.8*o.height/o.width/2,64.9,25.2+35.8*o.height/o.width/2)
cf=navy.copy(); cf[:180]=0; cf[:,:215]=0; m=big(cf); o=np.zeros(m.shape+(4,),np.uint8); o[...,:3]=T(BK2)[:3]; o[...,3]=m; cf=Image.fromarray(o); cf=cf.crop(cf.getbbox())
sb=wt('SUN BELT','Saira.ttf',BK2,750,100,tracking=.02); en=[(wt(w,'Saira.ttf',W,700,70,tracking=.03,stroke=2),a_,b_) for w,a_,b_ in (('SUN',2.7,8.75),('BELT',10.6,20.5),('CONFERENCE',21.9,47.3))]
for x,y in ((4.5,10.0),(76.2,35.7)): img=put(img,sb,x,y,x+13.3,y+2.95); img=put(img,cf,x+.1,y+3.55,x+13.2,y+4.3)
for w,p,q in en: img=put(img,w,95.1,p,98.7,q,-90); img=put(img,w,-4.7,50-q,-1.1,50-p,90)
pn=ink(Image.open(EV+'sbc/pen.png').convert('RGBA'),BK2); wb=wt('THE WAY TO BEACH','Montserrat[wght].ttf',BK2,600,tracking=.02)
for x,y in ((27.9,41.7),(56.8,3.95)): img=put(img,pn,x,y,x+9.4,y+9.4*pn.height/pn.width); img=put(img,wb,x+.6,y+3.35,x+8.5,y+4.05)
M=np.array(Image.open('/tmp/p/afr.png').convert('RGBA')); al=np.clip((M[...,:3].min(-1).astype(np.float32)-90)*2.2,0,255).astype(np.uint8); n_,l_,s_,_=cv2.connectedComponentsWithStats((al>60).astype(np.uint8)); hh,ww=al.shape
for i in range(1,n_):
    x_,y_,w_,h_,_a=s_[i]
    if y_+h_>=hh-1 or x_<=0 or x_+w_>=ww-1: al[cv2.dilate((l_==i).astype(np.uint8),np.ones((7,7)))>0]=0
o=np.full(M.shape,255,np.uint8); o[...,3]=al; o=Image.fromarray(o); c=int(o.width*.305); wing=o.crop((0,0,c,o.height)); wing=wing.crop(wing.getbbox()); tx=o.crop((c,0,o.width,o.height)); tx=tx.crop(tx.getbbox())
for x in (3.1,83.5): img=put(img,wing,x,-3.7,x+2.4,-1.35); img=put(img,tx,x+3.0,-3.1,x+8.4,-1.75)
done('sbc-2026',img)
