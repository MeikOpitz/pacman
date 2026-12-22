import random,statistics,itertools,math,collections
random.seed(2)
red=["ykshy s aram","ykecho ols eesydy","ey shs okar","shekchy sykos","ykeody okchy","dchetay","ykchy kchey ykchys","chkchdar","ykar ykaly","lkshy kchy okar","chky chykchs chy","ykees ykchos"]
def bg(w):
    s="^"+w.replace(" ","_")+"$"; return {s[i:i+2] for i in range(len(s)-1)}
def sim(a,b): A,B=bg(a),bg(b); return len(A&B)/len(A|B)
def axes(): # 24 Spiegelachsen-Lagen: Achse durch Eintrag oder zwischen zwei Einträgen
    for a in range(24): yield a
def score(V,a):
    pairs=set()
    for i in range(12):
        j=(a-i)%12  # Spiegelpartner: i+j = a (mod 12) bei a gerade/ungerade
        if i<j: pairs.add((i,j))
    return statistics.mean(sim(V[i],V[j]) for i,j in pairs), pairs
for lab,V in [("ganze Einträge",red),("erstes Wort",[r.split()[0] for r in red])]:
    res=[(score(V,a)[0],a) for a in range(12)]
    best=max(res); base=statistics.mean(sim(V[i],V[j]) for i,j in itertools.combinations(range(12),2))
    nul=[]
    for _ in range(5000):
        W=V[:]; random.shuffle(W); nul.append(max(score(W,a)[0] for a in range(12)))
    p=sum(x>=best[0] for x in nul)/len(nul)
    print(f"== {lab}: beste Spiegelachse a={best[1]} Ähnlichkeit der Spiegelpaare {best[0]:.3f} | alle Paare Ø {base:.3f} | Zufall (beste Achse) Ø {statistics.mean(nul):.3f}, p={p:.3f}")
    for s,a in sorted(res,reverse=True)[:3]:
        print(f"   Achse {a:2d}: {s:.3f}  Paare:",[(V[i].split()[0],V[j].split()[0]) for i,j in sorted(score(V,a)[1])])
