import sys,random,re,collections
sys.path.insert(0,"/home/claude/dl7/markelov")
import voynich_scribe as V
J=lambda w:"".join(w)
params=V.Scribe.load_params(V.HERE/"data"/"ZL3b-n.params.json")
tl=V.Transcription.format(V.Transcription.load(V.HERE/"data"/"ZL3b-n.txt"))
hb=V.Transcription.select_bifolia(tl,language="A",scribe="1",section="H")
train,test=hb[0::2],hb[1::2]; ex=V.Transcription.words_of(train[:1])
q=lambda ws: sum(J(w).startswith("q") for w in ws)/len(ws)
print("Seiten im Test:", [p for b in test for p in [pg.get("name",pg.get("page","?")) for pg in b["pages"]]][:6], "...")
print(f"q-Anteil Vorlage f1+f8: {q(ex):.3f} | Anpassungs-Bögen: {q(V.Transcription.words_of(train)):.3f} | Test-Bögen: {q(V.Transcription.words_of(test)):.3f}")
vals=[]
for s in range(100,200):
    W=[w for b in V.Scribe(ex,params,random.Random(s)).write(test) for pg in b["pages"] for _,ws in pg["lines"] for w in ws]
    vals.append(q(W))
vals.sort(); print(f"Verfahren, 100 Läufe: Mittel {sum(vals)/100:.3f}, Spanne {vals[0]:.3f}–{vals[-1]:.3f}")
# unabhaengige Zaehlung direkt aus ZL3b, ohne Markelovs Code
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"; meta=None; W=[]
for line in open(P,errors="ignore"):
    m=re.match(r"<f\w+>\s*<!(.*)>",line)
    if m: d=dict(re.findall(r"\$(\w)=(\w+)",m.group(1))); meta=(d.get("I"),d.get("L"),d.get("H")); continue
    m=re.match(r"<f\w+\.\d+,.P\w*>\s*(.*)",line)
    if m and meta==("H","A","1"):
        s=re.sub(r"<[^>]*>","",m.group(1)); W+=[w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)]
print(f"Unabhängig gezählt, ganzer Kräuterteil A/Schreiber 1: {sum(w.startswith('q') for w in W)/len(W):.3f} ({len(W)} Wörter)")
