import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(176,204,234); TE=(136,158,48); PU=(98,50,74); BK2=(44,36,40); W=(244,244,244); TL=(142,172,96); PIL=(112,84,46)
img=K.wood(WD,seed=1124,var=.035,grain=.016)
for e in (0,1): img[lane_mask(e)]=PU
m=~mrect(0,0,94,50); img[m]=TE
for x in (17,77): K.line(img,(x,10),(x,40),W,.17)
for x in (37,57): K.line(img,(x,10),(x,40),W,.17)
for y in (10,40): K.line(img,(17,y),(77,y),W,.17)
def arc(R,yc,c,w):
    for e,s in ((0,1),(94,-1)):
        a=math.asin((25-yc)/R); K.polyline(img,[(e,yc)]+[(e+s*(5.25+R*math.cos(t)),25+R*math.sin(t)) for t in np.linspace(-a,a,240)]+[(e,50-yc)],c,w)
arc(19.75,5.25,TL,.15); center_circle(img,TL)
boundary(img,BK2); halfline(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,TL,e); restricted(img,(196,180,170),e)
threes(img,BK2); x28(img,BK2)
P=notm(Image.open(EV+'web/ftm_logo.png').convert('RGBA'),big=.0015); a=np.array(P); n,l,s_,_=cv2.connectedComponentsWithStats((a[...,3]>30).astype(np.uint8)); a[l!=1+s_[1:,4].argmax(),3]=0; P=Image.fromarray(a); P=P.resize((P.width*3,P.height*3),Image.LANCZOS); P=P.crop(P.getbbox()); w=35.2; h=w*P.height/P.width; print(h); img=stretch(img,P,47.2,9.2+h/2,w,h)
def plate(x0,y0,x1,y1,c,r):
    global img; b=np.zeros((int((y1-y0)*100),int((x1-x0)*100)),np.uint8); H,Wd=b.shape; r=int(r*100)
    if r: cv2.rectangle(b,(r,0),(Wd-r,H),255,-1); cv2.rectangle(b,(0,r),(Wd,H-r),255,-1); [cv2.circle(b,q,r,255,-1,cv2.LINE_AA) for q in ((r,r),(Wd-r,r),(r,H-r),(Wd-r,H-r))]
    else: b[:]=255
    img=blend(img,cv2.warpAffine(b,np.float32([[K.F/100,0,K.P(x0,0)[0]],[0,K.F/100,K.P(0,y0)[1]]]),(K.W,K.H),flags=cv2.INTER_AREA),c)
F=raster('web/fm.svg'); F0=F.crop((0,0,F.width,int(F.height*.735))); F0=F0.crop(F0.getbbox()); sw=wt('SOUTHWEST FLORIDA','Montserrat[wght].ttf',W,600,tracking=.04)
for x,y in ((56.0,41.7),(25.0,3.3)):
    plate(x,y,x+13,y+5,PIL,.7); w=8.9; h=3.55; img=put(img,ink(F0,W),x+2.0,y+.4,x+10.9,y+.4+h); img=put(img,sw,x+3.35,y+4.12,x+10.9,y+4.55)
SK=slant(wt('S','Archivo[wdth,wght].ttf',W,900,wdth=125),.35)
def smark():
    o=np.zeros((340,940,4),np.uint8); o[...,:3]=244; b=np.zeros((340,940),np.uint8)
    for q in ([(300,0),(940,0),(800,80),(440,86),(430,104),(690,124),(735,170),(700,214),(560,262),(330,262),(420,206),(520,196),(505,180),(330,160),(255,128),(235,70)],[(120,236),(330,236),(210,300),(0,300)],[(330,280),(520,280),(430,340),(230,340)]): cv2.fillPoly(b,[np.int32(q)],255,cv2.LINE_AA)
    o[...,3]=b; return Image.fromarray(o)
def light(s,c):
    f=ImageFont.truetype('/tmp/fonts/Saira[wdth,wght].ttf',300) if os.path.exists('/tmp/fonts/Saira[wdth,wght].ttf') else None; return f
S1=wt('SKECHERS','Montserrat[wght].ttf',W,400,tracking=.03); S2=slant(wt('BASKETBALL','Archivo[wdth,wght].ttf',W,800,wdth=125),.3); SM=smark()
for x,y in ((23.4,41.1),(53.6,5.2)):
    plate(x,y,x+17,y+3.75,BK2,0); img=put(img,SM,x+1.0,y+.85,x+6.5,y+2.95); img=put(img,S1,x+6.8,y+.85,x+15.7,y+1.85); img=put(img,S2,x+6.9,y+2.05,x+16.0,y+2.85)
# the college's pirate and letters
B=Image.open(EV+'web/buc.png').convert('RGBA'); B=B.resize((B.width*4,B.height*4),Image.LANCZOS)
a=np.array(Image.open(EV+'web/buc.png').convert('RGBA')); h=a[36:84,152:206]; h=cv2.resize(h,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC); al=np.clip((h[...,:3].min(-1).astype(int)-100)*2.2,0,255).astype(np.uint8); o=np.zeros(al.shape+(4,),np.uint8); o[...,:3]=T((112,66,84))[:3]; o[...,3]=al; FS=Image.fromarray(o); FS=FS.crop(FS.getbbox())
for x,y in ((80.6,35.7),(4.6,9.9)): img=put(img,B,x,y,x+4.0,y+4.1); img=put(img,FS,x+3.9,y+.2,x+8.1,y+3.9)
# sponsors' panels on the ends
HC=Image.open(EV+'web/hc.png').convert('RGBA').resize((720,720),Image.LANCZOS); HT=wt('HEXCLAD','Montserrat[wght].ttf',BK2,600,tracking=.03); HX=rowof([(HC,1.),(HT,.5)],gap=60); a=np.array(HX); HX=Image.new('RGBA',HX.size,(0,0,0,0)); HX.alpha_composite(HC.resize((300,300),Image.LANCZOS),(0,0)); q=HT.resize((int(HT.width*150/HT.height),150),Image.LANCZOS); HX.alpha_composite(q,(360,75)); HX=HX.crop(HX.getbbox())
ET=notm(raster('web/etr.svg'),big=.004)
for e in (0,1):
    X=-3.05 if e==0 else 97.05; R=90 if e==0 else -90; f=(lambda y:50-y) if e==0 else (lambda y:y)
    for y0,y1,c,L,ww in ((34.4,50,W,HX,12.4),(0,15.6,BK2,ET,11.6)):
        a,b=sorted((f(y0),f(y1))); rect(img,X-2.2,a,X+2.2,b,c); h=min(3.4,ww*L.height/L.width); ww=h*L.width/L.height; img=stretch(img,L,X,(a+b)/2,ww,h,rot=R)
done('fort-myers-tip-off-2026',img)
