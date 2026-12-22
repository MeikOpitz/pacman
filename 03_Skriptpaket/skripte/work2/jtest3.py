exec(open('jtest.py').read().split("rng=random.Random(5)")[0])
# Mutationsregel aus dem Trainingsteil: P(q | Endung des Vorworts) für Wörter mit o-Anfang
mc=collections.defaultdict(lambda:[0,0])
for l in tr_lines:
    for a,b in zip(l,l[1:]):
        if b.lstrip('q').startswith('o'): mc[a[-2:]][0]+=b.startswith('q'); mc[a[-2:]][1]+=1
gq=sum(v[0] for v in mc.values())/sum(v[1] for v in mc.values())
def pq(prev): a=mc[J(prev)[-2:]]; return (a[0]+5*gq)/(a[1]+5)
class MScribe(JScribe):
    def write(self,layout):
        res=JScribe.write(self,layout)
        r=self.rng
        for b in res:
            for pg in b["pages"]:
                for ps,ws in pg["lines"]:
                    for i in range(1,len(ws)):
                        w=J(ws[i])
                        if w.lstrip('q').startswith('o'):
                            base=w.lstrip('q'); new=('q'+base) if r.random()<pq(ws[i-1]) else base
                            ws[i]=new if isinstance(ws[i],str) else (tuple(["q"])+tuple(ws[i][1:] if J(ws[i]).startswith("q") else ws[i]) if new.startswith("q") else tuple(ws[i][1:]) if J(ws[i]).startswith("q") else ws[i])
        return res
rng=random.Random(5)
real_full,errs=V.Metrics.jackknife(test,random.Random(V.STATISTICS_SEED))
RL=L_of(test)
print('ORIGINAL', {k:round(v,3) for k,v in coupling(RL,rng).items()}, {k:round(v,2) for k,v in battery(RL).items()},flush=True)
exQ=V.Transcription.words_of(train)
for name,exm,K,beta in [('f1+f8 + q-Mutationsregel',ex,1,0.0),('q-reich + q-Mutationsregel',exQ,1,0.0)]:
    MScribe.K=K;MScribe.BETA=beta
    gens=[MScribe(exm,params,random.Random(s)).write(test) for s in (1,2,3,4,5,6)]
    cs=[coupling(L_of(g),rng) for g in gens]; bs=[battery(L_of(g)) for g in gens[:3]]
    C_={k:round(st.mean(c[k] for c in cs),3) for k in cs[0]}; B_={k:round(st.mean(b[k] for b in bs),2) for k in bs[0]}
    T,bad=markelov19(gens,real_full,errs,rng)
    print(name,C_,B_,'| T=',T,'Abweichler',bad,flush=True)
