import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(152,186,218); RD=(52,40,200); BK2=(32,30,30); W=(246,246,246); LR=(56,44,214)
img=K.wood(WD,seed=1127,var=.05,grain=.022)
for e in (0,1): img[lane_mask(e)]=RD
m=~mrect(0,0,94,50); img[m]=RD
def arc(R,yc,c,w):
    for e,s in ((0,1),(94,-1)):
        a=math.asin((25-yc)/R); K.polyline(img,[(e,yc)]+[(e+s*(5.25+R*math.cos(t)),25+R*math.sin(t)) for t in np.linspace(-a,a,240)]+[(e,50-yc)],c,w)
arc(19.75,5.25,LR,.15)
boundary(img,BK2); halfline(img,BK2)
for e in (0,1): lane_lines(img,BK2,e,hashcolor=RD,blockcolor=RD); ft_circle(img,BK2,e); restricted(img,(24,20,110),e)
threes(img,BK2); x28(img,BK2,near=True)
P=Image.open(EV+'web/eei.png').convert('RGBA'); w=21.4; h=w*P.height/P.width; img=stretch(img,P,46.9,14.7+h/2,w,h)
# the E | EVENTS plates
E=P.crop((340,440,1510,680)); a=np.array(E); a[a[...,3]<200]=(35,31,32,255); E=Image.fromarray(a); E=E.crop((0,0,E.width,E.height))
pl=Image.new('RGBA',(1730,470),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((0,0,1729,469),45,fill=(35,31,32,255)); k=1660/E.width; E=E.resize((1660,int(E.height*k)),Image.LANCZOS); pl.paste(E.crop((0,0,1660,min(430,E.height))),(35,(470-min(430,E.height))//2))
img=put(img,pl,24.9,4.4,42.2,9.1); img=put(img,pl,51.8,40.9,69.1,45.6)
# the ends: the wordmark, then the complex's lettering read off the picture
D=(40,30,92)
def g(c,h,st=15):
    f=ImageFont.truetype('/tmp/fonts/Graduate-Regular.ttf',400); o=Image.new('RGBA',(700,700),(0,0,0,0)); ImageDraw.Draw(o).text((100,60),c,font=f,fill=T(BK2),stroke_width=st,stroke_fill=T(BK2)); o=o.crop(o.getbbox()); k=h/o.height; return o.resize((int(o.width*k*1.12),int(h)),Image.LANCZOS)
P_=[]; x=0
for w_,big in (('WIDE',1),('WORLD',1),('OF',0),('SPORTS',1)):
    for i_,c in enumerate(w_): l=g(c,300 if i_==0 and big else 245 if big else 215,14 if i_==0 and big else 18); P_.append((x,l)); x+=l.width+10
    x+=75
t=Image.new('RGBA',(x-85,300),(0,0,0,0))
for x_,l in P_: t.alpha_composite(l,(x_,300-l.height))
print(t.size,40.3/2.95); wm=ink(raster('web/espnw.svg'),W)
for e in (0,1):
    f=(lambda y:50-y) if e==0 else (lambda y:y); off=1.95; X=-off if e==0 else 94+off; R=90 if e==0 else -90
    y0,y1=.0,11.0; img=stretch(img,wm,X,f((y0+y1)/2),11.0,2.7,rot=R); y0,y1=11.9,50.6; img=stretch(img,t,X,f((y0+y1)/2),y1-y0,2.9,rot=R)
    x=-6.6 if e==0 else 100.6
    for q in np.arange(-3,53,4.3): K.line(img,(x,q),(x,q+2.6),BK2,.12)
done('espn-events-invitational-2026',img)
