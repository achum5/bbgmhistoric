import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'hor/'; WD=(186,210,226); IK=(28,24,24); W=(248,248,248); NV=(84,30,2)
img=K.wood(WD,seed=2026,var=.05,grain=.024); LN=lambda a,b,c=IK,w=.17: K.line(img,a,b,c,w)
halfline(img,IK); center_circle(img,IK); threes(img,IK); boundary(img,IK)
# the old shorter arc, in white
for e in (0,1):
    f=lambda x:x if e==0 else 94-x; t=np.linspace(-np.pi/2,np.pi/2,120); R=19.75; p=[(f(.12),5.25),(f(5.25),5.25)]+[(f(5.25+R*np.cos(a)),25+R*np.sin(a)) for a in t]+[(f(5.25),44.75),(f(.12),44.75)]
    cv2.polylines(img,[np.int32([((x+12)*S*16,(y+8)*S*16) for x,y in p])],False,W,int(.17*S),cv2.LINE_AA,4)
    lane_lines(img,IK,e); ft_circle(img,IK,e); restricted(img,IK,e)
for x in (28,66): LN((x,-3),(x,3)); LN((x,47),(x,53))
# center: the championships' logo; circle and halfline pass over it as thin lines
lk=Image.open(D+'lock.png').convert('RGBA'); k=.085; w,h=276*k,264*k; X0,Y0=47-138*k,19-56*k; img=put(img,lk,X0,Y0,X0+w,Y0+h)
m=cv2.resize(np.array(lk)[...,3],(int(w*S),int(h*S)))>200; M=np.zeros(img.shape[:2],bool); a,b=int((X0+12)*S),int((Y0+8)*S); M[b:b+m.shape[0],a:a+m.shape[1]]=m
def over(ln,c,q):
    global img
    t=(ln.astype(np.float32)/255*M)[...,None]*q; img=(img*(1-t)+np.float32(c)*t).astype(np.uint8)
ln=np.zeros(img.shape[:2],np.uint8); cv2.circle(ln,(59*S,33*S),6*S,255,1,cv2.LINE_AA); over(ln,(200,215,230),.8)
ln[:]=0
for q in (-.085,.085): cv2.line(ln,(int((59+q)*S),14*S),(int((59+q)*S),52*S),255,2,cv2.LINE_AA)
over(ln,(110,190,240),.85)
# Barbasol near left and far right
bb=Image.open(D+'bb.png').convert('RGBA'); bb=bb.crop(bb.getbbox()); bh=13.7*bb.height/bb.width
img=put(img,bb,27.4,40.1,41.1,40.1+bh); img=put(img,bb,54.0,6.2,67.7,6.2+bh)
# Horizon H in the lanes
c=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/horizon.png').convert('RGBA'))[:170]; c[:,300:][140:]=0; c[...,:3]=T(IK)[:3]; H=Image.fromarray(c); n,l,s,_=cv2.connectedComponentsWithStats((c[...,3]>100).astype(np.uint8)); i=1+int(np.argmax(s[1:,4])); c[~cv2.dilate((l==i).astype(np.uint8),np.ones((3,3))).astype(bool),3]=0; H=Image.fromarray(c); H=H.crop(H.getbbox()); r=H.width/H.height; print(H.size)
w_=4.15; img=put(img,H,14.25,25.4-w_*r/2,14.25+w_,25.4+w_*r/2,90); img=put(img,H,79.75-w_,24.6-w_*r/2,79.75,24.6+w_*r/2,-90)
# the city's flag in the far corners
fl=Image.open(D+'flag.png'); 
for x in (-4.85,94.35): img[int((.25+8)*S):int((3.55+8)*S),int((x+12)*S):int((x+4.5+12)*S)]=W; img=put(img,fl,x+.12,.37,x+4.38,3.43)
# ends and far side
t=wt('INDIANAPOLIS','LibreFranklin[wght].ttf',IK,700,tracking=.36); img=put(img,t,-3.95,13.2,-1.45,36.8,90); img=put(img,t,95.45,13.2,97.95,36.8,-90)
a=wt('#MAJOREXPERIENCES','LibreFranklin[wght].ttf',IK,760,tracking=.05); b=wt('#MAJORCITIES','LibreFranklin[wght].ttf',IK,760,tracking=.05); q=19.4/a.width; img=put(img,a,5.0,-2.72,24.4,-.75); img=put(img,b,70.4,-2.72,70.4+b.width*q,-.75)
done('hor-2026',img)
