import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'ovc/'; WD=(156,192,214); TN=(92,144,176); W=(244,246,246); BK2=(30,28,28); FB=(120,52,30); C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
img=K.wood(WD,seed=1948,var=.05,grain=.026); tan=K.wood(TN,seed=49,var=.06,grain=.032); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
out=(X_<0)|(X_>94)|(Y_<0)|(Y_>50); img[out]=tan[out]
for e in (0,1):
    d=X_ if e==0 else 94-X_; ins=(d>=0)&(Y_>3.34)&(Y_<46.66)&(((d-5.25)**2+(Y_-25)**2<22.146**2)|(d<9.86)); lane=((d<19)&(abs(Y_-25)<6))|((d-19)**2+(Y_-25)**2<36); m=ins&~lane; img[m]=tan[m]
halfline(img,W); threes(img,W); boundary(img,W)
for e in (0,1):
    lane_lines(img,W,e); ft_circle(img,W,e); restricted(img,W,e); f=(lambda x:x) if e==0 else (lambda x:94-x)
    for y in (15.9,34.1): LN((f(0),y),(f(.95),y))
    for y in np.arange(-6.2,56,5.1): LN((f(-6.35),y),(f(-6.35),y+2.6),W,.17)
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
m=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/ovc.png').convert('RGBA')); m[186:205,375:398]=(166,20,60,255) if False else m[186:205,375:398]
tm=m[172:186,378:396]; m[172:186,378:396]=m[190,386]
k=8; q=cv2.resize(m,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); sh=cv2.addWeighted(q,1.9,cv2.GaussianBlur(q,(0,0),k*.8),-.9,0); a_=cv2.GaussianBlur(q[...,3],(0,0),3); lg=Image.fromarray(np.dstack([sh[...,:3],a_])); w_=21.4; h_=w_*318/500; img=put(img,lg,47-w_/2,25-h_/2,47+w_/2,25+h_/2)
fo=Image.open(D+'ford-1.png').convert('RGBA'); import cairosvg; cairosvg.svg2png(url=D+'ford-1.svg',write_to=D+'f1.png',output_width=2400); f_=np.array(Image.open(D+'f1.png').convert('RGB')); b=(f_[...,0]<200); ys,xs=np.where(b); f_=f_[ys.min():ys.max()+1,xs.min():xs.max()+1]; hh,ww=f_.shape[:2]; bl=np.clip((235-f_[...,0].astype(np.float32))/110,0,1)[...,None]
el=np.zeros((hh,ww),np.uint8); cv2.ellipse(el,(ww//2,hh//2),(ww//2-2,hh//2-2),0,0,360,255,-1,cv2.LINE_AA); o=np.float32(T(W)[:3])*(1-bl)+np.float32(T(FB)[:3])*bl; fo=Image.fromarray(np.dstack([o.astype(np.uint8),el]))
fc=wt('FORD CENTER','Archivo[wdth,wght].ttf',FB,900,110,tracking=.01).transform((1,1),Image.AFFINE,(1,0,0,0,1,0)) if False else wt('FORD CENTER','Archivo[wdth,wght].ttf',FB,900,110,tracking=.01)
def slant(im,s=.2):
    d=int(im.height*s); c=Image.new('RGBA',(im.width+d,im.height),(0,0,0,0)); c.paste(im,(0,0)); r=c.transform(c.size,Image.AFFINE,(1,s,-d,0,1,0),Image.BICUBIC); return r.crop(r.getbbox())
fc=slant(fc)
for x,y in ((27.2,4.7),(56.2,40.7)): img=put(img,fo,x,y,x+10.8,y+10.8*hh/ww); img=put(img,fc,x-.05,y+4.55,x+10.85,y+5.75)
ut=[wt('U','Montserrat[wght].ttf',BK2,700),wt('NITED','Montserrat[wght].ttf',BK2,700,tracking=.0),wt('BANK','Montserrat[wght].ttf',BK2,700,tracking=.0)]
def ub(img,x,y):
    P=lambda *p: cv2.fillPoly(img,[np.int32([C2(x+a,y+b_) for a,b_ in p])],BK2,cv2.LINE_AA)
    P((0.05,.1),(1.05,.1),(1.05,1.75),(1.15,2.35),(1.45,2.8),(1.95,3.2),(1.2,3.1),(.55,2.7),(.15,2.1),(.05,1.5)); P((1.4,.1),(2.6,.1),(2.6,1.7),(2.5,2.2),(2.2,2.75),(1.75,2.55),(1.5,2.2),(1.4,1.75))
    img=put(img,ut[0],x+3.45,y+.1,x+5.15,y+2.0); img=put(img,ut[1],x+5.4,y+.45,x+10.4,y+1.95); return put(img,ut[2],x+5.15,y+2.2,x+10.0,y+3.45)
for x,y in ((56.35,4.9),(27.1,41.7)): img=ub(img,x,y)
def ed(s,font,wg,wd,t=.03,e=26):
    a=wt(s,font,W,wg,wd,tracking=t); a=np.array(a); a=cv2.copyMakeBorder(a,e+4,e+4,e+4,e+4,cv2.BORDER_CONSTANT,value=(0,0,0,0)); r=cv2.dilate(a[...,3],cv2.getStructuringElement(2,(e,e))); z=a[...,3:]/255.; o=np.zeros(a.shape,np.uint8); o[...,:3]=(np.float32(T(BK2)[:3])*(1-z)+np.float32(T(W)[:3])*z).astype(np.uint8); o[...,3]=r; o=Image.fromarray(o); return o.crop(o.getbbox())
ev=ed('EVANSVILLE','Archivo[wdth,wght].ttf',800,62,.05); print(ev.size); img=put(img,ev,-4.8,15.7,-.95,34.8,90); img=put(img,ev,94.95,15.2,98.8,34.3,-90)
o1=slant(ed('OVCSPORTS','Saira.ttf',900,125,.03,22),.18); o2=slant(ed('.COM','Saira.ttf',900,115,.04,22),.18); o3=slant(ed('@OVCSPORTS','Saira.ttf',900,125,.03,22),.18)
img=put(img,o1,2.4,-3.0,21.2,-.55); img=put(img,o2,21.5,-2.1,26.4,-.6); img=put(img,o3,69.0,-3.15,91.3,-.8)
done('ovc-2026',img)
