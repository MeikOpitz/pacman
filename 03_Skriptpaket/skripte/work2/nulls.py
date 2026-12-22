import json,re,math,statistics,collections,random
random.seed(6)
src=open("seg.py").read(); exec(src[:src.index("PUA=")])
C=collections.Counter(w for a,b,c,ws in V for w in ws); top=set(w for w,_ in C.most_common(10))
F={"Original":lambda ws:ws,
 "ohne q-Wörter":lambda ws:[w for w in ws if not w.startswith("q")],
 "ohne Wörter auf -dy":lambda ws:[w for w in ws if not w.endswith("dy")],
 "ohne Wörter mit o-Anfang":lambda ws:[w for w in ws if not w.startswith("o")],
 "nur jedes 2. Wort (gerade)":lambda ws:ws[0::2],
 "nur jedes 2. Wort (ungerade)":lambda ws:ws[1::2],
 "ohne die 10 häufigsten Wörter":lambda ws:[w for w in ws if w not in top],
 "nur Wörter mit Galgenzeichen":lambda ws:[w for w in ws if re.search("[ktpf]",w)],
 "ohne Wörter mit Galgenzeichen":lambda ws:[w for w in ws if not re.search("[ktpf]",w)]}
print(f"{'Filter':32s} {'übrig':>6s} {'Wortlänge':>9s} {'H2':>5s} {'Typ/Tok':>7s} {'Leerz.':>6s} | Abstand nächste Sprache | Zufallslöschung gleicher Menge")
for n,f in F.items():
    D=[[a,b,c,f(ws)] for a,b,c,ws in V]; D=[x for x in D if x[3]]
    frac=sum(len(x[3]) for x in D)/sum(len(x[3]) for x in V)
    m=light(D); b,d=near(m)
    R=[[a,b2,c,[w for w in ws if random.random()<frac]] for a,b2,c,ws in V]; R=[x for x in R if x[3]]
    mr=light(R); br,dr=near(mr)
    print(f"{n:32s} {100*frac:5.0f}% {m['Wortlänge']:9.2f} {m['H2']:5.2f} {m['Typen/Token']:7.3f} {m['Leerzeichen']:6.3f} | {b} {d:.2f} | {dr:.2f}")
