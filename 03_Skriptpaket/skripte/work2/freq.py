import re,json,collections,math,random,statistics
random.seed(7)
B="/home/claude/vdata/Voynich-public/R code/"
def words(p): return re.findall(r"[a-z]+",open(B+p,errors="ignore").read().lower())
LAT=[w.replace("j","i").replace("v","u").replace("k","c").replace("w","u").replace("y","i").replace("z","s") for w in words("Historical_texts/original/Secreta_Secretorum_LAT")]
ITA=words("Historical_texts/original/Old Italian Rettorica.txt")
def lm(ws):
    c3=collections.Counter();c2=collections.Counter()
    for w in ws:
        s="^^"+w+"$"
        for i in range(len(s)-2): c3[s[i:i+3]]+=1;c2[s[i:i+2]]+=1
    return lambda s3: math.log((c3[s3]+0.05)/(c2[s3[:2]]+0.05*30))
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)]
TX={"Voynich":V[:15000],"Generator (Unsinn)":words("Gibberish_texts/TimmSchinner")[:15000],
    "Naibbe (verschl. Latein)":json.load(open("homo_4_0.3.json"))[:15000]}
def run(name,ws,ref,tag):
    score3=lm(ref); refL=[c for c,_ in collections.Counter("".join(ref)).most_common()]
    gl=[c for c,_ in collections.Counter("".join(ws)).most_common()]
    m={g:(refL[i] if i<len(refL) else refL[-1]) for i,g in enumerate(gl)}
    tri=collections.Counter()
    for w in ws:
        s="^^"+w+"$"
        for i in range(len(s)-2): tri[s[i:i+3]]+=1
    def sc(m):
        tot=0;n=0
        for t,c in tri.items():
            d="".join(m.get(x,x) for x in t); tot+=c*score3(d); n+=c
        return tot/n
    s0=sc(m); best=dict(m); bs=s0; cur=dict(m); cs=s0; T=0.05
    keys=list(m)
    for it in range(2500):
        a,b=random.sample(keys,2); new=dict(cur); new[a],new[b]=cur[b],cur[a]
        # gelegentlich Buchstabe neu wählen (homophone Zuordnung erlaubt)
        if random.random()<0.3: new[a]=random.choice(refL[:22])
        ns=sc(new)
        if ns>cs or random.random()<math.exp((ns-cs)/T): cur,cs=new,ns
        if cs>bs: best,bs=dict(cur),cs
        T*=0.9985
    dec=lambda w:"".join(best.get(x,x) for x in w)
    sample=" ".join(dec(w) for w in ws[:14])
    print(f"{name:26s} [{tag}] Häufigkeits-Zuordnung {s0:.2f} -> nach Optimierung {bs:.2f} | Beispiel: {sample}")
    return bs
LL=lm(LAT); real=statistics.mean(LL(("^^"+w+"$")[i:i+3]) for w in LAT[20000:23000] for i in range(len(w)+1))
print(f"Echtes Latein erreicht {real:.2f}")
for tag,ref in [("Latein",LAT),("Italienisch",ITA)]:
    for n,ws in TX.items(): run(n,ws,ref,tag)
