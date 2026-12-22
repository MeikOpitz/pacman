import re,json,collections,random,statistics,math
random.seed(5)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
rows=[]
for l in open(Z,errors="ignore"):
    m=re.match(r"<f67r2\.(\d+),(.)(\w\w)>\s*(.*)",l)
    if m: rows.append((int(m.group(1)),m.group(2),m.group(3),clean(m.group(4))))
sec=[];cur=None
for n,c,t,ws in rows:
    if 13<=n<=51:
        if t=="Pb" and c=="@": cur=[]; sec.append(cur)
        cur+=ws
red=[ws for n,c,t,ws in rows if n<=12]
print("Sektoren:",len(sec),[len(s) for s in sec])
L=json.load(open('/home/claude/work/lines.json'))
C=collections.Counter(w for f,lg,s,ws in L for w in ws)
secC=collections.defaultdict(collections.Counter)
for f,lg,s,ws in L:
    for w in ws: secC[w][s]+=1
names={'H':'Kräuter','A':'Astro','C':'Kosmo','Z':'Tierkreis','B':'Bäder','P':'Pharma','S':'Rezepte','T':'Text'}
tot=collections.Counter(); [tot.update(v) for v in secC.values()]
N=sum(tot.values())
def profile(ws):
    p=collections.Counter()
    for w in ws:
        if 2<=C[w]<=60:
            for s,k in secC[w].items(): p[s]+=k/C[w]
    t=sum(p.values()) or 1
    return {names[s]:round(100*p[s]/t) for s in sorted(p,key=lambda x:-p[x])[:4]}
print("Basis (ganzes Manuskript):",{names[s]:round(100*v/N) for s,v in tot.most_common(4)})
lab={1:"Sektor 1 (direkt nach Neumond-Linie)",6:"Sektor 6 (Vollmond)",7:"Sektor 7 (Vollmond)",12:"Sektor 12 (vor Neumond)"}
for k,t in lab.items(): print(f"  {t}: {' '.join(sec[k-1])} | Wortprofil: {profile(sec[k-1])}")
# zyklische Glätte und Spiegelsymmetrie
def prof(ws):
    c=collections.Counter()
    for w in ws: s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
def cos(a,b):
    k=set(a)&set(b); return sum(a[x]*b[x] for x in k)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
P=[prof(s) for s in sec]
S=[[cos(P[i],P[j]) for j in range(12)] for i in range(12)]
def neigh(o): return statistics.mean(S[o[i]][o[(i+1)%12]] for i in range(12))
def mirror(o): return statistics.mean(S[o[k]][o[11-k]] for k in range(6))
idx=list(range(12)); on,om=neigh(idx),mirror(idx); nn=[];nm=[]
for _ in range(5000):
    o=idx[:]; random.shuffle(o); nn.append(neigh(o)); nm.append(mirror(o))
print(f"Nachbar-Sektoren ähnlicher als zufällig? {on:.3f} vs {statistics.mean(nn):.3f}, p={sum(x>=on for x in nn)/len(nn):.3f}")
print(f"Spiegelpaare (zunehmend k <-> abnehmend 13-k) ähnlicher? {om:.3f} vs {statistics.mean(nm):.3f}, p={sum(x>=om for x in nm)/len(nm):.3f}")
