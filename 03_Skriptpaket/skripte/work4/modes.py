import re,collections,random,math,statistics
random.seed(4)
src=open("lines.py").read(); exec(src[:src.index("paras=[];cur=None")])
def first(w): return w[:2] if w.startswith(("ch","sh")) else w[0]
S=["o","ch","sh","q","d","a","y","s","k","t","p","l","r"]; E=["y","n","l","r","m","s","o"]
lines=[]
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,(.)(P\w)>\s*(.*)",l)
    if m and m.group(2)!="@":
        ws=clean(m.group(4))
        if len(ws)>=5: lines.append((m.group(1),first(ws[0]),ws[2:]))
def vec(ws):
    n=len(ws); fs=collections.Counter(first(w) for w in ws); fe=collections.Counter(w[-1] for w in ws)
    return [fs[x]/n for x in S]+[fe[x]/n for x in E]
F=[f"Anfang {x}" for x in S]+[f"Ende -{x}" for x in E]
V=[vec(ws) for _,_,ws in lines]
pm=collections.defaultdict(list)
for i,(pg,_,_) in enumerate(lines): pm[pg].append(i)
D=[None]*len(V)
for pg,ix in pm.items():
    mu=[statistics.mean(V[i][k] for i in ix) for k in range(len(F))]
    for i in ix: D[i]=[V[i][k]-mu[k] for k in range(len(F))]
lab=[c for _,c,_ in lines]
classes=[c for c,n in collections.Counter(lab).most_common() if n>=150]
def prof(labels):
    P={}
    for c in classes:
        ix=[i for i,l in enumerate(labels) if l==c]
        P[c]=[statistics.mean(D[i][k] for i in ix) for k in range(len(F))]
    return P
obs=prof(lab)
nulls=[]
for _ in range(200):
    l2=lab[:]
    for pg,ix in pm.items():
        vals=[lab[i] for i in ix]; random.shuffle(vals)
        for i,v in zip(ix,vals): l2[i]=v
    nulls.append(prof(l2))
print("Signifikante Abweichungen (Prozentpunkte gegenüber Seitenschnitt, |z|>3):")
for c in classes:
    out=[]
    for k in range(len(F)):
        sd=statistics.pstdev(n[c][k] for n in nulls) or 1e-9; z=obs[c][k]/sd
        if abs(z)>3: out.append(f"{F[k]} {100*obs[c][k]:+.1f} (z={z:+.1f})")
    print(f"  Zeilenanfang {c:3s} (n={lab.count(c)}): "+("; ".join(out) if out else "–"))
# Clustering der Profile: Korrelation zwischen Klassenprofilen
def corr(a,b):
    ma,mb=statistics.mean(a),statistics.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print("Ähnlichkeit der Profile (Korrelation):")
for a in classes: print("  ",a.ljust(3)," ".join(f"{corr(obs[a],obs[b]):+.2f}" for b in classes))
print("Spalten:",classes)
