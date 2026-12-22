import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(162,192,219); BK2=(30,28,28); W=(236,232,230); GY=(186,172,164); S=40
img=K.wood(WD,seed=1969,var=.055,grain=.026)
yy,xx=np.mgrid[0:img.shape[0],0:img.shape[1]]; out=(xx<12*S)|(xx>106*S)|(yy<8*S)|(yy>58*S); img[out]=BK2
halfline(img,BK2); center_circle(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2)
for x in (28,66):
    for a,b,c in ((-3,0,W),(0,3,BK2),(47,50,BK2),(50,53,W)): K.line(img,(x,a),(x,b),c,.17)
for x in (-6.6,100.6):
    for y in np.arange(-6,56,1.55): K.line(img,(x,y),(x,y+.8),W,.12)
art=np.array(Image.open('/home/user/bbgmhistoric/college/conferences/big-west.png').convert('RGBA')); N=8
on=art[...,3]>90; lum=art[...,:3].max(-1); blk=on&(lum<85); gry=on&~blk
def big(k,s=N): return np.clip((cv2.GaussianBlur(cv2.resize((np.pad(k,4)*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC),(0,0),s*1.05).astype(np.float32)-128)*3.2+128,0,255).astype(np.uint8)
def im(k,c): m=big(k); o=np.zeros(m.shape+(4,),np.uint8); o[...,:3]=T(c)[:3]; o[...,3]=m; o=Image.fromarray(o); return o.crop(o.getbbox())
L=on.copy(); L[:,297:]=0; B=blk.copy(); B[:,297:]=0
f,p=big(L),big(B); o=np.zeros(f.shape+(4,),np.float32); t=p[...,None]/255.; o[...,:3]=np.float32(T(GY)[:3])*(1-t)+np.float32(T(BK2)[:3])*t; o[...,3]=f; o=Image.fromarray(o.astype(np.uint8)); o=o.crop(o.getbbox())
img=put(img,o,29.4,14.2,64.4,35.8)
def word(y0,y1): k=on.copy(); k[:,:300]=0; k[:y0]=0; k[y1:]=0; return im(k,W)
ws=[(word(0,64),2.5,15.9),(word(64,127),17.4,28.0),(word(127,192),29.2,49.2)]
for w,a,b in ws: img=put(img,w,95.0,a,99.4,b,-90); img=put(img,w,-5.4,50-b,-1.0,50-a,90)
cu=np.array(raster('cu1/long.svg',2200)); cu[...,:3]=T(BK2)[:3]; cu=Image.fromarray(cu); cu=cu.crop(cu.getbbox()); com=wt('cu1.com','Montserrat[wght].ttf',BK2,600)
for x,y in ((30.7,5.3),(53.4,43.7)): img=put(img,cu,x,y,x+9.95,y+1.17); img=put(img,com,x+3.1,y+1.5,x+6.8,y+2.2)
done('bw-2026',img)
