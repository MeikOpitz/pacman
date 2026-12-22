exec(open("maschine2.py").read().rsplit("if __name__",1)[0])
import statistics as st
_TE=TE
def genL(layout,*a,**k):
    global TE
    TE=layout
    try: return gen2(*a,**k)
    finally: TE=_TE
REAL_TR=full(TR)
def loss_to(d,R): return sum(((d[k]-R[k])/s)**2 for k,s in KEYS.items())
res=[];r=random.Random(8)
grid=[(pc,tau,pm,beta,ps,pe,temp) for pc in [0.05,0.1,0.2] for tau in [2,5,12] for pm in [0.4,0.6] for beta in [1.5,1.8,2] for ps in [0.2,0.3] for pe in [0.15,0.25] for temp in [0.8,1.0]]
r.shuffle(grid)
for g in grid[:60]:
    ds=[full(genL(TR,*g,seed=s)) for s in range(2)]
    m={k:sum(d[k] for d in ds)/2 for k in ds[0]}
    res.append((loss_to(m,REAL_TR),g))
res.sort()
best=res[0][1];print('Beste Parameter (nur Trainingsteil):',best,'Verlust Training',round(res[0][0],1),flush=True)
REAL_TE=full(TE,True)
gens=[genL(TE,*best,seed=s) for s in range(100,106)]
ds=[full(g,True) for g in gens]
print(f"{'Kennwert':10s} {'Test-Original':>13s} {'Maschine Mittel':>15s} {'Streuung':>9s}")
for k in list(KEYS)+['Endung','Wort']:
    v=[d[k] for d in ds]; print(f"{k:10s} {REAL_TE[k]:13.3f} {st.mean(v):15.3f} {st.pstdev(v):9.3f}")
print('Verlust Test (10 Kennwerte):',round(loss_to({k:st.mean(d[k] for d in ds) for k in KEYS},REAL_TE),1))
json.dump(gens,open('maschine_clean_gens.json','w'));json.dump(best,open('maschine_clean_best.json','w'))
