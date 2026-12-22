import random
col='f o r y e A k s p o r y e A B p o r y e A d y e k y'.split()
G={'f','p'}
def norm(s): return ['G' if x in G else x for x in s]
CORE=['G','o','r','y','e','A']
def fit(seq):
    # DP: parse seq into cycles CORE + X (X = 1..2 any glyph); last cycle may be truncated; also allow leading truncated cycle
    # edit costs for core positions; returns min errors over parses
    n=len(seq);INF=99
    best=INF
    for start in range(6):  # phase: begin inside core at position start
        # dp over (i,pos) pos 0..5 core, 6 = X1, 7 = X2(optional)
        from functools import lru_cache
        @lru_cache(None)
        def f(i,pos):
            if i==n: return 0
            r=INF
            if pos<6:
                c=(seq[i]!=CORE[pos])
                r=min(r,c+f(i+1,pos+1))          # match/sub
                r=min(r,1+f(i+1,pos))            # insertion
                r=min(r,1+f(i,pos+1))            # deletion
            elif pos==6:
                r=min(r,f(i+1,7))
            else:
                r=min(r,f(i,0), f(i+1,0) if True else INF)  # X has 1 or 2 glyphs
            return r
        best=min(best,f(0,start))
    return best
real=fit(norm(col));print('Fehler real:',real)
random.seed(2);N=2000;le=0;dist={}
for _ in range(N):
    s=col[:];random.shuffle(s);d=fit(norm(s));dist[d]=dist.get(d,0)+1
    if d<=real: le+=1
print('Zufall <= real:',le/N, sorted(dist.items()))

def fit_core(seq,core):
    global CORE;CORE=core;return fit(seq)
def bestany(seq):
    cs={tuple(seq[i:i+6]) for i in range(len(seq)-5)}
    b=99
    for c in cs:
        for r in range(6):
            b=min(b,fit_core(seq,list(c[r:]+c[:r])))
    return b
r=bestany(norm(col));print('real, eigener bester Kern:',r)
random.seed(3);N=300;le=0;dist={}
for _ in range(N):
    s=col[:];random.shuffle(s);d=bestany(norm(s));dist[d]=dist.get(d,0)+1;le+=d<=r
print('fair: Zufall<=real',le/N,sorted(dist.items()))
