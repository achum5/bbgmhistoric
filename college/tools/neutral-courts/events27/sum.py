import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'sum/'; WD=(96,152,200); TN=(62,98,138); W=(244,247,247); BK2=(26,30,36)
img=K.wood(WD,seed=1605,var=.07,grain=.032); tan=K.wood(TN,seed=58,var=.075,grain=.034); LN=lambda a,b,c=BK2,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
out=(X_<0)|(X_>94)|(Y_<0)|(Y_>50); img[out]=tan[out]
for e in (0,1):
    d=X_ if e==0 else 94-X_; ins=(d>=0)&(Y_>3.34)&(Y_<46.66)&(((d-5.25)**2+(Y_-25)**2<22.146**2)|(d<9.86)); lane=((d<19)&(abs(Y_-25)<6))|((d-19)**2+(Y_-25)**2<36); m=ins&~lane; img[m]=tan[m]
halfline(img,BK2); threes(img,BK2); boundary(img,BK2)
su=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/summit.png').convert('RGBA'))
for e in (0,1):
    lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e); f=(lambda x:x) if e==0 else (lambda x:94-x); s_=1 if e==0 else -1
    # the school line (19'9") inside the college one
    LN((f(0),5.25),(f(5.25),5.25)); LN((f(0),44.75),(f(5.25),44.75)); P=[(f(5.25+19.75*np.cos(t)),25+19.75*np.sin(t)) for t in np.linspace(-np.pi/2,np.pi/2,90)]
    for a,b in zip(P,P[1:]): LN(a,b)
    for y in np.arange(-4.0,56,4.3): LN((f(-5.85),y),(f(-5.85),y+2.1))
    LN((f(0),-6),(f(0),0)); LN((f(0),50),(f(0),56))
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
lg=Image.open(D+'logo.png').convert('RGBA'); w_=20.6; h_=w_*lg.height/lg.width; img=put(img,lg,47.1-w_/2,25-h_/2,47.1+w_/2,25+h_/2)
rows=[wt('DENNY SANFORD','SourceSans-Bold.ttf',W,700,tracking=.02) if False else st('DENNY SANFORD','SourceSans-Bold.ttf',W,tracking=.02),st('PREMIER CENTER','SourceSans-Bold.ttf',W,tracking=.02)]
for e in (0,1):
    for im,a,b,d0,d1 in ((rows[0],2.15,17.8,2.75,4.05),(rows[1],1.95,18.55,1.0,2.35)):
        if e==0: img=put(img,im,-d1,a,-d0,b,90)
        else: img=put(img,im,94+d0,50-b,94+d1,50-a,-90)
# the league's mark in the lanes, one dark ink
z=np.load(D+'cls.npy')
x=cv2.imread(D+'fixed.png'); q=x.shape[1]/1000
c=z[int(8*q):int(333*q),int(190*q):int(812*q)]; k=((c==3)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(k)
for i in range(1,n):
    X0,Y0,w0,h0,a0=s[i]
    if X0<=1 or Y0<=1 or X0+w0>=k.shape[1]-1 or Y0+h0>=k.shape[0]-1 or a0<900: k[l==i]=0
k=cv2.GaussianBlur(k.astype(np.float32),(0,0),3); o=np.zeros(k.shape+(4,),np.uint8); o[...,:3]=T((34,46,66))[:3]; o[...,3]=(k*255).astype(np.uint8); ln=Image.fromarray(o); ln=ln.crop(ln.getbbox()); print(ln.size)
for e in (0,1):
    w_=6.45; h_=w_*ln.height/ln.width; cx=15.5+.05 if e==0 else 94-15.55; img=put(img,ln,cx-h_/2,25-w_/2,cx+h_/2,25+w_/2,90 if e==0 else -90)
done('sum-2026',img)
