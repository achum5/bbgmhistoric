import json,sys
BB='/home/user/bbgmhistoric/'
def T(ab,reg,nm,col,logo,**k): return dict(abbrev=ab,region=reg,name=nm,colors=col,imgURL=logo,**k)
L='/hist/college/logos/'
TEAMS=json.load(open('/tmp/o/teams.json'))
def job(id,away,home,shots,m,title='',site=None,bars=None,extra=None,still=None,name=None):
    d=json.load(open(f'{BB}opens/{id}.json')); b=dict(bars or {}); b.update(d)
    j=dict(name=name or id,bars=b,bug=None,extra=extra or {},shots=shots,m=m,info=dict(level='pro',teams=[TEAMS[away],TEAMS[home]],barTitle=title,site=site or dict(arena='',city='',state='')))
    if still:j['still']=still
    json.dump(j,open(f'/tmp/o/{name or id}.json','w')); return f'/tmp/o/{name or id}.json'
