import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'swac/'; WD=(172,203,226); TN=(104,158,199); W=(246,246,246); RD=(42,22,203); BK2=(26,24,26); AR='/mnt/project-files/college/courts/tools/swac/art/'; C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
img=K.wood(WD,seed=2026,var=.055,grain=.028); tan=K.wood(TN,seed=51,var=.05,grain=.03); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
out=(X_<0)|(X_>94)|(Y_<0)|(Y_>50)
for e in (0,1):
    d=X_ if e==0 else 94-X_; ins=(d>=0)&(Y_>3.34)&(Y_<46.66)&(((d-5.25)**2+(Y_-25)**2<22.146**2)|(d<9.86)); lane=((d<19)&(abs(Y_-25)<6))|((d-19)**2+(Y_-25)**2<36); m=ins&~lane&(Y_>=0)&(Y_<=50); img[m]=tan[m]
img[out]=RD
halfline(img,W); threes(img,W); boundary(img,W)
for e in (0,1):
    lane_lines(img,W,e); ft_circle(img,W,e); restricted(img,W,e); f=(lambda x:x) if e==0 else (lambda x:94-x)
    for y in np.arange(-4.2,54,5.45): LN((f(-5.75),y),(f(-5.75),y+2.8),W,.17)
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
for x in (38,56): LN((x,-3),(x,0)); LN((x,50),(x,53))
# center: the tournament's own logo
c=cv2.imread(D+'ph/e3d923a8.jpg'); h,w=c.shape[:2]; c=c[int(h*.03):int(h*.46),int(w*.31):int(w*.73)]; Z=5; q=c.shape[1]/1500*Z; c=cv2.resize(c,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); sh=cv2.addWeighted(c,1.7,cv2.GaussianBlur(c,(0,0),Z*.8),-.7,0)
m=np.zeros(c.shape[:2],np.uint8); P=lambda *p: cv2.fillPoly(m,[np.int32([(a*q*8,b*q*8) for a,b in p])],255,cv2.LINE_AA,3)
cv2.ellipse(m,(int(765*q),int(431*q)),(int(374*q),int(382*q)),0,0,360,255,-1,cv2.LINE_AA)
P((63,531),(1449,531),(1400,704),(33,704),(100,608)); P((172,361),(1364,361),(1352,430),(1392,480),(1386,531),(134,531),(170,480),(182,430)); P((428,262),(505,238),(528,187),(550,225),(612,222),(560,345),(450,356))
o=cv2.cvtColor(sh,cv2.COLOR_BGR2RGBA); o[...,3]=cv2.GaussianBlur(m,(0,0),2); lg=Image.fromarray(o); k=65.; img=put(img,lg,47-765/k,25.2-431/k,47+(1500-765)/k,25.2+(c.shape[0]/q-431)/k)
# far side: the conference's name in its own letters
GL={}
def gl(ch,c=BK2):
    a=np.load(D+f'gl/{ch}.npy'); z=np.zeros(a.shape+(4,),np.uint8); z[...,:3]=T(c)[:3]; z[...,3]=(np.clip(a,0,1)*255).astype(np.uint8); return Image.fromarray(z)
wd=lambda ch: {'I':.85,'W':2.75}.get(ch,1.9)
def name(img,y0,y1):
    s='SOUTHWESTERN ATHLETIC CONFERENCE'; tot=sum(3.0-1.0*2+0 if ch==' ' else wd(ch) for ch in s)+1.0*(len(s)-1); x=47-tot/2+NX
    for ch in s:
        if ch==' ': x+=1.0+1.0; continue
        img=put(img,gl(ch),x,y0,x+wd(ch),y1); print(ch,round(x,1),end=' '); x+=wd(ch)+1.0
    return img
NX=-1.0; img=name(img,-6.9,-2.3)
# Pepsi globe, far right
def globe(w=600):
    z=Image.new('RGBA',(w,w),(0,0,0,0)); d=ImageDraw.Draw(z); u=c[int(66*q):int(192*q),int(706*q):int(834*q)]; u=cv2.cvtColor(cv2.resize(u,(w,w),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB); mm=np.zeros((w,w),np.uint8); cv2.ellipse(mm,(w//2,w//2),(int(w*.435),int(w*.44)),0,0,360,255,-1,cv2.LINE_AA); return Image.fromarray(np.dstack([u,mm])).crop((int(w*.06),int(w*.06),int(w*.94),int(w*.94)))
img=put(img,globe(),65-1.35,5.1-1.35,65+1.35,5.1+1.35)
# lanes and ends: the league mark and the twelve schools in order
from PIL import ImageFilter
def rim(im,c=W,e=.03):
    a=np.array(im.convert('RGBA')); p=int(max(a.shape[:2])*e)+2; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0)); r=cv2.GaussianBlur(cv2.dilate(a[...,3],cv2.getStructuringElement(2,(2*p-3,2*p-3))),(0,0),1.5); z=a[...,3:]/255.; o=(np.float32(T(c)[:3])*(1-z)+a[...,:3]*z).astype(np.uint8); return Image.fromarray(np.dstack([o,r]))
def logo(k,lim=None):
    im=Image.open(k).convert('RGBA'); a=np.array(im)
    if a[2,2,3]>200 and a[2,2,:3].min()>235:
        bg=(a[...,:3].min(-1)>236).astype(np.uint8); n,l=cv2.connectedComponents(bg); e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1])-{0}; e.discard(0); a[np.isin(l,list(e)),3]=0
    im=Image.fromarray(a); return im.crop(im.getbbox())
L_=D+'lg/'
SCH=[[(3.0,L_+'2755.png',3.9,0),(9.3,AR+'tlr-67659350.png',4.3,1),(16.5,AR+'dyb-61570762016.png',4.1,1),(33.5,AR+'lor-60030872017.png',5.0,1),(40.8,AR+'mgy-2426.png',4.6,1),(47.0,AR+'mdc-59889022023.png',3.9,0)],
     [(3.0,AR+'jac-71471772007.png',4.2,1),(9.3,AR+'itb-75611542007.png',4.4,1),(15.9,AR+'wlr-80692052011.png',4.6,1),(33.5,AR+'sco-84570962016.png',4.3,1),(40.0,AR+'twd-86941932009.png',4.2,1),(47.0,AR+'pbf-60860702015.png',4.4,0)]]
def swac(letter=(255,255,255), edge=None, shadow=None, top=None, low=None, star_edge='edge'):
    """The Southwestern Athletic mark repainted part by part (None = bare floor): letters, the edge round them, the shadow behind, the star's upper and lower half."""
    im = Image.open('/home/user/bbgmhistoric/college/conferences/swac.png').convert('RGBA'); im = im.crop(im.getbbox()); im = im.resize((im.width * 4, im.height * 4), Image.LANCZOS); a = np.array(im); al_ = a[..., 3].copy(); W = a.shape[1]
    d = [np.abs(a[..., :3].astype(int) - np.array(c)).sum(-1) for c in ((224, 24, 33), (255, 255, 255), (176, 176, 176), (0, 0, 0))]; k = cv2.medianBlur(np.argmin(d, 0).astype(np.uint8), 5); X = np.arange(W)[None] / W; H = a.shape[0]; Y = np.arange(H)[:, None] / H
    st = (X < .257) | ((X < .285) & (Y < .13)); o = np.zeros(a.shape, np.uint8); on = al_ > 60
    for m, c in ((~st & (k == 0), letter), (~st & (k == 1), edge), (~st & (k == 2), shadow), (~st & (k == 3), shadow), (st & (k == 0), letter if top is None else top), (st & (k == 3), letter if low is None else low), (st & (k == 1), edge), (st & (k == 2), shadow)):
        if c is not None: o[m & on] = T(c)
    o[..., 3] = np.minimum(o[..., 3], al_); return Image.fromarray(o)
for e in (0,1):
    rt=90 if e==0 else -90; f=(lambda x:x) if e==0 else (lambda x:94-x)
    for y,p,w_,r in SCH[e]:
        im=logo(p); im=rim(im,W,.022) if r else im; h_=w_*im.height/im.width
        if h_>3.3: w_*=3.3/h_; h_=3.3
        cx=f(-3.0+.15); img=put(img,im,cx-h_/2,y-w_/2,cx+h_/2,y+w_/2,rt)
    for cx,w_,on in ((-2.6,9.0,1),(17.0,6.3,0)):
        cx=f(cx); im=swac((40,18,168),W if on else None,None,W,BK2); h_=w_*im.height/im.width; img=put(img,im,cx-h_/2,25-w_/2,cx+h_/2,25+w_/2,rt)
done('swac-2026',img)
