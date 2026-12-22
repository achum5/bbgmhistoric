import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'snake/'; WD=(180,206,226); IK=(26,30,38); BK=(20,18,18); W=(250,250,250)
img=K.wood(WD,seed=2226,var=.045,grain=.022); LN=lambda a,b,c=IK,w=.15: K.line(img,a,b,c,w)
H_,W_=img.shape[:2]; yy,xx=np.mgrid[:H_,:W_].astype(np.float32); X=xx/S-12; Y=yy/S-8
st_=K.wood((134,170,198),seed=2226,var=.045,grain=.022)
# stain between the pros' arc and the key
for e in (0,1):
    x=X if e==0 else 94-X; i3=((x>=0)&(abs(Y-25)<=22)&((x<=14.2)|(np.hypot(x-5.25,Y-25)<=23.75))); key=((x<=19)&(abs(Y-25)<=8))|((x>19)&(np.hypot(x-19,Y-25)<=6)); m=i3&~key; img[m]=st_[m]
# mountains at the near sideline
mt=cv2.imread(D+'mt.png'); y0,x0=int(51*S),int(37*S); a=img[y0:y0+mt.shape[0],x0:x0+mt.shape[1]]
lt=K.wood((126,166,196),seed=9,var=.03,grain=.02)[y0:y0+mt.shape[0],x0:x0+mt.shape[1]]; dk=K.wood((78,112,142),seed=9,var=.03,grain=.02)[y0:y0+mt.shape[0],x0:x0+mt.shape[1]]
f=lambda q:(cv2.GaussianBlur(q,(0,0),.9).astype(np.float32)/255)[...,None]; a=a*(1-f(mt[...,0]))+lt*f(mt[...,0]); a=a*(1-f(mt[...,1]))+dk*f(mt[...,1]); img[y0:y0+mt.shape[0],x0:x0+mt.shape[1]]=a.astype(np.uint8)
out=~((X>=-.3)&(X<=94.3)&(Y>=-.3)&(Y<=50.3)); ap=K.wood(BK,seed=3,var=0,grain=.003); img[out]=ap[out]
halfline(img,IK); center_circle(img,IK); threes(img,IK); boundary(img,IK)
def arcline(R,yc,xc):
    for e in (0,1):
        g=lambda x:x if e==0 else 94-x; t0=np.arcsin(yc/R); t=np.linspace(-t0,t0,160); p=[(g(0),25-yc)]+[(g(5.25+R*np.cos(v)),25+R*np.sin(v)) for v in t]+[(g(0),25+yc)]
        cv2.polylines(img,[np.int32([((x+12)*S*16,(y+8)*S*16) for x,y in p])],False,IK,int(.15*S),cv2.LINE_AA,4)
arcline(23.75,22,8.95); arcline(19.75,19.75,5.25)
for e in (0,1):
    g=lambda x:x if e==0 else 94-x; lane_lines(img,IK,e); ft_circle(img,IK,e); restricted(img,IK,e)
    for y,s in ((17,-1),(33,1)):
        LN((g(0),y),(g(19),y)); LN((g(19),25),(g(19),y))
        for x in (7,8,11,14): LN((g(x),y),(g(x),y+s*.55))
    # broken half of the free-throw circle, short marks at the baseline
    for q in np.linspace(100,260,8):
        t=np.radians(np.linspace(q-5,q+5,8)); cv2.polylines(img,[np.int32([((g(19+6*np.cos(v))+12)*S*16,(25+6*np.sin(v)+8)*S*16) for v in t])],False,IK,int(.15*S),cv2.LINE_AA,4)
    for y,l in ((14.5,1.1),(16.5,.6),(33.5,1.1),(35.5,.6)): LN((g(0),y),(g(l),y))
for x in (28,66):
    for q in (-.16,.16): LN((x+q,0),(x+q,3),IK,.12); LN((x+q,-3),(x+q,-.3),W,.12)
# ends
F='Archivo[wdth,wght].ttf'
import inspect
a=wt('MOUNTAIN','LibreFranklin[wght].ttf',W,850,tracking=.0); b=wt('AMERICA','LibreFranklin[wght].ttf',W,850,tracking=.0)
for t,p,q in ((a,1.75,25.2),(b,28.7,49.5)): img=put(img,t,94.85,p,98.35,q,-90); img=put(img,t,-4.35,50-q,-.85,50-p,90)
# the building's logo
lg=Image.open(D+'mac.png').convert('RGBA'); L=np.array(lg); sc=lg.width/1100
tr=L[:int(300*sc),int(90*sc):int(478*sc)].copy(); r=(tr[...,2].astype(int)<150)&(tr[...,0]>60); red=(tr[...,0].astype(int)-tr[...,1])>50; tr[red,:3]=(150,30,42); yq,xq=np.mgrid[:tr.shape[0],:tr.shape[1]]; tr[(xq>int(368*sc))&(yq<int(200*sc))]=0; tri=Image.fromarray(tr); tri=tri.crop(tri.getbbox())
t_=L[:int(268*sc),int(459*sc):].copy(); t_[int(200*sc):,:int(20*sc)]=0; tx=Image.fromarray(t_); tx=tx.crop(tx.getbbox()); tx=np.array(tx); tx[...,:3]=T(IK)[:3]; tx=Image.fromarray(tx)
h=9.5*tri.height/tri.width; img=put(img,tri,42.5,26.25-h,52,26.25)
def ringtext(s,R,h,a0,a1,top):
    """Letters round the circle: caps' feet at radius R (top) or heads at R (bottom), spread from a0 to a1 degrees."""
    global img
    f=ImageFont.truetype('/tmp/fonts/LibreFranklin[wght].ttf',400); f.set_variation_by_axes([850]); w=[f.getlength(c) for c in s]; tot=sum(w); q=0
    for c,k in zip(s,w):
        a=a0+(a1-a0)*(q+k/2)/tot; q+=k
        if c==' ': continue
        im=Image.new('RGBA',(700,700),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((350,350),c,font=f,fill=T(IK),anchor='ms'); bb=f.getbbox('H',anchor='ms'); cap=-bb[1]; u=h/cap; v=np.radians(a)
        rc=R+(h/2 if top else h/2); th=a+90 if top else a-90; cx,cy=47+rc*np.cos(v),25+rc*np.sin(v); z=np.array(im); M=cv2.getRotationMatrix2D((350,350-cap/2),-th,u*S); M[0,2]+=(cx+12)*S-350; M[1,2]+=(cy+8)*S-(350-cap/2)
        z=z.astype(np.float32); al=cv2.warpAffine(z[...,3],M,(W_,H_),flags=cv2.INTER_AREA)/255; img=(img*(1-al[...,None])+np.float32(IK)*al[...,None]).astype(np.uint8)
ringtext('MOUNTAIN AMERICA',6.35,1.6,-197,17,True); ringtext('CENTER',6.35,1.6,129,51,False)
# credit union marks, near right and far left
cu=wt('CREDIT UNION','LibreFranklin[wght].ttf',IK,700,tracking=.16)
for x,y in ((56.95,43.95),(27.25,8.2)):
    h=4.75*tri.height/tri.width; img=put(img,tri,x,y-h,x+4.75,y); hh=5.05*tx.height/tx.width; img=put(img,tx,x+4.6,y-.42-hh,x+9.65,y-.42); img=put(img,cu,x+5.45,y-.22,x+8.8,y+.06)
# RS Distributing
el=np.zeros((600,1000,4),np.uint8); cv2.ellipse(el,(500,300),(490,290),0,0,360,(46,48,108,255),-1,cv2.LINE_AA); el=Image.fromarray(el); r=st('RS','Kreon-Bold.ttf',W,tracking=.03); r=r.resize((640,400)); el.alpha_composite(r,(180,100)); img=put(img,el,59.2,5.0,63.75,7.75)
s=st('Distributing','Yellowtail-Regular.ttf',(60,44,52)); img=put(img,s,58.65,7.85,64.1,9.2)
u=st('USI','Kreon-Bold.ttf',(84,104,116),tracking=.05); img=put(img,u,29.5,39.95,35.8,42.95)
done('snake-2026',img)
