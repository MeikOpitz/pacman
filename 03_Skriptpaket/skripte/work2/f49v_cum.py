import re,random,collections,math
exec(open("f49v.py").read().split("for i,(s,nw")[0])
syms=[s for s,_,_,_ in rows]; nw=[a for _,a,_,_ in rows]; nc=[b for _,_,b,_ in rows]
def purity(vals,k):
    # Anteil der Zeilen, deren Rest (mod k) dem häufigsten Rest ihres Zeichens entspricht (nur wiederkehrende Zeichen)
    g=collections.defaultdict(list)
    for s,v in zip(syms,vals): g[s].append(v%k)
    hit=tot=0
    for s,v in g.items():
        if len(v)<2: continue
        hit+=collections.Counter(v).most_common(1)[0][1]; tot+=len(v)
    return hit/tot
def best(vals,ks):
    return max((purity(vals,k),k) for k in ks)
cumw=[sum(nw[:i]) for i in range(len(nw))]; cumc=[sum(nc[:i]) for i in range(len(nc))]
for name,vals,ks in [("Wörter bis Zeilenanfang",cumw,range(2,31)),("Glyphen bis Zeilenanfang",cumc,range(2,61)),("Zeilennummer",list(range(26)),range(2,14))]:
    p,k=best(vals,ks)
    # Nullmodell: Spaltenzeichen zufällig vertauscht, gleiche Suche über alle k
    null=[]
    for _ in range(2000):
        random.shuffle(syms); null.append(best(vals,ks)[0])
    syms=[s for s,_,_,_ in rows]
    pz=sum(x>=p for x in null)/len(null)
    print(f"{name:26s} beste Periode {k:2d}: {p:.0%} der wiederkehrenden Zeichen passen | Zufall im Mittel {sum(null)/len(null):.0%}, p = {pz:.2f}")
