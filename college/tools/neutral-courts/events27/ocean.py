import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(146,190,218); BK2=(52,44,40); GN=(140,208,112); BL=(176,112,34); GT=(120,176,96)
img=K.wood(WD,seed=1122,var=.045,grain=.02)
for e in (0,1): img[lane_mask(e)]=GN
m=~mrect(0,0,94,50); img[m]=BL
boundary(img,BL); K.line(img,(47,0),(47,50),(170,110,40),.17); center_circle(img,BK2)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2); x28(img,BK2)
O=Image.open(EV+'web/ocean_s.png').convert('RGBA'); a=np.array(O)[...,3]; r=np.where(a.max(1)>60)[0]; g=np.where(np.diff(r)>1)[0]; seg=np.split(r,g+1); print([(s[0],s[-1]) for s in seg])
o1=O.crop((0,int(seg[-2][0]),O.width,int(seg[-2][-1])+1)); o2=O.crop((0,int(seg[-1][0]),O.width,int(seg[-1][-1])+1)); o1=ink(o1.crop(o1.getbbox()),BK2); o2=ink(o2.crop(o2.getbbox()),GT)
for x,y in ((50.2,40.3),(27.5,4.8)): img=put(img,o1,x,y,x+16.3,y+16.3*o1.height/o1.width); w=16.3*o2.width/o1.width; img=put(img,o2,x+(16.3-w)/2,y+3.0,x+(16.3+w)/2,y+3.0+w*o2.height/o2.width)
done('sunshine-slam-2026',img)
