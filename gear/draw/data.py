import json,re,unicodedata,sys
R='https://raw.githubusercontent.com/achum5/bbgmhistoric/main/'
T='/home/user/bbgmhistoric/team-info.json'
raw=open(T).read(); d=json.loads(raw)
dump=lambda x: json.dumps(x,separators=(',',':'),ensure_ascii=False)
sh={k:v for k,v in d.items() if k not in('shoes',)}
import os
print('round trip', raw.rstrip('\n')==dump(d), repr(raw[-3:]))
N={'Nike':{'kobe-4':'Kobe 4','kobe-5':'Kobe 5','kobe-6':'Kobe 6','kobe-8':'Kobe 8','kobe-9':'Kobe 9','kobe-10':'Kobe 10','kobe-11':'Kobe 11','sabrina-3':'Sabrina 3','sabrina-4':'Sabrina 4','gt-cut-2':'G.T. Cut 2','gt-cut-3':'G.T. Cut 3','gt-cut-4':'G.T. Cut 4','gt-future':'G.T. Future','ja-3':'Ja 3','ja-4':'Ja 4','book-1':'Book 1','book-2':'Book 2','kd-14':'KD14','kd-17':'KD17','kd-19':'KD19','kyrie-2':'Kyrie 2','kyrie-7':'Kyrie 7','lebron-9':'LeBron 9','lebron-15':'LeBron 15','lebron-20':'LeBron 20','lebron-21':'LeBron 21','lebron-23':'LeBron 23','lebron-24':'LeBron 24','freak-7':'Giannis Freak 7','freak-8':'Giannis Freak 8','blazer':'Blazer','air-force-1':'Air Force 1 High','air-flight-89':'Air Flight 89','air-more-uptempo':'Air More Uptempo','air-foamposite-one':'Air Foamposite One','shox-bb4':'Shox BB4','air-zoom-huarache-2k4':'Air Zoom Huarache 2K4','hyperdunk-2008':'Hyperdunk 2008','hyperdunk-2012':'Hyperdunk 2012'},
'Jordan':{**{f'air-jordan-{n}':f'Air Jordan {n}' for n in (1,3,4,5,11,12,13,35,36,40,41)},'luka-1':'Luka 1','luka-5':'Luka 5','tatum-1':'Tatum 1','tatum-5':'Tatum 5'},
'adidas':{'superstar':'Superstar','top-ten':'Top Ten','pro-model-2g':'Pro Model 2G','crazylight':'Crazylight Boost','harden-1':'Harden Vol. 1','harden-9':'Harden Vol. 9','harden-10':'Harden Vol. 10','dame-6':'Dame 6','dame-10':'Dame 10','ae-1':'AE 1','ae-2':'AE 2'},
'Converse':{'chuck-taylor':'Chuck Taylor All Star','pro-leather':'Pro Leather','weapon':'Weapon','shai-001':'SHAI 001'},
'Puma':{'clyde':'Clyde','mb-01':'MB.01','mb-06':'MB.06','hali-1':'Hali 1','all-pro-nitro':'All-Pro NITRO'},
'Reebok':{'question':'Question'},'Under Armour':{'curry-1':'Curry 1','curry-4':'Curry 4','curry-6':'Curry 6','curry-11':'Curry 11','curry-12':'Curry 12'},
'Anta':{'kai-3':'KAI 3'},'361':{'joker-2':'Joker 2','ag-7':'AG 7'},'Rigorer':{'ar3':'AR3'},'Li-Ning':{'way-of-wade':'Way of Wade 12','jb':'JB2'},'New Balance':{'two-wxy':'TWO WXY'},'Skechers':{'skx-float':'SKX'}}

M={'Nike':'kobe-3-low=Kobe 3 Low;kobe-3=Kobe 3;kobe-ad=Kobe A.D.;kobe-ad-mid=Kobe A.D. Mid;lebron-nxxt-gen=LeBron NXXT Gen;lebron-22=LeBron 22;lebron-witness-10=LeBron Witness 10;lebron-witness-9=LeBron Witness 9;kd-18=KD 18;kd-16=KD 16;kd-15=KD 15;kd-13=KD 13;kd-12=KD 12;kd-9=KD 9;kd-6=KD 6;kd-4=KD 4;kd-3=KD 3;gt-cut=G.T. Cut;gt-cut-3-turbo=G.T. Cut 3 Turbo;gt-cut-academy=G.T. Cut Academy;gt-hustle-3=G.T. Hustle 3;gt-hustle-2=G.T. Hustle 2;gt-jump-2=G.T. Jump 2;caitlin-1=Caitlin 1;sabrina-2=Sabrina 2;sabrina-1=Sabrina 1;a-two=A’Two;a-one=A’One;kyrie-1=Kyrie 1;kyrie-3=Kyrie 3;kyrie-4=Kyrie 4;kyrie-5=Kyrie 5;kyrie-6=Kyrie 6;kyrie-low-4=Kyrie Low 4;kyrie-infinity=Kyrie Infinity;pg-1=PG 1;pg-2-5=PG 2.5;pg-6=PG 6;freak-1=Zoom Freak 1;freak-2=Zoom Freak 2;freak-4=Zoom Freak 4;freak-5=Zoom Freak 5;hyperdunk-2013=Hyperdunk 2013;hyperdunk-2016=Hyperdunk 2016;hyperdunk-2017=Hyperdunk 2017;hyperdunk-x=Hyperdunk X;st-charge=S.T. Charge;ja-1=Ja 1;ja-2=Ja 2;zoom-huarache-2k5=Zoom Huarache 2K5;air-force-max=Air Force Max;air-max-cb34=Air Max CB34;air-max-cb94=Air Max2 CB94;air-max2-strong=Air Max2 Strong;air-flight-huarache=Air Flight Huarache;air-max-uptempo=Air Max Uptempo;zoom-flight-95=Zoom Flight 95;air-penny=Air Penny;air-up=Air Up;air-thrill-flight=Air Thrill Flight;air-zoom-gp=Zoom GP;air-max-duncan-2=Air Max Duncan 2;zoom-lebron-3=Zoom LeBron 3;zoom-lebron-6=Zoom LeBron 6;lebron-7=LeBron 7;lebron-10=LeBron 10',
'Jordan':'triangle=Triangle;tatum-3=Tatum 3;tatum-4=Tatum 4;air-jordan-39=Air Jordan 39;air-jordan-37=Air Jordan 37;air-jordan-10=Air Jordan 10;luka-4=Luka 4;luka-2=Luka 2;zion-3=Zion 3;zion-4=Zion 4;heir=Heir;one-take=One Take;why-not=Why Not;cp3=CP3;melo=Melo;air-jordan-2=Air Jordan 2;air-jordan-6=Air Jordan 6;air-jordan-7=Air Jordan 7;air-jordan-8=Air Jordan 8;air-jordan-9=Air Jordan 9;air-jordan-14=Air Jordan 14',
'adidas':'crazy-energy=Crazy Energy+;don-8=D.O.N. Issue #8;don-6=D.O.N. Issue #6;ae-3=AE 3;believe-that=Believe That 1;harden-11=Harden Vol. 11;harden-3=Harden Vol. 3;harden-4=Harden Vol. 4;harden-5=Harden Vol. 5;harden-7=Harden Vol. 7;harden-8=Harden Vol. 8;adizero-select-3=Adizero Select 3.0;subzone-2=Subzone 2;fear-of-god=Fear of God Athletics II;dame-4=Dame 4;dame-7=Dame 7;dame-8=Dame 8;pro-bounce=Pro Bounce;crazy-explosive=Crazy Explosive;rose-1=adiZero Rose 1.5;tmac-1=T-Mac 1;tmac-2=T-Mac 2;tmac-3=T-Mac 3;garnett=Garnett;kb8=KB8;real-deal=The Real Deal;mutombo=Mutombo;ts-commander=TS Commander',
'Puma':'all-pro-nitro-2=All-Pro NITRO 2;mb-05=MB.05;mb-04=MB.04;mb-03=MB.03;scoot-zeros=Scoot Zeros;clyde-all-pro=Clyde All-Pro',
'Under Armour':'fox-3=Fox 3;curry-10=Curry 10;spawn-7=Spawn 7;hovr-havoc=HOVR Havoc;embiid-1=Embiid 1',
'New Balance':'p400=P400;p400-low=P400 Low;p350=P350;maxey-v1=Maxey V1;hesi-low-2=Hesi Low V2;kawhi-5=KAWHI V;kawhi-4=KAWHI IV;kawhi-1=KAWHI;fresh-foam-bb=Fresh Foam BB V3',
'Skechers':'nexus=SKX Nexus;full-court-press=SKX Full-Court Press;reign=SKX Reign;reign-2=SKX Reign 2.0',
'Anta':'kai-1=KAI 1;kai-2=KAI 2;kaibrid=Kaibrid;kt-11=KT 11;zap=Zap;airspace-6=Airspace 6;shock-wave-5=Shock Wave 5;kt-1=KT 1',
'Li-Ning':'way-of-wade-13=Way of Wade 13;all-city-14=Wade All City 14;yushuai-20=YuShuai 20;air-strike-13=Air Strike 13;cj-4=CJ 4;jb-4=JB4;jb-3=JB3',
'361':'shuffle-3=Shuffle 3','Peak':'aw5=AW5;aw4=AW4;big-triangle-6=Big Triangle 6',
'Reebok':'engine-a=Engine A;engine-a-26=Engine A 26;angel-reese-1=Angel Reese 1;answer-1=Answer 1;answer-4=Answer 4;zig=Zig;shaq-attaq=Shaq Attaq;shaqnosis=Shaqnosis;kamikaze-2=Kamikaze II;pump-omni=Pump Omni Zone II',
'Serious Player Only':'player-1-5=Player 1.5','Xero':'x1=X1','AND1':'mad-game-pro=Mad Game Pro;attack-4=Attack 4.0;tai-chi=Tai Chi','741':'rover=Rover;performance-2=Performance 2','Stria':'drumm-1=Drumm 1','Qiaodan':'fengci-3=Fengci Rise 3','Unitus':'judah-2=Judah 2','Volanti':'911=911 Rocket','Andiem':'pivot=Pivot','Egozaru':'ego-blaze=Ego Blaze',
'Fila':'grant-hill-1=Grant Hill 1;grant-hill-2=Grant Hill 2','Converse':'all-star-bb=All Star BB;aero-jam=Aero Jam;run-n-slam=Run \'N Slam','Ewing':'33-hi=33 Hi'}
for b,v in M.items():
    N.setdefault(b,{}).update(dict(x.split('=') for x in v.split(';')))
slug=lambda b:b.lower().replace(' ','-')
# NAME BRANDS ONLY (Alex, 2026-12-23): brands hardly anybody has heard of are drawn (their pictures stay, for leagues that
# already have them on somebody) but not listed, and whoever wears one is given what he wore before it.
SMALL={'361','peak','serious-player-only','xero','741','stria','qiaodan','unitus','volanti','andiem','egozaru','rigorer'}
# And these only on those they really pay: so few of everybody else that it is nobody.
OWN_ONLY={'anta','li-ning'}
cuts=json.load(open('/tmp/art/cuts.json'))
L={}
for b,m in N.items():
    for k,n in m.items():
        i=f'{slug(b)}/{k}'; L[i]={'brand':b,'name':n,'picture':f'{R}shoes/{i}.png','cut':cuts[i],'paint':True}
assert set(L)==set(cuts),set(L)^set(cuts)
L={i:v for i,v in L.items() if i.split('/')[0] not in SMALL}
listed=lambda i:i.split('/')[0] not in SMALL
short={i.split('/')[1]:i for i in cuts}
C={1947:'chuck-taylor 1',1970:'chuck-taylor 8,superstar 2',1973:'chuck-taylor 5,superstar 4,clyde 1',1976:'pro-leather 5,superstar 3,blazer 1,clyde 1,chuck-taylor 1',
1980:'pro-leather 5,blazer 2,superstar 2,top-ten 1',1983:'pro-leather 4,air-force-1 3,top-ten 2,blazer 1',1987:'weapon 4,air-force-1 3,top-ten 1,pro-leather 1',1990:'air-flight-89 4,air-force-1 1,weapon 1,run-n-slam 1,pump-omni 1',
1992:'air-flight-89 3,air-flight-huarache 4,pump-omni 3,run-n-slam 3,air-jordan-7 1,33-hi 1',1993:'air-flight-huarache 5,air-force-max 2,pump-omni 3,run-n-slam 3,aero-jam 1,mutombo 1,air-jordan-8 1,33-hi 1',
1994:'air-force-max 4,air-flight-huarache 3,air-up 3,pump-omni 3,run-n-slam 2,aero-jam 1,mutombo 1,air-jordan-9 1,33-hi 1',1995:'air-up 5,air-max2-strong 3,air-max-cb94 2,air-force-max 2,pump-omni 2,grant-hill-1 2,run-n-slam 1,aero-jam 1,mutombo 1,air-jordan-10 1',
1996:'air-max-uptempo 5,zoom-flight-95 4,air-thrill-flight 3,air-up 2,air-max2-strong 2,kamikaze-2 2,grant-hill-2 2,aero-jam 1,mutombo 1,air-jordan-11 1',1997:'air-more-uptempo 5,air-max-uptempo 3,air-penny 1,question 2,kamikaze-2 1,grant-hill-2 1,aero-jam 1,real-deal 1,air-jordan-12 1',
1998:'air-more-uptempo 3,air-foamposite-one 3,air-penny 1,air-jordan-13 2,question 1,answer-1 1,kb8 2,real-deal 1,grant-hill-2 1',1999:'air-foamposite-one 3,air-more-uptempo 1,air-zoom-gp 3,air-jordan-14 3,answer-1 2,kb8 1,tai-chi 1',
2001:'shox-bb4 5,air-zoom-gp 2,air-foamposite-one 1,air-force-1 2,air-jordan-14 1,air-jordan-11 1,answer-4 2,tmac-1 1,tai-chi 2',2003:'shox-bb4 3,air-force-1 3,air-max-duncan-2 1,air-jordan-11 1,answer-4 1,tmac-2 2,pro-model-2g 2,tai-chi 1',
2005:'air-zoom-huarache-2k4 5,air-force-1 1,melo 1,pro-model-2g 2,tmac-3 1,garnett 2,answer-4 1',2006:'zoom-huarache-2k5 5,air-zoom-huarache-2k4 1,zoom-lebron-3 1,melo 1,pro-model-2g 2,garnett 2',
2008:'zoom-huarache-2k5 4,kobe-3 2,melo 2,ts-commander 3,garnett 1',2009:'hyperdunk-2008 6,kobe-4 3,zoom-lebron-6 1,melo 1,cp3 1,ts-commander 3',2010:'hyperdunk-2008 4,kobe-5 4,kobe-4 1,lebron-7 1,melo 1,cp3 1,ts-commander 3',2011:'hyperdunk-2008 3,kobe-6 4,kobe-5 2,kd-3 1,melo 1,cp3 1,rose-1 2,ts-commander 1,zig 2',
2012:'hyperdunk-2008 2,kobe-6 3,kobe-5 1,kd-4 2,lebron-9 2,melo 1,cp3 1,rose-1 2,zig 1',2013:'hyperdunk-2012 5,kobe-8 4,kd-4 1,lebron-10 1,melo 1,cp3 1,rose-1 2',2014:'hyperdunk-2013 8,hyperdunk-2012 2,kobe-8 4,kobe-9 2,kd-6 2,lebron-10 1,cp3 2,rose-1 1,crazylight 2',2015:'hyperdunk-2013 6,kobe-9 3,kobe-10 2,kd-6 2,kyrie-1 1,cp3 2,crazylight 3,curry-1 1',
2016:'hyperdunk-2013 4,kobe-10 2,kobe-11 3,kd-6 1,kyrie-1 1,kyrie-2 2,cp3 2,crazylight 3,curry-1 1',
2017:'hyperdunk-2016 43,kobe-11 25,kobe-ad 17,kd-9 17,kyrie-2 8,kyrie-3 15,pg-1 3,cp3 22,crazylight 17,crazy-explosive 14,harden-1 4,curry-1 6,way-of-wade 3',2018:'hyperdunk-2017 47,kobe-ad-mid 47,kobe-ad 14,pg-1 29,kyrie-3 28,kyrie-4 6,kd-9 8,lebron-15 7,cp3 14,why-not 8,crazy-explosive 22,dame-4 12,harden-1 5,crazylight 5,curry-4 5,kt-1 2,way-of-wade 3',
2019:'hyperdunk-x 40,hyperdunk-2017 8,kobe-ad 39,kobe-ad-mid 27,pg-2-5 26,kyrie-4 20,kyrie-5 10,kd-9 5,lebron-15 5,cp3 10,why-not 10,pro-bounce 16,crazy-explosive 6,harden-3 6,dame-4 4,hovr-havoc 9,kawhi-1 2,kt-1 2,way-of-wade 4',
2020:'kobe-4 28,kobe-5 8,kobe-ad 22,kd-12 20,freak-1 16,kyrie-5 14,kyrie-6 12,kyrie-4 8,pg-2-5 18,hyperdunk-x 14,lebron-15 3,cp3 8,why-not 9,pro-bounce 12,harden-4 7,dame-6 6,all-star-bb 5,kawhi-1 5,hovr-havoc 5,curry-6 3,kt-1 2,way-of-wade 4',
2021:'kobe-5 35,kobe-4 20,kobe-6 14,kobe-ad 8,kd-13 20,freak-2 14,freak-1 6,kyrie-7 14,kyrie-6 10,kyrie-low-4 4,pg-2-5 10,air-jordan-35 14,why-not 8,harden-5 8,dame-7 8,dame-6 5,pro-bounce 4,clyde-all-pro 10,two-wxy 5,kawhi-1 3,all-star-bb 3,curry-6 2,embiid-1 2,kt-1 2,way-of-wade 4',
2022:'kobe-6 40,kobe-5 40,kobe-4 12,pg-6 20,kd-14 18,gt-cut 14,kyrie-7 16,freak-2 8,lebron-10 0.1,air-jordan-36 15,why-not 5,one-take 4,dame-7 9,harden-5 6,pro-bounce 3,clyde-all-pro 8,mb-01 2,two-wxy 7,all-star-bb 2,embiid-1 2,hovr-havoc 2,way-of-wade 5,kt-1 1',
2023:'kobe-6 50,kobe-5 22,kobe-4 8,pg-6 24,gt-cut 22,gt-cut-2 10,gt-hustle-2 5,gt-jump-2 3,kd-15 14,kyrie-7 10,kyrie-infinity 5,ja-1 5,freak-4 5,lebron-20 7,air-jordan-37 12,air-jordan-36 5,one-take 3,luka-1 4,tatum-1 3,dame-8 10,harden-7 9,all-pro-nitro 8,clyde-all-pro 2,mb-01 1,two-wxy 7,fresh-foam-bb 3,curry-10 4,way-of-wade 5,kt-1 1',
2024:'kobe-6 60,kobe-5 20,kobe-4 14,kobe-8 12,gt-cut-2 14,gt-cut 8,sabrina-1 14,kd-16 10,ja-1 8,book-1 4,lebron-21 6,lebron-20 5,gt-hustle-2 5,gt-jump-2 2,freak-5 4,pg-6 5,air-jordan-37 7,luka-2 6,tatum-1 3,one-take 3,zion-3 2,ae-1 8,harden-8 8,harden-7 3,dame-8 5,all-pro-nitro 7,mb-03 4,two-wxy 6,fresh-foam-bb 3,curry-11 4,way-of-wade 5,jb 1,kai-1 2,kt-1 1,ar3 2,ag-7 1',
2025:'kobe-6 63,kobe-5 26,kobe-4 19,kobe-8 15,kobe-9 5,gt-cut-3 29,sabrina-2 17,book-1 21,kd-17 18,ja-2 8,lebron-22 6,lebron-nxxt-gen 5,gt-hustle-2 4,air-jordan-39 9,tatum-3 5,luka-2 4,one-take 2,zion-3 2,ae-1 9,harden-9 6,harden-8 4,don-6 5,dame-10 4,all-pro-nitro 6,mb-04 3,scoot-zeros 2,two-wxy 5,fresh-foam-bb 3,hesi-low-2 2,curry-12 4,kai-2 5,way-of-wade 5,jb 3,skx-float 3,nexus 2,ar3 1,engine-a 1,joker-2 1',
2026:'kobe-6 71,kobe-5 27,kobe-4 24,kobe-8 12,sabrina-3 26,sabrina-2 5,gt-cut-3 20,gt-cut-3-turbo 6,ja-3 19,book-1 15,kd-18 10,lebron-nxxt-gen 6,lebron-23 3,air-jordan-40 14,tatum-4 5,luka-4 3,heir 3,ae-2 9,harden-10 6,crazy-energy 6,don-6 4,dame-10 3,hali-1 6,all-pro-nitro-2 6,mb-05 2,p400-low 4,hesi-low-2 3,two-wxy 3,curry-12 3,kai-3 8,way-of-wade 5,jb-3 3,nexus 4,engine-a 3,shai-001 2,joker-2 1'}
C[2022]=C[2022].replace(',lebron-10 0.1','')
common={str(y):{short[a.split()[0]]:int(a.split()[1]) for a in v.split(',') if a and listed(short[a.split()[0]])} for y,v in C.items()}
P='''Michael Jordan|1985 air-jordan-1,1987 air-jordan-2,1988 air-jordan-3,1989 air-jordan-4,1990 air-jordan-5,1991 air-jordan-6,1992 air-jordan-7,1993 air-jordan-8,1995 air-jordan-10,1996 air-jordan-11,1997 air-jordan-12,1998 air-jordan-13
Scottie Pippen|1992 air-flight-huarache,1996 air-more-uptempo
Penny Hardaway|1996 air-penny,1998 air-foamposite-one
Tim Duncan|1998 air-foamposite-one,2002 air-max-duncan-2,2004 garnett,2008 ts-commander
Allen Iverson|1997 question,1998 answer-1,2001 answer-4
Shaquille O'Neal|1993 shaq-attaq,1996 shaqnosis
Shawn Kemp|1996 kamikaze-2
Grant Hill|1995 grant-hill-1,1996 grant-hill-2
Gary Payton|1996 air-thrill-flight,2000 air-zoom-gp
Reggie Miller|1996 air-thrill-flight
Jason Kidd|1996 zoom-flight-95
Juwan Howard|1996 zoom-flight-95
Sean Elliott|1996 zoom-flight-95
Terrell Brandon|1996 zoom-flight-95
David Robinson|1994 air-force-max,1996 air-max2-strong
Charles Barkley|1993 air-force-max,1994 air-max-cb94,1996 air-max-cb34
Mitch Richmond|1996 air-max-uptempo
Vin Baker|1996 air-max-uptempo
John Stockton|1995 air-up
Patrick Ewing|1990 33-hi
Dikembe Mutombo|1993 mutombo
Larry Johnson|1993 aero-jam
Antoine Walker|1997 real-deal
Kevin Garnett|2004 garnett,2008 ts-commander
Tracy McGrady|2001 tmac-1,2003 tmac-2,2004 tmac-3
Vince Carter|2001 shox-bb4
Carmelo Anthony|2005 melo
Chris Paul|2009 cp3
Dwight Howard|2008 ts-commander
Derrick Rose|2011 rose-1,2018 crazy-explosive
Russell Westbrook|2018 why-not
Larry Bird|1980 pro-leather,1987 weapon
Magic Johnson|1980 pro-leather,1987 weapon
Kevin McHale|1987 weapon
Isiah Thomas|1987 weapon
Mark Aguirre|1987 weapon
Bernard King|1987 weapon
Julius Erving|1976 pro-leather
Moses Malone|1983 air-force-1
Walt Frazier|1973 clyde
Kareem Abdul-Jabbar|1971 superstar
George Gervin|1976 blazer
Wilt Chamberlain|1960 chuck-taylor
Bill Russell|1957 chuck-taylor
Kobe Bryant|1998 kb8,2006 zoom-huarache-2k5,2008 kobe-3,2009 kobe-4,2010 kobe-5,2011 kobe-6,2013 kobe-8,2014 kobe-9,2015 kobe-10,2016 kobe-11
LeBron James|2006 zoom-lebron-3,2009 zoom-lebron-6,2010 lebron-7,2012 lebron-9,2013 lebron-10,2018 lebron-15,2023 lebron-20,2024 lebron-21,2025 lebron-22,2026 lebron-23
Kevin Durant|2011 kd-3,2012 kd-4,2014 kd-6,2017 kd-9,2020 kd-12,2021 kd-13,2022 kd-14,2023 kd-15,2024 kd-16,2025 kd-17,2026 kd-18
Kyrie Irving|2015 kyrie-1,2016 kyrie-2,2017 kyrie-3,2018 kyrie-4,2019 kyrie-5,2020 kyrie-6,2021 kyrie-7,2022 kyrie-infinity,2024 kai-1,2025 kai-2,2026 kai-3
Paul George|2017 pg-1,2019 pg-2-5,2022 pg-6
Klay Thompson|2015 kt-1
Stephen Curry|2015 curry-1,2018 curry-4,2019 curry-6,2023 curry-10,2024 curry-11,2025 curry-12,2026 kobe-6
Dwyane Wade|2013 way-of-wade
Jimmy Butler|2023 jb,2026 jb-3
CJ McCollum|2024 jb
Fred VanVleet|2023 attack-4
James Harden|2017 harden-1,2019 harden-3,2020 harden-4,2021 harden-5,2023 harden-7,2024 harden-8,2025 harden-9,2026 harden-10
Damian Lillard|2018 dame-4,2020 dame-6,2021 dame-7,2023 dame-8,2025 dame-10
Anthony Edwards|2024 ae-1,2026 ae-2
Donovan Mitchell|2025 don-6
Jalen Williams|2025 ae-1,2026 ae-2
V.J. Edgecombe|2026 ae-2
Joel Embiid|2021 embiid-1,2024 skx-float
OG Anunoby|2025 skx-float
Julius Randle|2025 skx-float
De'Aaron Fox|2024 curry-11,2025 curry-12
Kawhi Leonard|2019 two-wxy,2020 kawhi-1,2025 kawhi-4
Tyrese Maxey|2023 two-wxy
Jamal Murray|2021 two-wxy
Shai Gilgeous-Alexander|2021 all-star-bb,2026 shai-001
Nikola Jokic|2025 joker-2
Aaron Gordon|2024 ag-7
Austin Reaves|2024 ar3
LaMelo Ball|2022 mb-01,2024 mb-03,2025 mb-04,2026 mb-05
Scoot Henderson|2024 scoot-zeros
Tyrese Haliburton|2025 hali-1
Josh Giddey|2026 hali-1
Ja Morant|2023 ja-1,2025 ja-2,2026 ja-3
Giannis Antetokounmpo|2020 freak-1,2021 freak-2,2023 freak-4,2024 freak-5,2026 freak-7
Luka Doncic|2023 luka-1,2024 luka-2,2026 luka-4
Jayson Tatum|2023 tatum-1,2025 tatum-3,2026 tatum-4
Devin Booker|2018 kobe-ad,2021 kobe-5,2024 book-1
Zion Williamson|2022 air-jordan-36,2024 zion-3,2026 zion-4
Bam Adebayo|2022 air-jordan-36,2026 air-jordan-40
Paolo Banchero|2023 air-jordan-37,2025 air-jordan-39,2026 air-jordan-40
Brandon Ingram|2026 air-jordan-40
Jalen Brunson|2021 kobe-6
DeMar DeRozan|2011 kobe-6,2013 kobe-8,2014 kobe-9,2015 kobe-10,2016 kobe-11,2018 kobe-ad,2020 kobe-4,2021 kobe-5,2025 kobe-8
Ausar Thompson|2026 sabrina-3
Tristan da Silva|2026 kobe-5
Javonte Green|2026 kobe-4
Maxime Raynaud|2026 kobe-6
Deni Avdija|2026 kobe-6'''
# Whose shoe deal is known, but not (or not always) which of the maker's he wore.
D='''Dominique Wilkins|1989 reebok
Dee Brown|1991 reebok
Shawn Kemp|1994 reebok
Yao Ming|2004 reebok
Steve Francis|2000 reebok
John Wall|2011 reebok,2014 adidas
Chauncey Billups|2004 adidas
Gilbert Arenas|2005 adidas
Dwight Howard|2005 adidas
James Harden|2016 adidas
Donovan Mitchell|2018 adidas
Trae Young|2019 adidas
Jalen Green|2022 adidas
Ray Allen|1998 jordan
Chris Paul|2006 jordan
Blake Griffin|2012 jordan
Kemba Walker|2012 jordan
Russell Westbrook|2013 jordan
Jimmy Butler|2015 jordan,2021 li-ning
Zion Williamson|2020 jordan
Jayson Tatum|2020 jordan
Luka Doncic|2020 jordan
Stephen Curry|2014 under-armour
Dennis Rodman|1998 converse
Klay Thompson|2015 anta
Gordon Hayward|2019 anta
Kevon Looney|2018 anta
CJ McCollum|2018 li-ning
Zach LaVine|2022 new-balance
Dejounte Murray|2020 new-balance
Deandre Ayton|2019 puma
Marvin Bagley III|2019 puma
Kyle Kuzma|2020 puma
Marcus Smart|2021 puma
RJ Barrett|2020 puma
Andrew Wiggins|2015 adidas
Nikola Jokic|2016 nike
Aaron Gordon|2015 nike
Jaylen Brown|2017 nike
Malik Monk|2018 nike'''
bios=json.load(open('/home/user/zengmcloud/data/real-player-data.basketball.json')); seasons={}
for x in bios['ratings']: seasons.setdefault(x['slug'],set()).add(x['season'])
norm=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower())
by={}
for k,b in bios['bios'].items(): by.setdefault(norm(b['name']),[]).append(k)
players={}
alias={'pennyhardaway':'anferneehardaway'}
for l in P.split('\n'):
    n,v=l.split('|'); e={a.split()[0]:short[a.split()[1]] for a in v.split(',') if listed(short[a.split()[1]])}
    if not e: continue
    c=by.get(norm(n)) or by.get(alias.get(norm(n),'')) or []
    first=int(min(e)); c=[k for k in c if any(abs(s-first)<=3 for s in seasons.get(k,[]))]
    if len(c)!=1: print('??',n,c); continue
    players[c[0]]=e

# TODAY'S LEAGUE, as ballershoesdb.com lists what each of them wears (2026-27).
fold={'Nike Kobe 6 Protro':'kobe-6','Nike Kobe 5 Protro':'kobe-5','Nike Zoom Kobe 4 Protro':'kobe-4','Nike Kobe 3 Low Protro':'kobe-3-low','Nike Kobe 3 Protro':'kobe-3','Nike Kobe 8 Protro':'kobe-8','Nike Kobe 11 Elite Low':'kobe-11','Nike Kobe 9 Elite Low Protro':'kobe-9','Nike Kobe 10 Protro':'kobe-10','Nike GT Cut 3':'gt-cut-3','Nike GT Cut 3 Turbo':'gt-cut-3-turbo','Nike GT Cut Academy':'gt-cut-academy','Nike Air Zoom GT Cut':'gt-cut','Nike Air Zoom GT Cut 2':'gt-cut-2','Nike GT Hustle 3':'gt-hustle-3','Nike GT Hustle 2':'gt-hustle-2','Nike G.T. Jump 2':'gt-jump-2','Nike Giannis Freak 8':'freak-8','Nike Hyperdunk 2017 Low':'hyperdunk-2017',
'Adidas D.O.N. Issue #8':'don-8','Adidas Anthony Edwards 3':'ae-3','Adidas Fear of God Athletics II':'fear-of-god','Adidas Dame X':'dame-10','Adidas Believe That 1':'believe-that','Skechers SKX JE 1':'skx-float','Skechers SKX Reign Low':'reign-2','Puma All-Pro Nitro 2 Elite':'all-pro-nitro-2','Puma Scoot Zeros III':'scoot-zeros','Under Armour D Fox 3':'fox-3','Under Armour Curry Flow 10':'curry-10','Way of Wade 12':'way-of-wade','Way of Wade 13':'way-of-wade-13','Wade All City 14':'all-city-14','Wade All City 13':'all-city-14','Xero Shoes X2':'x1','Anta Zap 3':'zap','Anta Instant Zap 1':'zap','361 Shuffle 3 High':'shuffle-3','361 AG7':'ag-7','741 Performance Rover':'rover','741 Performance 2':'performance-2','Stria Sport Drumm 1':'drumm-1','Qiaodan Fengci Rise 3.0':'fengci-3','Volanti 911 Rocket':'911','Egozaru Ego Blaze Low':'ego-blaze','Andiem Pivot 1.0':'pivot','Peak Big Triangle 6.0':'big-triangle-6','Serious Player Only Game 1.5':'player-1-5','Serious Player Only Easy1.5':'player-1-5','Li-Ning JB Buckets 2':'jb-3','Air Jordan 10 Retro':'air-jordan-10','Air Jordan 11 Retro':'air-jordan-11'}
import html
flat=lambda s:re.sub('[^a-z0-9]','',html.unescape(s).lower())
names={flat(v['brand']+v['name']):i for i,v in L.items()}
for i,v in L.items(): names.setdefault(flat(v['name']),i)
ALL=json.load(open('/tmp/bs/all.json')); wears={}; brand={}
B={slug(b) for b in N}
KNOWN={'Nike','Adidas','Jordan','Puma','New Balance','Under Armour','Converse','Reebok','Skechers','Anta','Li-Ning','AND1'}
for p in ALL['players']:
    x=next((y for y in (ALL['shoes'][str(q)] for q in p['s'] if str(q) in ALL['shoes']) if y['b'] in KNOWN),None)
    if not x: print('small brands only:',p['n']); continue
    n=html.unescape(x['n']); i=short[fold[n]] if n in fold else names.get(flat(n))
    if i: wears[p['n']]=i
    b=slug(x['b'].replace('°','')); brand[p['n']]=(i.split('/')[0] if i else b if b in B else 'nike'); 
    if not i: print('no drawing:',n,'->',brand[p['n']])
from collections import Counter
cnt=Counter(wears.values()); order={i:k for k,i in enumerate(L)}
common['2027']={i:cnt[i] for i in sorted(cnt,key=lambda i:order[i])}
common={y:{i:(round(n*.001,3) if i.split('/')[0] in OWN_ONLY else n) for i,n in v.items()} for y,v in common.items()}
deals={}; miss=[]
def who(n,near):
    c=by.get(norm(n)) or by.get(alias.get(norm(n),'')) or []
    return [k for k in c if any(abs(s-near)<=4 for s in seasons.get(k,[]))]
alias.update({'ronaldhollandii':'ronholland','alexandresarr':'alexsarr','herbjones':'herbertjones','nazreonreid':'nazreid','sviatoslavmykhailiuk':'svimykhailiuk','mohamedbamba':'mobamba','nicolasclaxton':'nicclaxton','cameronthomas':'camthomas'})
for n,i in {**brand}.items():
    n0=html.unescape(n); c=who(n0,2026) or who(re.sub(r' (Jr\.|Sr\.|II|III|IV)$','',n0),2026)
    if len(c)!=1:
        j=re.sub(r' (Jr\.|Sr\.|II|III|IV)$','',n0); c=[k for x in (' Jr.',' II',' III') for k in who(j+x,2026)]
    if len(c)!=1: miss.append(n0); continue
    if n in wears: players.setdefault(c[0],{})['2027']=wears[n]
    else: deals.setdefault(c[0],{})['2027']=i
    # (Nobody listed what he wore before: the same maker's, these last years.)
    if not any(int(y)<2027 for y in players.get(c[0],{})): deals.setdefault(c[0],{})['2024']=i
print('not found',len(miss),miss)
for l in D.split('\n'):
    n,v=l.split('|'); e={a.split()[0]:a.split()[1] for a in v.split(',')}; c=who(n,int(min(e)))
    if len(c)!=1: print('??deal',n,c); continue
    deals[c[0]]={**deals.get(c[0],{}),**e}
players={k:dict(sorted(v.items())) for k,v in players.items()}
deals={k:dict(sorted(v.items())) for k,v in deals.items()}
print(len(L),len(players))
shoes={'list':L,'players':players,'deals':deals,'common':common}
out={}
d['gear'].pop('marks',None); d['gear'].pop('brands',None)
BN={'nba':'NBA','nike':'Nike','jordan':'Jordan','adidas':'adidas','under-armour':'Under Armour','puma':'Puma','reebok':'Reebok','new-balance':'New Balance','converse':'Converse','fila':'Fila','and1':'AND1','anta':'Anta','li-ning':'Li-Ning','skechers':'Skechers','stance':'Stance','mcdavid':'McDavid'}
g={**d['gear'],'marks':{y:f'{R}gear/marks/{y}.png' for y in ('1998','2016','2018')},'brands':{b:{'name':n,'mark':f'{R}gear/marks/brands/{b}.png'} for b,n in BN.items()}}
for k,v in d.items():
    if k=='shoes': continue
    if k=='gear': out['gear']=g; out['shoes']=shoes
    else: out[k]=v
print(len(dump(shoes)))
if len(sys.argv)>1: open(T,'w').write(dump(out)+raw[len(raw.rstrip('\n')):])
json.dump({k:v for k,v in {'shoes':shoes,'gear':g}.items()},open('/tmp/art/blocks.json','w'))
