import re,random,json,sys,collections
sys.argv=["x"]; exec(open("nctx.py").read().split('if __name__')[0])
def mutate(g):
    r=random.random()
    if r<0.35 and "e" in g:
        i=g.index("e"); return g[:i]+"e"+g[i:] if random.random()<0.5 or "ee" not in g else g.replace("ee","e",1)
    if r<0.6 and ("k" in g or "t" in g):
        return g.replace("k","#").replace("t","k").replace("#","t")
    if r<0.8 and g.startswith(("ch","sh")): return ("sh" if g.startswith("ch") else "ch")+g[2:]
    if g.endswith("y"): return g[:-1]+random.choice(["dy","ey"]) if not g.endswith(("dy","ey")) else g[:-2]+"y"
    return g
def build(m,seed=1):
    random.seed(seed); V2={}
    for code,g in G.items():
        vs=[g]
        for _ in range(m-1):
            v=mutate(random.choice(vs)); vs.append(v)
        V2[code]=vs
    return V2
def encrypt2(text,lam,K,V2):
    t=clean(text); toks=[];i=0
    while i<len(t):
        if i==len(t)-1 or random.random()<UNI_P: toks.append(t[i]); i+=1
        else: toks.append(t[i:i+2]); i+=2
    out=[]
    for tok in toks:
        cands=[]
        for _ in range(K):
            if len(tok)==1: c=random.choice(V2[f"unigram_{draw()}_{tok}"])
            else: c=random.choice(V2[f"prefix_{draw()}_{tok[0]}"])+random.choice(V2[f"suffix_{draw()}_{tok[1]}"])
            cands.append(c)
        prev=out[-1] if out else ""
        out.append(random.choices(cands,weights=[lift(prev,c)**lam for c in cands])[0])
    return out
src=open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read()
words=re.findall(r"[A-Za-z]+",src)
import sys as _s
for m,UNI_P in [(4,0.30),(4,0.15),(4,0.05)]:
    V2=build(m); random.seed(11); cw=[]
    for i in range(0,len(words),9):
        cw+=encrypt2(" ".join(words[i:i+9]),1.5,5,V2)
        if len(cw)>=37000: break
    json.dump(cw[:37000],open(f"homo_{m}_{UNI_P}.json","w"))
print("ok")
