import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'wcc/'; WD=(186,212,234); ST=(84,170,220); BK2=(30,26,24); TL=(220,200,96); W=(246,246,246); SV=(188,180,176)
img=K.wood(WD,seed=2009,var=.045,grain=.022); LN=lambda a,b,c=BK2,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
# stained floor inside the threes, plain wood in the lanes and free-throw circles
st_=np.zeros(img.shape[:2],bool)
for e in (0,1):
    d=X_ if e==0 else 94-X_; r=(np.hypot(d-5.25,Y_-25)<=22.146)|((d<=9.9)&(abs(Y_-25)<=21.65)); r&=(abs(Y_-25)<=21.65)&(d>=0); r&=~(((d<=19)&(abs(Y_-25)<=6))|(np.hypot(d-19,Y_-25)<=6)); st_|=r
g=img[st_].astype(np.float32); img[st_]=(g/np.float32(WD)*np.float32(ST)).clip(0,255).astype(np.uint8)
# apron: teal over the left half, black over the right, cut on a slant
out=(X_<-.17)|(X_>94.17)|(Y_<-.17)|(Y_>50.17); teal=np.where(Y_<25,X_<32+Y_*1.05,X_<68.5+(Y_-50)*.75); img[out&teal]=TL; bk=(X_<0-.17)|(X_>94.33)|(Y_<-.33)|(Y_>50.33); img[bk&~teal]=BK2
halfline(img,BK2); threes(img,BK2); boundary(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
LN((28,-3.1),(28,3.1)); LN((66,-3.1),(66,0),W,.42); LN((66,-3.1),(66,3.1))
# center: the championship's own logo; on the floor CHAMPIONSHIP stands without its year
a=np.array(Image.open(D+'27_WCC_Bball_Vegas_Champ_Sponsor_RGB.png').convert('RGBA')); dk=a[1450,1000].copy(); row=a[1376:1452].copy(); w1=row[:,748:1562].copy(); row[:,440:1565]=dk; x0=996-407; row[:,x0:x0+814]=w1; a[1376:1452]=row
f=a[...,:3].astype(np.float32); t=np.clip((f.max(-1)-26)/60,0,1)[...,None]; f=f*t+np.float32(T(BK2)[:3])*(1-t); a[...,:3]=f.clip(0,255).astype(np.uint8); k=6/327.4; X0,Y0=47-997.5*k,25-1097*k
bl=(f.max(-1)<60)&(a[...,3]>200)
lg=Image.fromarray(a); img=put(img,lg,X0+180*k,Y0+481*k,X0+1820*k,Y0+1716*k) if False else put(img,lg.crop((180,481,1820,1716)),X0+180*k,Y0+481*k,X0+1820*k,Y0+1716*k)
m=cv2.warpAffine(bl.astype(np.uint8)*255,np.float32([[k*S,0,(X0+12)*S],[0,k*S,(Y0+8)*S]]),(img.shape[1],img.shape[0]),flags=cv2.INTER_AREA)>150
ln=np.zeros(img.shape[:2],np.uint8); cv2.circle(ln,(59*S,33*S),6*S,255,2,cv2.LINE_AA)
for q in (-.1,.1): cv2.line(ln,(int((59+q)*S),14*S),(int((59+q)*S),52*S),255,2,cv2.LINE_AA)
t=(ln.astype(np.float32)/255*m)[...,None]*.85; img=(img*(1-t)+np.float32(W)*t).astype(np.uint8)
# WCC in the lanes, cut from the league's own file
c=cv2.imread(D+'WCC_logo.jpg'); al=np.clip((70-c.max(-1).astype(np.float32))*5,0,255).astype(np.uint8); u=np.zeros(c.shape[:2]+(4,),np.uint8); u[...,:3]=T(BK2)[:3]; u[...,3]=al; n,l,s,_=cv2.connectedComponentsWithStats((al>120).astype(np.uint8)); ok=np.isin(l,[i for i in range(1,n) if s[i,4]>2000]); u[~cv2.dilate(ok.astype(np.uint8),np.ones((3,3))).astype(bool),3]=0; u=Image.fromarray(u); u=u.crop(u.getbbox()); print(u.size)
img=put(img,u,14.4,20.75,17.4,29.25,90); img=put(img,u,76.6,20.75,79.6,29.25,-90)
# far side: WEST COAST CONFERENCE with the league's W
v=np.array(u); n,l,s,_=cv2.connectedComponentsWithStats((v[...,3]>120).astype(np.uint8)); ks=sorted([i for i in range(1,n) if s[i,4]>2000],key=lambda i:s[i,0]); print([(int(s[i,0]),int(s[i,2])) for i in ks]); w_=v.copy(); w_[~np.isin(l,ks[:3]),3]=0; w_[...,:3]=246; w_=Image.fromarray(w_); w_=w_.crop(w_.getbbox())
ww=1.78*w_.width/w_.height; img=put(img,w_,31.3,-3.0,31.3+ww,-1.22); tx=wt('EST COAST CONFERENCE','Montserrat[wght].ttf',W,760,tracking=.035); img=put(img,tx,31.3+ww+.3,-2.98,62.8,-1.24)
# Credit Union 1
c1=wt('Credit Union 1','Montserrat[wght].ttf',BK2,520,tracking=.015); c2=wt('cu1.com','Montserrat[wght].ttf',BK2,430,tracking=.02)
for x,y in ((34.75,4.7),(59.25,43.6)): img=put(img,c1,x-6.05,y,x+6.05,y+1.27); img=put(img,c2,x-3,y+2.0,x+3,y+2.95)
# ends
t1=wt('2026','Montserrat[wght].ttf',W,700,tracking=.02); t2=wt('LAS VEGAS','Montserrat[wght].ttf',W,700,tracking=.01)
A,B=afr(W)
img=put(img,t2,-2.6,37.7,-.85,50.2,90); img=put(img,t1,-4.6,45.4,-2.95,50.2,90); img=put(img,t2,94.85,-.2,96.6,12.3,-90); img=put(img,t1,96.95,-.2,98.6,4.6,-90)
img=put(img,A,94.95,43.3,96.75,45.3,-90); img=put(img,B,95.2,45.6,96.35,50.3,-90); img=put(img,A,-2.75,4.7,-.95,6.7,90); img=put(img,B,-2.35,-.3,-1.2,4.4,90)
for i in range(-1,7):
    y=13.6+4.95*i
    if 6<y<44: LN((99.8,y-1.25),(99.8,y+1.25),W,.17)
done('wcc-2026',img)
