import json,re,math,statistics
src=open("lineup.py").read(); exec(src[:src.index("res={}")])
SUF=[('ol','edy'),('o','ol'),('hor','hdy'),('chy','al'),('or','ol'),('m','r'),('ody','edy')]
def suf(w):
    for x,y in SUF:
        if w.endswith(x) and len(w)>len(x): return w[:-len(x)]+y
    return w
res=json.load(open("lineup2.json"))
keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
L={n:r for n,r in res.items() if not n.isupper()}
sd={k:statistics.pstdev(r[k] for r in L.values()) for k in keys}
def near(m):
    d={n:math.sqrt(sum(((r[k]-m[k])/sd[k])**2 for k in keys)) for n,r in L.items()}
    b=min(d,key=d.get); return b,d[b]
V=json.load(open("/home/claude/work/lines.json")); V=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in V]
var={"original":V,
     "A an B angeglichen (Endungsregeln)":[[f,lg,s,[suf(w) for w in ws] if lg=="A" else ws] for f,lg,s,ws in V],
     "Zufallskontrolle (Regeln auf zufällige Seiten)":None}
import random; random.seed(1)
pagesA=sorted({f for f,lg,s,ws in V}); pick=set(random.sample(pagesA,sum(1 for p in pagesA if any(f==p and lg=="A" for f,lg,s,ws in V))))
var["Zufallskontrolle (Regeln auf zufällige Seiten)"]=[[f,lg,s,[suf(w) for w in ws] if f in pick else ws] for f,lg,s,ws in V]
for n,D in var.items():
    m=light(D); b,d=near(m)
    print(f"{n:48s} H2 {m['H2']:.2f} | Typen/Token {m['Typen/Token']:.3f} | Wortfolge {m['Wortfolge']:.3f} | Leerzeichen {m['Leerzeichen']:.3f} | nächste Sprache {b} {d:.2f}")
