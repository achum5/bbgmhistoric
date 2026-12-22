import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
import cairosvg,io
B5=EV+'big5/'; WD=(172,210,224); NV=(62,40,34); W=(247,247,247); BL=(206,104,40); RD=(52,34,200); BKT=(48,44,46); PU=(150,40,92)
hx=lambda c:'#%02x%02x%02x'%c[::-1]
ref=cv2.imread(B5+'big-5-classic-small-webpage-9faba49ebe.jpg')[535:775,520:675]
def lift(x0,y0,x1,y1,kind,c,S=20):
    """One color of the official picture (coordinates of its 5x view), as a clean mask S px per picture px."""
    q=ref[int(y0/5)-1:int(y1/5)+2,int(x0/5)-1:int(x1/5)+2].astype(np.float32); w=np.float32((250,250,250)); k=np.float32({'b':(180,105,0),'k':(32,28,30),'w':(35,30,205)}[kind]); a=w if kind!='w' else k; b=k if kind!='w' else w
    t=((q-a)@(b-a))/((b-a)@(b-a)); t=cv2.resize(t,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); t=np.clip((cv2.GaussianBlur(t,(0,0),S*.28)-.5)*7+.5,0,1)
    o=np.zeros(t.shape+(4,),np.uint8); o[...,:3]=T(c)[:3]; o[...,3]=(t*255).astype(np.uint8); o=Image.fromarray(o); return o.crop(o.getbbox())
big=lambda c:lift(122,226,645,382,'b',c); toy=lambda c:lift(292,106,634,180,'k',c); five=lambda c:lift(334,438,428,518,'w',c)
def svg(s,vb,w): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{s}</svg>'.encode(),output_width=w))).convert('RGBA')
def tbox(x,y,s,r=RD,c='#fff'):
    e=lambda cx,cy,rx,ry,w:f'<ellipse cx="{x+cx*s}" cy="{y+cy*s}" rx="{rx*s}" ry="{ry*s}" fill="none" stroke="{c}" stroke-width="{w*s}"/>'
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{hx(r)}"/>'+e(.5,.5,.355,.235,.045)+e(.5,.39,.215,.115,.04)+e(.5,.5,.095,.225,.04)
b,r=hx(BL),hx(RD); w='#f7f7f7'
SC=3
def on(P,im,x0,y0,x1,y1,ox=0,oy=0): P.alpha_composite(im.resize((round((x1-x0)*SC),round((y1-y0)*SC)),Image.LANCZOS),(round((x0-ox)*SC),round((y0-oy)*SC)))
def bell():
    """The Big 5 Classic bell as painted at center: a MEN'S ribbon across the ball and CLASSIC in a blue bar at the foot."""
    body='M213 660 C216 780 212 880 160 945 L606 945 C556 880 552 780 553 660 Z'
    s=f'''<g fill="{w}" stroke="{w}" stroke-linejoin="round"><path d="M104 52 L610 52 Q662 52 662 108 L662 532 L672 532 Q698 532 698 560 L698 636 Q698 662 672 662 L94 662 Q68 662 68 636 L68 560 Q68 532 94 532 L104 532 Z" stroke-width="4"/><path d="{body}" stroke-width="40"/>
<path d="M360 1040 h48 q8 30 24 54 q12 48 -48 48 q-60 0 -48 -48 q16 -24 24 -54Z" stroke-width="6"/></g>
<path d="M127 422 H640 V640 H127 Z M88 548 h16 v94 h-16 q0 0 0 -14 Z" fill="{b}"/><path d="M106 548 q-18 0 -18 18 v58 q0 18 18 18Z M664 548 q14 0 14 18 v58 q0 18 -14 18Z" fill="{b}"/>
<path d="M234 672 C236 790 230 880 186 943 L582 943 C536 880 530 790 532 672 Z" fill="{b}"/><path d="M296 850 V945" stroke="{w}" stroke-width="18"/>
<circle cx="383" cy="732" r="158" fill="{b}" stroke="{w}" stroke-width="19"/>
<g fill="none" stroke="{w}" stroke-width="19"><path d="M383 575 V890"/><path d="M236 668 Q383 582 530 668"/><path d="M336 582 C352 660 262 700 268 800 C270 830 282 850 300 866"/><path d="M430 582 C414 660 504 700 498 800 C496 830 484 850 466 866"/></g>
<path d="M326 398 H440 L484 478 L440 558 H326 L282 478 Z" fill="{r}" stroke="{w}" stroke-width="22"/>{tbox(127,77,134)}
<g stroke-linejoin="round"><path d="M100 750 H662 V884 L640 890 L600 860 H166 L126 890 L100 884Z" fill="{w}" stroke="{w}" stroke-width="14"/><path d="M648 838 V884 L600 852 Z M118 838 V884 L166 852Z" fill="{r}"/><rect x="112" y="762" width="542" height="78" fill="{r}"/></g>
<rect x="88" y="935" width="590" height="126" rx="63" fill="{w}"/><rect x="104" y="951" width="558" height="94" rx="47" fill="{b}"/><path d="M364 1064 h38 q6 18 20 38 q8 30 -39 30 q-47 0 -39 -30 q14 -20 20 -38Z" fill="{b}"/>'''
    P=svg(s,'60 44 646 1104',646*SC); o=(60,44); on(P,big(BL),127,231,640,375,*o); on(P,toy(BKT),296,113,630,174,*o); on(P,five(W),340,443,424,513,*o)
    on(P,wt("MEN'S",AR,W,800,125,tracking=.04),283,778,483,824,*o); on(P,wt('CLASSIC',AR,W,800,125,tracking=.03),170,972,596,1024,*o); return P
def plate():
    """The lane mark: the wide Big 5 Classic plate."""
    s=f'''<path d="M0 0 H590 L700 158 L590 316 H0Z" fill="{b}"/><rect x="18" y="90" width="430" height="144" fill="{w}"/><path d="M446 36 H562 L642 158 L562 280 H446 L376 158 Z" fill="{w}"/><path d="M460 62 H548 L612 158 L548 254 H460 L404 158 Z" fill="{r}"/>{tbox(52,12,72)}'''
    P=svg(s,'0 0 700 316',700*SC); on(P,big(BL),48,116,344,206); on(P,toy(W),152,32,340,66); on(P,five(W),452,120,564,200); on(P,wt('CLASSIC',AR,W,800,125,tracking=.03),44,250,364,288); return P
img=K.wood(WD,seed=1129,var=.035,grain=.018)
for e in (0,1): rect(img,*((-4.4,0,-.35,50) if e==0 else (94.35,0,98.4,50)),BL); rect(img,*((-.35,0,0,50) if e==0 else (94,0,94.35,50)),W)
boundary(img,NV); halfline(img,NV); center_circle(img,NV) if 'center_circle' in globals() else 0
for e in (0,1): lane_lines(img,NV,e); ft_circle(img,NV,e); restricted(img,NV,e)
threes(img,NV); [K.line(img,(x,y0),(x,y1),NV,.17) for x in (28,66) for y0,y1 in ((-3,1.8),(48.2,53))]
P=bell(); fx=lambda v:47+(v-383)/35.4; fy=lambda v:14.6+(v-232)/31.6; img=put(img,P,fx(60),fy(44),fx(706),fy(1148)); print(fy(52),fy(1061),fy(1142))
p=plate(); img=put(img,p,13.2,19.45,17.45,30.4,90); img=put(img,p,76.55,19.6,80.8,30.55,-90)
def ibx():
    t=wt('Independence','Montserrat[wght].ttf',W,600); H=t.height; s=svg('<path d="M34 0 h32 v34 h34 v32 h-34 v34 h-32 v-34 h-34 v-32 h34Z M130 0 h90 v52 q0 34 -45 52 q-45 -18 -45 -52Z" fill="#f7f7f7"/><path d="M175 22 q16 12 13 30 q12 10 -13 32 q-25 -22 -13 -32 q-3 -18 13 -30Z" fill="'+b+'"/>','0 0 222 106',444); k=H*.8/s.height; s=s.resize((int(s.width*k),int(s.height*k)),Image.LANCZOS)
    o=Image.new('RGBA',(t.width+40+s.width,H),(247,247,247,0)); o.alpha_composite(t,(0,0)); o.alpha_composite(s,(t.width+40,0)); return o
I=ibx(); img=put(img,I,-3.35,1.6,-1.35,17.4,90); img=put(img,I,95.35,1.6,97.35,17.4,-90)
def edge(n,px=0,c=W):
    L=big1(logo(n)) if n!='penn' else logo(n); return L
def fit(img,L,x,y,mw,mh,rot):
    k=min(mw/L.width,mh/L.height); return stretch(img,L,x,y,L.width*k,L.height*k,rot=rot)
T_=logo('temple'); k=np.array(T_); tm=Image.new('RGBA',(int(T_.height*1.5),int(T_.height*1.3)),T((62,30,150))); t=T_.copy(); q=np.array(t); q[...,:3]=247; t=Image.fromarray(q); tm.alpha_composite(t,((tm.width-t.width)//2,(tm.height-t.height)//2))
MK={'sju':edged(raster('big5/x/nav_main.svg',1200),(6,W)),'drx':edged(raster('big5/x/dx1.png'),(14,W)),'penn':logo('penn'),'tem':tm,'las':edged(logo('la-salle'),(8,W)),'vil':edged(logo('villanova'),(8,W))}
for e,N in ((0,('sju','penn','drx')),(1,('las','tem','vil'))):
    for n,y in zip(N,(34.4,39.7,45.0)): img=fit(img,MK[n],-2.38 if e==0 else 96.38,y,5.0 if n in ('sju','drx') else 3.6,3.45,90 if e==0 else -90)
def xf():
    def seg(s,g,c=BKT): return wt(s,'Montserrat[wght].ttf',c,g)
    t=wt('xfinity','Montserrat[wght].ttf',BKT,560); a=np.array(t); H=a.shape[0]; q=wt('xfinity','Montserrat[wght].ttf',PU,560); aq=np.array(q)
    f=ImageFont.truetype('/tmp/fonts/Montserrat[wght].ttf',300); f.set_variation_by_axes([560]); n=int(f.getlength('x')); m=np.zeros(a.shape[1],bool); m[int(n*.95):int(n*1.35)]=1; cut=int(H*.42)
    a[cut:,m,:3]=T(PU)[:3]; ln=a.shape[1]; a[int(H*.72):,int(ln*.86):,:3]=T(PU)[:3]; t=Image.fromarray(a); u=wt('mobile','Montserrat[wght].ttf',BKT,400); base=int(ImageFont.truetype('/tmp/fonts/Montserrat[wght].ttf',300).getbbox('y')[3])
    d=t.height-int(300*.205); o=Image.new('RGBA',(t.width+75+u.width,t.height+190),(0,0,0,0)); o.alpha_composite(t,(0,0)); o.alpha_composite(u,(t.width+75,max(0,d-u.height))); r_=wt('ARENA','Montserrat[wght].ttf',BKT,500,tracking=.28); k=130/r_.height; r_=r_.resize((int(r_.width*k),130),Image.LANCZOS); o.alpha_composite(r_,((o.width-r_.width)//2,t.height+60-30)); return o.crop(o.getbbox())
X=xf(); print(X.size); X.save('/tmp/p/xf.png')
img=put(img,X,23.5,2.9,38.2,6.7); img=put(img,X,55.7,43.4,70.4,47.2)
TB=svg(tbox(0,0,100),'0 0 100 100',600); tw=toy(BKT)
for x,y in ((54.8,2.7),(25.2,44.4)): img=put(img,TB,x,y,x+2.8,y+2.8); img=put(img,tw,x+3.6,y+.8,x+10.2,y+2.0)
BB=(170,96,30); i9=svg('<path d="M58 0 L8 56 H40 L22 104 L84 40 H50 Z" fill="#e6f032"/>','0 0 90 104',400)
img=put(img,wt('IBEW',AR,BB,800,120),11.8,-2.6,16.6,-.9); img=put(img,i9,16.8,-3.0,18.0,-.6); img=put(img,wt('98',AR,BB,800,120),18.4,-2.6,21.8,-.9)
done('big-5-classic-2026',img)
