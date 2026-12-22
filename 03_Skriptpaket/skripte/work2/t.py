import json,re,math,collections
L=json.load(open("/home/claude/work/lines.json"))
lines=[[w for w in l[3] if re.fullmatch("[a-z]+",w)] for l in L]
def endk(w):
    for e in ("aiin","ain","dy","ey","y","ol","al","or","ar","l","r","m","s","n","o"):
        if w.endswith(e): return "-"+e
    return "-"+w[-1]
def startk(w):
    for s in ("qo","ch","sh","ok","ot","o","d","y","s","a","k","t","p","l","c"):
        if w.startswith(s): return s+"-"
    return w[0]+"-"
P=[(endk(a),startk(b)) for ws in lines for a,b in zip(ws,ws[1:])]
n=len(P);E=collections.Counter(a for a,b in P);S=collections.Counter(b for a,b in P);J=collections.Counter(P)
ends=[e for e,_ in E.most_common(8)];sts=[s for s,_ in S.most_common(8)]
print("Verhältnis beobachtet/erwartet (>1.5 = bevorzugt, <0.6 = gemieden)\n"+" "*7+"".join(f"{s:>6}" for s in sts))
for e in ends:
    print(f"{e:>6} "+"".join(f"{J[(e,s)]/(E[e]*S[s]/n):6.2f}" for s in sts))
def MI(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);j=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
def cross_within(wordlines):
    cross=[(a[-1],b[0]) for ws in wordlines for a,b in zip(ws,ws[1:])]
    within=[(w[i],w[i+1]) for ws in wordlines for w in ws for i in range(len(w)-1)]
    return MI(cross),MI(within)
print()
c,w=cross_within(lines); print(f"Voynich:   Info über Leerzeichen {c:.3f} Bit | innerhalb Wort {w:.3f} Bit | Verhältnis {c/w:.2f}")
B="/home/claude/vdata/Voynich-public/R code/Historical_texts/original/"
for nm,p in [("Latein","Secreta_Secretorum_LAT"),("Italienisch","Old Italian Rettorica.txt"),("Englisch","Secreta_Secretorum_ENG")]:
    t=open(B+p,errors="ignore").read().lower()
    wl=[re.findall("[a-z]+",ln) for ln in t.splitlines()]
    wl=[x for x in wl if len(x)>1]
    c,w=cross_within(wl); print(f"{nm:10s} Info über Leerzeichen {c:.3f} Bit | innerhalb Wort {w:.3f} Bit | Verhältnis {c/w:.2f}")
tim=open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower()
wl=[re.findall("[a-z]+",ln) for ln in tim.splitlines()];wl=[x for x in wl if len(x)>1]
c,w=cross_within(wl); print(f"{'Sinnlos-Gen':10s} Info über Leerzeichen {c:.3f} Bit | innerhalb Wort {w:.3f} Bit | Verhältnis {c/w:.2f}")
