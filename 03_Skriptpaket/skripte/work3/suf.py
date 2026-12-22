import re,collections,random,math
random.seed(11)
exec(open('cb.py').read().split('# --- method')[0])
Z2="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def pages(hand):
    meta={};P=collections.defaultdict(list)
    for l in open(Z2,errors="ignore"):
        m=re.match(r"<(f\d+[rv]\d?)>\s*<!(.*)>",l)
        if m: meta[m.group(1)]=dict(re.findall(r"\$(\w)=(\w)",m.group(2))); continue
        m=re.match(r"<(f\d+[rv]\d?)\.\d+,.(\w)\w>\s*(.*)",l)
        if m and m.group(2)=="P" and meta.get(m.group(1),{}).get("H")==hand: P[m.group(1)]+=clean(m.group(3))
    return P
def split(P):
    ks=sorted(P); random.shuffle(ks); h=len(ks)//2
    return collections.Counter(w for k in ks[:h] for w in P[k]),collections.Counter(w for k in ks[h:] for w in P[k])
def js(a,b,top=400):
    na=sum(a.values());nb=sum(b.values()); keys=[w for w,_ in (a+b).most_common(top)]
    pa=[(a[w]+.5)/(na+.5*top) for w in keys]; pb=[(b[w]+.5)/(nb+.5*top) for w in keys]
    sa=sum(pa);sb=sum(pb); pa=[x/sa for x in pa]; pb=[x/sb for x in pb]
    return sum(.5*x*math.log2(2*x/(x+y))+.5*y*math.log2(2*y/(x+y)) for x,y in zip(pa,pb))
def apply(c,rules):
    out=collections.Counter()
    for w,n in c.items():
        for x,y in rules:
            if w.endswith(x) and len(w)>len(x): w=w[:-len(x)]+y; break
        out[w]+=n
    return out
def ends(c,k=25):
    e=collections.Counter()
    for w,n in c.items():
        for L in (1,2,3):
            if len(w)>L: e[w[-L:]]+=n
    return [x for x,_ in e.most_common(k)]
def learn(A,B,steps=8):
    rules=[];cur=js(A,B);cand=[(x,y) for x in ends(A) for y in ends(B) if x!=y]
    for _ in range(steps):
        best=min(cand,key=lambda r:js(apply(A,rules+[r]),B)); v=js(apply(A,rules+[best]),B)
        if cur-v<0.002: break
        rules.append(best);cur=v
    return rules
P1,P2,P3=pages("1"),pages("2"),pages("3")
A_tr,A_te=split(P1); B_tr,B_te=split(P2); C=collections.Counter(w for p in P3.values() for w in p)
rules=learn(A_tr,B_tr)
print("gelernte Regeln (Schreiber 1 -> 2):",rules)
print(f"Testseiten 1 vs 2: vorher {js(A_te,B_te):.3f} -> nachher {js(apply(A_te,rules),B_te):.3f}  | Untergrenze (2 vs 2, andere Seiten) {js(B_tr,B_te):.3f} | (1 vs 1) {js(A_tr,A_te):.3f}")
print(f"Übertragung auf Schreiber 3 (nicht gelernt): vorher {js(A_te,C):.3f} -> nachher {js(apply(A_te,rules),C):.3f}")
# Kontrolle: Regeln zwischen zwei Hälften von Schreiber 1 lernen
r0=learn(*split(P1)); print("Kontrolle 1 vs 1, gelernte Regeln:",r0)
# Rückrichtung: was wird aus chol?
print("Beispiele:",[(w,apply(collections.Counter({w:1}),rules).most_common(1)[0][0]) for w in ['chol','chor','shol','daiin','qokeey','okaiin','cthol','chey']])
