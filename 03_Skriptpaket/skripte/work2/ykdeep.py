import re,collections,random,statistics,math
random.seed(12)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
# alle Beschriftungen (L-Loci) als Einträge, gruppiert nach Seite+Typ, in Reihenfolge
groups=collections.defaultdict(list); alltext=[]
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)\.(\d+),.(\w\w)>\s*(.*)",l)
    if not m: continue
    ws=clean(m.group(4))
    if not ws: continue
    if m.group(3).startswith("L"): groups[(m.group(1),m.group(3))].append(ws[0])
    else: alltext+=ws
red=["ykshy","ykecho","ey","shekchy","ykeody","dchetay","ykchy","chkchdar","ykar","lkshy","chky","ykees"]
def stat(ws):
    # Look-elsewhere-korrigiert: stärkster gemeinsamer Anfang (1-3 Zeichen) – Anzahl Einträge damit, gewichtet nach Seltenheit im Gesamttext
    best=0;bp=None
    for k in (1,2,3):
        c=collections.Counter(w[:k] for w in ws if len(w)>=k)
        for p,n in c.items():
            base=max(sum(w.startswith(p) for w in alltext)/len(alltext),1e-4)
            # Binomial-Überraschung (−log10 p)
            N=len(ws); pv=sum(math.comb(N,i)*base**i*(1-base)**(N-i) for i in range(n,N+1))
            s=-math.log10(max(pv,1e-300))
            if s>best: best=s;bp=(p,n)
    return best,bp
o,op=stat(red); print(f"Roter Ring f67r2: stärkster Anfang {op}, Überraschung {o:.1f} (−log10 p)")
# Vergleich 1: jede Gruppe aus 12 aufeinanderfolgenden Beschriftungen im ganzen Manuskript (gleitendes Fenster)
win=[]
for g,ws in groups.items():
    if g[0]=="f67r2": continue
    for i in range(0,max(1,len(ws)-11)):
        if len(ws[i:i+12])==12: win.append((g,i,stat(ws[i:i+12])))
vals=[v[2][0] for v in win]
print(f"Vergleich: {len(win)} Zwölfergruppen aus anderen Beschriftungen | Anteil mit Überraschung >= {o:.1f}: {sum(v>=o for v in vals)/len(vals):.4f}")
top=sorted(win,key=lambda x:-x[2][0])[:5]; print("stärkste andere Gruppen:",[(t[0],t[2][1],round(t[2][0],1)) for t in top])
# Vergleich 2: 12 zufällige Wörter aus dem Fließtext
nul=[stat(random.sample(alltext,12))[0] for _ in range(3000)]
print(f"12 zufällige Textwörter: Anteil >= {o:.1f}: {sum(v>=o for v in nul)/len(nul):.4f}")
# Andere Ringe auf f67r2 / f67r1
for g,ws in groups.items():
    if g[0] in("f67r2","f67r1"): print(g,len(ws),stat(ws[:12]) if len(ws)>=12 else stat(ws))
