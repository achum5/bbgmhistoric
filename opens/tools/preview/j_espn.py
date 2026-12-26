from job import *
base=json.load(open(BB+'college/networks/espn.json'))['leadIn']
S=[['title',t] for t in (100,450,700,900,1200,1600,1800,2000,2250,2700,3350)]+[['shut',t] for t in (60,250,450,700,1100,3000)]+[['open',t] for t in (150,300,430)]
print(job('college-espn','C:Duke','C:Florida',S,[1,4,8,9,14,16],bars=base,site=dict(arena="Exactech Arena",city="Gainesville",state="FL")))
