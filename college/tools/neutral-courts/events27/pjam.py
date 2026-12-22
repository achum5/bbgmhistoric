import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; P=EV+'pj/'; D=EV+'pjam/'; WD=(184,207,220); LT=(203,225,235); BL=(214,146,66); AP=(186,104,36); IK=(34,28,28); W=(250,252,252); OR=(48,92,206); NV=(58,40,34); GR=(140,150,152); TN=(158,184,201)
img=K.wood(WD,seed=2027,var=.03,grain=.02); w2=K.wood(LT,seed=2027,var=.03,grain=.02); LN=lambda a,b,c,w=.17: K.line(img,a,b,c,w)
H_,W_=img.shape[:2]; yy,xx=np.mgrid[:H_,:W_].astype(np.float32); X=xx/S-12; Y=yy/S-8
# sun rays out of the logo, measured from the far half; the near half is its mirror
a=np.degrees(np.arctan2(Y-25,X-47))%360; a=np.where(a<180,360-a,a); m=np.zeros(img.shape[:2],np.float32); dpp=np.degrees(1/np.maximum(np.hypot(X-47,Y-25)*S,1))
for p,q in ((170,185),(194,202),(225.5,238.5),(252,262),(271,281),(303,317),(333,343),(352.5,370)): m=np.maximum(m,np.clip((a-p)/dpp+.5,0,1)*np.clip((q-a)/dpp+.5,0,1))
img=(img*(1-m[...,None])+w2*m[...,None]).astype(np.uint8)
# aprons, one palm in every corner: navy on the blue, tan on the wood
ins=((X>=0)&(X<=94)&(Y>=0)&(Y<=50)); ap=K.wood(AP,seed=5,var=.0,grain=.004); img[~ins]=ap[~ins]
pm=cv2.imread(P+'palm.png',0); k=.094; mm=np.zeros(img.shape[:2],np.float32)
t=np.pad(pm,60)[:,:]  # the trunk goes on in a straight line to the apron's edge
tr=np.zeros_like(t); cv2.fillPoly(tr,[np.int32([(100+60,118+60),(118+60,130+60),(47+60-60,232+60+95),(10+60-60,210+60+80)])],255); t=np.maximum(t,tr)
def palm(fx,fy):
    A=np.float64([[-k*S,0,(95.64+12)*S+(127+60)*k*S],[0,-k*S,(3.27+8)*S+(107+60)*k*S]])
    if fx: A[0]=-A[0]; A[0,2]+=W_
    if fy: A[1]=-A[1]; A[1,2]+=H_
    return cv2.warpAffine(t,A,(W_,H_),flags=cv2.INTER_CUBIC).astype(np.float32)/255
for fx in (0,1):
    for fy in (0,1): mm=np.maximum(mm,palm(fx,fy))
mm=np.clip((cv2.GaussianBlur(mm,(0,0),3)-.5)*4+.5,0,1); c=np.where(ins[...,None],np.float32(TN),np.float32(NV)); img=(img*(1-mm[...,None])+c*mm[...,None]).astype(np.uint8)
for x in (-5.9,99.9):
    for i in range(-2,11): LN((x,3.9+5*i),(x,6.2+5*i),(92,112,214),.17)
# volleyball court in grey
for p,q in (((17,10),(77,10)),((17,40),(77,40)),((17,10),(17,40)),((77,10),(77,40)),((37,10),(37,40)),((57,10),(57,40))): LN(p,q,GR,.15)
for x in (37,57):
    for i in range(5):
        for y0,s in ((9.3,-1),(40.7,1)): LN((x,y0+s*i*1.25),(x,y0+s*(i*1.25+.55)),GR,.15)
# the old arc, painted out a shade lighter than the wood
for e in (0,1):
    f=lambda x:x if e==0 else 94-x; u=np.linspace(-np.pi/2,np.pi/2,120); R=20.75; p=[(f(.2),25-R),(f(5.25),25-R)]+[(f(5.25+R*np.cos(v)),25+R*np.sin(v)) for v in u]+[(f(5.25),25+R),(f(.2),25+R)]
    cv2.polylines(img,[np.int32([((x+12)*S*16,(y+8)*S*16) for x,y in p])],False,(196,214,224),int(.17*S),cv2.LINE_AA,4)
# school wordmark near left and far right, islands' mark far left and near right, organizer's name under center
def tint(im,c): z=np.array(im); z[...,:3]=T(c)[:3]; z=Image.fromarray(z); return z.crop(z.getbbox())
uw=Image.open(D+'uvi-header-logo-lg.png').convert('RGBA').crop((160,0,740,134)); uw=uw.resize((uw.width*4,uw.height*4),Image.LANCZOS); z=np.array(uw); z[...,3]=np.clip((z[...,3].astype(float)-128)*2.2+128,0,255); uw=tint(Image.fromarray(z),(196,118,48)); h=26.9*uw.height/uw.width
img=put(img,uw,7.8,46.3,34.7,46.3+h); img=put(img,uw,59.3,.62,86.2,.62+h)
for e in (0,1):
    lane=((X>=0)&(X<=19)) if e==0 else ((X>=75)&(X<=94)); img[lane&(Y>=19)&(Y<=31)]=W
    lane_lines(img,BL,e); ft_circle(img,BL,e); restricted(img,(66,140,240),e)
threes(img,IK); halfline(img,BL); boundary(img,OR)
for y in (16.1,33.9): LN((0,y),(1.05,y),OR,.15); LN((92.95,y),(94,y),OR,.15)
us=Image.open(D+'usvi.png').convert('RGBA'); us=us.crop(us.getbbox()); h=10.5*us.height/us.width; print(us.size,h)
img=put(img,us,23.3,.55,33.8,.55+h); img=put(img,us,60.2,49.45-h,70.7,49.45)
b=np.array(Image.open(D+'bti.png').convert('RGBA')); b[:80]=0; bt=tint(Image.fromarray(b),(136,66,62)); img=put(img,bt,42.6,35.55,52.4,35.55+9.8*bt.height/bt.width)
u=st('UNIVERSITY OF THE VIRGIN ISLANDS','SourceSans-Bold.ttf',(66,34,34),tracking=.1); img=put(img,u,39.4,33.62,54.9,33.62+15.5*u.height/u.width)
lk=Image.open(P+'lock.png').convert('RGBA'); k=.0289; img=put(img,lk,47-352*k,15.95,47+358*k,15.95+605*k)
# UVI in the lanes
g=st('UVI','EBGaramond.ttf',BL,tracking=.03,stroke=8); r=g.width/g.height; print('uvi',r)
img=put(img,g,13.0,25-4.95,16.45,25+4.95,90); img=put(img,g,77.55,25-4.95,81.0,25+4.95,-90)
done('pjam-2026',img)
