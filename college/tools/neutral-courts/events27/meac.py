import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; WD=(156,196,214); W=(244,246,246); BK2=(26,24,24); PU=(120,40,52); GO=(40,166,240); RD=(96,116,236); NB=(96,34,30); C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
img=K.wood(WD,seed=757,var=.055,grain=.028); LN=lambda a,b,c=BK2,w=.15: K.line(img,a,b,c,w)
def ap(a,b,c,d,col): cv2.rectangle(img,C2(a,b),C2(c,d),col,-1)
ap(-12,-8,-.02,58,BK2); ap(94.02,-8,106,58,BK2); ap(-12,-8,106,-.02,BK2); ap(-12,50.02,106,58,BK2)
def arc(R,yc,col,w=.15):
    for e in (0,1):
        f=(lambda x:x) if e==0 else (lambda x:94-x); xs=5.25+np.sqrt(max(R*R-yc*yc,0)); t=np.arcsin(min(1,yc/R)); p=[(f(0),25-yc)]+[(f(5.25+R*np.cos(u)),25+R*np.sin(u)) for u in np.linspace(-t,t,160)]+[(f(0),25+yc)]
        cv2.polylines(img,[np.int32([C2(*q) for q in p])],False,col,max(2,int(w*S)),cv2.LINE_AA)
arc(23.75,22,(226,242,248),.14); arc(22.146,21.66,RD,.13); arc(20.75,20.75,NB); arc(19.75,19.75,BK2)
for e in (0,1):
    f=(lambda x:x) if e==0 else (lambda x:94-x); X=lambda a,b:(min(f(a),f(b)),max(f(a),f(b))); a,b=X(0,19); rect(img,a,19,b,31,BK2)
    q=(226,242,248)
    for y in (17,33): LN((f(0),y),(f(19),y),q)
    LN((f(19),17),(f(19),33),q)
    cv2.ellipse(img,C2(f(19),25),(6*S,6*S),0,-90 if e==0 else 90,90 if e==0 else 270,q,6,cv2.LINE_AA)
    for u in np.arange(13,167,27.5): z=[(f(19-6*np.sin(np.radians(v))),25-6*np.cos(np.radians(v))) for v in np.linspace(u,u+13.5,10)]; cv2.polylines(img,[np.int32([C2(*p) for p in z])],False,W,8,cv2.LINE_AA)
    for y0 in (19.5,30.0): LN((f(13),y0),(f(13),y0+.75),W,.3)
    restricted(img,W,e)
    for x in (11,14,17):
        for y,s in ((19,-1),(31,1)): LN((f(x),y),(f(x),y+s*.75),BK2,.17)
        for y,s in ((17,1),(33,-1)): LN((f(x),y),(f(x),y+s*.6),q,.12)
    for y,s in ((19,-1),(31,1)): a,b=X(7,8); rect(img,a,min(y,y+s*.7),b,max(y,y+s*.7),BK2)
    for y in (15.6,34.4): LN((f(0),y),(f(1.1),y),BK2)
halfline(img,W); boundary(img,W)
for x in (28,66): LN((x,0),(x,3)); LN((x,47),(x,50))
m=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/meac.png').convert('RGBA')); k=8; al=cv2.resize(m[...,3],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); al=cv2.GaussianBlur(al,(0,0),k*.4); al=np.clip((al.astype(np.float32)-128)*4+128,0,255)
gold=((m[...,0].astype(int)-m[...,2])>60).astype(np.uint8)*255; g=cv2.GaussianBlur(cv2.resize(gold,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC),(0,0),k*.5); g=np.clip((g.astype(np.float32)-128)*4+128,0,255)/255.
pd=140; o=np.zeros((al.shape[0]+2*pd,al.shape[1]+2*pd,4),np.float32); A=np.zeros(o.shape[:2],np.float32); A[pd:-pd,pd:-pd]=al; Gd=np.zeros(o.shape[:2],np.float32); Gd[pd:-pd,pd:-pd]=g
rim=cv2.dilate((A>128).astype(np.uint8),cv2.getStructuringElement(2,(171,171))); cs,_=cv2.findContours(rim,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); r_=np.zeros(rim.shape,np.uint8); cv2.drawContours(r_,cs,-1,255,-1); r_=cv2.GaussianBlur(r_,(0,0),4)
o[...,:3]=T(W)[:3]; z=(A/255.)[...,None]; col=np.float32(T(PU)[:3])*(1-Gd[...,None])+np.float32(T(GO)[:3])*Gd[...,None]; o[...,:3]=o[...,:3]*(1-z)+col*z; o[...,3]=np.maximum(r_,A)
lg=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); x0,y0,x1,y1=lg.getbbox(); s_=31.0/(500*k); w_,h_=lg.width*s_,lg.height*s_; img=put(img,lg,47-w_/2,26.2-h_/2,47+w_/2,26.2+h_/2)
nv=((m[...,2].astype(int)-m[...,0])>30)&(m[...,3]>128); n_,l_,st__,_=cv2.connectedComponentsWithStats(nv.astype(np.uint8),connectivity=4)
big=sorted(range(1,n_),key=lambda i:-st__[i,4])[:6]; print([tuple(st__[i]) for i in big])
from itertools import count
L=np.zeros(nv.shape,np.uint8)
for i in big:
    x,y,w,h,ar=st__[i]
    if y<60 and h<150 and w<460: L[l_==i]=255
mm=np.zeros(nv.shape,np.uint8); cv2.fillPoly(mm,[np.int32([(56,21),(182,21),(178,147),(104,147),(97,158),(88,147),(36,147),(44,118),(58,108),(72,52),(56,44)])],1); L[(mm>0)&nv]=255; L[165:]=0; print('letters',np.where(L.any(0))[0][[0,-1]],np.where(L.any(1))[0][[0,-1]])
L=cv2.copyMakeBorder(L,8,8,8,8,0); B=cv2.GaussianBlur(cv2.resize(L,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC),(0,0),k*.5); B=np.clip((B.astype(np.float32)-128)*4+128,0,255).astype(np.uint8); R=cv2.GaussianBlur(cv2.dilate(B,cv2.getStructuringElement(2,(49,49))),(0,0),3)
o=np.zeros(B.shape+(4,),np.float32); z=(B/255.)[...,None]; o[...,:3]=np.float32((226,214,232))*(1-z)+np.float32(T(PU)[:3])*z; o[...,3]=R; ml=Image.fromarray(o.astype(np.uint8)); ml=ml.crop(ml.getbbox()); print(ml.size)
img=put(img,ml,15.2,21.2,17.75,28.8,90); img=put(img,ml,76.25,21.2,78.8,28.8,-90)
ns=wt('NORFOLK SCOPE','Montserrat[wght].ttf',W,800,tracking=-.005); img=put(img,ns,-4.75,5.0,-1.1,44.9,90); img=put(img,ns,95.1,5.1,98.75,45.0,-90)
sv=wt('SEVENVENUES.COM','Montserrat[wght].ttf',W,800,tracking=.03)
for x in (8.9,67.0): img=put(img,sv,x,-2.0,x+18.1,-.65)
nk=(74,30,34); t1=[wt(t,'Montserrat[wght].ttf',nk,700,tracking=.0) for t in ('N','RFOLK')]; tc=wt('THE CITY OF','Montserrat[wght].ttf',(120,110,110),500,tracking=.12)
for x,y in ((28.3,4.3),(51.7,43.2)):
    img=put(img,t1[0],x,y+.75,x+1.95,y+2.75); img=put(img,t1[1],x+4.35,y+.7,x+14.0,y+2.8); cv2.circle(img,C2(x+3.2,y+1.75),int(1.05*S),(70,206,150),-1,cv2.LINE_AA); img=put(img,tc,x+8.0,y,x+14,y+.45)
done('meac-2026',img)
