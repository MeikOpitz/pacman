import json,re,math,statistics
exec(open("lineup.py").read().split("res={}")[0])
res=json.load(open("lineup.json"))
keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
langs=[n for n in res if n!="VOYNICH"]
sd={k:statistics.pstdev(res[n][k] for n in langs) for k in keys}
V=json.load(open("/home/claude/work/lines.json")); V=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in V]
def norm(w,lv):
    if lv>=1: w=re.sub(r"^q","",w)
    if lv>=2: w=w.replace("sh","ch")
    if lv>=3: w=re.sub("e+","e",w)
    if lv>=4: w=w.replace("aiin","ain").replace("aiiin","ain")
    if lv>=5: w=re.sub(r"(?<=.)t","k",w)          # k/t gallows
    if lv>=6: w=re.sub(r"a(?=[rl]$)","o",w)        # ar->or, al->ol
    return w or "o"
labs=["original","q weg","+ ch=sh","+ e-Ketten","+ ain=aiin","+ k=t","+ ar=or, al=ol"]
print(f"{'':22s}"+"".join(f"{k:>11s}" for k in keys)+f"{'Abstand':>9s}{'nächste Sprache':>20s}")
for lv,lab in enumerate(labs):
    D=[[f,lg,s,[norm(w,lv) for w in ws]] for f,lg,s,ws in V]
    m=light(D)
    ds={n:math.sqrt(sum(((m[k]-res[n][k])/sd[k])**2 for k in keys)) for n in langs}
    b=min(ds,key=ds.get)
    print(f"{lab:22s}"+"".join(f"{m[k]:11.3f}" for k in keys)+f"{ds[b]:9.2f}{b:>20s}",flush=True)
