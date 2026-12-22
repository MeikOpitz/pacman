import json,re,collections,math,random
random.seed(1)
exec(open("/home/claude/ca/split.py").read())
V=json.load(open("/home/claude/work/lines.json"))
vw=[w for f,lg,s,ws in V for w in ws if re.fullmatch("[a-z]+",w)][:28784]
nb=json.load(open("/home/claude/ca/synth.json"))["words"]
nc=json.load(open("nctx_1.5_5.json"))[:28784]
ts=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:28784]
G=json.load(open("gen.json")); gw=[w for f,lg,s,ws in G for w in ws][:28784]
B="/home/claude/vdata/Voynich-public/R code/Historical_texts/original/"
def MI(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);j=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
def excess(pairs,reps=5):
    xs=[x for x,_ in pairs];ys=[y for _,y in pairs]; base=[]
    for _ in range(reps):
        random.shuffle(ys); base.append(MI(list(zip(xs,ys))))
    return MI(pairs)-sum(base)/reps
for name,W in [("Voynich",vw),("Naibbe original",nb),("Naibbe + Anschluss",nc),("Unsinn Timm",ts),("Unsinn eigener Gen.",gw)]:
    sp=[split(w,"vokal") for w in W]
    within=[(p,s) for p,s in sp if s]
    across=[(sp[i][1] or sp[i][0], sp[i+1][0]) for i in range(len(sp)-1)]
    a=excess(within); b=excess(across)
    print(f"{name:22s} innerhalb Wort (Vorsilbe→Endung) {a:.3f} | über Wortgrenze (Endung→nächste Vorsilbe) {b:.3f} | Verhältnis {b/a:.2f}")
d=json.load(open("/home/claude/ca/synth.json"))
sp=[tuple(x) for x in d["splits"]]
within=[(p,s) for p,s in sp if s]
across=[(sp[i][1] or sp[i][0], sp[i+1][0]) for i in range(len(sp)-1)]
a=excess(within); b=excess(across)
print(f"{'Naibbe WAHRE Zerlegung':22s} innerhalb Wort {a:.3f} | über Wortgrenze {b:.3f} | Verhältnis {b/a:.2f}")
# Voynich: how much of within-word dependence is carried by the most frequent 130 types?
c=collections.Counter(vw); top=set(w for w,_ in c.most_common(130))
spv=[split(w,"vokal") for w in vw if w not in top]
print(f"{'Voynich ohne Top-130':22s} innerhalb Wort {excess([(p,s) for p,s in spv if s]):.3f}")
spn=[split(w,"vokal") for w in nb if w not in set(x for x,_ in collections.Counter(nb).most_common(130))]
print(f"{'Naibbe ohne Top-130':22s} innerhalb Wort {excess([(p,s) for p,s in spn if s]):.3f}")
