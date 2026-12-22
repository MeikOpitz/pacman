import json,re,math,statistics,collections
src=open("lineup.py").read(); exec(src[:src.index("res={}")])
res=json.load(open("lineup2.json")); keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
Lg={n:r for n,r in res.items() if not n.isupper() and "NAIBBE" not in n}
sd={k:statistics.pstdev(r[k] for r in Lg.values()) for k in keys}
mu={k:statistics.mean(r[k] for r in Lg.values()) for k in keys}
def near(m):
    d={n:math.sqrt(sum(((r[k]-m[k])/sd[k])**2 for k in keys)) for n,r in Lg.items()}
    b=min(d,key=d.get); return b,d[b]
V=json.load(open("/home/claude/work/lines.json")); V=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in V]
PUA=iter(chr(c) for c in range(0x4E00,0x9FFF))
def mk(units):
    units=sorted(units,key=len,reverse=True); m={u:next(PUA) for u in units}
    rx=re.compile("|".join(map(re.escape,units)))
    return lambda w: rx.sub(lambda x:m[x.group()],w)
G=["cth","ckh","cph","cfh","ch","sh"]
segs={"EVA roh":[],
 "ch/sh/Galgen-Bänke als 1 Zeichen":G,
 "+ aiin/ain/iin/in als 1":G+["aiiin","aiin","ain","iin","in","iir","ir"],
 "+ ee, dy, qo, ok/ot als 1":G+["aiiin","aiin","ain","iin","in","iir","ir","eee","ee","dy","qo","ok","ot"],
 "+ ol/or/al/ar/am als 1 (Silben)":G+["aiiin","aiin","ain","iin","in","iir","ir","eee","ee","dy","qo","ok","ot","ol","or","al","ar","am","ey","edy"]}
print(f"{'Einteilung':38s} {'Zeichen':>7s} {'Wortlänge':>9s} {'H2':>5s} {'Typ/Tok':>7s} {'Wortfolge':>9s} | nächste Sprache")
for n,u in segs.items():
    f=mk(u) if u else (lambda w:w)
    D=[[a,b,c,[f(w) for w in ws]] for a,b,c,ws in V]
    m=light(D); b,d=near(m); al=len(set("".join(w for x in D for w in x[3])))
    print(f"{n:38s} {al:7d} {m['Wortlänge']:9.2f} {m['H2']:5.2f} {m['Typen/Token']:7.3f} {m['Wortfolge']:9.3f} | {b} ({d:.2f})")
print("Sprachen: H2 Ø",round(mu['H2'],2),"Wortlänge Ø",round(mu['Wortlänge'],2))
