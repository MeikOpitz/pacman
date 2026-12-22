exec(open('ek19.py').read().split("for name,beta,bl in")[0])
import math
def bg(w): return {w[i:i+2] for i in range(len(w)-1)}
def gen3(beta,bl,gam,seed):
    r=random.Random(seed);k=r.randrange(0,len(toks)-9000);out=[];above=[]
    for l in TE:
        line=[];prev=None
        ctx_above=collections.Counter(b for w in above for b in bg(w))
        for j in range(len(l)):
            while True:
                t=toks[k];k+=1
                try: opts=options(t);break
                except KeyError: continue
            left=collections.Counter(b for w in line[-3:] for b in bg(w))
            def wgt(g,w):
                x=w*((lift(prev[-1],s2(g))**beta) if prev else LI(s2(g))**bl)
                if j==len(l)-1: x*=LE(g[-1])**bl
                sim=sum(1 for b in bg(g) if ctx_above[b] or left[b])/max(1,len(bg(g)))
                return x*math.exp(gam*sim)
            g=r.choices([g for g,_ in opts],[wgt(g,w) for g,w in opts])[0]
            line.append(g);prev=g
        out.append(line);above=line
    return out
for gam in [2,4,6]:
    gens=[wrap(gen3(2,2,gam,s)) for s in range(8)]
    print('Naibbe-S3 γ=',gam,'T=',*T19(gens),flush=True)
