import json,re,collections,math,random,statistics
random.seed(1)
L=json.load(open('/home/claude/work/lines.json'))
lines=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in L]
def mi(p):
    a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);j=collections.Counter(p);n=len(p)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
def corr(p):
    xs=[x for x,_ in p]; ys=[y for _,y in p]; r=[]
    for _ in range(20): random.shuffle(ys); r.append(mi(list(zip(xs,ys))))
    return mi(p)-statistics.mean(r)
pairs={"qo- / o-":(lambda w:"q" if w.startswith("qo") else ("o" if w.startswith("o") else None)),
 "sh- / ch-":(lambda w:"sh" if w.startswith("sh") else ("ch" if w.startswith("ch") else None)),
 "k / t (Galgen im Wort)":(lambda w:(lambda m:m.group(1) if m else None)(re.search(r"([kt])",w)) if re.search(r"[kt]",w) and not re.search(r"[pf]",w) else None),
 "ckh / cth":(lambda w:"ckh" if "ckh" in w else ("cth" if "cth" in w else None)),
 "p / f (Galgen im Wort)":(lambda w:"p" if "p" in w and "f" not in w else ("f" if "f" in w and "p" not in w else None)),
 "d- / s-":(lambda w:"d" if w.startswith("d") else ("s" if w.startswith("s") else None))}
print(f"{'Variantenpaar':26s} {'n':>6s} {'Abh. vom Ende des Vorworts':>27s} {'Kontrolle: Anfang Vorwort':>26s} {'Kontrolle: Ende 2 Wörter davor':>30s}")
for nm,f in pairs.items():
    A=[];C1=[];C2=[]
    for l in lines:
        for i in range(1,len(l)):
            v=f(l[i])
            if v is None: continue
            A.append((l[i-1][-1],v)); C1.append((l[i-1][0],v))
            if i>=2: C2.append((l[i-2][-1],v))
    print(f"{nm:26s} {len(A):6d} {corr(A):24.3f} Bit {corr(C1):23.3f} Bit {corr(C2):27.3f} Bit")
# Detail für qo/o und sh/ch: Anteil nach Endzeichen
for nm in ["qo- / o-","sh- / ch-"]:
    f=pairs[nm]; c=collections.defaultdict(collections.Counter)
    for l in lines:
        for i in range(1,len(l)):
            v=f(l[i])
            if v: c[l[i-1][-1]][v]+=1
    first=nm.split(" / ")[0].rstrip("-")
    print(nm,"Anteil erste Variante nach Endzeichen:",{e:f"{100*c[e][first[:2] if first!='qo' else 'q']/sum(c[e].values()):.0f}%" for e in sorted(c,key=lambda e:-sum(c[e].values()))[:7]})
