import re,random,statistics,collections
random.seed(8)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
meta={};starts=[]
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)>\s*<!(.*)>",l)
    if m: meta[m.group(1)]=dict(re.findall(r"\$(\w)=(\w)",m.group(2))); continue
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,@(P\w)>\s*(.*)",l)
    if m:
        ws=clean(m.group(3))
        if ws: starts.append((m.group(1),meta.get(m.group(1),{}).get("I"),ws[0],ws[1] if len(ws)>1 else ""))
def g1(w): return w[:2] if w.startswith(("ch","sh")) else w[:1]
def runs(seq): return sum(1 for a,b in zip(seq,seq[1:]) if a==b)
for sec,name in [("S","Rezept-/Sternabschnitt"),("H","Kräuterseiten"),("B","Bäderseiten")]:
    E=[s for s in starts if s[1]==sec]
    for lab,key in [("1. Zeichen des 1. Wortes",lambda s:g1(s[2])),("2. Zeichen des 1. Wortes",lambda s:s[2][1:2]),("1. Zeichen des 2. Wortes",lambda s:g1(s[3]))]:
        seq=[key(s) for s in E]; o=runs(seq); nul=[]
        for _ in range(3000): x=seq[:]; random.shuffle(x); nul.append(runs(x))
        print(f"{name:22s} n={len(E):3d} | {lab:26s}: gleiche Nachbarn {o} vs Zufall {statistics.mean(nul):.1f} | p={sum(v>=o for v in nul)/len(nul):.3f}")
E=[s for s in starts if s[1]=="S"]
print("Beispiel Abfolge (Rezeptteil, 1. Wort):"," ".join(s[2] for s in E[:40]))
