import json,random,collections,math,re,sys
exec(open('metrics.py').read())
exec(open('rep2.py').read().split("C={'Voynich B'")[0].split("exec(open('metrics.py').read())")[1])
TR=json.load(open('realtrain.json'));TE=json.load(open('realtest.json'))
voc=collections.Counter(w for l in TR for w in l)
V=list(voc);Wf=[voc[w] for w in V]
# Nachbarn (Editierabstand 1) im Wortschatz
byk=collections.defaultdict(list)
for w in V:
    for i in range(len(w)): byk[w[:i]+'*'+w[i+1:]].append(w)
    for i in range(len(w)+1): byk[w[:i]+'+'+w[i:]].append(w)
def neigh(w):
    s=set()
    for i in range(len(w)): s.update(byk.get(w[:i]+'*'+w[i+1:],[]))
    for i in range(len(w)): s.update(byk.get(w[:i]+'+'+w[i+1:],[]))   # deletion -> w minus char i
    for i in range(len(w)+1): s.update(x for x in byk.get(w[:i]+'+'+w[i:],[]) if len(x)==len(w)+1)
    s.discard(w); return list(s)
NB={}
P=collections.Counter();S=collections.Counter();r0=random.Random(5)
for l in TR:
    for a,b in zip(l,l[1:]): P[(a[-1],s2(b))]+=1
    for _ in range(5):
        m=l[:];r0.shuffle(m)
        for a,b in zip(m,m[1:]): S[(a[-1],s2(b))]+=1
lift=lambda e,s:(P[(e,s)]+1)/(S[(e,s)]/5+1)
mid_s=collections.Counter(s2(w) for l in TR for w in l[1:-1]);ls=collections.Counter(s2(l[0]) for l in TR if len(l)>2)
mid_e=collections.Counter(w[-1] for l in TR for w in l[1:-1]);le=collections.Counter(l[-1][-1] for l in TR if len(l)>2)
nl,nm,ne,nme=sum(ls.values()),sum(mid_s.values()),sum(le.values()),sum(mid_e.values())
LI=lambda s:((ls[s]+0.5)/nl)/((mid_s[s]+0.5)/nm)
LE=lambda e:((le[e]+0.5)/ne)/((mid_e[e]+0.5)/nme)
def gen(pc,tau,pm,beta,M=6,seed=1):
    r=random.Random(seed);out=[]
    for l in TE:
        line=[];prev=None
        for j in range(len(l)):
            cands=[]
            for _ in range(M):
                src=[w for w in line[:-1]] if False else None
                if out and r.random()<pc:
                    back=min(len(out),1+int(r.expovariate(1/tau)))
                    w=r.choice(out[-back])
                    if r.random()<pm:
                        if w not in NB: NB[w]=neigh(w)
                        if NB[w]: w=r.choices(NB[w],[voc[x] for x in NB[w]])[0]
                else: w=r.choices(V,Wf)[0]
                cands.append(w)
            def wt(g):
                x=(lift(prev[-1],s2(g))**beta) if prev else LI(s2(g))**beta
                if j==len(l)-1: x*=LE(g[-1])**beta
                return x
            g=r.choices(cands,[wt(c) for c in cands])[0]
            line.append(g);prev=g
        out.append(line)
    return out
def vert(L,seed=1):
    r=random.Random(seed);hit=base=0
    for i in range(1,len(L)):
        prev=set(L[i-1]);far=set(L[r.randrange(0,len(L))])
        for w in L[i]: hit+=w in prev;base+=w in far
    return hit/max(base,1)
def full(L,bat=False):
    d=suite(L,bat=bat);d['gleich_x']=stats(L)['gleich_x'];d['vert']=vert(L);return d
REAL=full(TE,True)
KEYS={'Kopp_in':0.03,'Zanf':0.06,'Zend':0.04,'q_y':4,'q_nrls':2,'Hapax':0.02,'TTR':0.02,'Wl':0.1,'gleich_x':0.2,'vert':0.1}
def loss(d): return sum(((d[k]-REAL[k])/s)**2 for k,s in KEYS.items())
if __name__=='__main__':
    print('Original',{k:round(v,3) for k,v in REAL.items()})
    res=[]
    for pc in [0.2,0.4,0.6]:
        for tau in [1.5,5]:
            for pm in [0.3,0.7]:
                for beta in [1,1.5,2]:
                    ds=[full(gen(pc,tau,pm,beta,seed=s)) for s in range(2)]
                    m={k:sum(d[k] for d in ds)/2 for k in ds[0]}
                    res.append((loss(m),pc,tau,pm,beta,m))
    res.sort(key=lambda x:x[0])
    for x in res[:6]: print(round(x[0],1),x[1:5],{k:round(x[5][k],3) for k in KEYS})
    json.dump([x[:5] for x in res[:6]],open('maschine_best.json','w'))
