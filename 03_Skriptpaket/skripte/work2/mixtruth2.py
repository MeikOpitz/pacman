import re,random,json,collections
_m=open("mixtruth.py").read()
_m=_m.replace("cb={w:[next(it) for _ in range(2)] for w in top}","""def vari(c):
    for _ in range(20):
        r=random.random()
        if r<0.4 and ('ch' in c or 'sh' in c): v=c.replace('ch','#').replace('sh','ch').replace('#','sh')
        elif r<0.8 and 'e' in c: v=c.replace('e','ee',1) if 'ee' not in c else c.replace('ee','e',1)
        else: v='q'+c if not c.startswith('q') else c[1:]
        if v!=c: return v
    return c+'y'
norm=lambda w: re.sub('e+','e',re.sub('^q','',w)).replace('sh','ch')
used=set(); cb={}
for w in top:
    while True:
        c=next(it)
        if norm(c) in used: continue
        used.add(norm(c)); cb[w]=[c,vari(c)]; break
ts=set(top)""")
_m=_m.replace('open("mixtruth.json","w")','open("mixtruth2.json","w")')
exec(_m)
