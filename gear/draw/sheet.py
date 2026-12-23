# every shoe in three pairs of colors as the game paints it
import glob,sys
from PIL import Image,ImageDraw
import numpy as np
fs=sorted(sys.argv[1:] or [f for f in glob.glob('shoes/*/*.png')])
W=320;C=5;H=190
SH=Image.new('RGB',(C*W,((len(fs)+C-1)//C)*H),(150,155,162)); d=ImageDraw.Draw(SH)
P=[((244,241,234),(200,16,46),(232,232,232)),((27,27,32),(245,166,35),(240,240,240)),((29,66,138),(255,255,255),(255,255,255))]
for i,f in enumerate(fs):
    m=Image.open(f).convert('RGBA'); a=np.asarray(m.resize((300,round(m.height*300/640)),Image.LANCZOS)).astype(float)/255
    sh,ac,so=[np.array(c,float) for c in P[i%3]]
    r,g,b=a[...,0:1],a[...,1:2],a[...,2:3]; l=sh@[.2126,.7152,.0722]
    out=sh*r+ac*g+so*b+np.maximum(0,1-r-g-b)*.26*255*min(1,max(0,(90-l)/50))
    im=Image.fromarray(np.dstack([np.clip(out,0,255),a[...,3]*255]).astype('uint8'),'RGBA')
    x,y=(i%C)*W+10,(i//C)*H+H-im.height-6; SH.paste(im,(x,y),im); d.text((x,(i//C)*H+4),f[6:-4],fill=(255,255,0))
SH.save('all.jpg',quality=90); print(len(fs))
