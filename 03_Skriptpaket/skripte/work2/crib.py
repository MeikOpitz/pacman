import re,json,collections,math,random,statistics
exec(open("/home/claude/ca/split.py").read())
random.seed(4)
B="/home/claude/vdata/Voynich-public/R code/"
lat=re.findall(r"[a-z]+",open(B+"Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower().replace("j","i").replace("v","u"))
ita=re.findall(r"[a-z]+",open(B+"Historical_texts/original/Old Italian Rettorica.txt",errors="ignore").read().lower())
def lm(words):
    c3=collections.Counter();c2=collections.Counter()
    for w in words:
        s="^^"+w+"$"
        for i in range(len(s)-2): c3[s[i:i+3]]+=1; c2[s[i:i+2]]+=1
    def score(w):
        s="^^"+w+"$"; return statistics.mean(math.log((c3[s[i:i+3]]+0.1)/(c2[s[i:i+2]]+0.1*27)) for i in range(len(s)-2))
    return score
LMs={"lat":lm(lat),"rom":lm(ita)}
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)]
VC=collections.Counter(V)
red=["ykshy","ykecho","ey","shekchy","ykeody","dchetay","ykchy","chkchdar","ykar","lkshy","chky","ykees"]
lists={"Monate lat.":("ianuarius februarius martius aprilis maius iunius iulius augustus september october nouember december","lat"),
 "Tierkreis lat.":("aries taurus gemini cancer leo uirgo libra scorpius sagittarius capricornus aquarius pisces","lat"),
 "Monate okzit.":("genier febrier mars abril mai junh julh agost setembre octobre novembre decembre","rom")}
def solve(pairs):
    m={}; conf=0
    for vw,pw in pairs:
        s,e=split(vw,"vokal"); best=None
        for c in range(1,len(pw)):
            a,b=pw[:c],pw[c:]; sc=(m.get(("S",s))==a)+(m.get(("E",e))==b)-(("S",s) in m and m[("S",s)]!=a)-(("E",e) in m and m[("E",e)]!=b)
            if best is None or sc>best[0]: best=(sc,a,b)
        _,a,b=best
        for k,v in ((("S",s),a),(("E",e),b)):
            if k in m and m[k]!=v: conf+=1
            else: m[k]=v
    return m,conf
def evaluate(m,score):
    dec=[];tok=0
    for w,n in VC.items():
        s,e=split(w,"vokal")
        if ("S",s) in m and ("E",e) in m: dec.append((m[("S",s)]+m[("E",e)],n)); tok+=n
    if not dec: return -9,0
    return sum(score(d)*n for d,n in dec)/tok, tok/len(V)
for name,(txt,lmk) in lists.items():
    P=txt.split(); score=LMs[lmk]; vocab=lat if lmk=="lat" else ita
    res=[]
    for s in range(12):
        for d in (1,-1):
            order=[P[(s+d*i)%12] for i in range(12)]
            m,conf=solve(list(zip(red,order))); sc,cov=evaluate(m,score); res.append((sc,cov,conf,s,d,m))
    best=max(res,key=lambda r:r[0])
    nul=[]
    V2=[w for w in set(vocab) if 3<=len(w)<=12]
    for _ in range(300):
        order=[random.choice([w for w in V2 if abs(len(w)-len(p))<=1]) for p in P]
        m,conf=solve(list(zip(red,order))); nul.append(evaluate(m,score)[0])
    p=sum(x>=best[0] for x in nul)/len(nul)
    m=best[5]; ex=[(w,m[("S",split(w,'vokal')[0])]+m[("E",split(w,'vokal')[1])]) for w,_ in VC.most_common(400) if ("S",split(w,'vokal')[0]) in m and ("E",split(w,'vokal')[1]) in m][:8]
    print(f"== {name}: beste Lage Start {best[3]} Richtung {best[4]} | Sprachähnlichkeit {best[0]:.2f} | entziffert {100*best[1]:.1f}% der Wörter | Widersprüche {best[2]}")
    print(f"   Zufallswörter statt {name}: Ø {statistics.mean(nul):.2f}, beste Lage wäre bei p={p:.2f}")
    print("   Beispiele häufiger Wörter nach dieser Belegung:",ex)
