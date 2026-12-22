import json,re,math,random,collections
random.seed(9)
V=json.load(open('/home/claude/work/lines.json'))
lines=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in V]
freq=collections.Counter(w for l in lines for w in l)
def end(w,k): return '#' if w=='#' else w[-k:]
def events(P,shuffle=False):
    ev=[]
    for l in lines:
        L=l
        for i,w in enumerate(L):
            if w.startswith(P) and freq[w[len(P):]]>=10 and freq[w]>=5: b=w[len(P):];x=1
            elif freq[P+w]>=5 and freq[w]>=10: b=w;x=0
            else: continue
            if shuffle:
                p=random.choice(L[:i]+L[i+1:]) if len(L)>1 else '#'
            else: p=L[i-1] if i>0 else '#'
            ev.append((p,b,x))
    return ev
def cv(ev,fn,K=5):
    idx=list(range(len(ev)));random.shuffle(idx);L=0;L0=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);g=[0,0]
        for i in idx:
            if i in te: continue
            c[fn(ev[i])][ev[i][2]]+=1;g[ev[i][2]]+=1
        pg=(g[1]+1)/(sum(g)+2)
        for i in te:
            a=c[fn(ev[i])];p=(a[1]+5*pg)/(sum(a)+5);x=ev[i][2]
            L+=-math.log2(p if x else 1-p);L0+=-math.log2(pg if x else 1-pg)
    return 100*(L0-L)/L0
print(f"{'Vorsilbe':8s} {'n':>6s} {'Anteil':>6s} {'Endung erklärt':>14s} {'Kontrolle (Zufallswort aus Zeile)':>34s}")
for P in ['q','o','d','s','y','l','ch','sh','k','t','a','qo','ol','do','so']:
    ev=events(P)
    if len(ev)<500: continue
    r=cv(ev,lambda e:end(e[0],2)); s=cv(events(P,True),lambda e:end(e[0],2))
    share=sum(e[2] for e in ev)/len(ev)
    print(f"{P:8s} {len(ev):6d} {share:6.2f} {r:13.1f}% {s:33.1f}%")
