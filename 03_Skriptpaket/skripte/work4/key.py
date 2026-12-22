import re,collections,random,math,statistics
random.seed(3)
src=open("lines.py").read(); exec(src[:src.index("def analyse")])
# Seitenzuordnung neu einlesen
P2=[];cur=None
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,(.)(P\w)>\s*(.*)",l)
    if not m: continue
    ws=clean(m.group(4))
    if len(ws)>=4: P2.append((m.group(1),ws))
def feats(ws):
    c=collections.Counter()
    for w in ws:
        s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
def score(lines,labels):
    # Ähnlichkeit Rest-der-Zeile zu Gruppen-Mittel (gleiches Anfangszeichen) minus zu Gesamtmittel, gemessen per Log-Likelihood
    g=collections.defaultdict(collections.Counter); allc=collections.Counter()
    for (pg,ws),lab in zip(lines,labels):
        f=feats(ws[1:]); g[lab].update(f); allc.update(f)
    V=len(allc); T=sum(allc.values()); s=0
    for (pg,ws),lab in zip(lines,labels):
        G=sum(g[lab].values())
        for k,v in feats(ws[1:]).items():
            s+=v*(math.log((g[lab][k]+0.5)/(G+0.5*V))-math.log((allc[k]+0.5)/(T+0.5*V)))
    return s/sum(sum(feats(ws[1:]).values()) for _,ws in lines)
def test(name,lines):
    labels=[first(ws[0]) for _,ws in lines]
    obs=score(lines,labels)
    bypage=collections.defaultdict(list)
    for i,(pg,_) in enumerate(lines): bypage[pg].append(i)
    nul=[]
    for _ in range(30):
        lab=labels[:]
        for pg,ix in bypage.items():
            vals=[labels[i] for i in ix]; random.shuffle(vals)
            for i,v in zip(ix,vals): lab[i]=v
        nul.append(score(lines,lab))
    print(f"{name:22s} Anfangszeichen der Zeile sagt Rest der Zeile voraus: {1000*obs:.2f} vs innerhalb der Seite gemischt {1000*statistics.mean(nul):.2f} (max {1000*max(nul):.2f}) | p={sum(x>=obs for x in nul)/len(nul):.2f}")
test("VOYNICH",P2)
for n in ["Latin_Aix","Secreta_Secretorum_LAT","Rettorica"]:
    C=ctrl(n); L2=[(f"p{i//3}",l) for i,l in enumerate([l for p in C for l in p]) if len(l)>=4]
    test(n,L2)
