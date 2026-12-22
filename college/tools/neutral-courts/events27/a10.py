import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
import cairosvg,io
A='a10/'; WD=(156,192,218); BK2=(36,32,34); W=(247,247,247); NV=(76,30,28); RD=(44,36,206); GDC=(70,140,160); YL=(40,200,255)
img=K.wood(WD,seed=1133,var=.045,grain=.022)
boundary(img,BK2); halfline(img,BK2); center_circle(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2); x28(img,BK2)
for e in (0,1):
    x=-6 if e==0 else 100
    for y in np.arange(1.2,50,3.1): K.line(img,(x,y),(x,y+1.3),BK2,.12)
def a10(c1,c2):
    s=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/a-10.png').convert('RGBA'))[:119]; r=(s[...,3]>90); r[:23,241:]=0; m=(r*255).astype(np.uint8); m=cv2.resize(m,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC); m=cv2.GaussianBlur(m,(0,0),5); m=np.clip((m.astype(np.float32)-128)*4+128,0,255).astype(np.uint8)
    red=cv2.resize(((s[...,0].astype(int)-s[...,1]>80)*255).astype(np.uint8),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_LINEAR)>127; red=cv2.dilate(red.astype(np.uint8),np.ones((9,9)))>0; o=np.zeros(m.shape+(4,),np.uint8); o[...,:3]=T(c2)[:3]; o[red,:3]=T(c1)[:3]; o[...,3]=m; o=Image.fromarray(o); return o.crop(o.getbbox())
def fifty(c,years=None):
    s=f'''<g fill="none" stroke="#000" stroke-width="13.5"><path d="M172 20 H74 L58 78"/><path d="M58 84 A88 88 0 1 1 20 206" /></g><circle cx="212" cy="156" r="88" fill="none" stroke="#000" stroke-width="13.5"/>'''
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 310 260">{s}</svg>'.encode(),output_width=1860))).convert('RGBA'); im=ink(im,c)
    if years:
        for t,y in years: q=wt(t,'Saira[wdth,wght].ttf' if 0 else AR,c,800,118); k=190/q.width*2.05; q=q.resize((int(q.width*k),int(q.height*k)),Image.LANCZOS); im.alpha_composite(q,(int(212*6-q.width/2),int(y*6-q.height/2)))
        d=ImageDraw.Draw(im); d.rectangle((212*6-200,156*6-4,212*6+200,156*6+4),fill=T(c))
    return im.crop(im.getbbox())
bet=raster(A+'bet.svg',2400); b=np.array(bet); yel=(b[...,0]>200)&(b[...,1]>150); 
def betterment(c):
    q=b.copy(); q[~yel,:3]=T(c)[:3]; q[yel,:3]=T(YL)[:3]; return Image.fromarray(q)
bw,bk=betterment(W),betterment(BK2)
# center: the league's 50-season mark with Betterment above it
F=fifty(BK2,(('1976',137),('2026',175))); print(F.size); img=put(img,F,48.5,18.9,62.95,31.25)
g=a10(BK2,BK2); img=put(img,g,28.6,21.6,52.1,21.6+23.5*g.height/g.width)
img=put(img,bk,34.0,18.55,49.2,18.55+15.2*74/538)
for x,y,w,h in ((26.4,5.1,15.8,3.7),(51.8,41.2,15.8,3.7),(79.2,-4.4,13.5,4.2),(1.3,-4.4,13.5,4.2)):
    rect(img,x,y,x+w,y+h,NV); lw=w*.89; lh=lw*74/538; img=put(img,bw,x+w*.05,y+h/2-lh/2,x+w*.05+lw,y+h/2+lh/2)
for s,x in (('@A10MBB',29.6),('#A10FIFTY',58.3)): q=wt(s,'Saira.ttf',BK2,750,100,tracking=.06); img=put(img,q,x,-2.55,x+1.25*q.width/q.height*.98,-1.3)
p=a10(RD,BK2)
for e in (0,1): img=stretch(img,p,16.6 if e==0 else 77.4,25,8.6,8.6*p.height/p.width*1.02,rot=90 if e==0 else -90)
# the ends: drawn upright once, 44 ft long, then turned
PX=60
def endpiece():
    o=Image.new('RGBA',(44*PX,5*PX),(0,0,0,0)); P=lambda im,x,y,w,h=None: o.alpha_composite(im.resize((int(w*PX),int((h or w*im.height/im.width)*PX)),Image.LANCZOS),(int(x*PX),int(y*PX)))
    P(fifty(GDC),1.35,.4,4.5,4.0); P(a10(RD,BK2),0,1.75,5.05); M=wt("MEN'S BASKETBALL",'Saira.ttf',RD,850,85,tracking=.01); C=wt('CHAMPIONSHIP','Saira.ttf',BK2,850,92,tracking=.01); P(M,6.1,.65,15.4,1.45); P(C,6.1,2.45,15.4,1.6)
    q=np.array(raster(A+'ppg.svg',2400)); w=q.shape[1]; t=q[...,3]>0; xs=np.zeros(t.shape,bool); xs[:,int(w*.17):]=1; q[xs&t,:3]=T((140,80,20))[:3]; xs[:,:int(w*.61)]=0; q[xs&t,:3]=T(BK2)[:3]; P(Image.fromarray(q),29.6,.75,14.4); P(wt('PITTSBURGH, PA',AR,BK2,700,88),30.7,2.95,12.0,1.25); return o
E_=endpiece(); img=put(img,E_,94.55,3.0,99.55,47.0,-90); img=put(img,E_,-5.55,3.0,-.55,47.0,90)
done('a10-2026',img)
