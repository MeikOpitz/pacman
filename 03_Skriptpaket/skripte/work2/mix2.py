import re,random,json,collections,math,sys
_ns=open("nomen.py").read(); exec(_ns[:_ns.index("def syll")]); exec(_ns[_ns.index("def naibbe_word"):_ns.index("V2=build")])
_w=open("wcode.py").read(); exec(_w[_w.index("# Voynich glyph-bigram"):_w.index("cw=collections.Counter(LW)")])
cw=collections.Counter(LW)
V4=build(4)
def run(N,h,UNI_P,typ=True,lam=1.5):
    random.seed(N*10+h)
    top=[w for w,_ in cw.most_common(N)]
    # codewords for nomenclator: take typical codewords not colliding w/ cipher alphabet strings is ignored here
    it=iter(cand if typ else random.sample(cand,len(cand)))
    cb={w:[next(it) for _ in range(h)] for w in top}; topset=set(top)
    cl=[]
    for w in LW:
        if w in topset: cl.append(cb[w])
        else: cl+=naibbe_word(w,V4,UNI_P)
        if len(cl)>=37000: break
    return emit(cl[:37000],lam=lam)
for N,h,up,lam in [(3000,2,0.25,3.0),(3000,3,0.25,3.0),(2000,2,0.25,4.0)]:
    out=run(N,h,up,lam=lam); json.dump(out,open(f"mix_{N}_{h}_{up}_L{lam}.json","w")); print(N,h,up,len(set(out)),flush=True)
