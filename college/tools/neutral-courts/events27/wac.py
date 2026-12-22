import sys,os; sys.path[:0]=['/tmp/nt','/tmp/art/ev/wac']
from evm import *
from blk import blk
S=40; D=EV+'wac/'; WD=(180,206,222); MR=(50,24,106); IK=(26,24,24); W=(250,250,250)
img=K.wood(WD,seed=2126,var=.05,grain=.024); LN=lambda a,b,c=IK,w=.17: K.line(img,a,b,c,w)
H_,W_=img.shape[:2]; yy,xx=np.mgrid[:H_,:W_].astype(np.float32); X=xx/S-12; Y=yy/S-8; ap=K.wood(MR,seed=6,var=.0,grain=.004); out=~((X>=0)&(X<=94)&(Y>=0)&(Y<=50)); img[out]=ap[out]
halfline(img,IK); threes(img,IK); boundary(img,IK)
# the league's open lettering in the lanes: white rim, wood letters
le=cv2.imread(D+'let.png',0); le=np.pad(le,60); d=lambda r:cv2.dilate(le,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
face=d(7); rim=cv2.morphologyEx(d(42),cv2.MORPH_CLOSE,np.ones((15,15))); a=np.where(face>127,0,rim); a=cv2.GaussianBlur(a,(0,0),2); wm=Image.fromarray(np.dstack([np.full(a.shape+(3,),250,np.uint8),a])); wm=wm.crop(wm.getbbox()); q=wm.height/wm.width
for e in (0,1):
    lane_lines(img,IK,e); ft_circle(img,IK,e); restricted(img,IK,e)
L=8.7; img=put(img,wm,14.7,25-L/2,14.7+L*q,25+L/2,90); img=put(img,wm,79.3-L*q,25-L/2,79.3,25+L/2,-90)
for x in (28,66): LN((x,0),(x,3)); LN((x,47),(x,50))
# center: the tournament's logo, halfline stops at it, circle over it as a hair
center_circle(img,IK); lk=Image.open(D+'lock.png').convert('RGBA'); k=25.7/lk.width; y0=12.35; h=lk.height*k; img=put(img,lk,47-25.7/2,y0,47+25.7/2,y0+h)
m=np.zeros(img.shape[:2],bool); al=np.array(lk.resize((int(25.7*S),int(h*S))))[...,3]>200; a,b=int((47-25.7/2+12)*S),int((y0+8)*S); m[b:b+al.shape[0],a:a+al.shape[1]]=al
ln=np.zeros(img.shape[:2],np.uint8); cv2.circle(ln,(59*S,33*S),6*S,255,1,cv2.LINE_AA); t=(ln.astype(np.float32)/255*m)[...,None]*.7; img=(img*(1-t)+np.float32((205,215,225))*t).astype(np.uint8)
# ends: #WACVEGAS and the arena's name
t=blk('#WACVEGAS',W); img=put(img,t,-4.75,30.8,-1.55,49.7,90); img=put(img,t,95.55,.3,98.75,19.2,-90)
# the arena's script, traced off the still (110 a foot, along the end)
ST=[(24,[(182,452),(192,330),(240,240),(310,185),(372,170),(394,205),(372,275),(318,370),(250,440),(196,462),(178,430),(186,370)]),(17,[(308,412),(355,345),(410,280),(424,276),(402,335),(392,385)]),(18,[(392,388),(440,340),(495,235),(530,168),(508,180),(476,280),(452,375)]),
(16,[(452,382),(505,350),(572,290),(566,282),(520,320),(498,378),(520,402),(560,385)]),(16,[(672,284),(630,296),(592,345),(590,384),(622,376),(676,292),(656,350),(652,384)]),(16,[(652,386),(705,320),(752,266),(738,290),(706,368),(748,318),(792,280),(784,300),(764,366)]),(18,[(764,368),(820,318),(880,262),(884,290),(858,340),(812,366)]),
(20,[(748,374),(820,338),(915,318),(990,320),(1014,345),(985,374),(905,408),(858,440),(886,450),(945,428),(1002,388)]),(15,[(890,424),(930,430),(975,412)]),(16,[(945,452),(985,412),(1020,404),(1002,440),(1000,456),(1046,436),(1066,412),(1040,408),(1010,440),(1030,460),(1070,448)]),
(17,[(1072,470),(1112,408),(1104,440),(1092,484),(1140,424),(1172,408),(1162,450),(1152,486),(1215,472),(1290,456),(1342,438)]),(17,[(1430,402),(1376,404),(1342,436),(1352,456),(1398,440),(1440,402),(1424,440),(1450,444),(1500,426)])]
def scr_at(e):
    f=(lambda u,v:(-6+v/110,17-u/110)) if e==0 else (lambda u,v:(100-v/110,33+u/110))
    m=np.zeros(img.shape[:2],np.uint8)
    for w,q in ST: cv2.polylines(m,[np.int32([((x+12)*S*16,(y+8)*S*16) for x,y in (f(*t) for t in curve(q))])],False,255,max(1,int(w/110*S)),cv2.LINE_AA,4)
    return m
for e in (0,1): t=(scr_at(e).astype(np.float32)/255)[...,None]; img=(img*(1-t)+np.float32(W)*t).astype(np.uint8)
# far side, near side
t=blk('@WACSPORTS',W); img=put(img,t,8.0,-2.25,20.2,-.5); t=blk('WACSPORTS.COM',W); img=put(img,t,73.2,-2.25,88.3,-.5)
t=blk('WESTERN ATHLETIC CONFERENCE',W); img=put(img,t,23,50.6,71,52.5)
img=afr_at(img,IK,32.5,4.55,w=9.6,ww=4.5,gap=.6)
done('wac-2026',img)
