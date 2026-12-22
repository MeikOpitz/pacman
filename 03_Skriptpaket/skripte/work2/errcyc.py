import random,itertools
col='o r y e A k s p o r y e A B p o r y e A d y e k y'.split()
def ed(a,b):  # a full, b prefix-free end (semi-global: b end free)
    n,m=len(a),len(b);prev=list(range(m+1))
    for i in range(1,n+1):
        cur=[i]+[0]*m
        for j in range(1,m+1):
            cur[j]=min(prev[j]+1,cur[j-1]+1,prev[j-1]+(a[i-1]!=b[j-1]))
        prev=cur
    return min(prev)  # free end of b
def best(seq,P):
    b=10**9;bp=None
    cands=set()
    for i in range(len(seq)-P+1): cands.add(tuple(seq[i:i+P]))
    for c in cands:
        for r in range(P):
            pat=list(c[r:]+c[:r]); d=ed(seq,pat*6)
            if d<b:b,bp=d,pat
    return b,bp
for P in (5,6,7,8,9):
    d,p=best(col,P)
    random.seed(1);ge=0;N=300
    for _ in range(N):
        s=col[:];random.shuffle(s)
        if best(s,P)[0]<=d:ge+=1
    print(P,'Fehler',d,'Muster',' '.join(p),'Zufall<=',round(ge/N,3))
