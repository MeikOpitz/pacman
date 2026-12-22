import json,re,collections,math,random
import numpy as np
from sklearn.cluster import KMeans
random.seed(0); np.random.seed(0)
L=json.load(open("/home/claude/work/lines.json"))
lines=[[w for w in ws if re.fullmatch("[a-z]+",w)] for f,lg,s,ws in L]
W=[w for l in lines for w in l]; C=collections.Counter(W); N=len(W)
P=collections.Counter((a,b) for l in lines for a,b in zip(l,l[1:])); NP=sum(P.values())
# 1) significant pairs: observed vs expected, with permutation-free z (Poisson)
sig=[]
for (a,b),o in P.items():
    if o<8: continue
    e=C[a]*C[b]/N*(NP/N)
    if o>=2*e: sig.append((o/e,o,a,b))
sig.sort(reverse=True)
print("Feste Wortpaare (≥8×, ≥2-fach über Erwartung):",len(sig))
for r,o,a,b in sig[:15]: print(f"   {a:>9s} {b:<9s} {o:4d}× ({r:.1f}-fach)")
# 2) word classes from context (prev word & next word identities)
top=[w for w,_ in C.most_common(250)]; idx={w:i for i,w in enumerate(top)}
ctx=[w for w,_ in C.most_common(150)]; cid={w:i for i,w in enumerate(ctx)}
M=np.zeros((len(top),2*len(ctx)))
for l in lines:
    for i,w in enumerate(l):
        if w not in idx: continue
        if i>0 and l[i-1] in cid: M[idx[w],cid[l[i-1]]]+=1
        if i+1<len(l) and l[i+1] in cid: M[idx[w],len(ctx)+cid[l[i+1]]]+=1
tot=M.sum(); pr=M.sum(1,keepdims=True)/tot; pc=M.sum(0,keepdims=True)/tot
with np.errstate(divide="ignore",invalid="ignore"):
    PM=np.log((M/tot)/(pr@pc)); PM[~np.isfinite(PM)]=0; PM=np.maximum(PM,0)
U,S,Vt=np.linalg.svd(PM,full_matrices=False); X=U[:,:20]*S[:20]
X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-9
km=KMeans(8,n_init=20,random_state=0).fit(X); lab=km.labels_
cls={w:lab[idx[w]] for w in top}
for k in range(8):
    ws=[w for w in top if cls[w]==k]
    print(f"Klasse {k}: n={len(ws):3d}  {' '.join(ws[:14])}")
json.dump({w:int(c) for w,c in cls.items()},open("cls.json","w"))
# 3) does class depend only on morphology? predict class from (prefix,ending)
pre=lambda w: next((p for p in ("qo","ch","sh","ok","ot","o","d","y","s","a") if w.startswith(p)),"_")
end=lambda w: next((e for e in ("aiin","ain","dy","ey","y","ol","al","or","ar","am","l","r","s") if w.endswith(e)),"_")
g=collections.defaultdict(collections.Counter)
for w in top: g[(pre(w),end(w))][cls[w]]+=1
acc=sum(c.most_common(1)[0][1] for c in g.values())/len(top)
print(f"\nKlasse allein aus Vorsilbe+Endung vorhersagbar: {100*acc:.0f}% (bei 8 Klassen)")
# 4) class-to-class transition structure
T=collections.Counter((cls[a],cls[b]) for l in lines for a,b in zip(l,l[1:]) if a in cls and b in cls)
A=collections.Counter(); B=collections.Counter()
for (x,y),v in T.items(): A[x]+=v;B[y]+=v
n=sum(T.values())
print("Klassenfolge stärkste Vorlieben (beob./erw.):")
for (x,y),v in sorted(T.items(),key=lambda kv:-kv[1]/(A[kv[0][0]]*B[kv[0][1]]/n))[:8]:
    print(f"   Klasse {x} → Klasse {y}: {v/(A[x]*B[y]/n):.2f}-fach ({v}×)")
