import sys,random,collections,math,statistics as st
sys.path.insert(0,"/home/claude/dl7/markelov")
import voynich_scribe as V
J=lambda w:"".join(w)
params=V.Scribe.load_params(V.HERE/"data"/"ZL3b-n.params.json")
tl=V.Transcription.format(V.Transcription.load(V.HERE/"data"/"ZL3b-n.txt"))
hb=V.Transcription.select_bifolia(tl,language="A",scribe="1",section="H")
train=hb[0::2]; ex=V.Transcription.words_of(train)
ENDS=["aiin","ain","dy","ey","y","ol","or","ar","al","am"]
def end(w):
    for e in ENDS:
        if w.endswith(e): return "-"+e
    return "-sonst"
STARTS=["qo","q","ch","sh","cth","ckh","o","d","s","y","k","t","p","f","a"]
def start(w):
    for s in STARTS:
        if w.startswith(s): return ("qo" if s=="q" else s)+"-"
    return "sonst-"
def lifts(lines):
    c=collections.Counter(); ce=collections.Counter(); cs=collections.Counter(); n=0
    for l in lines:
        for a,b in zip(l,l[1:]):
            e,s=end(a),start(b); c[(e,s)]+=1; ce[e]+=1; cs[s]+=1; n+=1
    return c,ce,cs,n
def loglift(c,ce,cs,n,e,s):
    k=c[(e,s)]+0.5; exp=ce[e]*cs[s]/n+0.5
    return math.log2(k/exp), 1/math.log(2)*math.sqrt(1/k+1/exp)  # Naeherung des Standardfehlers
real=[[J(w) for w in l] for l in V.Transcription.lines_of(hb)]
R=lifts(real)
runs=[]
for s in range(1,21):
    L=[[J(w) for w in ws] for b in V.Scribe(ex,params,random.Random(s)).write(hb) for pg in b["pages"] for _,ws in pg["lines"]]
    runs.append(lifts(L))
cells=[]
for e in sorted(R[1]):
    for s in sorted(R[2]):
        expn=R[1][e]*R[2][s]/R[3]
        if expn<8: continue
        lr,se=loglift(*R,e,s)
        ml=[loglift(*r,e,s)[0] for r in runs]
        m,sd=st.mean(ml),st.pstdev(ml)
        z=(lr-m)/math.sqrt(se**2+sd**2)
        cells.append((z,e,s,R[0][(e,s)],expn,lr,m))
N=len(cells); print(f"{N} Zellen geprüft, Bonferroni-Schwelle |z|>{3.3 if N<60 else 3.5}")
cells.sort(key=lambda x:-abs(x[0]))
print(f"{'Endung':7s}{'Anfang':7s}{'beob.':>6s}{'erw.':>7s}  Manuskript   Abschreiber    z")
for z,e,s,k,expn,lr,m in cells[:18]:
    print(f"{e:7s}{s:7s}{k:6d}{expn:7.1f}  {2**lr:6.2f}x      {2**m:6.2f}x   {z:+5.1f}")
print("--- zusammengefasst")
def grp(R,E,S):
    c,ce,cs,n=R; k=sum(c[(e,s)] for e in E for s in S); ee=sum(ce[e] for e in E); ss=sum(cs[s] for s in S)
    return k, ee*ss/n
for name,E,S in [("Galgen k-/t- nach -y/-ey",["-y","-ey"],["k-","t-"]),
                 ("Galgen k-/t- nach -aiin/-or/-ar/-al/-ol/-dy",["-aiin","-or","-ar","-al","-ol","-dy"],["k-","t-"]),
                 ("qo- nach -y/-ey/-dy",["-y","-ey","-dy"],["qo-"]),
                 ("qo- nach -aiin/-or/-ar/-al/-ol",["-aiin","-or","-ar","-al","-ol"],["qo-"])]:
    k,e=grp(R,E,S); mr=[grp(r,E,S) for r in runs]; ml=[a/b for a,b in mr]
    lr=k/e; m,sd=st.mean(ml),st.pstdev(ml)
    se=lr*math.sqrt(1/k)
    print(f"{name:48s} Manuskript {k:4d}/{e:6.1f} = {lr:.2f}x | Abschreiber {m:.2f}x ± {sd:.2f} | z={(lr-m)/math.sqrt(se**2+sd**2):+.1f}")
print("--- getrennt nach Hälften (Bögen 1,3,5… gegen 2,4,6…)")
for nm,part in [("Hälfte A",hb[0::2]),("Hälfte B",hb[1::2])]:
    RR=lifts([[J(w) for w in l] for l in V.Transcription.lines_of(part)])
    for name,E,S in [("k-/t- nach -y/-ey",["-y","-ey"],["k-","t-"]),("k-/t- nach -aiin/-or/-ar/-al/-ol/-dy",["-aiin","-or","-ar","-al","-ol","-dy"],["k-","t-"]),("qo- nach -ol",["-ol"],["qo-"])]:
        k,e=grp(RR,E,S); print(f"  {nm} {name:38s} {k:4d}/{e:6.1f} = {k/e:.2f}x")
