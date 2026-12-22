import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(124,184,234); BK2=(36,34,40); GN=(140,186,72); BL=(150,92,22); W=(246,246,246)
A=K.wood(WD,seed=1123,var=.06,grain=.03); B=K.wood(WD,seed=2123,var=.06,grain=.03); big=max(A.shape[:2]); r=cv2.rotate(cv2.resize(B,(A.shape[0],A.shape[1])) if 0 else np.tile(B,(2,1,1))[:A.shape[1],:A.shape[0]],0); r=r[:A.shape[0],:A.shape[1]]
Y,X=np.mgrid[0:A.shape[0],0:A.shape[1]]; t=3*K.F; k=((X//t+Y//t)%2).astype(bool); img=A.copy(); img[k]=(r[k]*.965).astype(np.uint8)
for e in (0,1): img[lane_mask(e)]=GN
m=~mrect(0,0,94,50); img[m]=BL
boundary(img,BK2); halfline(img,BK2)
for e,s in ((0,1),(94,-1)):
    a=math.asin(20.75/20.75*.9999); K.polyline(img,[(e,4.25)]+[(e+s*(5.25+20.75*math.cos(t)),25+20.75*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,240)]+[(e,45.75)],BK2,.17)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,W,e)
threes(img,BK2); x28(img,BK2)
q=cv2.imread(EV+'web/cancw.jpg'); q=cv2.resize(q,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC); g=q.astype(int); Bb,G,R=g[...,0],g[...,1],g[...,2]
def rc(m,c):
    m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)[...,None]; global q; q=(q*(1-m)+np.float32(c)*m).astype(np.uint8)
rc((R>200)&(G<150)&(Bb>70)&(R-Bb>70)&(R-G>95)&(Bb>G-25),(44,50,206)); rc((R>195)&(G>150)&(Bb<150)&(G-Bb>45),(48,226,240)); rc((R<100)&(G>110)&(Bb>95),(172,196,84)); rc((R<75)&(G<75)&(Bb<130),(84,34,42))
w0=(q.min(-1)>228).astype(np.uint8); n,l,s_,_=cv2.connectedComponentsWithStats(w0); al=np.where(l==l[2,2],0,255).astype(np.uint8)
for i in range(1,n):
    if i!=l[2,2] and s_[i,1]>w0.shape[0]*.72 and s_[i,4]<2500: al[l==i]=0
al=cv2.GaussianBlur(cv2.erode(al,np.ones((5,5),np.uint8)),(0,0),1.8)
P=Image.fromarray(np.dstack([q[...,::-1],al])); P=P.crop(P.getbbox()); img=stretch(img,P,47,24.2,15.1,16.4); print(P.size)
E_=wt('TRIPLE CROWN SPORTS','Montserrat[wght].ttf',BK2,600,tracking=.12); img=ends(img,E_,E_,38.4,38.4,2.1,1.65)
done('cancun-challenge-2026',img)
