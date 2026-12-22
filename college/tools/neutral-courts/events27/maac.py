import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'maac/'; WD=(162,192,214); W=(246,246,246); BK2=(26,24,26); PU=(120,34,52)
img=K.wood(WD,seed=1010,var=.05,grain=.024); LN=lambda a,b,c=BK2,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
halfline(img,BK2); threes(img,BK2)
out=(X_<-.42)|(X_>94.42)|(Y_<-.17)|(Y_>50.17); img[out]=BK2; boundary(img,BK2)
for e in (0,1):
    lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e); f=(lambda x:x) if e==0 else (lambda x:94-x)
    LN((f(0),34.6),(f(.9),34.6)); LN((f(0),15.4),(f(.9),15.4))
for x in (28,66): LN((x,-3.2),(x,-.17),W); LN((x,-.17),(x,3.1)); LN((x,53.2),(x,50.17),W); LN((x,50.17),(x,46.9))
# center: the 2026 championships' logo
c=cv2.imread(D+'logo26.jpg')[180:700,20:600]; blu=(c[...,0].astype(int)>125)&(c[...,2]<60)&(c[...,1]>45); Z=5; q=cv2.resize(c,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); sh=cv2.addWeighted(q,1.6,cv2.GaussianBlur(q,(0,0),Z*.8),-.6,0)
r=(q[...,2].astype(int)>105)&(q[...,2].astype(int)-q[...,0]>10)|(q.max(2)<100); r=cv2.morphologyEx(r.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9))); n,l,s,_=cv2.connectedComponentsWithStats(r); m=(l==1+s[1:,4].argmax()).astype(np.uint8); ff=np.pad(m,2); cv2.floodFill(ff,None,(0,0),7); m=(ff!=7)[2:-2,2:-2].astype(np.uint8); m=cv2.erode(m,cv2.getStructuringElement(2,(5,5))); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)
o=cv2.cvtColor(sh,cv2.COLOR_BGR2RGB).astype(np.float32); bad=np.clip((o[...,2]-o[...,0]-60)/60,0,1)*(cv2.dilate(1-m,np.ones((25,25)))); o=o*(1-bad[...,None])+np.float32((205,14,60))*bad[...,None]
lg=Image.fromarray(np.dstack([o.astype(np.uint8),(al*255).astype(np.uint8)])); bb=lg.getbbox(); lg=lg.crop(bb); print(bb); k=68./2.5*Z/1.0; k=68*Z/2.5; x0=47-752/68; y0=32.4-1120/68; img=put(img,lg,x0+bb[0]/k,y0+bb[1]/k,x0+bb[2]/k,y0+bb[3]/k)
# lanes: the MAAC letters
import cairosvg; cairosvg.svg2png(url=D+'maac-1.svg',write_to=D+'m1.png',output_width=2400); a=np.array(Image.open(D+'m1.png').convert('RGB')).astype(int); let=((abs(a-np.array((49,53,143))).sum(-1)<60)).astype(np.uint8); a2=cairosvg.svg2png(url=D+'maac.svg',output_width=2400); import io; b=np.array(Image.open(io.BytesIO(a2)).convert('L')); el=lambda k:cv2.getStructuringElement(2,(k,k))
n,l,s,_=cv2.connectedComponentsWithStats(let); 
for i in range(1,n):
    if s[i,4]<2000: let[l==i]=0
sh_=cv2.warpAffine(let,np.float32([[1,0,46],[0,1,44]]),let.shape[::-1]); u=cv2.dilate(let|sh_,el(29)); rim=cv2.dilate(let,el(29)); g=lambda m:cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]
o=np.float32(T(W)[:3])*np.ones(let.shape+(1,),np.float32); sd=((sh_>0)&(rim==0)).astype(np.uint8); o=o*(1-g(sd))+np.float32((176,166,158))*g(sd); o=o*(1-g(let))+np.float32(T(PU)[:3])*g(let); mk=Image.fromarray(np.dstack([o.astype(np.uint8),(g(u)[...,0]*255).astype(np.uint8)])); mk=mk.crop(mk.getbbox()); print('maac',mk.size)
img=put(img,mk,12.75,20.75,12.75+8.55*mk.height/mk.width,29.3,90); img=put(img,mk,94-12.75-8.55*mk.height/mk.width,20.7,94-12.75,29.25,-90)
# ends
wd={'M':2.2,'E':1.5,'T':1.65,'R':1.65,'O':1.6,'A':1.95,'L':1.4,'N':1.75,'I':.48,'C':1.6}; LT={h:st(h,'BebasNeue-Regular.ttf',W) for h in wd}
p=0; L_=[]
for ch in 'METRO ATLANTIC':
    if ch==' ': p+=1.8; continue
    L_.append((ch,p,p+wd[ch])); p+=wd[ch]+1.38
tot=L_[-1][2]; print('ends',tot)
for ch,a0,a1 in L_:
    k=38.5/tot; a0*=k; a1*=k; img=put(img,LT[ch],-3.75,45-a1,-.75,45-a0,90); img=put(img,LT[ch],94.75,5+a0,97.75,5+a1,-90)
# Boardwalk Hall and Air Force Reserve
def bh(img,x,y):
    w=13.4; t=lambda s,wg=500,tr=.06: wt(s,'Montserrat[wght].ttf',BK2,wg,tracking=tr)
    K.line(img,(x+.15,y+.4),(x+3.45,y+.4),BK2,.1); K.line(img,(x+w-3.45,y+.4),(x+w-.15,y+.4),BK2,.1)
    img=put(img,t('JIM WHELAN',520,.14),x+4.1,y+.08,x+w-4.1,y+.58); img=put(img,t('BOARDWALK',680,.1),x,y+1.0,x+w,y+2.25); return put(img,t('HALL',680,.1),x+3.8,y+2.7,x+w-3.8,y+3.95)
img=bh(img,28.1,6.5); img=bh(img,52.3,39.75)
img=afr_at(img,BK2,33.0,39.1,9.6,4.2,.6); img=afr_at(img,BK2,60.6,4.7,9.6,4.2,.6)
done('maac-2026',img)
