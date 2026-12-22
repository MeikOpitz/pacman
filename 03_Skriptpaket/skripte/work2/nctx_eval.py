import json,re,math,statistics,collections
exec(open("lineup.py").read().split("res={}")[0])
res=json.load(open("lineup2.json"))
keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
langs=[n for n in res if n.isascii() and n not in("VOYNICH","NAIBBE (Latein, Plinius)","TIMM-GENERATOR")]
sd={k:statistics.pstdev(res[n][k] for n in langs) for k in keys}
def mk9(ws): return [[f"p{i//300}","A","H",ws[i:i+9]] for i in range(0,len(ws),9)]
def qrate(lines,end):
    ev=[b.startswith("q") for l in lines for a,b in zip(l,l[1:]) if a.endswith(end) and (b.startswith("o") or b.startswith("qo"))]
    return 100*sum(ev)/max(1,len(ev))
V=json.load(open("/home/claude/work/lines.json")); Vl=[[w for w in ws if re.fullmatch("[a-z]+",w)] for f,lg,s,ws in V]
print(f"{'':28s}"+"".join(f"{k:>11s}" for k in keys)+f"{'q n.-dy':>9s}{'q n.-ar':>9s}{'Abstand':>9s}")
print(f"{'VOYNICH':28s}"+"".join(f"{res['VOYNICH'][k]:11.3f}" for k in keys)+f"{qrate(Vl,'dy'):9.0f}{qrate(Vl,'ar'):9.0f}")
for lam,K in [("0",1),("1.5",5),("2",6)]:
    ws=json.load(open(f"nctx_{lam}.0_{K}.json" if "." not in lam else f"nctx_{lam}_{K}.json"))
    D=mk9(ws); m=light(D); lines=[l[3] for l in D]
    dist=math.sqrt(sum(((m[k]-res['VOYNICH'][k])/sd[k])**2 for k in keys))
    nm=f"Naibbe Latein λ={lam} (K={K})" if lam!="0" else "Naibbe Latein original"
    print(f"{nm:28s}"+"".join(f"{m[k]:11.3f}" for k in keys)+f"{qrate(lines,'dy'):9.0f}{qrate(lines,'ar'):9.0f}{dist:9.2f}")
