import sys,glob
from PIL import Image
n=sys.argv[1];cols=int(sys.argv[2]) if len(sys.argv)>2 else 4
d=sorted(glob.glob(f'/tmp/o/out/{n}_d_*.jpg'));m=sorted(glob.glob(f'/tmp/o/out/{n}_m_*.jpg'))
w,h=480,270;mw,mh=360,270
rows=-(-len(d)//cols);mc=(cols*w)//mw;mr=-(-len(m)//mc)
s=Image.new('RGB',(cols*w,rows*h+mr*mh))
for i,f in enumerate(d): s.paste(Image.open(f).resize((w,h)),((i%cols)*w,(i//cols)*h))
for i,f in enumerate(m): s.paste(Image.open(f).resize((mw,mh)),((i%mc)*mw,rows*h+(i//mc)*mh))
s.save(f'/tmp/o/{n}.jpg',quality=88)
