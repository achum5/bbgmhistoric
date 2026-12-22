import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(158,196,222); LT=(196,212,222); BK0=(24,22,20); SL=(62,52,44); PB=(170,96,30); GO=(88,150,186); PU=(150,46,62); W=(246,246,244)
img=K.wood(WD,seed=816,var=.04,grain=.018)
for e in (0,1): img=lay(img,inside(e)&~lane_mask(e)&~ftd(e),LT,60+e,.92,var=.022,grain=.01); img=lay(img,ftd(e)&~lane_mask(e),SL,64+e,1.,var=.05,grain=.02)
# the dark figured apron: a lattice of diamonds with a rosette in each
N=int(4.7*K.F); M=int(4.9*K.F); t=np.zeros((M,N),np.float32); Y,X=np.mgrid[0:M,0:N].astype(np.float32); u=np.abs(X/N-.5)*2; v=np.abs(Y/M-.5)*2; d=u+v
t[np.abs(d-1)<.13]=1; r=np.hypot((X-N/2),(Y-M/2)*N/M)/N*2; a=np.arctan2(Y-M/2,X-N/2); t[r<.36+.12*np.cos(4*a)]=.8; t[(r<.17+.05*np.cos(4*a+math.pi))]=0; t=cv2.GaussianBlur(t,(0,0),4)*.75
T0=np.tile(t,(K.H//M+2,K.W//N+2)); ox=int(K.P(0,0)[0])%N; oy=int(K.P(0,0)[1])%M; T0=np.roll(np.roll(T0,ox,1),oy,0)[:K.H,:K.W][...,None]
ap=(np.float32((27,26,27))*(1-T0)+np.float32((44,54,64))*T0).astype(np.uint8); m=~mrect(0,0,94,50); img[m]=ap[m]
for x0,x1 in ((-6.2,0),(94,100.2)): rect(img,x0,7.6,x1,42.4,BK0)
P=Image.open(EV+'pe_dd.png').convert('RGBA'); P=P.crop((0,int(P.height*.235),P.width,int(P.height*.83))); P=P.crop(P.getbbox()); h=32.4*P.height/P.width; cy=22.2+h/2
img=blend(img,disc_mask((47,25),13).astype(np.uint8)*255,BK0)
def gold(m):
    global img
    g=np.linspace(0,1,K.W)[None,:,None]; c=np.float32((92,152,190))*(.92+.16*np.abs(np.sin(g*40))); al=(m[...,None]/255.); img=(img*(1-al)+c*al).astype(np.uint8)
gm=np.zeros((K.H,K.W),np.uint8)
def gp(pts,w): cv2.polylines(gm,[K.to_px(pts)],False,255,int(w*K.F),cv2.LINE_AA,3)
gp(K.poly_arc(47,25,11.9,math.radians(200),math.radians(340)),.5); gp(K.poly_arc(47,25,11.9,math.radians(40),math.radians(140)),.5); gp([(47,13.4),(47,18.6)],.5); gp([(46.99,34.6),(46.99,37)],.5)
gp(curve([(39.8,18.6),(43.2,17.5),(47,17.1),(50.8,17.5),(54.2,18.6)]),.42)
for s in (-1,1): q=[(47+s*x,y) for x,y in ((3.9,18.8),(3.9,17.2),(4.6,15.9),(5.9,15.3),(7.4,15.9),(8.8,17.3))]; gp(curve(q),.42)
gold(gm)
pl0=grow(padded(P,60),46,BK0); k=32.4/P.width; m0=mrect(30,20,64,29.5); img=stretch(img,pl0,47,cy,pl0.width*k,pl0.height*k); img=stretch(img,P,47,cy,32.4,h)
boundary(img,(34,30,30))
for y0,y1 in ((0,12),(38,50)): halfline(img,(34,30,30),y0=y0,y1=y1)
for x in (46.87,47.13): K.line(img,(x,12),(x,38),GO,.045)
center_circle(img,GO,w=.06)
D=(34,30,30)
for e in (0,1): lane_lines(img,D,e); ft_circle(img,D,e); restricted(img,D,e)
threes(img,D)
for e,s in ((0,1),(94,-1)):
    for y in (16,34): K.line(img,(e,y),(e+s*1,y),D,.16)
x28(img,D,near=True)
PG=ink(notm(raster('prog.png')),PB); img=ends(img,PG,PG,10.6,10.6,1.42,-17.75)
PH=raster('pe_h.png'); img=ends(img,PH,PH,30.6,30.6,30.6*PH.height/PH.width,3.1)
R=raster('rula.png'); R=R.crop((int(R.width*.33),0,R.width,R.height)); R=ink(R,W)
for x0,y0 in ((24.0,1.9),(53.5,41.3)):
    b=np.zeros((680,1650),np.uint8); cv2.rectangle(b,(70,0),(1580,680),255,-1); cv2.rectangle(b,(0,70),(1650,610),255,-1)
    for c in ((70,70),(1580,70),(70,610),(1580,610)): cv2.circle(b,c,70,255,-1,cv2.LINE_AA)
    img=blend(img,cv2.warpAffine(b,np.float32([[K.F/100,0,K.P(x0,0)[0]],[0,K.F/100,K.P(0,y0)[1]]]),(K.W,K.H),flags=cv2.INTER_AREA),PU); img=put(img,R,x0+3.6,y0+1.45,x0+12.9,y0+5.35)
MG=ink(raster('mgmr.png'),(38,34,36)); w=18; hh=w*MG.height/MG.width
img=put(img,MG,26.6,40.9,44.6,40.9+hh); img=put(img,MG,49.4,3.7,67.4,3.7+hh)
L=raster('mgmr.png'); L=ink(L.crop((0,0,int(L.width*.193),L.height)),(38,34,36)); BM=rowof([(wt('BET','Montserrat[wght].ttf',(38,34,36),500),1.),(wt('MGM','Montserrat[wght].ttf',(38,34,36),900),1.)],gap=14)
img=put(img,L,3.2,37.5,6.4,40.7); img=put(img,BM,6.9,38.15,17.6,40.05)
done('players-era',img)
