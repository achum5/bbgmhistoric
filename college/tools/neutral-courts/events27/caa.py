import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(166,190,208); NV=(44,21,14); W=(242,240,240); BK2=(34,30,32); RD=(70,40,196); AFB=(94,46,46); S=40
img=K.wood(WD,seed=1983,var=.05,grain=.024)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]; out=(xx<12*S)|(xx>106*S)|(yy<8*S)|(yy>58*S); img[out]=NV
C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
halfline(img,W); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w)
for e in (0,1):
    X=(lambda v:v) if e==0 else (lambda v:94-v)
    rect(img,min(X(0),X(19)),17,max(X(0),X(19)),33,NV)
    for a,b in (((0,17),(19,17)),((0,33),(19,33)),((0,19),(19,19)),((0,31),(19,31)),((19,17),(19,33))): LN((X(a[0]),a[1]),(X(b[0]),b[1]))
    for x in (11.1,14.3,17.5): LN((X(x),18.2),(X(x),19)); LN((X(x),31),(X(x),31.8))
    for y0,y1 in ((18.2,19),(31,31.8)): rect(img,min(X(7),X(8)),y0,max(X(7),X(8)),y1,W)
    for x in (7.2,8.0,11.2,14.4): LN((X(x),16.3),(X(x),16.9),BK2,.15); LN((X(x),33.1),(X(x),33.7),BK2,.15)
    ft_circle(img,W,e); restricted(img,W,e)
    a=np.linspace(np.pi/2,3*np.pi/2,14)
    for k in range(1,13,2):
        P=[(X(19+5.95*np.cos(t)),25+5.95*np.sin(t)) for t in np.linspace(a[k],a[k+1],6)]
        for p,q in zip(P[:-1],P[1:]): LN(p,q,W,.16)
threes(img,BK2); boundary(img,W)
for x in (0,94): LN((x,-3.6),(x,0)); LN((x,50),(x,53.6))
for x in (28,66): LN((x,-2.6),(x,3)); LN((x,47),(x,52.6))
for x in (38,56): LN((x,-2),(x,0)); LN((x,50),(x,52))
for x,s in ((-6.2,-1),(100.2,1)):
    for y0,y1,yk in ((-.2,17.8,17.8),(32.2,50.2,32.2)):
        LN((x,y0),(x,y1)); LN((x,yk),(x+s*3.4,yk))
        for y in np.arange(y0+2.2,y1-.6,2.25): LN((x,y),(x+s*.75,y),W,.13)
def lift(n): im=Image.open(EV+'caa/'+n).convert('RGBA'); return im.crop(im.getbbox())
m=lift('mbb.png'); w=17.5; img=put(img,m,47-.504*w,31.3-w*m.height/m.width,47+.496*w,31.3)
lg=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/caa.png').convert('RGBA')); print(lg.shape)
Image.fromarray(lg).save('/tmp/p/caalogo.png')
# the lanes carry the letters of the same mark: cut from the championship logo
q=np.array(Image.open(EV+'caa/wbb.png').convert('RGBA')); H,Wd=q.shape[:2]; r=q[int(H*.412):int(H*.602),int(Wd*.16):int(Wd*.84)]; wh=(r[...,:3].min(-1)>200)&(r[...,3]>200)
k=cv2.morphologyEx(wh.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))); n,l,s,_=cv2.connectedComponentsWithStats(k); ids=[i for i in range(1,n) if s[i][4]>s[1:,4].max()*.25]; k=np.isin(l,ids).astype(np.uint8); k=cv2.dilate(k,np.ones((9,9))); k=cv2.erode(k,np.ones((3,3))); a=cv2.GaussianBlur(k*255,(0,0),1.5); o=np.full(a.shape+(4,),255,np.uint8); o[...,3]=a; o=ink(Image.fromarray(o),W); print(o.size,len(ids)); o.save('/tmp/p/caaw.png')
for e in (0,1): img=put(img,o,(15.6,75.9)[e],21.2,(18.1,78.4)[e],28.9,(90,-90)[e])
MT='Montserrat[wght].ttf'; t=edged(wt('WASHINGTON, DC',MT,W,570,tracking=.045),(4,RD)); img=put(img,t,95.0,1.1,99.0,48.3,-90); img=put(img,t,-5.0,1.7,-1.0,48.9,90)
OS='OpenSans.ttf'; img=put(img,wt('@TheEventsDC',MT,W,800,tracking=.02),76.0,-2.6,92.3,-.9); img=put(img,wt('X',MT,W,500),73.9,-2.45,75.3,-1.05); img=put(img,wt('@eventsDC',MT,W,800,tracking=.02),3.1,-2.35,15.0,-.8)
poly(img,[(1.35,-2.2),(2.65,-2.2),(2.65,-.9),(1.35,-.9)],W); poly(img,[(1.55,-2.0),(2.45,-2.0),(2.45,-1.1),(1.55,-1.1)],NV)
cv2.circle(img,C2(2.0,-1.55),int(.3*S),W,int(.13*S),cv2.LINE_AA)
# sponsor marks: Air Force Reserve (lifted from the same logo file), CareFirst Arena
M=np.array(m); H,Wd=M.shape[:2]; b=M[int(H*.783):int(H*.866),int(Wd*.322):int(Wd*.66)]; Image.fromarray(b).save('/tmp/p/afr.png'); al=np.clip((b[...,:3].min(-1).astype(np.float32)-90)*2.2,0,255).astype(np.uint8); n_,l_,s_,_c=cv2.connectedComponentsWithStats((al>60).astype(np.uint8)); hh,ww=al.shape
for i in range(1,n_):
    x_,y_,w_,h_,a_=s_[i]
    if y_+h_>=hh-1 or x_<=0 or x_+w_>=ww-1: al[cv2.dilate((l_==i).astype(np.uint8),np.ones((7,7)))>0]=0
af=np.zeros(b.shape,np.uint8); af[...,:3]=T(AFB)[:3]; af[...,3]=al; cut=int(af.shape[1]*.305); wing=Image.fromarray(af[:,:cut]); wing=wing.crop(wing.getbbox()); tx=Image.fromarray(af[:,cut:]); tx=tx.crop(tx.getbbox())
for x,y in ((59.1,5.2),(24.4,38.0)): img=put(img,wing,x+3.3,y,x+7.4,y+4.0); img=put(img,tx,x,y+4.55,x+10.6,y+6.9)
G='EBGaramond.ttf'; CB=(160,100,40)
def cross(img,x,y,r=.85): # the Blue Cross and the Blue Shield, small
    for a,b_ in ((.36,1.),(1.,.36)): poly(img,[(x-r*a,y-r*b_),(x+r*a,y-r*b_),(x+r*a,y+r*b_),(x-r*a,y+r*b_)],CB)
    cv2.circle(img,C2(x,y),int(r*.62*S),W,-1,cv2.LINE_AA); cv2.circle(img,C2(x,y),int(r*.5*S),CB,-1,cv2.LINE_AA)
    cv2.circle(img,C2(x,y-.18),int(.09*S),W,-1,cv2.LINE_AA); LN((x,y-.1),(x,y+.3),W,.13); LN((x-.25,y),(x+.25,y),W,.08)
    X=x+1.95
    def sh(k): return curve([(X-.75*k,y-.72*k),(X-.4*k,y-.86*k),(X,y-.78*k),(X+.4*k,y-.86*k),(X+.75*k,y-.72*k),(X+.74*k,y),(X+.45*k,y+.62*k),(X,y+.98*k),(X-.45*k,y+.62*k),(X-.74*k,y),(X-.75*k,y-.72*k)])
    poly(img,sh(1.),CB); poly(img,sh(.8),W); poly(img,sh(.66),CB); LN((X,y-.4),(X,y+.45),W,.12); LN((X-.3,y-.12),(X+.3,y-.12),W,.08)
for x,y in ((25.5,3.9),(55.4,41.85)):
    img=put(img,st('CareFirst',G,BK2,tracking=.0,stroke=5),x,y,x+8.1,y+1.75); cross(img,x+9.75,y+.75); img=put(img,st('Arena',G,BK2,stroke=5),x+6.7,y+2.25,x+12.4,y+3.75)
done('caa-2026',img)
