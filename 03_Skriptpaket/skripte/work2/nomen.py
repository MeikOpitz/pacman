import re,random,json,sys,collections
src=open("homo.py").read(); exec(src[:src.index("src=open(")])
exec(open("coord.py").read().split("LET=units_letters")[0].split("random.seed(21)")[1].split("src=open")[0]) if False else None
random.seed(5)
pre=[g for c,g in G.items() if c.startswith("prefix_")]; suf=[g for c,g in G.items() if c.startswith("suffix_")]
pool=list({p+s for p in pre for s in suf}|{g for c,g in G.items() if c.startswith("unigram_")}); ext=set(pool)
for _ in range(3): ext|={mutate(x) for x in ext}
pool=list(ext); random.shuffle(pool); print('Pool',len(pool))
raw=open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read()
LW=[clean(w) for w in re.findall(r"[A-Za-z]+",raw)]; LW=[w for w in LW if w][:40000]
V="aeiouy"
def syll(t):
    out=[];i=0
    while i<len(t):
        j=i
        while j<len(t) and t[j] not in V: j+=1
        k=j
        while k<len(t) and t[k] in V and k-j<2: k+=1
        if k<len(t) and t[k] not in V and (k+1>=len(t) or t[k+1] not in V): k+=1
        if k==i: k=i+1
        out.append(t[i:k]); i=k
    return out
def codebook(units,h,hfreq=0.0):
    c=collections.Counter(units); cb={}; it=iter(pool)
    for u,n in c.most_common():
        k=max(1,int(round(h*(1+hfreq*(n/max(c.values())*10)))))
        cb[u]=[next(it) for _ in range(k)]
    return cb
def naibbe_word(w,V2,UNI_P=0.30):
    toks=[];i=0
    while i<len(w):
        if i==len(w)-1 or random.random()<UNI_P: toks.append(w[i]); i+=1
        else: toks.append(w[i:i+2]); i+=2
    res=[]
    for t in toks:
        if len(t)==1: res.append([random.choice(V2[f"unigram_{tb}_{t}"]) for tb in W])
        else: res.append([random.choice(V2[f"prefix_{tb}_{t[0]}"])+random.choice(V2[f"suffix_{tb2}_{t[1]}"]) for tb in W for tb2 in W])
    return res
def emit(cand_lists,lam=1.5,K=5):
    out=[]
    for cl in cand_lists:
        cands=[random.choice(cl) for _ in range(K)]
        prev=out[-1] if out else ""
        out.append(random.choices(cands,weights=[lift(prev,x)**lam for x in cands])[0])
    return out
V2=build(2)
variants={}
# 1 syllable cipher
S=[s for w in LW for s in syll(w)]
for h in (2,4):
    cb=codebook(S,h); variants[f"Silben, {h} Formen"]=emit([cb[s] for s in S][:37000])
# 2 word code
for h in (1,3):
    cb=codebook(LW,h); variants[f"Wortcode, {h} Formen"]=emit([cb[w] for w in LW][:37000])
# 3 nomenclator
cw=collections.Counter(LW)
for N in (50,200):
    top=set(w for w,_ in cw.most_common(N)); cb=codebook([w for w in LW if w in top],3)
    cl=[]
    for w in LW:
        if w in top: cl.append(cb[w])
        else: cl+=naibbe_word(w,V2)
        if len(cl)>=37000: break
    variants[f"Nomenklator Top{N}, Rest Naibbe"]=emit(cl[:37000])
for k,v in variants.items(): json.dump(v,open("nom_"+re.sub(r"\W","",k)+".json","w")); print(k,len(v),len(set(v)))
