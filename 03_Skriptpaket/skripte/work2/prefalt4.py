exec(open('prefalt2.py').read().split("src=open('prefalt.py')")[0])
src=open('prefalt.py').read();fn_src=src.split("def end")[1].split("print(f\"{'Vorsilbe'")[0]
exec("def end"+fn_src)
for name in ['Voynich','Latin','Italian','German','Gälisch','Manx']:
    lines=C[name];freq=collections.Counter(w for l in lines for w in l)
    d=[]
    for P in list('abcdefghijklmnopqrstuvwxyz')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<400 or sum(e[2] for e in ev)<60: continue
        e2=cv(ev,lambda e:end(e[0],2)); ww=cv(ev,lambda e:e[0]); d.append((ww,e2))
    d.sort(key=lambda x:x[1])
    m=len(d)//2
    print(f"{name:9s} Endung2 Median {sorted(x[1] for x in d)[m]:5.1f}%  ganzes Wort Median {sorted(x[0] for x in d)[m]:5.1f}%  Wort besser in {sum(a>b+1 for a,b in d)}/{len(d)}")
