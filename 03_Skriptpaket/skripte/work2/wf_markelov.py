import sys,random,re,json,statistics as st
exec(open("pred.py").read().split("R=json.load")[0])
sys.path.insert(0,"/home/claude/dl7/markelov")
import voynich_scribe as VS
J=lambda w:"".join(w)
params=VS.Scribe.load_params(VS.HERE/"data"/"ZL3b-n.params.json")
tl=VS.Transcription.format(VS.Transcription.load(VS.HERE/"data"/"ZL3b-n.txt"))
hb=VS.Transcription.select_bifolia(tl,language="A",scribe="1",section="H")
train=hb[0::2]
def D_real():
    D=[]
    for bi,b in enumerate(hb):
        for pi,pg in enumerate(b["pages"]):
            for ps,ws in pg["lines"]: D.append([f"b{bi}p{pi}","A","H",[J(w) for w in ws]])
    return D
def D_gen(ex,seed):
    D=[]
    for bi,b in enumerate(VS.Scribe(ex,params,random.Random(seed)).write(hb)):
        for pi,pg in enumerate(b["pages"]):
            for ps,ws in pg["lines"]: D.append([f"b{bi}p{pi}","A","H",[J(w) for w in ws]])
    return D
R=D_real(); shape=[len(l[3]) for l in R]; pages=[l[0] for l in R]
def layout(words):
    D=[];it=iter(words)
    for p,k in zip(pages,shape): D.append([p,"A","H",[next(it) for _ in range(k)]])
    return D
nW=sum(shape)
B="/home/claude/vdata/Voynich-public/R code/"
timm=re.findall(r"[a-z]+",open(B+"Gibberish_texts/TimmSchinner",errors="ignore").read())
naib=re.findall(r"[a-z]+",open("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt",errors="ignore").read())
lat=re.findall(r"[a-z]+",open(B+"Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower())
ita=re.findall(r"[a-z]+",open(B+"Historical_texts/original/Old Italian Rettorica.txt",errors="ignore").read().lower())
def wf(D): r,s=excess(D,lambda a,b:True,reps=4); return r-s
print(f"Kräuter A, Schreiber 1: {nW} Wörter, {len(set(pages))} Seiten")
print(f"{'Voynich (echt)':34s} {wf(R):+.3f} Bit")
for nm,ex in [("Markelov, Original-Vorlage f1+f8",VS.Transcription.words_of(train[:1])),("Markelov, q-reiche Vorlage",VS.Transcription.words_of(train))]:
    v=[wf(D_gen(ex,s)) for s in range(1,6)]
    print(f"{nm:34s} {st.mean(v):+.3f} ± {st.pstdev(v):.3f} Bit")
for nm,W in [("Timm-Generator",timm),("Naibbe (Original)",naib),("Latein (Secreta)",lat),("Altitalienisch",ita)]:
    v=[wf(layout(W[o:o+nW])) for o in (0,nW) if o+nW<=len(W)]
    print(f"{nm:34s} {st.mean(v):+.3f} Bit")
