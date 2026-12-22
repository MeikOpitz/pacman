import re,json,statistics as st
exec(open("pred.py").read().split("R=json.load")[0])
R=json.load(open("/home/claude/work/lines.json"))
R=[[f,lg,s,[w for w in ws if re.fullmatch('[a-z]+',w)]] for f,lg,s,ws in R]
def norm(w,steps):
    if "q" in steps and w.startswith("qo"): w=w[1:]
    if "g" in steps: w=re.sub(r"c[ktpf]h","G",w); w=re.sub(r"[ktpf]","K",w)
    if "c" in steps: w=re.sub(r"[cs]h","C",w)
    if "e" in steps: w=re.sub(r"e+","e",w)
    return w
for nm,steps in [("Original",""),("ohne q-Vorsatz","q"),("+ Galgen k/t/p/f gleich","qg"),("+ ch/sh gleich","qgc"),("+ e-Längen gleich","qgce")]:
    D=[[f,lg,s,[norm(w,steps) for w in ws]] for f,lg,s,ws in R]
    r,s=excess(D,lambda a,b:True,reps=4)
    W=[w for l in D for w in l[3]]; T=len(set(W))
    print(f"{nm:26s} Wortfolge {r-s:+.3f} Bit | Wortformen {T:5d}")
