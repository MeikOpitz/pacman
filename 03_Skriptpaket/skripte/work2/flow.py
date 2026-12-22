import re,collections,math,random,statistics
random.seed(4)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
meta={};order=[];lines=collections.defaultdict(list)
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)>\s*<!(.*)>",l)
    if m:
        h=m.group(2); g=lambda k:(re.search(r"\$"+k+r"=(\w+)",h) or [None,"?"])[1]
        meta[m.group(1)]={"I":g("I"),"H":g("H"),"Q":g("Q")}; order.append(m.group(1)); continue
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,.(P)\w*>\s*(.*)",l)
    if m:
        t=re.sub(r"<[^>]*>|\{[^}]*\}","",m.group(3)); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
        ws=[w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
        if ws: lines[m.group(1)].append(ws)
pages=[f for f in order if len(lines[f])>=8]
def prof(block):
    c=collections.Counter()
    for l in block:
        for w in l:
            s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
def cos(a,b): return sum(a[k]*b.get(k,0) for k in a)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
k=3
within=[];across=[];randp=[]
for a,b in zip(pages,pages[1:]):
    if meta[a]["H"]!=meta[b]["H"]: continue
    La,Lb=lines[a],lines[b]
    across.append(cos(prof(La[-k:]),prof(Lb[:k])))
    within.append(cos(prof(La[-2*k:-k]),prof(La[-k:])))   # same page, adjacent blocks
    others=[p for p in pages if meta[p]["H"]==meta[a]["H"] and abs(pages.index(p)-pages.index(a))>10]
    if not others: continue
    o=random.choice(others); randp.append(cos(prof(La[-k:]),prof(lines[o][:k])))
print(f"Seitenpaare (gleicher Schreiber): {len(across)}")
print(f"  innerhalb einer Seite (Block → nächster Block): {statistics.mean(within):.3f}")
print(f"  über die Seitengrenze (Seitenende → nächster Seitenanfang): {statistics.mean(across):.3f}")
print(f"  Seitenende → Anfang einer weit entfernten Seite: {statistics.mean(randp):.3f}")
# distance decay within scribe
print("\nÄhnlichkeit ganzer Seiten nach Abstand im Buch (gleicher Schreiber, gleicher Bildtyp):")
P={f:prof(lines[f]) for f in pages}
dec=collections.defaultdict(list)
for i,a in enumerate(pages):
    for j in range(i+1,min(len(pages),i+60)):
        b=pages[j]
        if meta[a]["H"]==meta[b]["H"] and meta[a]["I"]==meta[b]["I"]:
            d=j-i; bucket=1 if d==1 else 2 if d<=3 else 5 if d<=7 else 10 if d<=15 else 25 if d<=30 else 50
            dec[bucket].append(cos(P[a],P[b]))
for bkt in sorted(dec): print(f"  Abstand ~{bkt:2d} Seiten: {statistics.mean(dec[bkt]):.3f} (n={len(dec[bkt])})")
# quire effect: same quire vs different quire at similar distance (3-7)
sq=[];dq=[]
for i,a in enumerate(pages):
    for j in range(i+2,min(len(pages),i+8)):
        b=pages[j]
        if meta[a]["H"]==meta[b]["H"] and meta[a]["I"]==meta[b]["I"]:
            (sq if meta[a]["Q"]==meta[b]["Q"] else dq).append(cos(P[a],P[b]))
print(f"\nAbstand 2–7 Seiten: gleiche Lage (Quire) {statistics.mean(sq):.3f} (n={len(sq)}) | andere Lage {statistics.mean(dq):.3f} (n={len(dq)})")
