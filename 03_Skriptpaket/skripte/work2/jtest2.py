exec(open('jtest.py').read().split("rng=random.Random(5)")[0])
rng=random.Random(5)
real_full,errs=V.Metrics.jackknife(test,random.Random(V.STATISTICS_SEED))
RL=L_of(test)
print('ORIGINAL', {k:round(v,3) for k,v in coupling(RL,rng).items()}, {k:round(v,2) for k,v in battery(RL).items()},flush=True)
exQ=V.Transcription.words_of(train)
def genq(seed,K,beta):
    JScribe.K=K;JScribe.BETA=beta
    return JScribe(exQ,params,random.Random(seed)).write(test)
for name,K,beta in [('q-reich ohne Regel',1,0.0),('q-reich Regel K=4 b=0.5',4,0.5),('q-reich Regel K=4 b=1',4,1.0),('q-reich Regel K=2 b=1',2,1.0)]:
    gens=[genq(s,K,beta) for s in (1,2,3,4,5,6)]
    cs=[coupling(L_of(g),rng) for g in gens]; bs=[battery(L_of(g)) for g in gens[:3]]
    C_={k:round(st.mean(c[k] for c in cs),3) for k in cs[0]}; B_={k:round(st.mean(b[k] for b in bs),2) for k in bs[0]}
    T,bad=markelov19(gens,real_full,errs,rng)
    print(name,C_,B_,'| T=',T,'Abweichler',bad,flush=True)
