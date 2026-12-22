import collections,math,random,os
_cwd=os.getcwd();os.chdir('/home/claude/work8');exec(open('wp_lib.py').read());os.chdir(_cwd)
s2=lambda w:w[:2]
def _mi(C):
    n=sum(C.values());A=collections.Counter();B=collections.Counter()
    for (a,b),c in C.items():A[a]+=c;B[b]+=c
    return sum(c/n*math.log2(c*n/(A[a]*B[b])) for (a,b),c in C.items() if c>0)
def _coup(pairs,seed=2):
    r=random.Random(seed);E=collections.Counter(pairs);bs=[b for _,b in pairs];sh=0
    for _ in range(5):
        r.shuffle(bs);sh+=_mi(collections.Counter(zip([a for a,_ in pairs],bs)))/5
    return _mi(E)-sh
def js(a,b):
    k=set(a)|set(b);na=sum(a.values());nb=sum(b.values());s=0
    for x in k:
        p=a[x]/na;q=b[x]/nb;m=(p+q)/2
        s+=(p*math.log2(p/m) if p else 0)+(q*math.log2(q/m) if q else 0)
    return s/2
def suite(L,N=7000,bat=True):
    within=[(a[-1],s2(b)) for l in L for a,b in zip(l,l[1:])]
    across=[(L[i-1][-1][-1],s2(L[i][0])) for i in range(1,len(L)) if L[i-1] and L[i]]
    mid_s=collections.Counter(s2(w) for l in L for w in l[1:-1]); ls=collections.Counter(s2(l[0]) for l in L if len(l)>2)
    mid_e=collections.Counter(w[-1] for l in L for w in l[1:-1]); le=collections.Counter(l[-1][-1] for l in L if len(l)>2)
    q=collections.defaultdict(lambda:[0,0])
    for l in L:
        for a,b in zip(l,l[1:]):
            k='y' if a[-1]=='y' else 'nrls' if a[-1] in 'nrls' else 'o'; q[k][0]+=b.startswith('q');q[k][1]+=1
    W=[w for l in L for w in l][:N]; c=collections.Counter(W)
    d=dict(Wörter=len([w for l in L for w in l]),Kopp_in=_coup(within),Kopp_über=_coup(across),Zanf=js(ls,mid_s),Zend=js(le,mid_e),
           q_y=100*q['y'][0]/max(1,q['y'][1]),q_nrls=100*q['nrls'][0]/max(1,q['nrls'][1]),
           Hapax=sum(v==1 for v in c.values())/len(W),TTR=len(c)/len(W),Wl=sum(map(len,W))/len(W))
    if bat:
        try: k,e,w=run(L); d.update(Endung=e,Wort=w,nP=k)
        except Exception: d.update(Endung=float('nan'),Wort=float('nan'),nP=0)
    return d
def show(name,ds):
    keys=list(ds[0].keys()); m={k:sum(d[k] for d in ds)/len(ds) for k in keys}
    print(f"{name:14s} "+"  ".join(f"{k} {m[k]:.3f}" if isinstance(m[k],float) and abs(m[k])<10 else f"{k} {m[k]:.1f}" for k in keys),flush=True)
