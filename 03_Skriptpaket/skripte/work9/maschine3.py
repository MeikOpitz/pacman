exec(open("maschine2.py").read().rsplit("if __name__",1)[0])
res=[];r=random.Random(8)
grid=[(pc,tau,pm,beta,0.25,0.2,temp) for pc in [0.05,0.1,0.15] for tau in [5,12] for pm in [0.4,0.6] for beta in [1.5,1.8,2] for temp in [0.8,0.9,1.0]]
r.shuffle(grid)
for g in grid[:40]:
    ds=[full(gen2(*g,seed=s)) for s in range(2)]
    m={k:sum(d[k] for d in ds)/2 for k in ds[0]}
    res.append((loss(m),g,m))
res.sort(key=lambda x:x[0])
for x in res[:5]: print(round(x[0],1),x[1],{k:round(x[2][k],3) for k in KEYS},flush=True)
json.dump([x[1] for x in res[:3]],open('maschine3_best.json','w'))
