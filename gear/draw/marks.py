import re,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
I='/tmp/ref/si/package/icons/'
def path(n): return re.search(r' d="([^"]+)"',open(I+n+'.svg').read()).group(1)
# the league's logo: its tile white, blue left of the man, red right
open('/tmp/art/nba.svg','w').write(f'<svg viewBox="6.6 -0.1 10.8 24.2" xmlns="http://www.w3.org/2000/svg"><path fill="#fff" d="{path("nba")}"/></svg>')
open('/tmp/art/nike.svg','w').write(f'<svg viewBox="0 7.4 24 9.2" xmlns="http://www.w3.org/2000/svg"><path d="{path("nike")}"/></svg>')
subprocess.run(['node','svg2png.cjs','nba.svg','540','1210','nba0.png','nike.svg','1440','552','nike0.png'],check=True)
m=Image.open('nba0.png').convert('RGBA')
base=Image.new('RGB',m.size,(0,0,0)); base.paste((255,255,255),mask=m.split()[3])
W,H=m.size
bw=base.convert('L').point(lambda v:255 if v>128 else 0)
seed=bw.copy()
# outside, then the two sides
for xy in [(0,0),(W-1,0),(0,H-1),(W-1,H-1)]:
    if seed.getpixel(xy)==0: ImageDraw.floodfill(seed,xy,60)
ImageDraw.floodfill(seed,(int(W*.15),int(H*.12)),100)
px=seed.load(); n=0
out=Image.new('RGBA',m.size); op=out.load()
for y in range(H):
    for x in range(W):
        v=px[x,y]
        op[x,y]=(0,0,0,0) if v==60 else (29,66,138,255) if v==100 else (200,16,46,255) if v==0 else (255,255,255,255)
t=Image.new('L',(400,200)); ImageDraw.Draw(t).text((10,10),'NBA',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',100),fill=255); t=t.crop(t.getbbox()).resize((int(W*.3),int(H*.062)))
out.paste((255,255,255,255),(int(W*.1),int(H*.885)),t)
out.save('nba.png')
C=128
def fit(im,w,h):
    k=min(w/im.width,h/im.height); im=im.convert('RGBa').resize((round(im.width*k),round(im.height*k)),Image.LANCZOS).convert('RGBA'); return im
nba=fit(out,60,112); sw=fit(Image.open('nike0.png').convert('RGBA'),114,60)
def text(t,size):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',size); im=Image.new('RGBA',(600,200)); ImageDraw.Draw(im).text((20,20),t,font=f,fill=(0,0,0,255)); return im.crop(im.getbbox())
def sheet(cells,o):
    s=Image.new('RGBA',(C*4,C*3))
    for i,im in cells.items():
        s.paste(im,((i%4)*C+(C-im.width)//2,(i//4)*C+(C-im.height)//2))
    s.save(o)
league={0:nba,2:nba,4:nba,5:nba}
sheet({0:nba,1:sw,2:nba,3:sw,4:sw,5:nba,6:sw,7:sw,8:sw,9:sw},'marks/2018.png')
try: st=fit(text('STANCE',90),112,40)
except Exception as e: print(e); st=None
sheet({**league,6:st},'marks/2016.png')
sheet(league,'marks/1998.png')
bg=Image.new('RGB',(C*4*2,C*3*2),(120,130,140))
for i,n in enumerate(['2018','2016','1998']):
    s=Image.open(f'marks/{n}.png'); bg.paste(s,((i%2)*C*4,(i//2)*C*3),s)
bg.save('marks.jpg')
