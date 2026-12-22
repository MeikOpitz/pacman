exec(open('maschine.py').read().split("if __name__")[0])
OPS=[('k','t'),('t','k'),('ch','sh'),('sh','ch'),('ee','e'),('e','ee'),('ee','eee'),('o','a'),('a','o'),('d','l'),('l','r'),('r','l'),('dy','y'),('y','dy'),('aiin','ain'),('ain','aiin'),('aiin','ar'),('ar','al'),('al','ol'),('ol','or'),('ok','ot'),('ot','ok'),('ch','cth'),('ch','ckh'),('cth','ch'),('ckh','ch'),('edy','eedy'),('ey','eey'),('qo','o')]
tri=collections.Counter();bi=collections.Counter();A=set()
for w in voc.elements():
    s='^^'+w+'$';A|=set(w)
    for i in range(2,len(s)): tri[s[i-2:i+1]]+=1;bi[s[i-2:i]]+=1
def lp(w):
    s='^^'+w+'$';return sum(-math.log2((tri[s[i-2:i+1]]+0.05)/(bi[s[i-2:i]]+0.05*len(A))) for i in range(2,len(s)))/(len(w)+1)
thr=sorted(lp(w) for w in voc)[int(0.9*len(voc))]
def mutate(w,r):
    for _ in range(6):
        a,b=r.choice(OPS)
        if a=='qo' : x='qo'+w if w.startswith('o') else (w[1:] if w.startswith('qo') else None)
        else:
            idx=[i for i in range(len(w)) if w.startswith(a,i)]
            x=(lambda i:w[:i]+b+w[i+len(a):])(r.choice(idx)) if idx else None
        if x and x!=w and lp(x)<=thr: return x
    return w
pre=collections.Counter({'s':0.068,'y':0.108,'d':0.111,'p':0.148,'t':0.07})
def gen2(pc,tau,pm,beta,ps,pe,temp=0.7,M=6,seed=1):
    r=random.Random(seed);out=[];Wt=[f**temp for f in Wf]
    for l in TE:
        line=[];prev=None
        for j in range(len(l)):
            cands=[]
            for _ in range(M):
                if out and r.random()<pc:
                    back=min(len(out),1+int(r.expovariate(1/tau)));w=r.choice(out[-back])
                else: w=r.choices(V,Wt)[0]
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
if __name__=='__main__':
    res=[];r=random.Random(7)
    grid=[(pc,tau,pm,beta,ps,pe,temp) for pc in [0.2,0.4] for tau in [2,5] for pm in [0.3,0.6] for beta in [1.5,2] for ps in [0.2,0.4] for pe in [0.15,0.25] for temp in [0.6,0.8]]
    r.shuffle(grid)
    for g in grid[:48]:
        ds=[full(gen2(*g,seed=s)) for s in range(2)]
        m={k:sum(d[k] for d in ds)/2 for k in ds[0]}
        res.append((loss(m),g,m))
    res.sort(key=lambda x:x[0])
    for x in res[:6]: print(round(x[0],1),x[1],{k:round(x[2][k],3) for k in KEYS},flush=True)
    json.dump([x[1] for x in res[:4]],open('maschine2_best.json','w'))
