import re,collections,math,random,statistics
random.seed(1)
exec(open("img.py").read().split("pages=[f for f")[0])
def prof(ws):
    c=collections.Counter()
    for w in ws:
        s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
def cos(a,b): return sum(a[k]*b.get(k,0) for k in a)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
def jac(a,b): A=set(a);B=set(b); return len(A&B)/len(A|B)
quires={1:range(1,9),3:range(17,25),4:range(25,33),5:range(33,41),6:range(41,49),7:range(49,57)}
rows=[]
for q,r in quires.items():
    L=list(r)
    for k in range(3):   # non-central bifolia
        a,b=L[k],L[7-k]
        av,br,fr=f"f{a}v",f"f{b}r",f"f{a+1}r"
        if not(text[av] and text[br] and text[fr]): continue
        same=meta[av]["H"]==meta[fr]["H"]
        rows.append((q,a,b,cos(prof(text[av]),prof(text[br])),cos(prof(text[av]),prof(text[fr])),jac(text[av],text[br]),jac(text[av],text[fr]),same,meta[av]["H"],meta[fr]["H"]))
print("Bifolium  Seite→Gegenblatt  Seite→heutige Nachbarseite  (Zeichen | Wortschatz)  Schreiber")
for q,a,b,c1,c2,j1,j2,same,h1,h2 in rows:
    print(f"  {a}|{b:<3d}  f{a}v→f{b}r {c1:.3f}|{j1:.3f}   f{a}v→f{a+1}r {c2:.3f}|{j2:.3f}   {h1}/{h2}")
for lab,sel in [("alle",lambda r:True),("nur gleicher Schreiber bei Nachbarseite",lambda r:r[7])]:
    R=[r for r in rows if sel(r)]
    d=[r[3]-r[4] for r in R]; dj=[r[5]-r[6] for r in R]
    win=sum(x>0 for x in d)
    # sign test p
    n=len(d); p=sum(math.comb(n,k) for k in range(win,n+1))/2**n
    print(f"\n{lab}: n={n} | Gegenblatt ähnlicher in {win} von {n} Fällen (Vorzeichentest p={p:.3f}) | Ø Vorsprung Zeichen {statistics.mean(d):+.3f}, Wortschatz {statistics.mean(dj):+.3f}")
