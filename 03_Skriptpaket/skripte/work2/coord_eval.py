import json,re,math,statistics,collections,random
exec(open("finger2.py").read().split("for name,W in")[0])
excess_mi=excess
exec(open("lineup.py").read().split("res={}")[0])
res=json.load(open("lineup2.json"))
keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
langs=[n for n in res if n not in("VOYNICH","NAIBBE (Latein, Plinius)","TIMM-GENERATOR")]
sd={k:statistics.pstdev(res[n][k] for n in langs) for k in keys}
def mk9(ws): return [[f"p{i//300}","A","H",ws[i:i+9]] for i in range(0,len(ws),9)]
def qrate(W,end):
    ev=[b.startswith("q") for a,b in zip(W,W[1:]) if a.endswith(end) and (b.startswith("o") or b.startswith("qo"))]
    return 100*sum(ev)/max(1,len(ev))
rows=[("VOYNICH",vw),("Naibbe 4x, Einzel 30%",json.load(open("homo_4_0.3.json"))),("Koord. Buchstaben 5x5",json.load(open("coord_3458.json"))),("Koord. Silben, 2 Formen",json.load(open("coord_8647.json"))),("Koord. Silben, 3 Formen",json.load(open("coord_442.json"))),("Koord. Silben, 4 Formen",json.load(open("coord_9767.json")))]
print(f"{'':28s} {'H2':>6s} {'T/T':>6s} {'Wortf.':>7s} {'Leerz.':>7s} {'innen':>6s} {'über':>6s} {'q-dy/ar':>9s} {'Abst.':>6s}")
for n,W in rows:
    m=light(mk9(W[:37000])) if n!="VOYNICH" else res["VOYNICH"]
    sp=[split(w,"vokal") for w in W[:28784]]
    a=excess_mi([(p,s) for p,s in sp if s]); b=excess_mi([(sp[i][1] or sp[i][0],sp[i+1][0]) for i in range(len(sp)-1)])
    dist=math.sqrt(sum(((m[k]-res['VOYNICH'][k])/sd[k])**2 for k in keys))
    print(f"{n:28s} {m['H2']:6.2f} {m['Typen/Token']:6.3f} {m['Wortfolge']:7.3f} {m['Leerzeichen']:7.3f} {a:6.3f} {b:6.3f} {qrate(W,'dy'):4.0f}/{qrate(W,'ar'):<4.0f} {dist:6.2f}")
