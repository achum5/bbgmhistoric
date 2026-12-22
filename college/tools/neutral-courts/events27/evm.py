# evm.py : event floors. Everything of the league floors' kit (/tmp/meac) plus lifting straight from a fitted still.
import sys; sys.path.insert(0,'/tmp/meac'); sys.path.insert(0,'/tmp/pw')
from amark import *
from ff2 import warp as _w
EV='/tmp/art/ev/'
def flat(k,f,x0,x1,y0,y1,S=40): return _w(k,f,x0,x1,y0,y1,S)
def inklift(k,f,box,ink,bg,c=None,lo=.38,hi=.7,S=60,rot=0,drop=0.,clip=None):
    """One-ink mark read off a still: how far each pixel sits between the ground color bg and the ink color, inside box (x0,x1,y0,y1). Returned upright after turning by rot (90/-90/180), in color c."""
    i=flat(k,f,*box,S).astype(np.float32); a,b=np.float32(bg),np.float32(ink); t=((i-a)@(b-a))/((b-a)@(b-a)); a_=np.clip((cv2.GaussianBlur(t,(0,0),S/28)-lo)/(hi-lo),0,1); a_=cv2.GaussianBlur(a_,(0,0),S/40); a_=np.clip((a_-.3)/.4,0,1)
    if clip: a_[~clip(*np.meshgrid(np.linspace(box[0],box[1],a_.shape[1]),np.linspace(box[2],box[3],a_.shape[0])))]=0
    if drop:
        n,l,s,_=cv2.connectedComponentsWithStats((a_>.4).astype(np.uint8)); a_[np.isin(l,[j for j in range(1,n) if s[j,4]<s[1:,4].max()*drop])]=0
    if rot: a_=cv2.rotate(a_,{90:0,-90:2,180:1}[rot])
    o=np.zeros(a_.shape+(4,),np.uint8); o[...,:3]=T(c or ink)[:3]; o[...,3]=(a_*255).astype(np.uint8); return Image.fromarray(o)
def raster(n,w=2400):
    import cairosvg,os
    p=EV+n
    if n.endswith('.svg'):
        q=p[:-4]+f'-{w}.png'
        if not os.path.exists(q): cairosvg.svg2png(url=p,write_to=q,output_width=w)
        p=q
    im=Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def done(key,img):
    import os; os.makedirs('/tmp/evout',exist_ok=True); K.finish(img,f'/tmp/evout/{key}.jpg'); print(key,'ok')
def curve(p,n=16):
    """An open smooth curve through the points."""
    p=np.float64([p[0]]+list(p)+[p[-1]]); o=[]
    for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[p[-1]]
def linesmask(*L,w=.5):
    m=np.zeros((K.H,K.W),np.uint8)
    for p in L: cv2.polylines(m,[K.to_px(p)],False,255,max(1,int(w*K.F)),cv2.LINE_AA,3)
    return m
def st(s,font,c,tracking=0.,stroke=0,px=300):
    """Lettering from a font with one weight only."""
    f=ImageFont.truetype('/tmp/fonts/'+font,px); im=Image.new('RGBA',(int(sum(f.getlength(h) for h in s)+abs(tracking)*px*len(s))+4*stroke+60,px*2),T(c)[:3]+(0,)); d=ImageDraw.Draw(im); x=stroke+20
    for h in s: d.text((x,stroke+10),h,font=f,fill=T(c),stroke_width=stroke,stroke_fill=T(c)); x+=f.getlength(h)+tracking*px
    return im.crop(im.getbbox())
_af={}
def afr(c):
    """Air Force Reserve: (wing, lettering), cut from the CAA's sponsor mark."""
    if not _af:
        M=np.array(Image.open('/tmp/p/afr.png').convert('RGBA')); al=np.clip((M[...,:3].min(-1).astype(np.float32)-90)*2.2,0,255).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats((al>60).astype(np.uint8)); h,w=al.shape
        for i in range(1,n):
            x,y,a,b,_q=s[i]
            if y+b>=h-1 or x<=0 or x+a>=w-1: al[cv2.dilate((l==i).astype(np.uint8),np.ones((7,7)))>0]=0
        _af['a']=al
    al=_af['a']; o=np.zeros(al.shape+(4,),np.uint8); o[...,:3]=T(c)[:3]; o[...,3]=al; o=Image.fromarray(o); k=int(o.width*.305); a,b=o.crop((0,0,k,o.height)),o.crop((k,0,o.width,o.height)); return a.crop(a.getbbox()),b.crop(b.getbbox())
def afr_at(img,c,cx,y,w=10.3,ww=4.6,gap=.75):
    """The stacked mark: wing over AIR FORCE / RESERVE, centered on cx, top at y."""
    a,b=afr(c); h=ww*a.height/a.width*.95; img=put(img,a,cx-ww/2,y,cx+ww/2,y+h); return put(img,b,cx-w/2,y+h+gap,cx+w/2,y+h+gap+w*.228)
