import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(168,192,222); BK2=(34,31,30); W=(244,244,244); MR=(48,28,70); GR=(92,84,86)
img=K.wood(WD,seed=1121,var=.035,grain=.016)
m=~mrect(0,0,94,50); img[m]=BK2
def nba(c):
    for e,s in ((0,1),(94,-1)):
        b=e+s*5.25; t=np.linspace(-1.19,1.19,200); K.polyline(img,[(e,3)]+[(b+s*23.75*math.cos(q),25+23.75*math.sin(q)) for q in t if abs(23.75*math.sin(q))<22]+[(e,47)],c,.17)
        for y,d in ((17,-1),(33,1)):
            K.line(img,(e,y),(e+s*19,y),c,.17); K.line(img,(e+s*18.95,y),(e+s*18.95,y-d*1.),c,.17)
            for k in (7,8,11,14): K.line(img,(e+s*k,y),(e+s*k,y+d*.5),c,.17)
        for k in range(5):
            a=math.pi/2+math.pi*(k+.28)/5; b_=a+math.pi/5*.5; K.polyline(img,[(e+s*(19+6*math.cos(u)),25+6*math.sin(u)) for u in np.linspace(a,b_,12)],c,.17)
threes(img,W); nba(BK2)
for e,s in ((0,1),(94,-1)):
    for y,d in ((19,-1),(31,1)):
        K.line(img,(e,y),(e+s*19,y),W,.15); rect(img,min(e+s*7,e+s*8),min(y,y+d*.6),max(e+s*7,e+s*8),max(y,y+d*.6),W)
        for k in (11,14.2,17.4): K.line(img,(e+s*k,y),(e+s*k,y+d*.6),W,.15)
    K.line(img,(e+s*19,17.9),(e+s*19,32.1),W,.17); ft_circle(img,W,e); restricted(img,W,e)
boundary(img,W); halfline(img,W); x28(img,W)
# the shield, black and white on its ribbon
A=cv2.imread(EV+'acr/n2.jpg'); q=A[128:420,215:585]; q=cv2.resize(q,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC)
g=cv2.GaussianBlur(q,(0,0),1.5).astype(int); bl=(((g[...,0]-g[...,2])>38)&(g[...,0]>74)).astype(np.uint8); n,l,s_,_=cv2.connectedComponentsWithStats(bl); nb=((bl==0)*255).astype(np.uint8); nb=cv2.morphologyEx(nb,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); nb[:4]=nb[-4:]=0; nb[:,:4]=nb[:,-4:]=0
cl=cv2.morphologyEx(np.pad(nb,60),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))[60:-60,60:-60]; cs,_=cv2.findContours(cl,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); mm=np.zeros(cl.shape,np.uint8); cv2.drawContours(mm,[max(cs,key=cv2.contourArea)],-1,255,-1)
gap=(mm>0)&(cv2.dilate(255-nb,np.ones((5,5),np.uint8))>0)&(g[...,0]-g[...,2]>38)&(g[...,1]<g[...,0]*.66); gm=np.clip((cv2.GaussianBlur(cv2.dilate(gap.astype(np.uint8)*255,np.ones((5,5),np.uint8)),(0,0),5)[...,None]/255.-.38)/.24,0,1); q=(q*(1-gm)+244*gm).astype(np.uint8)
mm=(np.clip((cv2.GaussianBlur(cv2.erode(mm,np.ones((7,7),np.uint8)),(0,0),6)/255.-.38)/.24,0,1)*255).astype(np.uint8)
L=Image.fromarray(np.dstack([q[...,::-1],mm])); L=L.crop(L.getbbox()); w=25.0; h=w*L.height/L.width; print('shield',L.size,h); img=stretch(img,grow(L,14,W),47,14.6+h/2,w*1.022,h*1.026); img=stretch(img,L,47,14.6+h/2,w,h)
MW=raster('web/merc.svg'); MB=ink(MW,BK2); AA=ink(notm(Image.open(EV+'web/aa.png').convert('RGBA')),GR); a=np.array(AA); a[:,:int(AA.width*.25),:3]=(74,84,126); AA=Image.fromarray(a)
h=14.7*MW.height/MW.width
img=put(img,MB,47.8,1.8,62.5,1.8+h); img=put(img,MB,31.5,48.2-h,46.2,48.2)
h2=17.8*AA.height/AA.width; img=put(img,AA,23.2,2.0,41.0,2.0+h2); img=put(img,AA,53.0,48-h2,70.8,48)
img=put(img,MW,7.6,-3.8,21.6,-3.8+14*MW.height/MW.width); img=put(img,MW,73.6,-3.8,87.6,-3.8+14*MW.height/MW.width)
# Spotlight 29 Casino's red pads either side of the scorer's table
G=Image.open(EV+'web/slc.png').convert('RGBA'); G=ink(G.crop(G.getbbox()),W)
sp=wt('SPOTLIGHT 29','Archivo[wdth,wght].ttf',W,800,wdth=125) if 0 else slant(wt('SPOTLIGHT 29','Montserrat[wght].ttf',W,800,tracking=.02),.12); ca=slant(wt('CASINO','Montserrat[wght].ttf',W,800,tracking=.14),.12); co=wt('COACHELLA, CA','Montserrat[wght].ttf',W,700,tracking=.1)
for x in (28.4,50.6):
    rect(img,x,-4.6,x+15,-.25,MR); poly(img,[(x+9.6,-4.6),(x+15,-4.6),(x+15,-.25),(x+8.0,-.25)],(36,26,44))
    img=put(img,sp,x+.6,-4.2,x+10,-2.95); img=put(img,ca,x+2.0,-2.7,x+8.6,-1.55); img=put(img,co,x+3.2,-1.2,x+8.4,-.65); img=put(img,G,x+10.9,-4.3,x+14.7,-.6)
# POPWTR.com plates
PO=slant(wt('POPWTR','Archivo[wdth,wght].ttf',W,900,wdth=125),.14); CO=wt('.com','Montserrat[wght].ttf',W,500)
R=rowof([(PO,.80),(CO,.80)],gap=6)
for x,y in ((79.2,35.8),(3.0,11.1)):
    rect(img,x,y,x+11.8,y+3.1,BK2); w=10.8; h=w*R.height/R.width; img=put(img,R.crop(R.getbbox()),x+.5,y+.62,x+11.3,y+2.45)
V=np.array(Image.open(EV+'web/vgps.png').convert('L').resize((2048,848),Image.LANCZOS)); a=np.clip((250-V.astype(int))*1.7,0,255).astype(np.uint8); o=np.zeros(a.shape+(4,),np.uint8); o[...,:3]=244; o[...,3]=a; V=Image.fromarray(o); V=V.crop(V.getbbox())
for yc in (8.9,41.1):
    img=stretch(img,V,-3.05,yc,13.2,4.9,rot=90); img=stretch(img,V,97.05,yc,13.2,4.9,rot=-90)
for x in (-6.2,100.2):
    for q in np.arange(-7,57,2.55): K.line(img,(x,q),(x,q+1.25),W,.17)
done('acrisure-series-2026',img)
