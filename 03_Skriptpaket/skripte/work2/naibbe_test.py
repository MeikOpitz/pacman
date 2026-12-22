import re,json,math,statistics,collections
exec(open("lineup.py").read().split("res={}")[0])
res=json.load(open("lineup.json"))
def lines_from(path):
    raw=[l.split() for l in open(path,errors="ignore").read().splitlines() if l.strip()]
    ws=[w for l in raw for w in l if re.fullmatch("[a-z]+",w)]
    avg=sum(len(l) for l in raw)/len(raw)
    return ws,avg
nb,avg=lines_from("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt")
print("Naibbe-Wörter:",len(nb),"Ø Wörter/Zeile in Datei:",round(avg,1))
def mk8(ws): return [[f"p{i//300}","A","H",ws[i:i+9]] for i in range(0,len(ws),9)]
res["NAIBBE (Latein, Plinius)"]=light(mk8(nb[:37000]))
ts=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:37000]
res["TIMM-GENERATOR"]=light(mk8(ts))
keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
langs=[n for n in res if n not in("VOYNICH","NAIBBE (Latein, Plinius)","TIMM-GENERATOR")]
sd={k:statistics.pstdev(res[n][k] for n in langs) for k in keys}
d=lambda a,b: math.sqrt(sum(((res[a][k]-res[b][k])/sd[k])**2 for k in keys))
print(f"{'':26s}"+"".join(f"{k:>12s}" for k in keys)+f"{'Abst. Voynich':>15s}")
for n in ["VOYNICH","NAIBBE (Latein, Plinius)","TIMM-GENERATOR","Latin","Italian"]:
    print(f"{n:26s}"+"".join(f"{res[n][k]:12.3f}" for k in keys)+(f"{d(n,'VOYNICH'):15.2f}" if n!="VOYNICH" else ""))
best=min(langs,key=lambda b:d('VOYNICH',b)); print("nächste echte Sprache:",best,round(d('VOYNICH',best),2))
# q-rule & q in Naibbe
lines=[nb[i:i+9] for i in range(0,len(nb),9)]
def qrate(end):
    ev=[b.startswith("q") for l in lines for a,b in zip(l,l[1:]) if a.endswith(end) and (b.startswith("o") or b.startswith("qo"))]
    return 100*sum(ev)/max(1,len(ev))
print(f"Naibbe: q nach -dy {qrate('dy'):.0f}% | q nach -ar {qrate('ar'):.0f}%   (Voynich: 62% / 15%)")
json.dump(res,open("lineup2.json","w"))
