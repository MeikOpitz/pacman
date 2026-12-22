exec(open('common_pa.py').read())
def events2(P):
    ev=[]
    for L in lines:
        for i,w in enumerate(L):
            if i<2: continue
            if w.startswith(P) and freq[w[len(P):]]>=10 and freq[w]>=5: x=1
            elif freq[P+w]>=5 and freq[w]>=10: x=0
            else: continue
            ev.append((L[i-1],L[i-2],x))
    return ev
def cvb2(ev,fn,bo,K=5):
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
for name in ['Voynich','Latin','Italian','German','French','Gälisch','Manx','Timm-Gen.','Naibbe']:
    lines=C[name];freq=collections.Counter(w for l in lines for w in l);globals()['lines']=lines;globals()['freq']=freq
    d=[];d2=[]
    for P in list('abcdefghijklmnopqrstuvwxyz')+['ch','sh','qo']:
        ev=events2(P)
        if len(ev)<400 or sum(e[2] for e in ev)<60: continue
        e1=lambda e:end(e[0],2)
        a=cvb2(ev,e1,lambda e:'')
        b=cvb2(ev,lambda e:e1(e)+'|'+end(e[1],2),e1)       # Endung -2 dazu
        c=cvb2(ev,lambda e:e1(e)+'|'+e[1],e1)               # ganzes Wort -2 dazu
        d.append(b-a);d2.append(c-a)
    if d:
        d.sort();d2.sort()
        print(f"{name:10s} Vorsilben {len(d):2d} | Endung(-2) zusätzlich: Median {d[len(d)//2]:+5.1f}, positiv {sum(x>0.5 for x in d)}/{len(d)} | Wort(-2) zusätzlich: Median {d2[len(d2)//2]:+5.1f}, positiv {sum(x>0.5 for x in d2)}/{len(d2)}",flush=True)
