import json,re,collections,math
V=json.load(open("/home/claude/work/lines.json"))
vw=[w for f,lg,s,ws in V for w in ws if re.fullmatch("[a-z]+",w)][:28784]
nb=json.load(open("/home/claude/ca/synth.json"))["words"]
ts=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:28784]
nc=json.load(open("nctx_1.5_5.json"))[:28784]
for name,W in [("Voynich",vw),("Naibbe original",nb),("Naibbe + Anschluss",nc),("Unsinn Timm",ts)]:
    c=collections.Counter(W); n=len(W); fr=sorted(c.values(),reverse=True)
    cov=lambda k: 100*sum(fr[:k])/n
    # biggest relative gap between consecutive ranks 50..300
    gaps=[(fr[i]/fr[i+1],i+1) for i in range(40,300) if fr[i+1]>0]
    g=max(gaps)
    print(f"{name:20s} Top50 {cov(50):4.1f}% | Top130 {cov(130):4.1f}% | Top300 {cov(300):4.1f}% | Formen mit ≥30× {sum(v>=30 for v in fr):4d} | größter Sprung Rang 40–300: ×{g[0]:.2f} bei Rang {g[1]} | Häufigkeit Rang 100/150/200: {fr[99]}/{fr[149]}/{fr[199]}")
