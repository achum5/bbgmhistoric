import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
PALE=(168,204,226); TAN=(120,168,200); BK2=(30,28,28); BL=(166,62,16); PU=(92,48,62); RED=(48,36,196); S=40; D=EV+'socon/'
img=K.wood(PALE,seed=2811,var=.035,grain=.018); tan=K.wood(TAN,seed=77,var=.035,grain=.018); LN=lambda a,b,c=BK2,w=.15: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]; X_,Y_=xx/S-12,yy/S-8
for e in (0,1):
    d=X_ if e==0 else 94-X_; ins=(d>=0)&(Y_>3.34)&(Y_<46.66)&(((d-5.25)**2+(Y_-25)**2<22.146**2)|(d<9.86)); lane=((d<19)&(abs(Y_-25)<6))|((d-19)**2+(Y_-25)**2<36); m=ins&~lane; img[m]=tan[m]
halfline(img,(150,140,130)); threes(img,BK2); boundary(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,(110,120,125),e)
for x in (0,94): LN((x,-3),(x,0))
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
for x in (38,56): LN((x,-2),(x,0)); LN((x,50),(x,52))
ch=Image.open(D+'ch.png').convert('RGBA'); ch=ch.crop(ch.getbbox()); h=17.9*ch.height/ch.width; img=put(img,ch,47-8.95,25-h/2,47+8.95,25+h/2)
a=cv2.polylines(np.zeros(img.shape[:2],np.uint8),[np.int32([((47+6*np.cos(t)+12)*S,(25+6*np.sin(t)+8)*S) for t in np.linspace(0,2*np.pi,200)])],True,150,3,cv2.LINE_AA)[...,None]/255.
img=(img*(1-a)+np.float32((226,190,176))*a).astype(np.uint8)
K.line(img,(47,16),(47,34),(190,120,100),.09)
hc=ink(Image.open(D+'hcp.png').convert('RGBA').crop((0,0,497,400)),PU)
for x,y in ((29.0,4.1),(55.5,38.4)): img=put(img,hc,x,y,x+9.4,y+7.5)
ig=np.array(Image.open(D+'ing.png').convert('RGBA')); ig[:,:190]=0; ig[100:]=0; ig=Image.fromarray(ig); ig=ig.crop(ig.getbbox()); ig=ink(ig,RED)
for x,y in ((56.1,5.0),(29.3,44.5)): img=put(img,ig,x,y,x+8.4,y+2.85)
bj=ink(Image.open(D+'boj.png').convert('RGBA'),RED); bj=bj.crop(bj.getbbox())
for x in (18.2,68.3): img=put(img,bj,x,-2.75,x+7.4,-.2)
nb=np.array(Image.open(D+'nbb.png').convert('RGBA')); nb[:,1765:]=0; nb=ink(Image.fromarray(nb),(44,62,196)); nb=nb.crop(nb.getbbox()); img=put(img,nb,81.4,-2.9,93.5,-.55)
av=np.array(Image.open(D+'avl.png').convert('RGBA')); av=Image.fromarray(av); av=ink(av.crop(av.getbbox()),(58,84,80)); img=put(img,av,6.2,-2.5,11.1,-.55)
import shutil,os
if not os.path.exists('/tmp/fonts/LiberationSans-Regular.ttf'): shutil.copy('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf','/tmp/fonts/')
ex=st('ExploreAsheville.com','LiberationSans-Regular.ttf',BK2,.03,stroke=3); print(ex.size); img=put(img,ex,28.9,-5.35,65.2,-2.35)
ea=Image.open(D+'ea.png').convert('RGBA'); ea=ea.crop(ea.getbbox()); ea=ea.resize((ea.width*6,ea.height*6),Image.LANCZOS); m=np.array(ea); m[...,3]=np.clip((cv2.GaussianBlur(m[...,3],(0,0),4).astype(np.float32)-128)*3+128,0,255); ea=ink(Image.fromarray(m),BL)
va=wt('@VisitAsheville','Inter[opsz,wght].ttf',BK2,500,tracking=-.01)
for p,q in ((-.4,18.1),(31.9,50.4)): img=put(img,ea,95.4,p,98.0,q,-90); img=put(img,ea,-4.0,50-q,-1.4,50-p,90)
img=put(img,va,95.7,20.2,97.3,29.4,-90); img=put(img,va,-3.3,20.6,-1.7,29.8,90)
so=np.array(ch); r,g,b,al=(so[...,i].astype(int) for i in range(4)); w=(np.minimum(np.minimum(r,g),b)); w=np.clip((w-110)*2.2,0,255)*(al>200); w[:105]=0; w[300:]=0; w[:,:190]=0; w[:,525:]=0
w=w.astype(np.uint8); n_,l_,s_,_=cv2.connectedComponentsWithStats((w>60).astype(np.uint8)); w[np.isin(l_,[i for i in range(1,n_) if s_[i,1]<122 and s_[i,4]<700])]=0; o=np.zeros(w.shape+(4,),np.uint8); o[...,:3]=T((160,40,40))[:3]; o[...,3]=w; o=Image.fromarray(o); o=o.crop(o.getbbox()); print('socon',o.size)
img=put(img,o,75.6,21.2,79.4,28.8,-90); img=put(img,o,14.6,21.2,18.4,28.8,90)
done('socon-2026',img)
