import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'aac/'; WD=(190,214,234); ST=(132,178,216); NV=(70,40,24); IK=(58,36,26); W=(248,248,248); RD=(56,40,214); YL=(20,234,240); BK2=(18,20,18)
img=K.wood(WD,seed=2026,var=.045,grain=.022); LN=lambda a,b,c=IK,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
st_=np.zeros(img.shape[:2],bool)
for e in (0,1):
    d=X_ if e==0 else 94-X_; r=((np.hypot(d-5.25,Y_-25)<=22.146)|(d<=9.9))&(abs(Y_-25)<=21.65)&(d>=0); r&=~(((d<=19)&(abs(Y_-25)<=6))|(np.hypot(d-19,Y_-25)<=6)); st_|=r
g=img[st_].astype(np.float32); img[st_]=(g/np.float32(WD)*np.float32(ST)).clip(0,255).astype(np.uint8)
img[(X_<0)|(X_>94)|(Y_<0)|(Y_>50)]=NV
halfline(img,IK); center_circle(img,IK); threes(img,IK); boundary(img,RD)
for e in (0,1): lane_lines(img,IK,e); ft_circle(img,IK,e); restricted(img,IK,e)
for x in (28,66): LN((x,0),(x,3)); LN((x,-2.9),(x,0),W)
for x in (0,94): LN((x,-2.9),(x,-.1),W)
# center: the championships' lockup, the white center circle and halfline showing over it
lk=Image.open(D+'lock.png').convert('RGBA'); k=.02296; X0,Y0=47-667*k,19.4-405*k; img=put(img,lk,X0,Y0,X0+1340*k,Y0+1300*k)
m=cv2.resize(np.array(lk)[...,3],(int(1340*k*S),int(1300*k*S)))>200; M=np.zeros(img.shape[:2],bool); a,b=int((X0+12)*S),int((Y0+8)*S); M[b:b+m.shape[0],a:a+m.shape[1]]=m
ln=np.zeros(img.shape[:2],np.uint8); cv2.circle(ln,(59*S,33*S),6*S,255,2,cv2.LINE_AA); t=(ln.astype(np.float32)/255*M)[...,None]*.8; img=(img*(1-t)+np.float32(W)*t).astype(np.uint8)
# the A near left, and turned about the middle, far right
A=Image.open('/home/user/bbgmhistoric/college/conferences/american.png').convert('RGBA'); A=A.crop(A.getbbox())
img=put(img,A,4.7,36.4,11.1,43.3); img=put(img,A,82.9,6.7,89.3,13.6)
# ends: MORGAN & MORGAN and BUILT TO RISE
p=Image.new('RGBA',(1980,340),T(BK2)); d=ImageDraw.Draw(p); d.rounded_rectangle((14,14,1965,325),18,outline=T(YL)[:3]+(255,),width=8)
mm=wt('MORGAN & MORGAN','Oswald[wght].ttf',YL,600,tracking=.03).resize((1760,205),Image.LANCZOS); p.alpha_composite(mm,(110,68)); ri=Image.open(D+'rise.png')
img=put(img,p,-5.05,.0,-1.65,19.8,90); img=put(img,p,95.65,30.2,99.05,50.0,-90)
img=put(img,ri,-4.85,30.3,-1.75,49.9,90); img=put(img,ri,95.75,.1,98.85,19.7,-90)
for i in range(13):
    y=2.8+3.7*i
    for x in (-6.9,100.9): LN((x,y-.9),(x,y+.9),W,.2)
# far side
bh=wt('BIRMINGHAM','Archivo[wdth,wght].ttf',W,760,wdth=125,tracking=.16); img=put(img,bh,37.6,-3.7,56.4,-2.1)
done('aac-2026',img)
