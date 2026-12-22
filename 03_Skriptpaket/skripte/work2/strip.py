import json,re
exec(open("pred.py").read().split("R=json.load")[0])
V=json.load(open("/home/claude/work/lines.json")); V=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in V]
def red(w,mode):
    if mode>=1 and w.startswith("q"): w=w[1:]
    if mode>=2: w=re.sub("e+","e",w)
    if mode>=3: w=re.sub(r"^(o|ch|sh|d|y|s)(?=.)","",w)   # drop initial prefix glyph
    return w or "o"
def mk9(ws): return [[f"p{i//300}","A","H",ws[i:i+9]] for i in range(0,len(ws),9)]
N=json.load(open("homo_4_0.3.json"))
for name,D in [("Voynich",V),("Chiffre (4 Formen, 30%, Anschluss)",mk9(N[:37000]))]:
    for mode,lab in [(0,"unverändert"),(1,"ohne q"),(2,"ohne q, e-Ketten vereinheitlicht"),(3,"zusätzlich ohne Anfangsglyphe")]:
        D2=[[f,lg,s,[red(w,mode) for w in ws]] for f,lg,s,ws in D]
        r,s_=excess(D2,lambda a,b:True,reps=3)
        print(f"{name:36s} {lab:36s} Wortfolge-Info {r-s_:+.3f}",flush=True)
