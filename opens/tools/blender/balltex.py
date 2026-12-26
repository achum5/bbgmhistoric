# basketball maps on an equirect (u: longitude, v: latitude): seams, pebbles,
# ESPN's jagged strokes.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
W,H=4096,2048
lon=(np.arange(W)+.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H)+.5)/H*np.pi
lo,la=np.meshgrid(lon.astype('f4'),lat.astype('f4'))
x=np.cos(la)*np.cos(lo);y=np.cos(la)*np.sin(lo);z=np.sin(la)
# seams: two great circles, a ")(" pair of small ones
d=np.minimum(np.abs(np.arcsin(np.clip(z,-1,1))),np.abs(np.arcsin(np.clip(y,-1,1))))
# (each side's: a circle about the y axis' ends, leaning out in the middle)
s=np.abs(y)-(0.60+0.10*np.abs(z)**2)
d=np.minimum(d,np.abs(s)/np.sqrt(np.maximum(1-y*y,.05)))
seam=np.clip((d-0.012)/0.022,0,1)
rng=np.random.default_rng(3)
# pebbles: even spots on the sphere
p=np.zeros((H,W),'f4'); 
for r in range(6,H,9):
    n=max(6,int(W*np.cos(la[r,0])/9)); u=((np.arange(n)+rng.random()+rng.normal(0,.12,n))/n*W).astype(int)%W
    rr=np.clip(r+rng.integers(-2,3,n),0,H-1); p[rr,u]=1
p=gaussian_filter(p,2.1,mode='wrap');p/=p.max()
h=0.55*seam+0.09*p*(seam>.95)
Image.fromarray((np.clip(h/0.7,0,1)*65535).astype('u2')).save('/tmp/a/ball_h.png')
Image.fromarray((seam*255).astype('u1')).save('/tmp/a/ball_seam.png')
# jagged strokes: a brush gone back and forth
im=Image.new('L',(W,H),0);dr=ImageDraw.Draw(im)
for k in range(34):
    cx,cy=rng.integers(0,W),rng.integers(300,H-300);a=rng.uniform(-.5,.5)+(.9 if k%2 else -.4);L=rng.integers(170,330);n=rng.integers(4,8)
    pts=[]
    for i in range(n):
        q=(i/(n-1)-.5)*L*1.3; o=(1 if i%2 else -1)*L*.45
        pts.append((cx+q*np.cos(a)-o*np.sin(a),cy+q*np.sin(a)+o*np.cos(a)))
    for a0,b0 in zip(pts,pts[1:]):
        w0=rng.uniform(10,22); v=np.subtract(b0,a0);v=v/np.hypot(*v);nn=np.array([-v[1],v[0]])*w0
        dr.polygon([tuple(np.array(a0)-v*20),tuple(np.array(a0)+nn),tuple(np.array(b0)+nn*.3),tuple(np.array(b0)+v*30),tuple(np.array(b0)-nn*.6),tuple(np.array(a0)-nn)],fill=255)
im.filter(ImageFilter.GaussianBlur(1.2)).save('/tmp/a/ball_zig.png')
