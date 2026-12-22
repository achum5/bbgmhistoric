import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
GD='green/'; WD=(146,194,226); W=(247,247,247); GN=(64,80,22); BKP=(34,28,28)
img=K.wood(WD,seed=1131,var=.035,grain=.024)
for e in (0,1): img[lane_mask(e)]=GN
boundary(img,W); halfline(img,W)
for e in (0,1): lane_lines(img,W,e); ft_circle(img,W,e); restricted(img,W,e)
threes(img,W); [K.line(img,(x,y0),(x,y1),W,.17) for x in (28,66) for y0,y1 in ((-.1,3),(47,50.1))]; [K.line(img,(x,y0),(x,y1),W,.17) for x in (38,56) for y0,y1 in ((-2,0),)]
# center: the event's 2026 logo, white round every leaf as on the floor
L=raster(GD+'logo.png'); L=L.resize((L.width*4,L.height*4),Image.LANCZOS); print(L.size, np.array(L)[L.height//3,L.width//2])
a=np.array(L); m=(a[...,3]>128).astype(np.uint8); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); big=max(cs,key=cv2.contourArea); f=np.zeros_like(m); cv2.drawContours(f,[c for c in cs],-1,1,-1)
wh=Image.fromarray(np.dstack([np.full(a.shape[:2]+(3,),247,np.uint8),f*255])); wh.alpha_composite(L); L=edged(wh,(20,W)); img=put(img,L,38.05,15.45,55.95,33.35)
g=raster(GD+'gm.svg',2400)
def plate(img,x,y):
    rect(img,x,y,x+14.75,y+4.65,W); return put(img,g,x+.95,y+.3,x+14.0,y+.3+13.05*g.height/g.width)
img=plate(img,26.2,5.7); img=plate(img,53.05,39.65)
r=ink(raster(GD+'gbr2.svg',2400),(66,72,30)); 
for x,y in ((54.8,5.95),(28.5,39.55)): img=put(img,r,x,y,x+10.4,y+10.4*r.height/r.width)
def etrade():
    V=(232,130,132); C=(240,178,60); f=lambda s:wt(s,AR,W,800,122); A,B=f('E'),f('TRADE'); H=B.height; w=int(H*1.25); st=Image.new('RGBA',(w*4,w*4),(0,0,0,0)); d=ImageDraw.Draw(st); c=w*2
    for i in range(6):
        t=math.radians(60*i); col=C if i in (0,1,5) else V; u=np.array([math.cos(t),math.sin(t)]); v=np.array([-u[1],u[0]]); d.polygon([tuple(np.array([c,c])+u*s+v*z) for s,z in ((0,-w*.42),(w*1.95,-w*.36),(w*1.95,w*.36),(0,w*.42))],fill=T(col))
    st=st.resize((w,w),Image.LANCZOS); o=Image.new('RGBA',(A.width+w+B.width+16,int(H*2.1)),(0,0,0,0)); o.alpha_composite(A,(0,(w-H)//2)); o.alpha_composite(st,(A.width+6,0)); o.alpha_composite(B,(A.width+w+14,(w-H)//2)); s=wt('from Morgan Stanley','Montserrat[wght].ttf',W,600); k=H*.62/s.height; s=s.resize((int(s.width*k),int(s.height*k)),Image.LANCZOS); o.alpha_composite(s,(int(o.width*.17),int(w+H*.12))); return o.crop(o.getbbox())
E=etrade()
for (x0,y0,x1,y1),t in (((94.55,.2,98.5,13.2),-90),((-4.5,36.8,-.55,49.8),90)): rect(img,x0,y0,x1,y1,BKP); img=put(img,E,x0+.55,y0+1.05,x1-.55,y1-1.15,t)
done('greenbrier-tip-off-2026',img)
