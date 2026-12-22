import re,collections,random,statistics,sys
random.seed(3)
src=sys.argv[1]
pages=collections.OrderedDict()
ring=None
for line in open(src,errors="ignore"):
    m=re.match(r"<(f7[0-3][rv]\d?)\.(\d+),([@&+=])(\w\w)>\s*(?:<!(\d\d):(\d\d)>)?(.*)",line)
    if not m: continue
    f,n,mark,typ,hh,mm,txt=m.groups()
    if typ!="Lz": 
        if typ.startswith("C"): ring=(f,n)
        continue
    w=re.sub(r"<[^>]*>|\{[^}]*\}","",txt); w=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",w)
    w=re.sub(r"[^a-z]","",w)
    ang=(int(hh)%12)*30+int(mm)*0.5 if hh else None
    pages.setdefault(f,collections.OrderedDict()).setdefault(ring,[]).append((ang,w))
seqs={}
for f,rings in pages.items():
    s=[]
    for r,labs in rings.items():
        labs=[x for x in labs if x[1]]
        if all(a is not None for a,_ in labs): labs=sorted(labs,key=lambda x:x[0])
        s+= [w for _,w in labs]
    seqs[f]=s; print(f,len(s),len(rings),"Ringe")
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]/max(len(a),len(b),1)
full=[s for f,s in seqs.items() if len(s)>=28]
def best(a,b):
    n=min(len(a),len(b)); bestv=9
    for d in (1,-1):
        bb=b[::d]
        for k in range(len(bb)):
            r=bb[k:]+bb[:k]
            v=statistics.mean(lev(a[i],r[i]) for i in range(n))
            bestv=min(bestv,v)
    return bestv
def total(S): return statistics.mean(best(S[i],S[j]) for i in range(len(S)) for j in range(i+1,len(S)))
obs=total(full)
null=[total([random.sample(s,len(s)) for s in full]) for _ in range(40)]
print(f"Seiten mit ~30 Labels: {len(full)}")
print(f"Beste Grad-Ausrichtung beobachtet {obs:.4f} | Zufall {statistics.mean(null):.4f} ± {statistics.stdev(null):.4f} | p={sum(n<=obs for n in null)/len(null):.3f}")
# exact matches at the same degree under best alignment vs random
print("\nAnfang ot/ok je Ring (außen=0):")
cnt=collections.defaultdict(collections.Counter)
for f,rings in pages.items():
    for i,(r,labs) in enumerate(rings.items()):
        for a,w in labs: cnt[i][w[:2] if w[:2] in("ot","ok") else "andere"]+=1
for i in sorted(cnt): print(" Ring",i,dict(cnt[i]))
