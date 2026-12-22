import re,json,collections,math,random,statistics
exec(open("/home/claude/ca/split.py").read())
random.seed(2)
B="/home/claude/vdata/Voynich-public/R code/"
def rd(p,n=37000): return re.findall(r"[a-zäöüß]+",open(p,errors="ignore").read().lower())[:n]
def bible(n):
    x=open(f"/home/claude/dl5/bible-corpus/bibles/{n}.xml",errors="ignore").read()
    return re.findall(r"[a-zäöüß]+"," ".join(re.findall(r"<seg[^>]*>(.*?)</seg>",x,re.S)).lower())[:37000]
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)]
def onset(w):  # Anlaut-Konsonanten | Rest ab erstem Vokal
    m=re.match(r"^([^aeiouyäöü]*)(.*)$",w); return m.group(1),m.group(2)
T={"Voynich (Stamm|Endung)":[split(w,"vokal") for w in V],
   "Naibbe (verschlüsselt)":[split(w,"vokal") for w in json.load(open("homo_4_0.3.json"))[:37000]],
   "Timm-Generator":[split(w,"vokal") for w in rd(B+"Gibberish_texts/TimmSchinner")],
   "Latein (Anlaut|Rest)":[onset(w) for w in rd(B+"Historical_texts/original/Secreta_Secretorum_LAT")],
   "Italienisch (Anlaut|Rest)":[onset(w) for w in rd(B+"Historical_texts/original/Old Italian Rettorica.txt")],
   "Deutsch Bibel (Anlaut|Rest)":[onset(w) for w in bible("German")],
   "Latein (Wortanfang|Endung 2 Buchst.)":[(w[:-2],w[-2:]) for w in rd(B+"Historical_texts/original/Secreta_Secretorum_LAT") if len(w)>3]}
def mi(p):
    a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);j=collections.Counter(p);n=len(p)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
def stats(pairs):
    pairs=[(p,s) for p,s in pairs if s and p]
    xs=[x for x,_ in pairs]; ys=[y for _,y in pairs]; r=[]
    for _ in range(5): random.shuffle(ys); r.append(mi(list(zip(xs,ys))))
    m=mi(pairs)-statistics.mean(r)
    a=collections.Counter(x for x,_ in pairs); b=collections.Counter(y for _,y in pairs); j=collections.Counter(pairs); n=len(pairs)
    S=[x for x,_ in a.most_common(25)]; E=[y for y,_ in b.most_common(30)]
    sub=sum(j[(s,e)] for s in S for e in E); rs={s:sum(j[(s,e)] for e in E) for s in S}; cs={e:sum(j[(s,e)] for s in S) for e in E}
    cells=[(s,e) for s in S for e in E]; ex={c:rs[c[0]]*cs[c[1]]/sub for c in cells}
    zeros=sum(1 for c in cells if j[c]==0 and ex[c]>=10); big=sum(1 for c in cells if ex[c]>=10)
    cov=sum(j[c]>0 for c in cells)/len(cells)
    return m,zeros,big,cov
print(f"{'':38s} {'Abhängigkeit':>12s} {'gesperrte Felder':>18s} {'belegt':>7s}")
for k,p in T.items():
    m,z,bg,c=stats(p); print(f"{k:38s} {m:10.2f} Bit {z:5d} von {bg:4d} ({100*z/max(bg,1):4.1f}%) {100*c:6.0f}%")
print("\nFairer Vergleich: Anlaut/Stamm × die ersten 2 Zeichen danach (gleich große Inventare)")
T2={k:[(p,s[:2]) for p,s in v] for k,v in T.items() if "Endung 2" not in k}
for k,p in T2.items():
    m,z,bg,c=stats(p); print(f"{k:38s} {m:10.2f} Bit {z:5d} von {bg:4d} ({100*z/max(bg,1):4.1f}%) {100*c:6.0f}%")
