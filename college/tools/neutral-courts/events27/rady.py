import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
sys.path.insert(0,'/tmp/wcc')
B=cv2.imread('/home/user/bbgmhistoric/college/courts/LVT.jpg'); print(B.shape); img=cv2.resize(B,(K.W,K.H),interpolation=cv2.INTER_CUBIC)
def fresh(x0,y0,x1,y1,dx,dy=0):
    a,b=[int(v) for v in K.P(x0,y0)],[int(v) for v in K.P(x1,y1)]; u,v=int(dx*K.F),int(dy*K.F); s=img[a[1]+v:b[1]+v,a[0]+u:b[0]+u].copy(); m=np.zeros(s.shape[:2],np.float32); m[12:-12,12:-12]=1; m=cv2.GaussianBlur(m,(0,0),5)[...,None]; img[a[1]:b[1],a[0]:b[0]]=(img[a[1]:b[1],a[0]:b[0]]*(1-m)+s*m).astype(np.uint8)
fresh(38.5,15.5,46.7,21.5,-7.6,-0); 
fresh(41,27.4,55,35,-13.2)
P=Image.open(EV+'web/radyc.png').convert('RGBA'); P=P.resize((P.width*4,P.height*4),Image.LANCZOS); P=P.crop(P.getbbox()); w=23.2; h=w*P.height/P.width; print('logo h',h); img=stretch(img,P,47,14.4+h/2,w,h)
R=raster('web/rch.svg'); a=np.array(R); a0=a[...,3]; c=np.where(a0.max(0)>40)[0]; g=np.split(c,np.where(np.diff(c)>R.width*.0075)[0]+1); print([(s[0],s[-1]) for s in g])
def sl(a_,b_): q=R.crop((a_,0,b_+1,R.height)); return q.crop(q.getbbox())
DG=(70,70,72); be=sl(0,348); ra=sl(433,876); ch=sl(918,1773); he=sl(1831,2399); cap=he.height
for x,y in ((23.7,39.6),(55.2,4.7)):
    img=put(img,be,x,y,x+5.4,y+5.4); f=1.33/cap; X=x+6.0
    img=put(img,ra,X,y+.25,X+ra.width*f,y+.25+ra.height*f); q=ch.height*f; b=y+.25+1.33+2.2; img=put(img,ch,X,b-(1.33+ (ch.height-cap)*f*.62),X+ch.width*f,b+(ch.height-cap)*f*.38); img=put(img,he,X,y+4.13,X+he.width*f,y+4.13+1.33)
done('rady-childrens-invitational-2026',img)
