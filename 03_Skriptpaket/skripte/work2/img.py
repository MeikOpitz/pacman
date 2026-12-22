import re,collections,math,random,statistics
random.seed(2)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
meta={};order=[];text=collections.defaultdict(list)
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)>\s*<!(.*)>",l)
    if m:
        f=m.group(1); h=m.group(2)
        g=lambda k:(re.search(r"\$"+k+r"=(\w+)",h) or [None,"?"])[1]
        meta[f]={"I":g("I"),"H":g("H"),"L":g("L"),"Q":g("Q")}; order.append(f); continue
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,.(P)\w*>\s*(.*)",l)
    if m:
        t=re.sub(r"<[^>]*>|\{[^}]*\}","",m.group(3)); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
        text[m.group(1)]+= [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
pages=[f for f in order if len(text[f])>=60]
def prof(ws):  # glyph-bigram profile inside words (dense, robust)
    c=collections.Counter()
    for w in ws:
        s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
P={f:prof(text[f]) for f in pages}
def cos(a,b):
    return sum(a[k]*b.get(k,0) for k in a)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
names={"H":"Kräuter","P":"Gefäße","B":"Bad","S":"Sterne","A":"Astron.","C":"Kosmol.","Z":"Tierkr.","T":"Text"}
print("Seiten:",len(pages)," Bildtypen×Schreiber:",collections.Counter((meta[f]["I"],meta[f]["H"]) for f in pages).most_common(12))
pairs=collections.defaultdict(list)
for a,b in zip(pages,pages[1:]):
    sh=meta[a]["H"]==meta[b]["H"]; st=meta[a]["I"]==meta[b]["I"]
    k=("gleicher Schreiber" if sh else "anderer Schreiber")+", "+("gleiches Bild" if st else "anderes Bild")
    pairs[k].append(cos(P[a],P[b]))
print("\nÄhnlichkeit direkt benachbarter Seiten (1 = identisch):")
for k in sorted(pairs): print(f"  {k:40s} n={len(pairs[k]):3d}  Ø {statistics.mean(pairs[k]):.3f}")
# key test: same scribe, different image vs same scribe same image
A=pairs["gleicher Schreiber, gleiches Bild"]; Bv=pairs.get("gleicher Schreiber, anderes Bild",[])
if Bv:
    obs=statistics.mean(A)-statistics.mean(Bv); allv=A+Bv; c=0
    for _ in range(5000):
        random.shuffle(allv); c+= statistics.mean(allv[:len(A)])-statistics.mean(allv[len(A):])>=obs
    print(f"\nBildwechsel bei gleichem Schreiber senkt Ähnlichkeit um {obs:.3f} | p={c/5000:.3f}")
    print("Bildwechsel-Stellen (gleicher Schreiber):",[(a,names.get(meta[a]['I']),b,names.get(meta[b]['I']),meta[a]['H']) for a,b in zip(pages,pages[1:]) if meta[a]['H']==meta[b]['H'] and meta[a]['I']!=meta[b]['I']])
print()
h1=[cos(P[a],P[b]) for a,b in zip(pages,pages[1:]) if meta[a]['H']=='1'==meta[b]['H'] and meta[a]['I']==meta[b]['I']]
for a,b in [("f87v","f88r"),("f89v1","f90r1"),("f96r","f99r")]:
    v=cos(P[a],P[b]); print(f"{a}→{b} (Kräuter↔Gefäße, Schreiber 1): {v:.3f} | Rang unter {len(h1)} normalen Nachbarpaaren von Schreiber 1: {1+sum(x<v for x in h1)}")
print(f"Schreiber 1 normale Nachbarn: Median {statistics.median(h1):.3f}, Spanne {min(h1):.3f}–{max(h1):.3f}")
# word-level: share of vocabulary
def jac(a,b): A=set(text[a]);B=set(text[b]); return len(A&B)/len(A|B)
wj=collections.defaultdict(list)
for a,b in zip(pages,pages[1:]):
    k=("gleicher" if meta[a]["H"]==meta[b]["H"] else "anderer")+" Schreiber, "+("gleiches" if meta[a]["I"]==meta[b]["I"] else "anderes")+" Bild"
    wj[k].append(jac(a,b))
print("Gemeinsamer Wortschatz benachbarter Seiten:",{k:round(statistics.mean(v),3) for k,v in sorted(wj.items())})
