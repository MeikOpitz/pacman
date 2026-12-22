import sys,random,math,collections,statistics as st
sys.path.insert(0,"/home/claude/dl7/markelov"); sys.path.insert(0,"/home/claude/ca")
import voynich_scribe as V
from split import split
P=V.HERE/"data"/"ZL3b-n.txt"
params=V.Scribe.load_params(V.HERE/"data"/"ZL3b-n.params.json")
tl=V.Transcription.format(V.Transcription.load(P))
hb=V.Transcription.select_bifolia(tl,language="A",scribe="1",section="H")
train,test=hb[0::2],hb[1::2]; ex=V.Transcription.words_of(train[:1])
def J(w): return w if isinstance(w,str) else "".join(w)
def lines_real(bif): return [[J(w) for w in l] for l in V.Transcription.lines_of(bif)]
def lines_gen(seed):
    out=[]
    for b in V.Scribe(ex,params,random.Random(seed)).write(test):
        for pg in b["pages"]:
            for ps,ws in pg["lines"]: out.append([J(w) for w in ws])
    return out
END=["aiin","ain","dy","ey","y","ol","or","ar","al"]
def end(w):
    for e in END:
        if w.endswith(e): return e
    return "x"
def nxt(w): return "q" if w.startswith("q") else w[:1]
def mi(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);c=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def metrics(L,rng):
    pairs=[(end(l[i]),nxt(l[i+1])) for l in L for i in range(len(l)-1)]
    sh=[]
    for _ in range(10):
        LL=[l[:] for l in L]; [rng.shuffle(l) for l in LL]
        sh.append(mi([(end(l[i]),nxt(l[i+1])) for l in LL for i in range(len(l)-1)]))
    coup=mi(pairs)-st.mean(sh)
    q=collections.defaultdict(lambda:[0,0])
    for x,y in pairs: q[x][0]+=y=="q"; q[x][1]+=1
    qr={e:q[e][0]/max(1,q[e][1]) for e in ["dy","y","ol","aiin","or"]}
    W=[w for l in L for w in l]
    # Stamm x Endung: Anteil gesperrter Kombinationen unter haeufigen Staemmen/Endungen
    sp=[split(w,"vokal") for w in W]
    S=collections.Counter(s for s,e in sp);E=collections.Counter(e for s,e in sp);C=collections.Counter(sp)
    ts=[s for s,_ in S.most_common(15)]; te=[e for e,_ in E.most_common(15)]
    n=len(W);blocked=0;tot=0
    for s in ts:
        for e in te:
            exp=S[s]*E[e]/n
            if exp>=3: tot+=1; blocked+= C[(s,e)]==0
    hap=sum(1 for v in collections.Counter(W).values() if v==1)/len(set(W))
    return dict(coup=coup,qdy=qr["dy"],qy=qr["y"],qol=qr["ol"],qaiin=qr["aiin"],blocked=blocked/max(1,tot),hapax=hap)
rng=random.Random(9)
R=metrics(lines_real(test),rng)
G=[metrics(lines_gen(s),rng) for s in range(1,21)]
print(f"Testteil: {sum(len(l) for l in lines_real(test))} Wörter (Kräuter, Sprache A, Schreiber 1)")
for k in R:
    v=[g[k] for g in G]; m,sd=st.mean(v),st.pstdev(v)
    print(f"{k:8s} Manuskript {R[k]:.3f}  Verfahren {m:.3f} ± {sd:.3f}  z={(m-R[k])/sd if sd else float('nan'):+.1f}")
print("--- Wortanfänge (Anteil)")
def starts(L):
    W=[w for l in L for w in l]; c=collections.Counter(nxt(w) if not w.startswith("q") else "q" for w in W); n=len(W)
    return {k:c[k]/n for k in ["q","o","d","c","s","y","k","t","p"]}
r=starts(lines_real(test)); g=[starts(lines_gen(s)) for s in range(1,11)]
for k in r: print(f"  {k}: Manuskript {r[k]:.3f}  Verfahren {st.mean(x[k] for x in g):.3f}")
ex_q=sum(1 for w in ex if J(w).startswith("q"))/len(ex); print("q-Anteil im Vorlage-Bogen f1+f8:",round(ex_q,3))
print("Beispiel Verfahren:", " ".join(lines_gen(3)[5]))
