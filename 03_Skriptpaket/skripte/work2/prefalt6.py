exec(open('common_pa.py').read())
import statistics
for name in ['Voynich','Latin','Italian','German','French','Gälisch','Manx']:
    for minf in (30,100):
        lines=C[name];freq=collections.Counter(w for l in lines for w in l)
        d=[];ns=[]
        for P in list('abcdefghijklmnopqrstuvwxyz')+['ch','sh','qo']:
            ev=[e for e in events(P) if e[0]!='#' and freq[e[0]]>=minf]
            if len(ev)<400 or sum(e[2] for e in ev)<60: continue
            e2=cv(ev,lambda e:end(e[0],2)); ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2)); d.append(ww-e2);ns.append(len(set(e[0] for e in ev)))
        if d: d.sort();print(f"{name:9s} Vorwort ≥{minf:3d}x: Zugewinn Median {d[len(d)//2]:+5.1f}, positiv {sum(x>0.5 for x in d)}/{len(d)}, ~{int(statistics.median(ns))} versch. Vorwörter",flush=True)
