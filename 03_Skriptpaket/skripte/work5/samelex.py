import re,json,collections,math,random,statistics as st
random.seed(11)
V=json.load(open('/home/claude/work/lines.json'))
L=[([w for w in ws if re.fullmatch('[a-z]+',w)],f) for f,lg,s,ws in V if lg=="B"]
voc=collections.Counter(w for l,_ in L for w in l)
def ini(w):
    for p in ["qo","ch","sh","o","d","s","y","k","t","a","l","r","p","f"]:
        if w.startswith(p): return p
    return "x"
def fin(w):
    for e in ["aiin","ain","dy","ey","y","ol","or","ar","al","am"]:
        if w.endswith(e): return e
    return "x"
nxt=collections.defaultdict(collections.Counter); pg=collections.defaultdict(collections.Counter)
for l,f in L:
    for i,w in enumerate(l):
        pg[w][f]+=1
        if i+1<len(l): nxt[w][ini(l[i+1])]+=1
def js(a,b):
    A=sum(a.values());B=sum(b.values())
    if not A or not B: return float("nan")
    keys=set(a)|set(b); d=0
    for k in keys:
        p=a[k]/A;q=b[k]/B;m=(p+q)/2
        if p: d+=p/2*math.log2(p/m)
        if q: d+=q/2*math.log2(q/m)
    return d
def cos(a,b):
    return sum(a[k]*b[k] for k in a)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
M=15
def pairs_of(f):
    out=[]
    for w in voc:
        u=f(w)
        if u and u!=w and u in voc and voc[w]>=M and voc[u]>=M and (u,w) not in out: out.append((w,u))
    return out
types={
 "X / qX (q-Wechsel)": pairs_of(lambda w: w[1:] if w.startswith("qo") else None),
 "k / t (Galgen-Variante)": pairs_of(lambda w: w.replace("k","t",1) if "k" in w else None),
 "ch / sh": pairs_of(lambda w: "sh"+w[2:] if w.startswith("ch") else None),
 "-dy / -ey (Endung)": pairs_of(lambda w: w[:-2]+"ey" if w.endswith("dy") else None),
}
freq=[w for w in voc if voc[w]>=M]
rnd=[]
while len(rnd)<200:
    a,b=random.sample(freq,2)
    if abs(math.log(voc[a]/voc[b]))<0.7: rnd.append((a,b))
types["Zufallspaare (gleich häufig)"]=rnd
# Kontrolle: dasselbe Wort, zufällig in zwei Hälften geteilt
def splitself(w):
    a=collections.Counter();b=collections.Counter();c=collections.Counter();d=collections.Counter()
    for l,f in L:
        for i,x in enumerate(l):
            if x!=w: continue
            h=random.random()<0.5
            (c if h else d)[f]+=1
            if i+1<len(l): (a if h else b)[ini(l[i+1])]+=1
    return a,b,c,d
print(f"{'Paartyp':30s}{'Paare':>6s}  Folgewort-Unterschied (JS)  Seiten-Ähnlichkeit (cos)")
for n,ps in types.items():
    J=[x for x in (js(nxt[a],nxt[b]) for a,b in ps) if x==x]; C=[cos(pg[a],pg[b]) for a,b in ps]
    print(f"{n:30s}{len(ps):6d}  {st.mean(J):.3f}                        {st.mean(C):.3f}")
sel=[w for w,_ in voc.most_common(80)][10:70:2]
S=[splitself(w) for w in sel]
print(f"{'Dasselbe Wort, 2 Hälften':30s}{len(S):6d}  {st.mean(js(a,b) for a,b,_,_ in S):.3f}                        {st.mean(cos(c,d) for _,_,c,d in S):.3f}")
print("--- Wie stark bestimmt das VORIGE Wort die Formwahl? (Anteil erklärt)")
def mi(p):
    n=len(p);a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);c=collections.Counter(p)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
for n,ps in types.items():
    if n.startswith("Zufall"): continue
    first={a for a,b in ps}; second={b for a,b in ps}; P=[]
    for l,_ in L:
        for x,y in zip(l,l[1:]):
            if y in first: P.append((fin(x)+x[-1],1))
            elif y in second: P.append((fin(x)+x[-1],0))
    m=mi(P); ys=[y for _,y in P]; s=[]
    for _ in range(10): random.shuffle(ys); s.append(mi([(a,y) for (a,_),y in zip(P,ys)]))
    q=sum(y for _,y in P)/len(P); H=-(q*math.log2(q)+(1-q)*math.log2(1-q))
    print(f"  {n:30s} {(m-st.mean(s))/H:5.1%}  (n={len(P)})")
