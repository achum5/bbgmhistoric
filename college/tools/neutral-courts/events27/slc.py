import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
import os
D=EV+'slc/'; S=40; WD=(146,186,218); BK2=(34,30,30); W=(244,246,246); GD=(78,150,170); GL=(120,200,222); DK=(28,30,46); C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
img=K.wood(WD,seed=1963,var=.05,grain=.028); LN=lambda a,b,c=BK2,w=.15: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
# lanes: white from the free-throw circle, fading to black at the baseline
for e in (0,1):
    d=X_ if e==0 else 94-X_; m=((d>=0)&(d<19)&(abs(Y_-25)<6))|((d>=19)&((d-19)**2+(Y_-25)**2<36)); t=np.interp(d,[0,4.6,7.2,10.8,14.6],[0,.04,.2,.55,1.]); g=np.stack([t*(a-b)+b for a,b in zip((236,238,238),(40,34,36))],-1); img[m]=g[m]
def ap(a,b,c,d,col=BK2): cv2.rectangle(img,C2(a,b),C2(c,d),col,-1)
ap(-6.55,-4,-.02,54); ap(94.02,-4,100.55,54); ap(-6.55,-3.2,100.55,-.02); ap(-6.55,50.02,100.55,53.2); ap(28.1,-3.2,65.9,-.02,(226,230,232))
halfline(img,BK2); threes(img,BK2); boundary(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,W,e)
for x in (0,94): LN((x,0),(x,50),(140,180,212),.14)
for x in (28,66): LN((x,-3.2),(x,3)); LN((x,47),(x,50))
for y in np.arange(-3,53,4.13): LN((100.2,y),(100.2,y+1.95),W,.22); LN((-6.2,50-y),(-6.2,48.05-y),W,.22)
import cairosvg
if not os.path.exists(D+'m.png'): cairosvg.svg2png(url=D+'m.svg',write_to=D+'m.png',output_width=4000)
M=np.array(Image.open(D+'m.png').convert('RGBA')); k=4
crop=lambda x0,y0,x1,y1: (lambda q:q.crop(q.getbbox()))(Image.fromarray(M[y0*k:y1*k,x0*k:x1*k]))
slc=M[:210*k].copy(); w_=slc[...,:3].min(-1)>200; let=slc.copy(); let[~w_,3]=0; let=Image.fromarray(let); st_=slc.copy(); st_[:,:780*k]=0; st_[w_,3]=0; g_=(st_[...,0].astype(int)-st_[...,2]>50); st_[~g_,3]=0; star=Image.fromarray(st_)
def mark(c,sc=None):
    a=np.array(let); a[...,:3]=T(c)[:3]; b=np.array(star); b[...,:3]=T(sc or c)[:3]; m=b[...,3:]/255.; o=a.astype(np.float32)*(1-m)+b*m; o[...,3]=np.maximum(a[...,3],b[...,3]); o=Image.fromarray(o.astype(np.uint8)); return o.crop(o.getbbox())
sb=mark(BK2); sw=mark(W)
img=put(img,sb,76.5,20.6,78.5,29.4,-90); img=put(img,sb,15.5,20.6,17.5,29.4,90)
# ends: gold star, SOUTHLAND with the ball for its O
L=[('S',4,100,2.9,8.1),('U',208,302,13.95,19.05),('T',304,399,19.7,23.95),('H',401,498,24.5,29.4),('L',504,585,30.15,34.2),('A',586,688,34.55,39.9),('N',692,788,40.2,45.1),('D',795,890,45.65,50.75)]
for n,a,b,p,q in L:
    g=ink(crop(a,238,b,314),W); img=put(img,g,95.15,p,98.9,q,-90); img=put(img,g,-4.9,50-q,-1.15,50-p,90)
sg=Image.fromarray(st_); sg=sg.crop(sg.getbbox())
def ball(R=6):
    s=100; o=np.zeros((int(2*R*s/6)+8,)*2+(4,),np.uint8); c=o.shape[0]//2; r=c-4; o[...,:3]=250; q=np.zeros(o.shape[:2],np.uint8); cv2.circle(q,(c,c),r,255,-1,cv2.LINE_AA); h=q.copy(); lw=max(2,int(r*.055))
    cv2.line(q,(c,c-r),(c,c+r),0,lw,cv2.LINE_AA); cv2.ellipse(q,(c-int(r*1.05),c),(int(r*.62),int(r*.95)),0,-90,90,0,lw,cv2.LINE_AA); cv2.ellipse(q,(c+int(r*1.05),c),(int(r*.62),int(r*.95)),0,90,270,0,lw,cv2.LINE_AA); cv2.ellipse(q,(c,c+int(r*.35)),(int(r*1.08),int(r*.95)),0,195,345,0,lw,cv2.LINE_AA)
    q[c-int(r*.27):c+int(r*.33)]=h[c-int(r*.27):c+int(r*.33)]; o[...,3]=q; im=Image.fromarray(o); g=sb.resize((int(r*1.62),int(r*.44)),3); im.paste(g,(c-int(r*.84),c-int(r*.17)),g); return im
bl=ball()
for p,q in ((8.75,13.3),): img=put(img,bl,94.85,p,99.05,q,-90); img=put(img,bl,-5.05,50-q,-.85,50-p,90)
gs=ink(sg,(70,160,196)); img=put(img,gs,94.85,-3.2,99.05,1.25,-90); img=put(img,gs,-5.05,48.75,-.85,53.2,90)
# the trophy, drawn from two views of the floor
def P(c,*p,w=.13,o=DK):
    q=np.int32([C2(*v) for v in p]); 
    if c is not None: cv2.fillPoly(img,[q],c,cv2.LINE_AA)
    if w: cv2.polylines(img,[q],True,o,max(1,int(w*S)),cv2.LINE_AA)
def E(c,x,y,a,b,w=.13,o=DK):
    if c is not None: cv2.ellipse(img,C2(x,y),(int(a*S),int(b*S)),0,0,360,c,-1,cv2.LINE_AA)
    if w: cv2.ellipse(img,C2(x,y),(int(a*S),int(b*S)),0,0,360,o,max(1,int(w*S)),cv2.LINE_AA)
def both(c,*p,**k): P(c,*p,**k); P(c,*[(94-x,y) for x,y in p],**k)
f=.25; ov=img.copy(); cv2.rectangle(ov,C2(37.6,14.6),C2(59.2,46),(214,226,236),-1); img=cv2.addWeighted(img,.86,ov,.14,0)
for s_ in (1,-1):
    X=lambda x:47+s_*(x-47)
    for a,b in (((44.9,28.8),(46.4,35.2)),((45.4,28.8),(46.7,35.2)),((42.2,28.8),(44.0,35.6))): LN((X(a[0]),a[1]),(X(b[0]),b[1]),DK,.11)
P(GL,(46.6,20.3),(47.4,20.3),(47.4,35.8),(46.6,35.8),w=.12)
both(GL,(42.05,20.6),(41.0,21.6),(42.9,29.0),(44.15,35.9),(44.8,35.9),(44.7,34.0),(43.3,27),(43,22),w=.12)
both(GD,(42.05,20.3),(45.2,20.3),(45.2,21.4),(43.5,23.3),(43.9,25.6),(45.1,29.0),(46.35,34.6),(44.65,34.6),(43.2,28.8),(41.9,25.6),(41.05,21.6),w=.13)
both(BK2,(44.7,34.4),(46.3,34.4),(46.3,36.2),(44.7,36.2),w=0)
E(GD,47,36.1,4.95,.62); E(BK2,47,36.75,5.05,.62,0); E(None,47,36.55,4.95,.55,.06,W); E(None,47,36.95,4.95,.55,.06,W)
P(BK2,(42.5,37.0),(51.5,37.0),(51.5,43.6),(42.5,43.6),w=0); E(GD,47,43.6,6.2,.75); P(BK2,(42.5,37.4),(51.5,37.4),(51.5,43.45),(42.5,43.45),w=0); E(BK2,47,43.45,4.5,.5,0)
E(BK2,47,44.45,6.25,.72,0); P(BK2,(40.75,43.75),(53.25,43.75),(53.25,44.45),(40.75,44.45),w=0); 
q=np.array([(47+6.2*np.cos(t),43.6+.75*np.sin(t)) for t in np.linspace(0,2*np.pi,90)]); P(GD,*q,w=.08); P(BK2,(42.5,40),(51.5,40),*[(47+4.5*np.cos(t),43.35+.5*np.sin(t)) for t in np.linspace(0,np.pi,40)],w=0)
for dy in (.35,.75): cv2.ellipse(img,C2(47,43.75+dy),(int(6.15*S),int(.72*S)),0,8,172,W,2,cv2.LINE_AA)
img=put(img,sw,43.1,39.1,51.0,40.95)
P(BK2,(45.9,16.6),(48.1,16.6),(48.1,18.0),(45.9,18.0),w=0)
P(GL,(41.9,18.0),(45.9,17.55),(48.1,17.55),(52.1,18.0),(52.1,18.4),(41.9,18.4),w=.1)
P(BK2,(41.7,18.35),(46.0,17.85),(48.0,17.85),(52.3,18.35),(52.3,19.8),(41.7,19.8),w=0)
cv2.ellipse(img,C2(47,20.6),(int(4.3*S),int(2.1*S)),0,205,335,(120,130,140),2,cv2.LINE_AA)
for a,b in (((45.95,17.95),(47,19.35)),((48.05,17.95),(47,19.35))): LN(a,b,(196,216,226),.18)
P((196,214,226),(40.75,19.8),(53.25,19.8),(53.25,20.3),(40.75,20.3),w=.13)
E(GD,47,10.85,6.35,6.35,0)
b_=img.copy(); cv2.ellipse(b_,C2(47,10.85),(int(6.0*S),int(6.0*S)),0,125,205,GL,int(.35*S),cv2.LINE_AA); img=b_
m=np.zeros(img.shape[:2],np.uint8); cv2.circle(m,C2(47,10.85),int(6.35*S),255,-1); b_=img.copy()
cv2.ellipse(b_,C2(48.3,11.2),(int(6.1*S),int(5.0*S)),0,0,360,DK,5,cv2.LINE_AA); cv2.line(b_,C2(40.6,11.05),C2(53.4,10.75),DK,5,cv2.LINE_AA); img[m>0]=b_[m>0]
E(None,47,10.85,6.35,6.35,.13)
P((176,204,214),(45.3,7.2),(47.8,6.95),(52.4,7.55),(52.75,9.9),(49,9.65),(45.6,9.85),w=.11); img=put(img,sb,45.75,7.65,52.7,9.45)
# "Southland", read off the closest view and straightened
s=50; a=flat('SLC','C1',31,68,18,35,s).astype(np.float32); g=a.max(2); sm=((g<100)&(a.max(2)-a.min(2)<66)).astype(np.uint8)*255; sm[cv2.dilate((g<6).astype(np.uint8),np.ones((13,13)))>0]=0; sm[:200,415:1300]=0; sm[:252,480:1160]=0; sm[125:186,215:420]=0; sm[:140]=0; sm[640:,500:]=0; sm[:,1772:]=0; sm[:,:18]=0; sm[186:225,200:262]=0
for q,w in (([(1660,450),(1700,370),(1735,305),(1762,268)],34),([(236,236),(275,206),(320,190),(362,192),(393,215),(400,250),(392,290)],17),([(183,375),(215,405),(262,436),(312,470),(345,508)],19),([(214,508),(180,520),(135,553),(92,600),(58,655),(48,700)],15),([(168,340),(180,300),(205,262),(240,232)],24),([(1655,585),(1690,550),(1722,492)],13)): cv2.polylines(sm,[np.int32(curve(q))],False,255,w,cv2.LINE_AA)
n_,l_,s_,_=cv2.connectedComponentsWithStats((cv2.dilate(sm,np.ones((5,5)))>0).astype(np.uint8)); sm[np.isin(l_,[i for i in range(1,n_) if s_[i,4]<5000])]=0
def can(x,y): fx,fy=x/s+31,y/s+18; return 47+(fx-47.8)*.965,.942*(fy-.077*(fx-47.8))-1.2
src=np.float32([(0,0),(1800,0),(0,800)]); dst=np.float32([[ (u+12)*S,(v+8)*S] for u,v in (can(*p) for p in src)]); A=cv2.getAffineTransform(src,dst); H_,W_=img.shape[:2]
sm=cv2.GaussianBlur(sm,(0,0),3.2); mk=cv2.warpAffine(sm,A,(W_,H_),flags=3).astype(np.float32); mk=np.clip((mk-128)*3+128,0,255).astype(np.uint8)
hl=cv2.dilate(mk,cv2.getStructuringElement(2,(35,35))); hl=cv2.warpAffine(hl,np.float32([[1,0,9],[0,1,5]]),(W_,H_)); hl=cv2.GaussianBlur(hl,(0,0),2)
for q,c in ((hl,(94,166,190)),(mk,BK2)): z=q[...,None]/255.; img=(img*(1-z)+np.float32(c)*z).astype(np.uint8)
# sponsors
for cx,y in ((30.6,3.6),(63.4,38.2)): img=afr_at(img,BK2,cx,y,11.6,5.0,.6)
lo=inklift('SLC','C3',(80.6,88.9,37.9,41.2),(48,62,78),(104,164,212),c=BK2,rot=180,lo=.2,hi=.62,S=110,drop=.02); lo=lo.crop(lo.getbbox()); print('LA',lo.size); lh=8.05*lo.height/lo.width; fy=wt('Feed Your Soul.','JosefinSans[wght].ttf',BK2,400); el=wt('ExploreLouisiana.com','JosefinSans[wght].ttf',BK2,500,tracking=.12)
for x,y in ((5.0,9.45),(80.85,35.85)): img=put(img,lo,x,y,x+8.05,y+lh); img=put(img,fy,x+3.2,y+2.62,x+7.5,y+3.2); img=put(img,el,x+1.7,y+3.75,x+6.45,y+4.1)
ex=[wt(t,'Montserrat[wght].ttf',BK2,600,tracking=-.01) for t in ('E','onMobil')]
def exxon(img,x,y,w=10.2):
    u=w/10.2; h=1.55*u; img=put(img,ex[0],x,y,x+1.1*u,y+h); 
    for i,x0 in enumerate((1.25,2.2)): 
        a=(x+x0*u,y+.42*h+(0 if i==0 else 0)); K.line(img,(x+x0*u,y+.32*h),(x+(x0+1.15)*u,y+(1.38 if i==0 else 1.0)*h),BK2,.27*u); K.line(img,(x+(x0+1.05)*u,y+.32*h),(x+(x0-.05)*u,y+(1.0 if i==0 else 1.38)*h),BK2,.27*u)
    return put(img,ex[1],x+3.5*u,y-.03*h,x+w,y+h*1.02)
LA=[(-94.04,33.02),(-91.17,33.0),(-91.1,32.2),(-91.6,31.4),(-91.6,31.0),(-89.73,31.0),(-89.85,30.65),(-89.6,30.15),(-89.2,30.2),(-89.4,29.8),(-89.0,29.2),(-89.4,28.95),(-90.1,29.1),(-90.9,29.05),(-91.3,29.5),(-92.1,29.55),(-92.6,29.6),(-93.8,29.7),(-93.7,30.4),(-93.55,31.1),(-94.04,31.99)]
def boot(img,x,y,h=2.8):
    p=[(x+(a+94.04)*.86*h/4.07,y+(33.02-b)*h/4.07) for a,b in LA]; cv2.polylines(img,[np.int32([C2(*v) for v in p])],True,BK2,5,cv2.LINE_AA)
for x,y in ((52.95,4.4),(24.7,43.55)): img=exxon(img,x,y); boot(img,x+10.75,y-.75)
done('slc-2026',img)
