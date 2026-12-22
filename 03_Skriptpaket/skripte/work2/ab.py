import json,re,math,collections,random
random.seed(5)
exec(open("t.py").read().split("P=[")[0].split("lines=")[0])
L=json.load(open("/home/claude/work/lines.json"))
def endk(w):
    for e in ("aiin","ain","dy","ey","y","ol","al","or","ar","l","r","m","s","n","o"):
        if w.endswith(e): return "-"+e
    return "-"+w[-1]
def startk(w):
    for s in ("qo","ch","sh","ok","ot","o","d","y","s","a","k","t","p","l","c"):
        if w.startswith(s): return s+"-"
    return w[0]+"-"
def table(sel):
    P=[(endk(a),startk(b)) for l in L if sel(l) for ws in [[w for w in l[3] if re.fullmatch("[a-z]+",w)]] for a,b in zip(ws,ws[1:])]
    n=len(P);E=collections.Counter(a for a,b in P);S=collections.Counter(b for a,b in P);J=collections.Counter(P)
    return P,{(e,s):(J[(e,s)]+0.5)/(E[e]*S[s]/n+0.5) for e in E for s in S if E[e]>=40 and S[s]>=40}
PA,A=table(lambda l:l[1]=="A"); PB,B=table(lambda l:l[1]=="B")
keys=[k for k in A if k in B]
la=[math.log(A[k]) for k in keys]; lb=[math.log(B[k]) for k in keys]
def corr(x,y):
    mx,my=sum(x)/len(x),sum(y)/len(y)
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
r=corr(la,lb)
print(f"Wortpaare A={len(PA)} B={len(PB)}, gemeinsame Regel-Zellen={len(keys)}")
print(f"Übereinstimmung der Anschlussregeln A vs B: r = {r:.2f}")
# split-half within B for ceiling
idx=[i for i,l in enumerate(L) if l[1]=="B"]; random.shuffle(idx); h=set(idx[:len(idx)//2])
_,B1=table(lambda l:l[1]=="B" and L.index(l) in h) if False else (None,None)
Ls=[(i,l) for i,l in enumerate(L)]
def tableI(sel):
    P=[(endk(a),startk(b)) for i,l in Ls if sel(i,l) for ws in [[w for w in l[3] if re.fullmatch("[a-z]+",w)]] for a,b in zip(ws,ws[1:])]
    n=len(P);E=collections.Counter(a for a,b in P);S=collections.Counter(b for a,b in P);J=collections.Counter(P)
    return {(e,s):(J[(e,s)]+0.5)/(E[e]*S[s]/n+0.5) for e in E for s in S if E[e]>=40 and S[s]>=40}
B1=tableI(lambda i,l:l[1]=="B" and i in h); B2=tableI(lambda i,l:l[1]=="B" and i not in h)
k2=[k for k in B1 if k in B2]
print(f"Zum Vergleich B-Hälfte gegen B-Hälfte (Obergrenze): r = {corr([math.log(B1[k]) for k in k2],[math.log(B2[k]) for k in k2]):.2f}")
print("\nStärkste Unterschiede (Faktor A / Faktor B):")
diff=sorted(keys,key=lambda k:-abs(math.log(A[k])-math.log(B[k])))[:8]
for k in diff: print(f"  {k[0]:>6} → {k[1]:<4} A {A[k]:4.2f}  B {B[k]:4.2f}")
print("\nKernregeln im Vergleich:")
for k in [("-dy","qo-"),("-ey","qo-"),("-y","a-"),("-or","qo-"),("-ar","qo-"),("-ol","qo-"),("-aiin","qo-"),("-ar","a-"),("-or","ch-")]:
    if k in A and k in B: print(f"  {k[0]:>6} → {k[1]:<4} A {A[k]:4.2f}  B {B[k]:4.2f}")
