import sys; sys.path.insert(0,'/tmp/nt')
from evm import *
WD=(205,218,224); BK2=(38,32,30); LN=(208,184,92); W=(248,248,248)
img=K.wood(WD,seed=1119,var=.03,grain=.014)
for e in (0,1): img[lane_mask(e)]=LN
m=~mrect(0,0,94,50); img[m]=(30,24,24)
halfline(img,BK2); boundary(img,BK2)
img[disc_mask((47,25),9)]=LN
P=Image.open(EV+'web/bhm.png').convert('RGBA'); P=ink(P.crop(P.getbbox()),W); h=15.2; w=h*P.width/P.height; img=stretch(img,P,47,25.0,w,h)
for e in (0,1): lane_lines(img,BK2,e); ft_circle(img,BK2,e); restricted(img,BK2,e)
threes(img,BK2); x28(img,BK2)
B=Image.open(EV+'web/baha_new.png').convert('RGBA').resize((1600,968),Image.LANCZOS); a=np.array(B); a[:,1480:][:int(968*.42)][...,3][:,60:]=0; B=ink(Image.fromarray(a),BK2); print(B.size)
h=16.6*B.height/B.width
img=put(img,B,53.6,3.3,70.2,3.3+h); img=put(img,B,23.8,46.7-h,40.4,46.7)
done('baha-mar-2026',img)
