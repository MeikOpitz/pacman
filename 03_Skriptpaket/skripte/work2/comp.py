src=open("phase.py").read(); exec(src[:src.index("# zyklische")])
import itertools
P=[prof(s) for s in sec] if 'prof' in dir() else None
def prof(ws):
    c=collections.Counter()
    for w in ws: s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
def cos(a,b):
    k=set(a)&set(b); return sum(a[x]*b[x] for x in k)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
groups={"Nonen am 7. (Mär,Mai,Jul,Okt)":[2,4,6,9],"30-Tage-Monate (Apr,Jun,Sep,Nov)":[3,5,8,10],"31-Tage-Monate":[0,2,4,6,7,9,11]}
for label,items in [("Sektor-Texte",[prof(s) for s in sec]),("rote Namen",[prof(r) for r in red])]:
    S=[[cos(items[i],items[j]) for j in range(12)] for i in range(12)]
    allm=statistics.mean(S[i][j] for i in range(12) for j in range(12) if i<j)
    def gscore(al,g): return statistics.mean(S[al[a]][al[b]] for a,b in itertools.combinations(g,2))-allm
    als=[[(s+d*i)%12 for i in range(12)] for s in range(12) for d in (1,-1)]
    print("==",label)
    for gn,g in groups.items():
        fixed=gscore(als[0],g)  # Januar = Sektor 1 (ab Neumond-Linie), im Uhrzeigersinn
        best=max(gscore(a,g) for a in als)
        nul=[]
        for _ in range(2000):
            p=list(range(12)); random.shuffle(p); nul.append(gscore(p,g))
        nb=[]
        for _ in range(300):
            p=list(range(12)); random.shuffle(p); nb.append(max(gscore([p[k] for k in a],g) for a in als))
        print(f"   {gn:34s} Januar=Sektor1: {fixed:+.3f} (p={sum(x>=fixed for x in nul)/len(nul):.2f}) | beste der 24 Lagen: {best:+.3f} (p={sum(x>=best for x in nb)/len(nb):.2f})")
