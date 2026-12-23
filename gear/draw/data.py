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
slug=lambda b:b.lower().replace(' ','-')
cuts=json.load(open('/tmp/art/cuts.json'))
L={}
for b,m in N.items():
    for k,n in m.items():
        i=f'{slug(b)}/{k}'; L[i]={'brand':b,'name':n,'picture':f'{R}shoes/{i}.png','cut':cuts[i],'paint':True}
assert set(L)==set(cuts),set(L)^set(cuts)
short={i.split('/')[1]:i for i in L}
C={1947:'chuck-taylor 1',1970:'chuck-taylor 8,superstar 2',1973:'chuck-taylor 5,superstar 4,clyde 1',1976:'pro-leather 5,superstar 3,blazer 1,clyde 1,chuck-taylor 1',
1980:'pro-leather 5,blazer 2,superstar 2,top-ten 1',1983:'pro-leather 4,air-force-1 3,top-ten 2,blazer 1',1987:'weapon 4,air-force-1 3,top-ten 1,pro-leather 1',1990:'air-flight-89 4,weapon 1,air-force-1 1',
1993:'',1997:'air-more-uptempo 4,question 1,air-jordan-12 1',1998:'air-more-uptempo 2,air-foamposite-one 2,question 1,air-jordan-13 1',2001:'shox-bb4 4,air-foamposite-one 1,air-force-1 1,air-jordan-11 1',
2003:'shox-bb4 2,pro-model-2g 2,air-force-1 2',2005:'air-zoom-huarache-2k4 4,pro-model-2g 2,air-force-1 1',2009:'hyperdunk-2008 6,kobe-4 3,pro-model-2g 1',2010:'hyperdunk-2008 4,kobe-5 4,kobe-4 1',2011:'kobe-6 4,hyperdunk-2008 3,kobe-5 2',
2012:'kobe-6 4,hyperdunk-2008 3,lebron-9 2',2013:'hyperdunk-2012 5,kobe-8 4,lebron-9 1',2014:'hyperdunk-2012 4,kobe-8 3,kobe-9 3',2015:'hyperdunk-2012 3,kobe-9 3,kobe-10 3',2016:'kobe-10 3,hyperdunk-2012 3,kobe-11 2,kyrie-2 2',
2017:'kobe-11 4,kyrie-2 2,hyperdunk-2012 2,harden-1 1',2018:'kobe-11 3,crazylight 2,kyrie-2 1,lebron-15 1,harden-1 1',2020:'kobe-4 3,kobe-5 3,kobe-11 1,dame-6 1,crazylight 1',2021:'kobe-6 4,kobe-5 3,kobe-4 2,kyrie-7 2,air-jordan-35 1,dame-6 1',
2022:'kobe-6 5,kobe-5 2,kobe-4 2,kd-14 2,air-jordan-36 2,kyrie-7 1,dame-6 1',2023:'kobe-6 5,gt-cut-2 3,kobe-5 2,kobe-4 1,air-jordan-36 1,kd-14 1,all-pro-nitro 1',2024:'kobe-6 6,gt-cut-2 3,kobe-4 2,kobe-5 2,kobe-8 2,ae-1 1,all-pro-nitro 1',
2025:'kobe-6 63,gt-cut-3 29,kobe-5 26,book-1 21,kobe-4 19,kd-17 18,kobe-8 15,ae-1 9,harden-9 6,all-pro-nitro 6',2026:'kobe-6 71,kobe-5 27,sabrina-3 26,kobe-4 24,gt-cut-3 20,ja-3 19,book-1 15,air-jordan-40 14,kobe-8 12,ae-2 9,harden-10 6,hali-1 6',
2027:'kobe-6 60,kobe-5 24,kobe-4 20,gt-cut-4 18,sabrina-4 16,sabrina-3 10,ja-4 14,book-2 14,air-jordan-41 14,kobe-8 10,kd-19 8,ae-2 9,harden-10 6,hali-1 6'}
common={str(y):{short[a.split()[0]]:int(a.split()[1]) for a in v.split(',') if a} for y,v in C.items()}
P='''Michael Jordan|1985 air-jordan-1,1988 air-jordan-3,1989 air-jordan-4,1990 air-jordan-5,1996 air-jordan-11,1997 air-jordan-12,1998 air-jordan-13
Scottie Pippen|1996 air-more-uptempo
Penny Hardaway|1998 air-foamposite-one
Allen Iverson|1997 question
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
Kobe Bryant|2009 kobe-4,2010 kobe-5,2011 kobe-6,2013 kobe-8,2014 kobe-9,2015 kobe-10,2016 kobe-11
LeBron James|2012 lebron-9,2018 lebron-15,2023 lebron-20,2024 lebron-21,2026 lebron-23,2027 lebron-24
Kevin Durant|2022 kd-14,2025 kd-17,2027 kd-19
Kyrie Irving|2016 kyrie-2,2021 kyrie-7,2024 kai-3
Klay Thompson|2024 kai-3
Stephen Curry|2015 curry-1,2018 curry-4,2019 curry-6,2024 curry-11,2025 curry-12,2026 kobe-6,2027 way-of-wade
Dwyane Wade|2013 way-of-wade
Jimmy Butler|2024 jb
CJ McCollum|2024 jb
James Harden|2017 harden-1,2025 harden-9,2026 harden-10
Damian Lillard|2020 dame-6,2025 dame-10
Anthony Edwards|2024 ae-1,2026 ae-2
Donovan Mitchell|2018 crazylight,2020 dame-6,2025 harden-9,2026 harden-10
Trae Young|2020 dame-6,2025 harden-9,2026 harden-10
Jalen Williams|2025 ae-1,2026 ae-2
V.J. Edgecombe|2026 ae-2
Derrick Rose|2018 crazylight
Joel Embiid|2021 curry-6,2025 skx-float
OG Anunoby|2025 skx-float
Julius Randle|2025 skx-float
De'Aaron Fox|2024 curry-11,2025 curry-12
Kawhi Leonard|2019 two-wxy
Tyrese Maxey|2023 two-wxy
Jamal Murray|2021 two-wxy
Shai Gilgeous-Alexander|2025 shai-001
Nikola Jokic|2025 joker-2
Aaron Gordon|2024 ag-7
Austin Reaves|2024 ar3
LaMelo Ball|2022 mb-01,2027 mb-06
Scoot Henderson|2024 all-pro-nitro
Tyrese Haliburton|2025 hali-1
Josh Giddey|2026 hali-1
Ja Morant|2023 ja-3,2027 ja-4
Giannis Antetokounmpo|2024 freak-7,2027 freak-8
Luka Doncic|2023 luka-1,2026 luka-5
Jayson Tatum|2024 tatum-1,2027 tatum-5
Devin Booker|2018 kobe-11,2021 kobe-5,2024 book-1,2027 book-2
Zion Williamson|2022 air-jordan-36,2026 air-jordan-40,2027 air-jordan-41
Bam Adebayo|2022 air-jordan-36,2026 air-jordan-40,2027 air-jordan-41
Paolo Banchero|2023 air-jordan-36,2026 air-jordan-40,2027 air-jordan-41
Brandon Ingram|2026 air-jordan-40
Jalen Brunson|2021 kobe-6
DeMar DeRozan|2011 kobe-6,2013 kobe-8,2014 kobe-9,2015 kobe-10,2016 kobe-11,2021 kobe-5,2025 kobe-8
Ausar Thompson|2026 sabrina-3
Tristan da Silva|2026 kobe-5
Javonte Green|2026 kobe-4
Maxime Raynaud|2026 kobe-6
Deni Avdija|2026 kobe-6'''
bios=json.load(open('/home/user/zengmcloud/data/real-player-data.basketball.json')); seasons={}
for x in bios['ratings']: seasons.setdefault(x['slug'],set()).add(x['season'])
norm=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower())
by={}
for k,b in bios['bios'].items(): by.setdefault(norm(b['name']),[]).append(k)
players={}
alias={'pennyhardaway':'anferneehardaway'}
for l in P.split('\n'):
    n,v=l.split('|'); e={a.split()[0]:short[a.split()[1]] for a in v.split(',')}
    c=by.get(norm(n)) or by.get(alias.get(norm(n),'')) or []
    first=int(min(e)); c=[k for k in c if any(abs(s-first)<=3 for s in seasons.get(k,[]))]
    if len(c)!=1: print('??',n,c); continue
    players[c[0]]=e
print(len(L),len(players))
shoes={'list':L,'players':players,'common':common}
out={}
d['gear'].pop('marks',None); g={**d['gear'],'marks':{y:f'{R}gear/marks/{y}.png' for y in ('1998','2016','2018')}}
for k,v in d.items():
    if k=='shoes': continue
    if k=='gear': out['gear']=g; out['shoes']=shoes
    else: out[k]=v
print(len(dump(shoes)))
if len(sys.argv)>1: open(T,'w').write(dump(out)+raw[len(raw.rstrip('\n')):])
json.dump({k:v for k,v in {'shoes':shoes,'gear':g}.items()},open('/tmp/art/blocks.json','w'))
