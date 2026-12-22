import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(148,190,222); NV=(72,36,18); W=(248,248,248); BK2=(40,26,20)
S=40
img=K.wood(WD,seed=1946,var=.045,grain=.024)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]; out=(xx<12*S)|(xx>106*S)|(yy<8*S)|(yy>58*S); img[out]=NV
halfline(img,NV)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2)
for x in (28,66):
    for a,b in ((-3,3),(47,53)): K.line(img,(x,a),(x,b),W,.17)
for x in (38,56): K.line(img,(x,-2),(x,0),W,.17)
art=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/mac.png').convert('RGBA')); N=8
nav=(art[...,2].astype(int)-art[...,0]>30)&(art[...,3]>90)&~(art[...,1]>110); grn=(art[...,1].astype(int)-art[...,0]>80)&(art[...,3]>90)&(art[...,1]>120); gry=(np.abs(art[...,0].astype(int)-176)<14)&(np.abs(art[...,1].astype(int)-176)<14)&(art[...,3]>90)
big=lambda k,s=N: np.clip((cv2.GaussianBlur(cv2.resize((k*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC),(0,0),s*.6).astype(np.float32)-128)*3.2+128,0,255).astype(np.uint8)
sh=slice(0,446); op=(art[...,3]>90); op[360:390,345:385]=0; op[446:]=0
def shield():
    f=big(op[sh]); o=np.zeros(f.shape+(4,),np.float32); o[...,:3]=T(W)[:3]
    nv=nav.copy(); nv[362:388,345:385]=0; gy=cv2.morphologyEx(gry.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0; reg=np.zeros(gy.shape,bool); reg[60:110,180:310]=1; reg[275:345,205:280]=1; gy&=reg
    for k,c in ((nv[sh],NV),(grn[sh],(82,158,22)),(gy[sh],(168,170,170))): t=big(k)[...,None]/255.; o[...,:3]=o[...,:3]*(1-t)+np.float32(T(c)[:3])*t
    o[...,3]=f; o=Image.fromarray(o.clip(0,255).astype(np.uint8)); return o.crop(o.getbbox())
sd=shield(); img=put(img,sd,37.05,16.0,56.95,34.5)
for e in (0,1): img=put(img,sd,(11.0,76.2)[e],21.3,(17.8,83.0)[e],28.7,(90,-90)[e])
# the conference's own letters: two lines on the art, one line on the floor
def letters_(k): # white-on-clear crops of every letter, left to right
    n,l,s,_=cv2.connectedComponentsWithStats(k.astype(np.uint8),connectivity=8); return [(s[i][0],s[i][1],s[i][2],s[i][3],l==i) for i in range(1,n) if s[i][4]>40]
def im(k): m=big(k); o=np.full(m.shape+(4,),255,np.uint8); o[...,3]=m; return Image.fromarray(o)
def tint(o,c): return ink(o,c)
top=nav.copy(); top[:455]=0; top[505:]=0; bot=nav.copy(); bot[:510]=0
a=im(top); a=a.crop(a.getbbox()); b=im(bot); b=b.crop(b.getbbox()); gap=int(a.height*.55); o=Image.new('RGBA',(a.width+gap+b.width,max(a.height,b.height)),(255,255,255,0)); o.alpha_composite(a,(0,0)); o.alpha_composite(b,(a.width+gap,0)); o=tint(o,W)
img=put(img,o,-4.15,.5,-1.7,49.5,90); img=put(img,o,95.7,.5,98.15,49.5,-90)
# MACtion
A3=(op&~nav&~grn); A3[:149]=0; A3[239:]=0
for r in range(149,239): A3[r,:int(74-(r-149)*.12)]=0; A3[r,(410 if r<217 else int(424-(r-217)*.4)):]=0
cc=[c for c in letters_(A3) if c[2]>40]; print([c[:4] for c in cc])
m=np.zeros(A3.shape,bool)
for c in cc:
    if c[3]>70: m|=c[4]
mac=im(m); mac=mac.crop(mac.getbbox()); mac=ink(mac,W); 
L=sorted(letters_(top),key=lambda c:c[0]); B=sorted(letters_(bot),key=lambda c:c[0]); print([c[:4] for c in L],[c[:4] for c in B])
def one(c): q=im(c[4]); return ink(q,W).crop(ink(q,W).getbbox())
I_=one(L[1]); O_=one(B[1]); N_=one(B[2]); h=O_.height; sl=.30
th=int(h*.27); tw=int(h*.98); t=Image.new('RGBA',(tw+int(sl*h),h),(255,255,255,0)); d=ImageDraw.Draw(t); P=lambda x,y:(x+sl*(h-y),y); d.polygon([P(0,0),P(tw,0),P(tw,th),P(0,th)],fill=(255,255,255,255)); c0=(tw-th*1.15)/2; d.polygon([P(c0,th-2),P(c0+th*1.15,th-2),P(c0+th*1.15,h),P(c0,h)],fill=(255,255,255,255))
seq=[t,I_,O_,N_]; g=int(h*.02); ww=sum(s.width for s in seq)-int(h*.12)*3; tion=Image.new('RGBA',(ww+40,h),(255,255,255,0)); x=0
for s in seq: tion.alpha_composite(s.resize((s.width,h),Image.LANCZOS),(x,0)); x+=s.width-int(h*.12)
tion=tion.crop(tion.getbbox()); th2=int(mac.height*.70); tion=tion.resize((int(tion.width*th2/tion.height),th2),Image.LANCZOS); lead=int(mac.height*.02)
mt=Image.new('RGBA',(mac.width+tion.width,mac.height),(255,255,255,0)); mt.alpha_composite(mac,(0,0)); mt.alpha_composite(tion,(mac.width-lead,0)); mt=mt.crop(mt.getbbox()); mt.save('/tmp/p/mt.png'); print(mt.size)
for x in (11.4,67.0): img=put(img,mt,x,-3.05,x+15.6,-.5)
cu=np.array(raster('cu1/long.svg',2200)); cu[...,:3]=T(BK2)[:3]; cu=Image.fromarray(cu); cu=cu.crop(cu.getbbox()); com=wt('cu1.com','Montserrat[wght].ttf',BK2,600)
for x,y in ((28.9,4.9),(55.1,43.2)): img=put(img,cu,x,y,x+10.1,y+1.2); img=put(img,com,x+3.15,y+1.55,x+6.8,y+2.25)
done('mac-2026',img)
