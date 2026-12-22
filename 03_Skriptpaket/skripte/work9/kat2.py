exec(open('kategorie.py').read().split("# 1) Gestreute")[0])
cells=collections.defaultdict(list)
for a,b in itertools.combinations(pages,2):
    if meta[a]['L']!=meta[b]['L'] or meta[a]['H']!=meta[b]['H']: continue
    d=abs(qi[meta[a]['Q']]-qi[meta[b]['Q']]); db='gleiche Lage' if d==0 else '1-2 Lagen' if d<=2 else '3-6' if d<=6 else '7+'
    cells[(meta[a]['I']==meta[b]['I'],db)].append(cos(a,b))
print('Gleiche Hand+Sprache: mittlere Ähnlichkeit (Anzahl Paare)')
for db in ['gleiche Lage','1-2 Lagen','3-6','7+']:
    s=cells[(True,db)];o=cells[(False,db)]
    f=lambda x:f"{sum(x)/len(x):.3f} ({len(x)})" if x else '-'
    print(f"  {db:13s} gleiche Bildart {f(s):16s} andere Bildart {f(o)}")
# Regression mit Permutationstest auf Bildart, innerhalb Hand+Sprache, kontrolliert über Lagenabstand (exakt)
pairs=[(a,b) for a,b in itertools.combinations(pages,2) if meta[a]['L']==meta[b]['L'] and meta[a]['H']==meta[b]['H']]
def effect(lab):
    g=collections.defaultdict(lambda:[[],[]])
    for a,b in pairs:
        d=abs(qi[meta[a]['Q']]-qi[meta[b]['Q']]);g[d][lab[a]==lab[b]].append(cos(a,b))
    num=den=0
    for d,(o,s) in g.items():
        if o and s: w=min(len(o),len(s));num+=w*(sum(s)/len(s)-sum(o)/len(o));den+=w
    return num/den if den else 0
lab={p:meta[p]['I'] for p in pages}; obs=effect(lab)
# Permutation: Bildart innerhalb gleicher Lage vertauschen ist kaum möglich -> tausche Bildart-Labels zwischen Seiten derselben Hand
r=random.Random(1);null=[]
byh=collections.defaultdict(list)
for p in pages: byh[(meta[p]['H'],meta[p]['L'])].append(p)
for _ in range(200):
    L2=dict(lab)
    for k,ps in byh.items():
        # Blockpermutation: Label-Folge zyklisch verschieben (erhält Zusammenhang der Blöcke)
        ps=sorted(ps,key=lambda p:order[p]);s=r.randrange(len(ps));labs=[lab[p] for p in ps];labs=labs[s:]+labs[:s]
        for p,l in zip(ps,labs): L2[p]=l
    null.append(effect(L2))
print('Bildart-Effekt bei gleichem Lagenabstand:',round(obs,4),'| Null (zyklisch verschobene Bildarten) Median',round(sorted(null)[100],4),'p≈',sum(x>=obs for x in null)/200)
