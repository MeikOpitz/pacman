import random,statistics,itertools
random.seed(9)
red=["ykshy s aram","ykecho ols eesydy","ey shs okar","shekchy sykos","ykeody okchy","dchetay","ykchy kchey ykchys","chkchdar","ykar ykaly","lkshy kchy okar","chky chykchs chy","ykees ykchos"]
L={"Latein Monate":"ianuarius februarius martius aprilis maius iunius iulius augustus september october november december",
"Okzitanisch":"genier febrier mars abril mai junh julh agost setembre octobre novembre decembre",
"Katalanisch":"gener febrer marc abril maig juny juliol agost setembre octubre novembre desembre",
"Italienisch":"gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre",
"Deutsch alt":"jenner hornung merz april mai brachet heuet augst herbstmonat weinmonat wintermonat christmonat",
"Hebräisch":"nisan iyyar sivan tammuz av elul tishri heshvan kislev tevet shevat adar",
"Arabisch (islam.)":"muharram safar rabialawwal rabialthani jumadaalula jumadaalakhira rajab shaban ramadan shawwal dhualqada dhualhijja",
"Tierkreis lat.":"aries taurus gemini cancer leo virgo libra scorpius sagittarius capricornus aquarius pisces",
"Planeten+Wochentage lat.":"saturnus iupiter mars sol venus mercurius luna dominica feria secunda tertia quarta"}
def bg(w):
    s="^"+w.replace(" ","_")+"$"; return {s[i:i+2] for i in range(len(s)-1)}
def sim(a,b): A,B=bg(a),bg(b); return len(A&B)/len(A|B)
def mat(xs): return [[sim(a,b) for b in xs] for a in xs]
def corr(M,N,perm):
    xs=[];ys=[]
    for i,j in itertools.combinations(range(12),2): xs.append(M[i][j]); ys.append(N[perm[i]][perm[j]])
    mx,my=statistics.mean(xs),statistics.mean(ys); sx=sum((x-mx)**2 for x in xs)**.5; sy=sum((y-my)**2 for y in ys)**.5
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/(sx*sy)
aligns=[[(s+d*i)%12 for i in range(12)] for s in range(12) for d in (1,-1)]
for variant,V in [("ganze Einträge",red),("nur erstes Wort",[r.split()[0] for r in red])]:
    M=mat(V); print(f"== Rote Namen ({variant})")
    for n,t in L.items():
        N=mat(t.split()); best=max(corr(M,N,a) for a in aligns)
        nul=[]
        for _ in range(300):
            p=list(range(12)); random.shuffle(p); nul.append(max(corr(M,N,[p[k] for k in a]) for a in aligns))
        pv=sum(x>=best for x in nul)/len(nul)
        print(f"   {n:24s} beste Übereinstimmung r={best:+.2f} | Zufallsreihenfolge Ø {statistics.mean(nul):+.2f} | p={pv:.2f}")
# innere Ähnlichkeit: wie stark ähneln sich die Namen innerhalb jeder Liste?
print("== Wie ähnlich sind die Namen einer Liste untereinander (Ø Bigramm-Jaccard)?")
allL=dict(L); allL["VOYNICH rot (erstes Wort)"]=" ".join(r.split()[0] for r in red)
for n,t in allL.items():
    xs=t.split(); print(f"   {n:26s} {statistics.mean(sim(a,b) for a,b in itertools.combinations(xs,2)):.3f}")
