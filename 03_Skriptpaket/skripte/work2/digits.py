import re,json,collections,math,random,statistics
exec(open("/home/claude/ca/split.py").read())
random.seed(5)
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)]
def mi_corr(pairs):
    def mi(p):
        a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);j=collections.Counter(p);n=len(p)
        return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
    xs=[x for x,_ in pairs]; ys=[y for _,y in pairs]; r=[]
    for _ in range(10): random.shuffle(ys); r.append(mi(list(zip(xs,ys))))
    return mi(pairs)-statistics.mean(r)
def analyse(name,pairs,topn=15):
    a=collections.Counter(x for x,_ in pairs); b=collections.Counter(y for _,y in pairs)
    TA=[x for x,_ in a.most_common(topn)]; TB=[y for y,_ in b.most_common(topn)]
    seen=set(pairs); cov=sum((x,y) in seen for x in TA for y in TB)/(topn*topn)
    # erwartete Abdeckung bei Unabhängigkeit
    n=len(pairs); fa={x:a[x]/n for x in TA}; fb={y:b[y]/n for y in TB}
    exp=statistics.mean(1-(1-fa[x]*fb[y])**n for x in TA for y in TB)
    print(f"{name:40s} Stamm-Endung-Abhängigkeit {mi_corr(pairs):.3f} Bit | Kombinationen der 15 häufigsten Stämme×Endungen belegt: {100*cov:.0f}% (bei freier Kombination erwartet {100*exp:.0f}%)")
vp=[split(w,"vokal") for w in V]; vp=[(p,s) for p,s in vp if s]
analyse("Voynich (Stamm | Endung)",vp)
# Simulation: Zahlencodebuch. 999 häufigste lateinische Wörter, Codenummer = alphabetische Position (Codebuch nach ABC sortiert)
B="/home/claude/vdata/Voynich-public/R code/"
lat=re.findall(r"[a-z]+",open(B+"Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower())
top=[w for w,_ in collections.Counter(lat).most_common(999)]
for lab,order in [("Zahlencodebuch alphabetisch",sorted(top)),("Zahlencodebuch nach Häufigkeit",top)]:
    num={w:i+1 for i,w in enumerate(order)}
    pairs=[(num[w]//10,num[w]%10) for w in lat if w in num][:30000]
    analyse(lab+" (Zehner | Einer)",pairs,10)
# Latein selbst: Stamm | Endung (letzte 2 Buchstaben)
analyse("Latein (Wortanfang | letzte 2 Buchst.)",[(w[:-2],w[-2:]) for w in lat if len(w)>3][:30000])
