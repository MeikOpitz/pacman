import re,collections,random,math,statistics
random.seed(1)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
# Absätze aus ZL (P-Loci): @ = neuer Absatz
paras=[];cur=None
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,(.)(P\w)>\s*(.*)",l)
    if not m: continue
    ws=clean(m.group(4))
    if m.group(2)=="@" or cur is None: cur=[]; paras.append(cur)
    if ws: cur.append(ws)
    if "<$>" in m.group(4): cur=None
paras=[p for p in paras if len(p)>=2]
LEN=[len(l) for p in paras for l in p]
H="/home/claude/vdata/Voynich-public/R code/Historical_texts/cleaned/"
def ctrl(name):
    ws=re.findall(r"[^\W\d_]+",open(H+name,encoding="utf-8",errors="ignore").read().lower())[:40000]
    out=[];i=0;k=0
    while i<len(ws)-30:
        p=[]
        for _ in range(random.choice([3,4,5,6,8,10])):
            n=LEN[k%len(LEN)]; k+=1; p.append(ws[i:i+n]); i+=n
        out.append(p)
    return out
def first(w): return w[0] if not w.startswith(("ch","sh")) else w[:2]
def last(w): return w[-1]
def MI(pairs):
    a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);j=collections.Counter(pairs);n=len(pairs)
    mi=sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
    # Bias-Korrektur durch Mischen
    ys=[y for _,y in pairs]; r=[]
    for _ in range(20):
        random.shuffle(ys); p2=list(zip([x for x,_ in pairs],ys))
        a2=collections.Counter(x for x,_ in p2);b2=collections.Counter(y for _,y in p2);j2=collections.Counter(p2)
        r.append(sum(v/n*math.log2(v*n/(a2[x]*b2[y])) for (x,y),v in j2.items()))
    return mi-statistics.mean(r)
def analyse(name,P):
    within=[(last(a),first(b)) for p in P for l in p for a,b in zip(l,l[1:])]
    across=[(last(p[i][-1]),first(p[i+1][0])) for p in P for i in range(len(p)-1) if p[i] and p[i+1]]
    # Wortschatz-Zusammenhang: aufeinanderfolgende Zeilen vs. Zeilen mit Abstand 3+ im selben Absatz
    def jac(a,b): A,B=set(a),set(b); return len(A&B)/len(A|B) if A|B else 0
    nb=[jac(p[i],p[i+1]) for p in P for i in range(len(p)-1)]
    far=[jac(p[i],p[j]) for p in P for i in range(len(p)) for j in range(i+3,len(p))]
    # Position in der Zeile: wie viel verrät die Position über das Wort (Anfangszeichen)?
    pos=[]
    for p in P:
        for l in p:
            for k,w in enumerate(l): pos.append((("erst" if k==0 else "letzt" if k==len(l)-1 else "mitte"),first(w)))
    print(f"{name:24s} Anschluss im Satz {MI(within):.3f} | über Zeilenende {MI(across):.3f} | Zeilen-Nachbarn Wortüberlapp {statistics.mean(nb):.3f} vs Abstand>=3 {statistics.mean(far) if far else float('nan'):.3f} | Position→Wortanfang {MI(pos):.3f}")
analyse("VOYNICH",paras)
for n in ["Latin_Aix","Secreta_Secretorum_LAT","Picatrix","Rettorica","Cirurgie"]: analyse(n,ctrl(n))
