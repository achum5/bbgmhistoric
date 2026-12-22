import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
import cairosvg,re
S=40; D=EV+'leg/'; WD=(178,207,228); IN=(128,172,208); NV=(66,38,20); W=(248,248,248); DK=(48,36,34)
img=K.wood(WD,seed=2718,var=.045,grain=.022); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w)
H_,W_=img.shape[:2]; yy,xx=np.mgrid[:H_,:W_].astype(np.float32); X=xx/S-12; Y=yy/S-8
dk=K.wood(IN,seed=2718,var=.045,grain=.022)
for e in (0,1):
    x=X if e==0 else 94-X; m=(x>=0)&(abs(Y-25)<=22)&((x<=14.2)|(np.hypot(x-5.25,Y-25)<=23.75)); img[m]=dk[m]
svg=open(D+'tl.svg').read(); P=re.findall(r'<path\s[^>]*?d="([^"]+)"',svg,re.S)
def shape(ps,cx,cy,k):
    """Alpha of the badge's own shapes, k feet to a badge unit, badge center at cx, cy."""
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}"><g transform="translate({(cx+12)*S},{(cy+8)*S}) scale({k*S}) translate(-199.7,-199.3)">'+''.join(f'<path d="{p}" fill="{c}"/>' for p,c in ps)+'</g></svg>'
    a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=s.encode()),np.uint8),-1); return a
def lay(a): 
    global img
    al=a[...,3:].astype(np.float32)/255; img=(img*(1-al)+a[...,:3]*al).astype(np.uint8)
ol=P[3]; let=P[12]   # the monogram's outline and its letters
q=shape([(ol,'#fff')],47.2,24.55,.192)[...,3]; l=shape([(let,'#fff')],47.2,24.55,.192)[...,3]
t=cv2.GaussianBlur(np.where(l>0,np.minimum(q,255-l),q),(0,0),1)[...,None].astype(np.float32)/255; t[(X<0)|(X>94)]=0; img=(img*(1-t)+dk*t).astype(np.uint8)
out=~((X>=-.17)&(X<=94.17)&(Y>=-.17)&(Y<=50.17)); ap=K.wood(NV,seed=3,var=0,grain=.003); img[out]=ap[out]
for e in (0,1):
    x=X if e==0 else 94-X; m=(x>=0)&(x<=19)&(abs(Y-25)<=8); img[m]=ap[m]
halfline(img,W); threes(img,W); boundary(img,W)
cairosvg.svg2png(url=D+'dal-3708.svg',write_to=D+'horse.png',output_width=2400); horse=Image.open(D+'horse.png').convert('RGBA')
for e in (0,1):
    g=lambda x:x if e==0 else 94-x; R=23.75; t0=np.arcsin(22/R); v=np.linspace(-t0,t0,160)
    p=[(g(0),3)]+[(g(5.25+R*np.cos(a)),25+R*np.sin(a)) for a in v]+[(g(0),47)]; cv2.polylines(img,[np.int32([((x+12)*S*16,(y+8)*S*16) for x,y in p])],False,W,int(.17*S),cv2.LINE_AA,4)
    for y,s in ((17,-1),(33,1)):
        LN((g(0),y),(g(19),y))
        for x in (7,8,11,14): LN((g(x),y),(g(x),y+s*.55))
    for y in (13.8,36.2): LN((g(0),y),(g(1.1),y))
    restricted(img,W,e)
    # the horse, its ear cut at the circle
    a=np.array(horse); u=2400/1200; cx,cy,rr=607.5*u,599*u,445*u; yq,xq=np.mgrid[:a.shape[0],:a.shape[1]]; d=np.hypot(xq-cx,yq-cy)
    wm=(a[...,:3].min(-1)>150)&(d>rr*.962); a[wm,:3]=(6,24,34)
    a[...,3]=np.minimum(a[...,3],np.clip((rr-d)*90,0,255)).astype(np.uint8); wh=np.zeros_like(a); wh[...,:3]=T(W)[:3]; wh[...,3]=np.clip((rr*1.018-d)*90,0,255); 
    bk=np.zeros_like(a); bk[...,:3]=(6,24,34); bk[...,3]=np.clip((rr*.99-d)*90,0,255)
    z=Image.fromarray(wh); z.alpha_composite(Image.fromarray(bk)); z.alpha_composite(Image.fromarray(a)); z=z.crop((int(cx-rr*1.02),int(cy-rr*1.02),int(cx+rr*1.02),int(cy+rr*1.02)))
    ln=np.array(z); fx=(xq[int(cy-rr*1.02):int(cy+rr*1.02),int(cx-rr*1.02):int(cx+rr*1.02)]-cx)*(1 if e==0 else -1); dd=d[int(cy-rr*1.02):int(cy+rr*1.02),int(cx-rr*1.02):int(cx+rr*1.02)]; hh,ww=min(ln.shape[0],dd.shape[0]),min(ln.shape[1],dd.shape[1]); ln=ln[:hh,:ww]; ln[(fx[:hh,:ww]<0)&(dd[:hh,:ww]>rr*.985),3]=0; z=Image.fromarray(ln)
    img=put(img,z,g(19)-6.12,18.88,g(19)+6.12,31.12)
    LN((g(19),17),(g(19),33))
    for q_ in np.linspace(101,259,9):
        t_=np.radians(np.linspace(q_-4.5,q_+4.5,8)); cv2.polylines(img,[np.int32([((g(19+6*np.cos(v))+12)*S*16,(25+6*np.sin(v)+8)*S*16) for v in t_])],False,W,int(.17*S),cv2.LINE_AA,4)
    for y in (20.1,29.9): LN((g(13),y-.3),(g(13),y+.3))
# center badge
img=put(img,raster('leg/tl.svg',2400),40.95,18.95,53.05,31.05)
# line-drawn badges on the ends, in the wood's color
def rgb(c): return '#%02x%02x%02x'%(c[2],c[1],c[0])
wc=rgb((160,190,212)); nv=rgb(NV)
for cx,cy in ((-5.3,42.0),(99.3,8.0)):
    c=shape([(p,k) for p,k in [(P[0],wc),(P[1],nv),(P[2],wc)]+[(p,nv) for p in P[4:12]]+[(P[3],nv),(P[12],wc)]+[(p,wc) for p in P[13:]]],cx,cy,6.7/150.3); c[(X>-.17)&(X<94.17)]=0; lay(c)
boundary(img,W)
# far sideline
f='LeckerliOne-Regular.ttf'
img=put(img,st('Welcome to Legends Land',f,W,stroke=5),5.3,-4.25,32.5,-1.3); img=put(img,st('The Greatest Show on Wood',f,W,stroke=5),61.1,-4.25,91.7,-1.3)
# Kia
k=cv2.imread('/home/user/bbgmhistoric/ads/kia.png',-1)[...,3]; k=cv2.GaussianBlur(cv2.resize(k,None,fx=10,fy=10,interpolation=cv2.INTER_CUBIC),(0,0),4); a=np.zeros((*k.shape,4),np.uint8); a[...,:3]=T(DK)[:3]; a[...,3]=np.clip((k.astype(int)-110)*8,0,255); a=Image.fromarray(a)
for x,y in ((80.7,8.5),(5.3,39.6)): img=put(img,a,x,y,x+8,y+8*28/120)
# hospital: cross, name; cross and heart
def cross(cols,px=600):
    im=Image.new('RGBA',(px,px),(0,0,0,0)); d=ImageDraw.Draw(im); u=px/131
    B,C,Y_=cols; pt=lambda q:[(x*u,y*u) for x,y in q]
    d.polygon(pt([(67,0),(91,0),(91,42),(67,66)]),B); d.polygon(pt([(131,67),(131,91),(89,91),(66,67)]),B); d.polygon(pt([(64,131),(41,131),(41,89),(64,66)]),B); d.polygon(pt([(0,64),(0,41),(42,41),(65,64)]),B)
    d.polygon(pt([(43,21),(65,21),(65,62),(43,40)]),Y_); d.polygon(pt([(111,43),(111,65),(70,65),(92,43)]),C); d.polygon(pt([(89,111),(67,111),(67,70),(89,92)]),Y_); d.polygon(pt([(21,90),(21,68),(62,68),(40,90)]),C)
    return im
G=(104,120,140,255); g2=(128,144,160,255); hb=(70,84,120,255)
nm=st('BaylorScott&White','EBGaramond.ttf',(96,72,62),stroke=2); mc=wt('MEDICAL CENTER','LibreFranklin[wght].ttf',(96,72,62),750,tracking=.06); fr=wt('FRISCO','LibreFranklin[wght].ttf',(150,122,92),750,tracking=.04)
img=put(img,cross((hb,g2,G)),30.6,3.75,32.7,5.85); img=put(img,nm,32.95,3.85,43.5,5.25); img=put(img,mc,33.05,5.45,38.5,5.83); img=put(img,fr,33.05,6.15,34.65,6.48)
def heart(px=700):
    im=Image.new('RGBA',(px,px),(0,0,0,0)); d=ImageDraw.Draw(im); L=curve([(.50,.20),(.40,.07),(.22,.04),(.07,.17),(.06,.36),(.20,.60),(.38,.80),(.53,.97)]); R_=curve([(.60,.10),(.76,.05),(.93,.17),(.95,.36),(.84,.60),(.66,.82),(.55,.97)])
    for Q,w0 in ((L,30),(R_,34)):
        n=len(Q)
        for i,(x,y) in enumerate(Q): r=w0*(.25+.75*np.sin(np.pi*min(.95,.12+.8*i/n)))/2; d.ellipse((x*px-r,y*px-r,x*px+r,y*px+r),fill=(84,88,100,255))
    return im
for x,y in ((4.2,7.3),(81.55,39.6)): img=put(img,cross((G,g2,G)),x,y+.6,x+2.7,y+3.3); K.line(img,(x+3.55,y+.3),(x+3.55,y+3.5),(140,140,146),.05); img=put(img,heart(),x+4.45,y,x+7.35,y+3.4)
# Choctaw, Thrivent
c=cv2.imread(D+'cho.img',-1); c[...,:3]=(76,46,58)
c1=Image.fromarray(cv2.cvtColor(c[:,:486],cv2.COLOR_BGRA2RGBA)); c1=c1.crop(c1.getbbox()); c2=Image.fromarray(cv2.cvtColor(c[:,532:],cv2.COLOR_BGRA2RGBA)); c2=c2.crop(c2.getbbox())
img=put(img,c1,30.6,41.2,44.2,43.35); img=put(img,c2,32.6,44.4,44.0,45.0)
t=cv2.imread(D+'thr.png',-1)[:,:972]; t=Image.fromarray(cv2.cvtColor(t,cv2.COLOR_BGRA2RGBA)); img=put(img,t,50.5,42.05,64.3,42.05+13.8*t.height/t.width)
done('legends-2026',img)
