import re,glob,json,collections,math,random
random.seed(3)
exec(open('celt.py').read().split('res=')[0].replace("random.seed(7)",""))
def mi(p):
    n=len(p);a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);c=collections.Counter(p)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def variants(vocab,minc=5):
    out={}
    for v in vocab:
        if vocab[v]<minc or len(v)<3: continue
        for u,pat in [(v[1:],"+"+v[0]+"_"),(v[0]+v[2:],"_"+v[1]+"@2")]:
            if u in vocab and vocab[u]>=minc and len(u)>=2: out[v]=(u,pat)
    return out
def best(L):
    vocab=collections.Counter(w for l in L for w in l); var=variants(vocab)
    pats=collections.defaultdict(list)
    for l in L:
        for a,b in zip(l,l[1:]):
            if b in var: u,p=var[b]; pats[p].append((a[-1],1))
            else:
                for v,(u,p) in []: pass
    # Grundform-Vorkommen zuordnen
    base={}
    for v,(u,p) in var.items(): base.setdefault(u,[]).append(p)
    for l in L:
        for a,b in zip(l,l[1:]):
            if b in base:
                for p in base[b]: pats[p].append((a[-1],0))
    res=[]
    for p,pairs in pats.items():
        if len(pairs)<400: continue
        m=mi(pairs); ys=[y for _,y in pairs]; s=[]
        for _ in range(10): random.shuffle(ys); s.append(mi([(x,y) for (x,_),y in zip(pairs,ys)]))
        q=sum(y for _,y in pairs)/len(pairs); H=-(q*math.log2(q)+(1-q)*math.log2(1-q))
        res.append(((m-sum(s)/len(s))/H,p,len(pairs),q))
    return max(res) if res else None
out=[]
for n,L in sets.items():
    b=best(L)
    if b: out.append((b[0],n,b[1],b[2],b[3]))
out.sort(reverse=True)
for i,(v,n,p,k,q) in enumerate(out,1):
    print(f"{i:2d}. {n:22s} stärkster Formwechsel {p:7s} erklärt {v:5.1%} der Formwahl  (n={k}, Anteil Variante {q:.0%})")
print("--- gezielt")
def pat(L,P):
    vocab=collections.Counter(w for l in L for w in l); var={v:u for v,(u,p) in variants(vocab).items() if p==P}
    base=set(var.values()); pairs=[]
    for l in L:
        for a,b in zip(l,l[1:]):
            if b in var: pairs.append((a[-1],1))
            elif b in base: pairs.append((a[-1],0))
    m=mi(pairs); ys=[y for _,y in pairs]; s=[]
    for _ in range(10): random.shuffle(ys); s.append(mi([(x,y) for (x,_),y in zip(pairs,ys)]))
    q=sum(y for _,y in pairs)/len(pairs); H=-(q*math.log2(q)+(1-q)*math.log2(1-q))
    return (m-sum(s)/len(s))/H,len(pairs),q,len(var)
for n,P in [("== VOYNICH B","+q_"),("== VOYNICH A","+q_"),("Gaelic-PART","_h@2"),("Manx-PART","_h@2"),("French","+l_"),("Q'eqchi'","+q_")]:
    v,k,q,np_=pat(sets[n],P); print(f"{n:15s} {P:6s} erklärt {v:5.1%} (n={k}, Variante {q:.0%}, {np_} Wortpaare)")
