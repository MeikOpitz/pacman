import re,collections,math
exec(open('rule_hands.py').read().split('groups=')[0])
lines=[l for k,ls in L.items() if k[0]=="B" for l in ls]
vocab=collections.Counter(w for l in lines for w in l)
pairs={w[1:] for w in vocab if w.startswith("qo") and vocab[w]>=5 and vocab[w[1:]]>=5}
t=collections.defaultdict(lambda:[0,0])
for l in lines:
    for a,b in zip(l,l[1:]):
        if (b.startswith("qo") and b[1:] in pairs) or b in pairs:
            t[a][0]+=b.startswith("q"); t[a][1]+=1
def endcls(w):
    for e in ["dy","ey","hy","y","aiin","ain","ol","or","ar","al","am","l","r"]:
        if w.endswith(e): return e
    return "x"
grp=collections.defaultdict(list)
for w,(q,n) in t.items():
    if n>=25: grp[endcls(w)].append((w,q,n))
for e,ws in sorted(grp.items(),key=lambda x:-sum(n for _,_,n in x[1])):
    if len(ws)<2: continue
    Q=sum(q for _,q,_ in ws);N=sum(n for _,_,n in ws);p=Q/N
    chi=sum((q-n*p)**2/(n*p*(1-p)) for _,q,n in ws); df=len(ws)-1
    s=", ".join(f"{w} {q/n:.0%}({n})" for w,q,n in sorted(ws,key=lambda x:-x[1]/x[2]))
    print(f"-{e:5s} gesamt {p:.0%} | Chi²={chi:5.1f} bei df={df} (Zufall ≈ {df}) | {s}")
