exec(open('suf.py').read().split('P1,P2,P3=')[0])
SUF=[('ol','edy'),('o','ol'),('hor','hdy'),('chy','al'),('or','ol'),('m','r'),('ody','edy')]
def applyp(c,rules):
    for x,y,f in rules:
        out=collections.Counter()
        for w,n in c.items():
            if w.startswith(x) and len(w)>len(x):
                out[y+w[len(x):]]+=n*f; out[w]+=n*(1-f)
            else: out[w]+=n
        c=out
    return c
def pres(c,k=20):
    e=collections.Counter()
    for w,n in c.items():
        for L in (1,2,3):
            if len(w)>L: e[w[:L]]+=n
    return [x for x,_ in e.most_common(k)]
def learnp(A,B,steps=8):
    rules=[];cur=js(A,B)
    cand=[(x,y,f) for x in pres(A) for y in pres(B) if x!=y for f in (0.25,0.5,0.75,1.0)]
    cand+=[(x,'q'+x,f) for x in ('o','ok','ot','ol') for f in (0.25,0.5,0.75,1.0)]
    for _ in range(steps):
        best=min(cand,key=lambda r:js(applyp(A,rules+[r]),B)); v=js(applyp(A,rules+[best]),B)
        if cur-v<0.002: break
        rules.append(best);cur=v
    return rules
P1,P2,P3=pages("1"),pages("2"),pages("3")
A_tr,A_te=split(P1); B_tr,B_te=split(P2); C=collections.Counter(w for p in P3.values() for w in p)
S_tr=apply(A_tr,SUF); S_te=apply(A_te,SUF)
R=learnp(S_tr,B_tr); print("Anfangsregeln:",R)
T=applyp(S_te,R)
print(f"Testseiten: roh {js(A_te,B_te):.3f} | +Endungen {js(S_te,B_te):.3f} | +Anfänge {js(T,B_te):.3f} | Untergrenze {js(B_tr,B_te):.3f}")
print(f"Schreiber 3: roh {js(A_te,C):.3f} | +Endungen {js(S_te,C):.3f} | +Anfänge {js(T,C):.3f}")
na=sum(T.values());nb=sum(B_te.values())
d=sorted(set(T)|set(B_te),key=lambda w:-abs(T[w]/na-B_te[w]/nb))[:10]
print("Restunterschiede %:",[(w,round(100*T[w]/na,2),round(100*B_te[w]/nb,2)) for w in d])
