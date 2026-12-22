import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; WD=(172,206,220); NV=(44,28,22); W=(246,246,246); BK2=(30,24,24); C2=lambda x,y:(int((x+12)*S),int((y+8)*S))
OR=(38,146,240); YE=(20,238,222); GR=(40,200,120); LG=(60,232,170); BL=(222,126,34)
img=K.wood(WD,seed=2029,var=.045,grain=.022); LN=lambda a,b,c=BK2,w=.15: K.line(img,a,b,c,w)
def ap(a,b,c,d,col): cv2.rectangle(img,C2(a,b),C2(c,d),col,-1)
ap(-12,-8,-.02,58,NV); ap(94.02,-8,106,58,NV); ap(-12,-8,106,-.02,NV); ap(-12,50.02,106,58,NV)
# the sidelines' tiles, one period read off the final
P_=22.2; T0=[(0,39.9,41.8,OR),(0,41.8,43.9,LG),(0,45.7,47.8,YE),(0,49.7,51.8,GR),(0,56.1,58.2,BL),(1,41.2,43.4,BL),(1,45.0,47.2,YE),(1,53.4,55.4,YE),(1,55.4,57.5,GR),(1,57.5,61.6,YE),(2,40.4,42.5,BL),(2,44.3,46.4,YE),(2,46.4,48.6,OR),(2,50.0,52.1,GR),(2,52.1,54.3,LG),(2,56.6,58.8,OR),(2,60.4,62.3,LG),(3,45.4,47.5,GR),(3,47.5,49.7,YE),(3,55.7,57.7,OR),(3,57.9,60.0,LG),(3,60.0,62.0,YE)]
for y0 in (-5.2,50.0):
    m=np.zeros(img.shape[:2],np.uint8)
    for r,a,b,c in T0:
        for n in range(-3,4):
            u,v=y0+r*1.3,y0+r*1.3+1.3; q=[(a+n*P_+.33,u),(b+n*P_+.33,u),(b+n*P_-.33,v),(a+n*P_-.33,v)]
            if q[1][0]<-.0 or q[3][0]>94: continue
            q=[(min(max(x,0),94),y) for x,y in q]; cv2.fillPoly(img,[np.int32([C2(*p) for p in q])],c,cv2.LINE_AA)
img[C2(0,0)[1]:C2(0,50)[1],C2(0,0)[0]:C2(94,0)[0]]=K.wood(WD,seed=2029,var=.045,grain=.022)[C2(0,0)[1]:C2(0,50)[1],C2(0,0)[0]:C2(94,0)[0]]
for e in (0,1): rect(img,*((0,19,19,31) if e==0 else (75,19,94,31)),NV)
halfline(img,BK2); threes(img,BK2)
for e in (0,1):
    lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,W,e); f=lambda x: x if e==0 else 94-x
    for a,b in (((0,19.22),(18.8,19.22)),((0,30.78),(18.8,30.78)),((18.8,19.22),(18.8,30.78))): LN((f(a[0]),a[1]),(f(b[0]),b[1]),(230,226,220),.05)
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
jx=wt('JACKSONVILLE, FL','Saira.ttf',W,800,125,tracking=.05)
img=put(img,jx,95.2,7.2,98.1,42.8,-90); img=put(img,jx,-4.1,7.2,-1.2,42.8,90)
# the tournament logo, cleaned up from the league's own graphic
a=cv2.imread('/tmp/nr/ASUN/mx/E8bMtL-EKt4_3.jpg'); h,w=a.shape[:2]; c=a[int(h*.66):int(h*.99),int(w*.78):]; c=c[54:237,30:272]
k=12; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); c=cv2.GaussianBlur(c,(0,0),k*.42); f_=c.astype(np.float32); mx=f_.max(2); mn=f_.min(2); hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); H=hsv[...,0].astype(int); sat=(mx-mn)/(mx+1)
cls=[((sat<.3),W,250),((sat>=.3)&(H>=8)&(H<23),OR,238),((sat>=.3)&(H>=23)&(H<34),(20,240,244),238),((sat>=.3)&(H>=34)&(H<80),(36,220,120),215),((sat>=.3)&(H>=80)&(H<125),(222,164,40),215)]
o=np.zeros(c.shape,np.float32); o[:]=NV
ink_=(mx>124); 
for m_,col,_ in cls:
    z=cv2.GaussianBlur(((m_&(mx>100))*255).astype(np.uint8),(0,0),k*.35).astype(np.float32); z=np.clip((z-118)*6,0,255)*np.clip((mx-112)/22,0,1); z=(z/255.)[...,None]; o=o*(1-z)+np.float32(col)*z
bd=((sat>=.3)&(H>=6)&(H<24)&(mx>120)).astype(np.uint8); cs,_=cv2.findContours(cv2.morphologyEx(bd,cv2.MORPH_CLOSE,np.ones((15,15))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); al=np.zeros(bd.shape,np.uint8); cv2.drawContours(al,[max(cs,key=cv2.contourArea)],-1,255,-1); al=cv2.GaussianBlur(al,(0,0),3)
lg=Image.fromarray(np.dstack([np.clip(o,0,255).astype(np.uint8)[...,::-1],al])); lg=lg.crop(lg.getbbox()); print('logo',lg.size); w_=25.7; h_=w_*lg.height/lg.width; img=put(img,lg,47-w_/2,25.6-h_/2,47+w_/2,25.6+h_/2)
# arena mark
G=(86,72,66); PB=(112,44,48)
def vy(img,x,y):
    Q=lambda a,b:C2(x+a,y+b); L_=lambda a,b,c=G,w=.07: K.line(img,(x+a[0],y+a[1]),(x+b[0],y+b[1]),c,w)
    cv2.circle(img,Q(.95,1.0),int(.9*S),G,3,cv2.LINE_AA); cv2.fillPoly(img,[np.int32([Q(.95+r*np.sin(t),1.0-r*np.cos(t)) for i in range(8) for r,t in [((.82 if i%2==0 else .16),i*np.pi/4)]])],G,cv2.LINE_AA)
    img=put(img,st('VyStar','EBGaramond.ttf',G,0,3),x+2.0,y+.2,x+6.75,y+2.05)
    L_((0,2.35),(12.6,2.35)); L_((7.2,1.4),(7.2,2.3),PB,.13); L_((7.2,1.45),(8.4,1.1),PB,.1); L_((7.75,1.35),(7.75,2.3),PB,.2); L_((8.15,1.3),(8.15,2.3),PB,.06)
    cv2.polylines(img,[np.int32([Q(a,b) for a,b in ((8.4,1.1),(8.9,.75),(9.7,.6),(10.8,.62),(11.6,.55))])],False,PB,4,cv2.LINE_AA); L_((10.1,.95),(10.1,2.0),PB,.13); L_((10.75,.8),(10.75,2.1),PB,.14); L_((10.1,1.0),(10.75,.85),PB,.1)
    cv2.fillPoly(img,[np.int32([Q(a,b) for a,b in ((11.4,2.3),(11.4,.6),(11.9,.8),(11.9,1.1),(12.7,1.35),(12.7,2.3))])],PB,cv2.LINE_AA)
    return put(img,wt('Veterans Memorial Arena','Saira.ttf',G,500,110,tracking=.12),x+.2,y+2.75,x+12.5,y+3.35)
for x,y in ((30.7,5.75),(52.4,41.6)): img=vy(img,x,y)
done('asun-2026',img)
