import json,re,collections,math,glob
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)][:37000]
B="/home/claude/vdata/Voynich-public/R code/"
def rd(p): return re.findall(r"[a-z]+",open(B+p,errors="ignore").read().lower())[:37000]
T={"VOYNICH":V,"Nomenklator-Modell (Runde 34)":json.load(open("mix_3000_2_0.25_L3.0.json"))[:37000],
   "Naibbe 4 Formen":json.load(open("homo_4_0.3.json"))[:37000],"Timm-Generator":rd("Gibberish_texts/TimmSchinner"),
   "Latein (Secreta)":rd("Historical_texts/original/Secreta_Secretorum_LAT")}
def ed1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    s,l=(a,b) if len(a)<len(b) else (b,a)
    return any(l[:i]+l[i+1:]==s for i in range(len(l)))
def m(W):
    C=collections.Counter(W); n=len(W)
    L=collections.Counter(min(len(w),12) for w in W)
    return {"Einmal-Wörter":sum(1 for v in C.values() if v==1)/len(C),"Top-10-Anteil":sum(v for _,v in C.most_common(10))/n,
            "Wortlängen":[L[k]/n for k in range(1,13)],"Wiederholung":sum(a==b for a,b in zip(W,W[1:]))/n,
            "Fast-Wiederholung":sum(ed1(a,b) for a,b in zip(W,W[1:]))/n}
def js(p,q):
    r=0
    for a,b in zip(p,q):
        mm=(a+b)/2
        if a>0: r+=0.5*a*math.log2(a/mm)
        if b>0: r+=0.5*b*math.log2(b/mm)
    return r
M={k:m(W) for k,W in T.items()}; v=M["VOYNICH"]
print(f"{'':30s} {'Einmal':>7s} {'Top10':>7s} {'Wdh.':>6s} {'Fast-Wdh.':>9s} {'Längen-Abst.':>12s}")
for k,x in M.items():
    print(f"{k:30s} {x['Einmal-Wörter']:7.3f} {x['Top-10-Anteil']:7.3f} {100*x['Wiederholung']:5.2f}% {100*x['Fast-Wiederholung']:8.2f}% {js(x['Wortlängen'],v['Wortlängen']):12.4f}")
