import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
S=40; D=EV+'mvc/'; WD=(166,202,228); GY=(142,137,128); W=(246,246,246); BK2=(28,26,25); NV=(136,46,22); RD=(48,38,204); GR=(78,156,44)
img=K.wood(WD,seed=1991,var=.045,grain=.022); LN=lambda a,b,c=W,w=.17: K.line(img,a,b,c,w)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]].astype(np.float32); X_,Y_=xx/S-12,yy/S-8
for e in (0,1):
    d=X_ if e==0 else 94-X_; img[(d>=0)&(d<=19)&(abs(Y_-25)<=6)]=GY
halfline(img,W); center_circle(img,W); threes(img,W)
out=(X_<-.17)|(X_>94.17)|(Y_<-.17)|(Y_>50.17); img[out]=BK2; boundary(img,W)
for e in (0,1): lane_lines(img,W,e); ft_circle(img,W,e); restricted(img,W,e)
for x in (28,38,56,66): x<60 and LN((x,-3),(x,0)); LN((x,50),(x,53))
rgb=lambda c:np.array(T(c)[:3],np.float32)
# center: Arch Madness, the tournament's own file, in floor inks
a=np.array(Image.open(D+'am.png').convert('RGBA')); h,w=a.shape[:2]; o=a[...,:3].astype(np.float32); al=a[...,3].copy(); yy2=np.arange(h)[:,None]/h*np.ones((1,w)); wht=np.clip((o.min(-1)-60)/150,0,1); blue=(o[...,2]-o[...,0]>40)
bl=np.clip((o[...,2]-o[...,0])/130,0,1)[...,None]; mid=(yy2>.29)&(yy2<.672); o[mid]=(np.float32((246,246,246))*(1-bl)+rgb(NV)*bl)[mid]
silver=(yy2<.672)&(np.abs(a[...,0].astype(int)-a[...,2])<14)&(a[...,0]<235)&(a[...,0]>120); o[silver]=(a[...,:3].astype(np.float32)*np.float32((.99,1.05,1.12)))[silver]
o[(yy2>=.672)&(yy2<.80)]=rgb(NV); o[yy2>=.80]=rgb(RD); n,l,s,_=cv2.connectedComponentsWithStats((al>90).astype(np.uint8))
for i in range(1,n):
    if s[i,0]>w*.955 and s[i,2]<w*.05 and (s[i,3]<h*.03 or s[i,1]>h*.8): al[cv2.dilate((l==i).astype(np.uint8),np.ones((5,5)))>0]=0
lg=Image.fromarray(np.dstack([o.clip(0,255).astype(np.uint8),al])); img=put(img,lg,35.7,15.7,58.95,33.9)
# The Valley + ARCHMADNESS.COM between two rules
import cairosvg; cairosvg.svg2png(url=D+'val.svg',write_to=D+'val.png',output_width=2000); v=np.array(Image.open(D+'val.png').convert('RGBA')); v=v[:int(v.shape[0]*.836)]; n,l,s,_=cv2.connectedComponentsWithStats((v[...,3]>90).astype(np.uint8))
for i in range(1,n):
    if s[i,0]>v.shape[1]*.95 and s[i,2]<v.shape[1]*.05: v[l==i,3]=0
f=v[...,:3].astype(np.float32); isb=f[...,2]-f[...,0]>40; isr=f[...,0]-f[...,2]>90; f[isb]=rgb(NV); f[isr]=rgb(RD); v[...,:3]=f.astype(np.uint8); v=Image.fromarray(v); v=v.crop(v.getbbox())
g=cv2.imread(D+'ph/86e5cd62.jpg'); q=lambda x,y:(x*1.28,(y-1672)*1.28+830); P=np.float32([q(140,1760),q(1385,1766),q(1430,1828),q(90,1818)]); Wd,Hd=2600,250; M=cv2.getPerspectiveTransform(P,np.float32([[0,0],[Wd,0],[Wd,Hd],[0,Hd]])); r=cv2.warpPerspective(g,M,(Wd,Hd),flags=cv2.INTER_CUBIC).astype(np.float32); t=np.clip((112-r[...,2])/50,0,1); t[:46]=0; t[-40:]=0; t=cv2.GaussianBlur(t,(0,0),2); t=np.clip((t-.35)/.3,0,1)
c=np.zeros((Hd,Wd,4),np.uint8); c[...,:3]=T(NV)[:3]; c[...,3]=(t*255).astype(np.uint8); com=Image.fromarray(c); com=com.crop(com.getbbox()); print(com.size)
def valley(img,x,y):
    img=put(img,v,x,y,x+10.5,y+5.35); img[int((y+5.55+8)*S):int((y+5.7+8)*S),int((x+.25+12)*S):int((x+10.2+12)*S)]=NV; img[int((y+6.55+8)*S):int((y+6.7+8)*S),int((x+.25+12)*S):int((x+10.2+12)*S)]=NV; return put(img,com,x+.42,y+5.84,x+10.05,y+6.42)
img=valley(img,56.0,3.2); img=valley(img,28.5,39.2)
# Enterprise Center
cairosvg.svg2png(url=D+'enterprise-rent-a-car.svg',write_to=D+'ent.png',output_width=3000,background_color='#ffffff'); u=cv2.imread(D+'ent.png',0).astype(np.float32); h=u.shape[0]; u=u[4:h-4,4:int(3000*.2225)]; gg=u.min(); k=np.clip((u-gg)/(255-gg),0,1)[...,None]; e_=Image.fromarray((rgb(GR)*(1-k)+np.float32((246,246,246))*k).astype(np.uint8)).convert('RGBA'); print(e_.size)
et=wt('enterprise','Montserrat[wght].ttf',BK2,560,tracking=.015); ec=wt('CENTER','Montserrat[wght].ttf',GR,430,tracking=.06)
def ent(img,cx,y): img=put(img,e_,cx-2.8,y,cx+2.8,y+4.75); img=put(img,et,cx-5,y+5.6,cx+5,y+7.55); return put(img,ec,cx-2.65,y+7.75,cx+2.65,y+8.65)
img=ent(img,32.6,5.4); img=ent(img,61.6,37.3)
# ends and the far apron
sl=wt('ST. LOUIS','Montserrat[wght].ttf',W,640,tracking=.2)
img=put(img,sl,-3.3,14.7,-.95,35.3,90); img=put(img,sl,94.95,14.7,97.3,35.3,-90)
ht=wt('#ArchMadness','Montserrat[wght].ttf',W,760,tracking=.0); d_=int(ht.height*.22); cn=Image.new('RGBA',(ht.width+d_,ht.height),(0,0,0,0)); cn.paste(ht,(0,0)); ht=cn.transform(cn.size,Image.AFFINE,(1,.22,-d_,0,1,0),Image.BICUBIC); ht=ht.crop(ht.getbbox()); img=put(img,ht,58.7,-4.4,58.7+1.95*ht.width/ht.height,-2.45)
done('mvc-2026',img)
