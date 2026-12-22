import sys,random,collections,statistics as st
sys.path.insert(0,"/home/claude/dl7/markelov")
import voynich_scribe as V
J=lambda w:"".join(w)
params=V.Scribe.load_params(V.HERE/"data"/"ZL3b-n.params.json")
tl=V.Transcription.format(V.Transcription.load(V.HERE/"data"/"ZL3b-n.txt"))
hb=V.Transcription.select_bifolia(tl,language="A",scribe="1",section="H")
train,test=hb[0::2],hb[1::2]
END=["aiin","ain","dy","ey","y","ol","or","ar","al"]
def end(w):
    for e in END:
        if w.endswith(e): return e
    return "x"
def prof(lines):
    W=[w for l in lines for w in l]; qs=sum(w.startswith("q") for w in W)/len(W)
    c=collections.defaultdict(lambda:[0,0])
    for l in lines:
        for a,b in zip(l,l[1:]): c[end(a)][0]+=b.startswith("q"); c[end(a)][1]+=1
    r={e:c[e][0]/max(1,c[e][1]) for e in ["dy","y","aiin","ol"]}
    hap=sum(v==1 for v in collections.Counter(W).values())/len(set(W))
    return qs,r,hap
real=prof([[J(w) for w in l] for l in V.Transcription.lines_of(test)])
def show(n,p): print(f"{n:34s} q {p[0]:.3f} | nach -dy {p[1]['dy']:.3f} -y {p[1]['y']:.3f} -aiin {p[1]['aiin']:.3f} -ol {p[1]['ol']:.3f} | Hapax {p[2]:.3f}")
show("Manuskript (Testseiten)",real)
qb=sorted(train,key=lambda b:-sum(J(w).startswith("q") for w in V.Transcription.words_of([b]))/len(V.Transcription.words_of([b])))
for name,exb in [("Vorlage f1+f8 (Original)",train[:1]),("q-reichster Anpassungsbogen",qb[:1]),("alle 12 Anpassungsbögen",train)]:
    ex=V.Transcription.words_of(exb); qex=sum(J(w).startswith("q") for w in ex)/len(ex)
    ps=[]
    for s in range(1,21):
        L=[[J(w) for w in ws] for b in V.Scribe(ex,params,random.Random(s)).write(test) for pg in b["pages"] for _,ws in pg["lines"]]
        ps.append(prof(L))
    m=(st.mean(p[0] for p in ps),{e:st.mean(p[1][e] for p in ps) for e in ps[0][1]},st.mean(p[2] for p in ps))
    show(f"{name} (Vorlage q {qex:.3f})",m)
