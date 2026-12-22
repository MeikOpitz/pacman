import re,random,json,collections,math
_ns=open("nomen.py").read(); exec(_ns[:_ns.index("def syll")]); exec(_ns[_ns.index("def naibbe_word"):_ns.index("V2=build")])
_w=open("wcode.py").read(); exec(_w[_w.index("# Voynich glyph-bigram"):_w.index("cw=collections.Counter(LW)")])
cw=collections.Counter(LW); V4=build(4)
random.seed(3000*10+2)
top=[w for w,_ in cw.most_common(3000)]; it=iter(cand)
cb={w:[next(it) for _ in range(2)] for w in top}; ts=set(top)
cl=[];lab=[]
for w in LW:
    if w in ts: cl.append(cb[w]); lab.append(w)
    else:
        parts=naibbe_word(w,V4,0.25); cl+=parts; lab+=["#"]*len(parts)
    if len(cl)>=37000: break
out=emit(cl[:37000],lam=3.0)
json.dump({"words":out,"labels":lab[:37000],"cb":cb},open("mixtruth.json","w"))
print("ok",len(set(out)))
