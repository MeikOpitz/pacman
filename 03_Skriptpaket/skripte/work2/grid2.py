import re,json,collections,math
import numpy as np
exec(open("/home/claude/ca/split.py").read())
L=json.load(open('/home/claude/work/lines.json'))
RG={"ch/sh":["ch","sh","lch","tch"],"Galgen (k/t)":["qok","ok","ot","qot","k","t","yk","yt","lk","olk"],"d/s/r":["d","s","r"],"cth":["cth","otch","dch"],"o/qo":["o","qo"]}
CG={"a-Endungen":["aiin","ar","ain","al","am","air","aly"],"e/o-Endungen":["edy","ol","ey","or","eol","eody","ody","eor","eo","eos","ees","os"],"ee-Endungen":["eey","eedy","eeey","eeo","eeody"],"y/dy":["y","dy"],"daiin":["daiin"]}
def table(lang):
    W=[w for f,lg,s,ws in L if lang in (None,lg) for w in ws if re.fullmatch('[a-z]+',w)]
    c=collections.Counter()
    for w in W:
        p,s=split(w,"vokal")
        r=next((k for k,v in RG.items() if p in v),None); q=next((k for k,v in CG.items() if s in v),None)
        if r and q: c[(r,q)]+=1
    M=np.array([[c[(r,q)] for q in CG] for r in RG],float); E=np.outer(M.sum(1),M.sum(0))/M.sum()
    return M/E
for lab,lg in [("gesamt",None),("nur Dialekt A",'A'),("nur Dialekt B",'B')]:
    R=table(lg); print(f"== {lab}: beobachtet/erwartet (1 = frei kombinierbar)")
    print("   "+" ".join(f"{q[:12]:>13s}" for q in CG))
    for i,r in enumerate(RG): print(f"   {r:14s}"+" ".join(f"{R[i,k]:13.2f}" for k in range(len(CG))))
