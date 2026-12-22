import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
N='/home/user/bbgmhistoric/college/courts/neutral/'
WD=(158,194,222); BL=(128,52,28); NV=(84,34,30); W=(244,244,244); OR=(36,74,226); BR=(98,136,172); LTB=(196,120,52)
img=K.wood(WD,seed=1219,var=.045,grain=.02)
for e in (0,1): img[lane_mask(e,w=16)]=BL
rect(img,0,-8,94,0,BL); rect(img,0,50,94,58,BL)
def cut(f,x0,x1,y0,y1): i=cv2.imread(N+f); return i[int((y0+8)*20):int((y1+8)*20),int((x0+12)*20):int((x1+12)*20)]
# NBA three, tan
for e,s in ((0,1),(94,-1)):
    b=e+s*5.25; t=np.linspace(-1.19,1.19,200); K.polyline(img,[(e,3)]+[(b+s*23.75*math.cos(q),25+23.75*math.sin(q)) for q in t if abs(23.75*math.sin(q))<22]+[(e,47)],BR,.17)
boundary(img,W); 
for y0,y1 in ((0,17),(33.6,50)): halfline(img,(40,30,26),y0=y0,y1=y1)
for e,s in ((0,1),(94,-1)):
    lane_lines(img,W,e,hashcolor=OR,blockcolor=OR); ft_circle(img,W,e); restricted(img,W,e); K.polyline(img,[(e,17),(e+s*19,17),(e+s*19,33),(e,33)],W)
    for y,d in ((17,-1),(33,1)):
        rect(img,e+s*7,y,e+s*8,y+d*.5,OR)
        for k in (11,14.1,17.2): K.line(img,(e+s*k,y),(e+s*k,y+d*.5),OR,.17)
    for k in range(5):
        a=math.pi/2+math.pi*(k+.28)/5; b=a+math.pi/5*.5; q=[(e+s*(19+6*math.cos(u)),25+6*math.sin(u)) for u in np.linspace(a,b,12)]; K.polyline(img,q,W,.17)
threes(img,W)
for x in (28,66): K.line(img,(x,0),(x,3),W,.17); K.line(img,(x,47),(x,50),W,.17)
# the shield (event logo file) with this year's city
A=cv2.imread(EV+'cbs-classic-atl-2025.png')[122:628,128:630]; A=cv2.resize(A,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC)
m=np.zeros(A.shape[:2],np.uint8); q=(A.min(-1)<128).astype(np.uint8); c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m,[max(c,key=cv2.contourArea)],-1,255,-1); m=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5))),(0,0),2)
b=np.abs(A.astype(int)-np.array([187,118,68])).max(-1)<40; ys=np.where(b.mean(1)>.5)[0]; xs=np.where(b.mean(0)>.08)[0]; y0,y1,x0,x1=ys[0],ys[-1],xs[0],xs[-1]; A[y0+4:y1-3,x0+6:x1-5]=np.median(A[b],0)
S=Image.fromarray(np.dstack([A[...,::-1],m])); C=wt('NEW YORK','Montserrat[wght].ttf',W,800,tracking=.02); h=int((y1-y0)*.66); C=C.resize((int(C.width*h/C.height),h),Image.LANCZOS); S.alpha_composite(C,((x0+x1-C.width)//2,(y0+y1-h)//2)); S=S.crop(S.getbbox())
w=16.6; hh=w*S.height/S.width; img=stretch(img,S,47,18.4+hh/2,w,hh)
for i,n in enumerate(('kansas','ohio-state','kentucky','north-carolina')):
    l=logo(n); k=min(3.5/l.width,2.95/l.height); img=stretch(img,l,40.6+i*4.27,16.3,l.width*k,l.height*k)
E=Image.open(EV+'cbs-sports-wordmark.png').convert('RGBA'); E=ink(E.crop(E.getbbox()),NV); img=ends(img,E,E,25.8,25.8,2.85,2.25)
def mk(d):
    r=cut('champions-classic-2025-26.jpg',26.0,44.0,3.3,9.6); r=cv2.resize(r,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC).astype(np.float32); bg=np.median(r.reshape(-1,3),0); a=np.clip((np.abs(r-bg).max(-1)-45)/40,0,1); a=cv2.GaussianBlur(a,(0,0),1); blue=(r[...,0]-r[...,2])>25; o=np.zeros(r.shape[:2]+(4,),np.uint8); o[...,:3]=(26,24,30); o[:int(o.shape[0]*.5),:,:3]=(32,72,150); o[blue,:3]=(32,72,150); o[...,3]=a*255; return Image.fromarray(o)
M=mk(0); img=stretch(img,M,35,6.45,18,6.3); img=stretch(img,M,59,43.55,18,6.3)
done('cbs-sports-classic-2026-27',img)
