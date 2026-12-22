import re,random,json,sys,collections
src=open("homo.py").read(); exec(src[:src.index("src=open(")])
def encrypt_r(text,lam,K,V2,rho,mem,UNI_P=0.30,win=40):
    t=clean(text); toks=[];i=0
    while i<len(t):
        if i==len(t)-1 or random.random()<UNI_P: toks.append(t[i]); i+=1
        else: toks.append(t[i:i+2]); i+=2
    out=[]
    for tok in toks:
        if len(tok)==1: allf=V2[f"unigram_{draw()}_{tok}"]; pool=[x for tb in W for x in V2[f"unigram_{tb}_{tok}"]]
        else: pool=[p+s for tb in W for tb2 in W for p in V2[f"prefix_{tb}_{tok[0]}"][:2] for s in V2[f"suffix_{tb2}_{tok[1]}"][:2]]
        cands=[]
        for _ in range(K):
            if len(tok)==1: c=random.choice(V2[f"unigram_{draw()}_{tok}"])
            else: c=random.choice(V2[f"prefix_{draw()}_{tok[0]}"])+random.choice(V2[f"suffix_{draw()}_{tok[1]}"])
            cands.append(c)
        # recency: also allow picking a recently written form that encodes the same token
        recent=[w for w in mem[-win:] if w in set(pool)]
        if recent and rho>0: cands+= [random.choice(recent)]*int(rho)
        prev=(out[-1] if out else (mem[-1] if mem else ""))
        c=random.choices(cands,weights=[lift(prev,x)**lam for x in cands])[0]
        out.append(c); mem.append(c)
    return out
src2=open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read()
words=re.findall(r"[A-Za-z]+",src2)
V2=build(4)
for rho in (0,3,8):
    random.seed(11); cw=[]; mem=[]
    for i in range(0,len(words),9):
        cw+=encrypt_r(" ".join(words[i:i+9]),1.5,5,V2,rho,mem)
        if len(cw)>=37000: break
    json.dump(cw[:37000],open(f"rec_{rho}.json","w")); print("rho",rho,"fertig",flush=True)
