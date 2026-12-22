exec(open('prefalt4.py').read().split("for name in")[0])
def cvb(ev,fn,bo,K=5):
    idx=list(range(len(ev)));random.shuffle(idx);L=0;L0=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);cb=collections.defaultdict(lambda:[0,0]);g=[0,0]
        for i in idx:
            if i in te: continue
            e=ev[i];c[fn(e)][e[2]]+=1;cb[bo(e)][e[2]]+=1;g[e[2]]+=1
        pg=(g[1]+1)/(sum(g)+2)
        for i in te:
            e=ev[i];b=cb[bo(e)];pb=(b[1]+5*pg)/(sum(b)+5);a=c[fn(e)];p=(a[1]+3*pb)/(sum(a)+3);x=e[2]
            L+=-math.log2(p if x else 1-p);L0+=-math.log2(pg if x else 1-pg)
    return 100*(L0-L)/L0
for name in ['Voynich','Latin','Italian','German','French','Gälisch','Manx']:
    lines=C[name];freq=collections.Counter(w for l in lines for w in l)
    d=[]
    for P in list('abcdefghijklmnopqrstuvwxyz')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<400 or sum(e[2] for e in ev)<60: continue
        e2=cv(ev,lambda e:end(e[0],2)); ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2)); d.append(ww-e2)
    d.sort()
    print(f"{name:9s} Zugewinn ganzes Wort über Endung: Median {d[len(d)//2]:+5.1f} Prozentpunkte, positiv in {sum(x>0.5 for x in d)}/{len(d)}")
