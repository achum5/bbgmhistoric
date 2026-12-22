import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
import cairosvg,io
WD=(166,198,220); BK2=(38,34,34); W=(244,244,244); TL=(176,170,40); S=40; NVY=(40,26,18)
img=K.wood(WD,seed=2026,var=.05,grain=.026)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]
for e in (0,1): m=lane_mask(e); img[m]=(img[m]*.72+np.float32((236,240,244))*.28).astype(np.uint8)
out=(xx<12*S)|(xx>106*S)|(yy<8*S)|(yy>58*S); img[out]=BK2
halfline(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2)
for a,b in (((-.1,-.1),(94.1,-.1)),((-.1,50.1),(94.1,50.1)),((-.1,-.1),(-.1,50.1)),((94.1,-.1),(94.1,50.1))): K.line(img,a,b,TL,.2)
for x in (28,66):
    for a,b in ((-4,0),(50,54)): K.line(img,(x,a),(x,b),TL,.17)
# --- the championship mark, drawn over the conference's own small picture (units = its pixels, 8x here)
Z=16
def C(P,c='#f5f5f5',ex=''): return f'<path d="{P}" fill="{c}" {ex}/>'
def pl(P,c='#f5f5f5',mir=False,cx=100):
    r=C('M'+' L'.join(f'{x},{y}' for x,y in P)+'Z',c); return r+(C('M'+' L'.join(f'{2*cx-x},{y}' for x,y in P)+'Z',c) if mir else '')
DK='#12181c'; s=''
s+=C('M150,33.5 C172,38 191,55 194,73 C195,81 193,87 189,92 C192,82 190,72 184,62 C176,51 163,44 150,41Z')
s+=C('M150,45.3 C168,51 184,66 187,82 C190,101 170,117 150,123 C168,115 185,100 183.3,84 C181,69 167,54.5 150,48Z')
s+=C('M14.5,77 L18,79 C16,88 17.5,96 23,102.5 C30,111 40,117.5 50,123 C38,120 25,112 18.5,103 C13,95 12,86 14.5,77Z')
s+=C('M6.3,71 L11.2,73.5 C10,80 10,87 12.2,93 C7,87 5.5,79 6.3,71Z')
s+=pl([(54,121),(65,124.5),(82,136),(67,131)],mir=True)+pl([(53.5,53),(55.7,53),(52.2,60.5),(50,61.2)],mir=True)
s+=pl([(25.5,99),(36,93.6),(52,100),(60.5,114.6),(42,109)],mir=True)
s+=C('M25,76.2 Q62,55.3 100,55.3 Q138,55.3 175,76.2 L175,98.3 Q138,77 100,77 Q62,77 25,98.3Z')
s+=C('M52,96 Q76,87 100,87 Q124,87 148,96 C140,113 124,129.6 100,129.6 C76,129.6 60,113 52,96Z','#f58220')
b=f'fill="none" stroke="{DK}" stroke-width="2.3"'
s+=f'<g {b}><path d="M100,86.5 V130"/><path d="M59.5,92 Q75,111 100,111 Q125,111 140.5,92"/><path d="M81,88 Q90,112 72.5,123.5"/><path d="M119,88 Q110,112 127.5,123.5"/></g>'
# rocket
s+=C('M45,19 C50,15 55,12.6 60.6,12 C60.6,19 58.7,24.5 55,29.6Z')+f'<path d="M46.5,19.6 Q51,16 56.5,14.6" fill="none" stroke="{DK}" stroke-width="1"/>'
s+=pl([(43.6,20.6),(53.8,30.4),(33.6,53.6),(22.8,43.6)])+pl([(37,26.4),(21,31.7),(10,44.3),(20.8,43.6)])+pl([(50.2,36.4),(48.6,46.5),(44.4,56.5),(35.6,67),(34.7,55.4)])
s+=pl([(21.8,44.9),(32.4,54.9),(30,57.6),(19.4,47.8)])+pl([(18.4,48.9),(29,58.7),(26.8,60.3),(16.8,50.8)])
s+=C('M15.5,53 L25.5,62.5 Q20.5,69.5 14,72 L10,68.5 Q9.5,60 15.5,53Z','#d81e48')
for k in range(3): s+=f'<path d="M{17.2-k*2.1},{57+k*2.8} l5,5" stroke="{DK}" stroke-width=".8" stroke-dasharray="1.5 .8"/>'
for x,y,r in ((173,36,3.2),(162.5,61.5,3.2),(17,110,3.2),(160,31.5,1.6),(183.5,46,1.6),(153.5,54.6,1.6),(172,69,1.6),(11,97.5,1.6),(27.8,118.3,1.8)): s+=C(f'M{x},{y-r} Q{x+r*.18},{y-r*.18} {x+r},{y} Q{x+r*.18},{y+r*.18} {x},{y+r} Q{x-r*.18},{y+r*.18} {x-r},{y} Q{x-r*.18},{y-r*.18} {x},{y-r}Z')
# Air National Guard wings
s+=pl([(69.6,4.3),(68.2,8),(69.6,13),(74,17.4),(79.6,20),(79.6,17.6),(74.6,13.4),(71.6,9.4)],mir=True,cx=80)+f'<path d="M70,9 L79,18.6 M90,9 L81,18.6" stroke="{DK}" stroke-width=".5"/>'
s+=pl([(74.4,21.4),(77.2,19.6),(79,21.4),(77.4,23.6)],mir=True,cx=80)+pl([(80,22.6),(82.6,23.8),(80,25.6),(77.4,23.8)])
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140">{s}</svg>'
L=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=200*Z))).convert('RGBA')
def at(im,x0,y0,x1,y1): im=im.resize((int((x1-x0)*Z),int((y1-y0)*Z)),Image.LANCZOS); L.alpha_composite(im,(int(x0*Z),int(y0*Z)))
def bend(im,x0,x1,y0,y1,a): # letters keep upright, each column dropped by the banner's curve
    w,h=int((x1-x0)*Z),int((y1-y0)*Z); q=np.array(im.resize((w,h),Image.LANCZOS)); d=(((np.arange(w)/Z+x0)-100)/75.)**2*a*Z; o=np.zeros((h+int(d.max())+2,w,4),np.uint8); o[...,:3]=q[0,0,:3]
    for x in range(w): k=int(round(d[x])); o[k:k+h,x]=q[:,x]
    L.alpha_composite(Image.fromarray(o),(int(x0*Z),int(y0*Z)))
D3=(28,24,18)
bend(wt('CHAMPIONSHIPS','Saira.ttf',D3,900,88,tracking=.05,stroke=3),33.3,166.7,59.6,73.2,20.7)
bend(wt('HUNTSVILLE AL','Saira.ttf',W,700,100,tracking=.05),71,128.5,80.3,85.3,10)
at(wt('AIR','LibreFranklin[wght].ttf',W,800,tracking=-.03),94.2,8.2,114.5,18.6); at(wt('NATIONAL','LibreFranklin[wght].ttf',W,500,tracking=-.02),115.8,8.2,139.5,12.1); at(wt('GUARD','LibreFranklin[wght].ttf',W,600,tracking=-.02),115.8,13.1,140.8,18.7)
cs=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/cusa.png').convert('RGBA')); star=(cs[...,0]>150)&(cs[...,1]<90)&(cs[...,3]>90); on=(cs[...,3]>90)&~star
big=lambda k,s=6: np.clip((cv2.GaussianBlur(cv2.resize((np.pad(k,3)*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC),(0,0),s*.6).astype(np.float32)-128)*3.2+128,0,255).astype(np.uint8)
def cu(ca,cb):
    a,b=big(on)[...,None]/255.,big(star)[...,None]/255.; o=np.zeros(a.shape[:2]+(4,),np.float32); o[...,:3]=np.float32(T(ca)[:3])*(1-b)+np.float32(T(cb)[:3])*b; o[...,3]=np.maximum(a,b)[...,0]*255; o=Image.fromarray(o.astype(np.uint8)); return o.crop(o.getbbox())
at(cu(W,(72,30,216)),55,29.8,145.4,50.8)
yr=wt('2026','Saira.ttf',D3,850,110,tracking=.02); yr=yr.resize((int(23.5*Z),int(6.6*Z)),Image.LANCZOS).rotate(48.5,expand=True,resample=Image.BICUBIC); L.alpha_composite(yr,(int(38.6*Z-yr.width/2),int(37.3*Z-yr.height/2)))
el=Image.new('RGBA',(2030,1340),(0,0,0,0)); ImageDraw.Draw(el).ellipse((0,0,2029,1339),fill=T(D3)); img=put(img,el,36.85,18.25,57.15,31.65)
fx,fy=.0967,.0945; img=put(img,L,47-100*fx,30.55-129.5*fy,47+100*fx,30.55-129.5*fy+140*fy)
lm=cu(BK2,BK2)
# the star's thin seam stays open on the lanes
q=np.array(lm); h,w=q.shape[:2]; b2=cv2.resize(big(star),None,fx=1,fy=1); ys,xs=np.where(np.maximum(big(on),big(star))>0); b2=b2[ys.min():ys.max()+1,xs.min():xs.max()+1][:h,:w]; rim=cv2.dilate(b2,np.ones((9,9)))-b2; q[...,3]=np.where(rim>90,0,q[...,3]); lm=Image.fromarray(q)
for e in (0,1): img=put(img,lm,(15.9,75.8)[e],19.75,(18.2,78.1)[e],30.4,(90,-90)[e])
for t,a,b in (('VON',.7,9.9),('BRAUN',12.35,27.8),('CENTER',30.4,48.75)):
    w=st(t,'BebasNeue-Regular.ttf',W,tracking=.07,stroke=4); img=put(img,w,95.0,a,99.35,b,-90); img=put(img,w,-5.35,50-b,-1.0,50-a,90)
for t,x0,x1 in (('@CONFERENCEUSA',67.9,79.3),('#ROCKETCITYHOOPS',13.2,25.4)): img=put(img,wt(t,AR,W,900,75,tracking=.02),x0,-2.95,x1,-1.3)
for x0,x1 in ((67.3,84),(10,26.7)): img=put(img,wt('@VONBRAUNCENTER',AR,TL,800,80,tracking=.05),x0,51.5,x1,53.0)
# Huntsville, The Star of Alabama
PU=(84,40,60)
def hsv(img,dx,dy):
    X=lambda P:[(x+dx,y+dy) for x,y in P]
    poly(img,X([(59.0,42.95),(61.0,41.15),(61.15,42.1),(61.1,43.3),(60.45,42.65),(59.85,42.35)]),(52,196,122)); poly(img,X([(60.2,41.1),(60.72,40.15),(60.85,40.65),(60.75,41.1)]),(200,160,60)); poly(img,X([(61.0,41.1),(61.9,40.75),(61.7,41.35)]),(80,190,240)); poly(img,X([(59.4,41.4),(60.0,41.35),(59.7,41.65)]),(140,50,90))
    c=curve(X([(58.75,42.75),(59.8,41.7),(61.3,40.75)])); d=curve(X([(59.05,41.35),(60.3,41.15),(61.9,41.55)]))
    for q_ in (c,d):
        for a,b in zip(q_[:-1],q_[1:]): K.line(img,tuple(a),tuple(b),(40,40,110),.09)
    H=st('H','Cinzel.ttf',PU,stroke=2); r=st('UNTSVILLE','Cinzel.ttf',PU,tracking=.12,stroke=2); img=put(img,H,55.2+dx,43.9+dy,56.35+dx,45.0+dy); img=put(img,r,56.75+dx,44.08+dy,65.6+dx,45.0+dy)
    return put(img,st('The Star of Alabama','EBGaramond.ttf',PU,tracking=.05,stroke=2),55.6+dx,45.3+dy,65.15+dx,46.1+dy)
img=hsv(img,0,0); img=hsv(img,-26.9,-35.7)
done('cusa-2026',img)
