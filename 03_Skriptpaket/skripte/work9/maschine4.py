exec(open("maschine2.py").read().rsplit("if __name__",1)[0])
def gen3(pc,tau,pm,beta,ps,pe,temp,pl,M=6,seed=1):
    r=random.Random(seed);out=[];Wt=[f**temp for f in Wf]
    for l in TE:
        line=[];prev=None
        for j in range(len(l)):
            cands=[]
            for _ in range(M):
                if line and r.random()<pl: w=mutate(r.choice(line[-2:]),r)
                elif out and r.random()<pc:
                    back=min(len(out),1+int(r.expovariate(1/tau)));w=r.choice(out[-back])
                    if r.random()<pm: w=mutate(w,r)
                else:
                    w=r.choices(V,Wt)[0]
                    if r.random()<pm: w=mutate(w,r)
                cands.append(w)
            def wt(g):
                x=(lift(prev[-1],s2(g))**beta) if prev else LI(s2(g))**beta
                if j==len(l)-1: x*=LE(g[-1])**beta
                return x
            g=r.choices(cands,[wt(c) for c in cands])[0]
            if j==0 and r.random()<ps: g=r.choices(list(pre),list(pre.values()))[0]+g
            if j==len(l)-1 and len(l)>2 and r.random()<pe and g[-1]!='m': g=g[:-1]+'m' if len(g)>2 else g+'m'
            line.append(g);prev=g
        out.append(line)
    return out
KEYS['fast_x']=0.15
def full2(L):
    d=full(L);d['fast_x']=stats(L)['fast_x'];return d
REAL.update(fast_x=stats(TE)['fast_x'])
if __name__=='__main__':
    res=[]
    for pl in [0,0.05,0.1,0.15]:
        for pm in [0.4,0.6]:
            for beta in [1.8,2]:
                g=(0.1,5,pm,beta,0.25,0.2,1.0,pl)
                ds=[full2(gen3(*g,seed=s)) for s in range(3)]
                m={k:sum(d[k] for d in ds)/3 for k in ds[0]}
                res.append((loss(m),g,m))
    res.sort(key=lambda x:x[0])
    for x in res[:4]: print(round(x[0],1),x[1],{k:round(x[2][k],3) for k in KEYS},flush=True)
    json.dump(res[0][1],open('maschine4_best.json','w'))
