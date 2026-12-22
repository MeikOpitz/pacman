import sys,random,json,collections,math,statistics as st
sys.argv=[sys.argv[0],sys.argv[1],'1','1']+sys.argv[2:]
variant=sys.argv[1]
src=open('fitB.py').read().split('fit.EvolutionarySearch.WORKERS')[0]
exec(src)
params=json.load(open(sys.argv[4]))['params']
exec(open('/home/claude/work2/common_pa.py').read().split("C={'Voynich'")[0])
exec("def end"+open('/home/claude/work2/prefalt.py').read().split("def end")[1].split("print(f\"{'Vorsilbe'")[0])
exec("def cvb"+open('/home/claude/work2/common_pa.py').read().split("def cvb")[1])
exec("def events2"+open('/home/claude/work2/dist2b.py').read().split("def events2")[1].split("def cvb2")[0])
exec("def cvb2"+open('/home/claude/work2/dist2b.py').read().split("def cvb2")[1].split("for name in")[0])
import voynich_scribe as scribe
J=lambda w:"".join(w)
def st_(w): return w[:2] if w.startswith('q') else w[:1]
def L_of(b): return [[J(w) for w in l] for l in scribe.Transcription.lines_of(b)]
def coupling(L,rng):
    def mi(P):
        n=len(P);a_=collections.Counter(x for x,_ in P);b_=collections.Counter(y for _,y in P);c=collections.Counter(P)
        return sum(v/n*math.log2(v*n/(a_[x]*b_[y])) for (x,y),v in c.items())
    P=[(a[-1],st_(b)) for l in L for a,b in zip(l,l[1:])];sh=[]
    for _ in range(10):
        LL=[l[:] for l in L];[rng.shuffle(l) for l in LL];sh.append(mi([(a[-1],st_(b)) for l in LL for a,b in zip(l,l[1:])]))
    q=lambda f:(lambda xs:sum(xs)/max(1,len(xs)))([b.startswith('q') for l in L for a,b in zip(l,l[1:]) if f(a)])
    W=[w for l in L for w in l]
    return dict(kopplung=mi(P)-st.mean(sh),q_ges=sum(w.startswith('q') for w in W)/len(W),q_dy=q(lambda a:a.endswith('dy')),q_n=q(lambda a:a.endswith('n')),q_rl=q(lambda a:a[-1] in 'rl'))
def battery(L):
    global lines,freq
    lines=L;freq=collections.Counter(w for l in L for w in l); globals()['lines']=L; globals()['freq']=freq
    a=[];b=[];c=[]
    for Pf in list('adklopqsty')+['ch','sh','qo']:
        ev=events(Pf)
        if len(ev)<250 or sum(e[2] for e in ev)<40: continue
        e2=cv(ev,lambda e:end(e[0],2)); sh=cv(events(Pf,True),lambda e:end(e[0],2))
        ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2))
        ev2=events2(Pf); e1=lambda e:end(e[0],2)
        x=cvb2(ev2,e1,lambda e:''); y=cvb2(ev2,lambda e:e1(e)+'|'+e[1],e1)
        a.append(e2-sh);b.append(ww-e2);c.append(y-x)
    m=lambda v:sorted(v)[len(v)//2] if v else float('nan')
    return dict(endung=m(a),wort=m(b),abst2=m(c),n=len(a))
rng=random.Random(5)
real_full,errs=scribe.Metrics.jackknife(test,random.Random(103))
RL=L_of(test)
print('ORIGINAL Testteil',{k:round(v,3) for k,v in coupling(RL,rng).items()},{k:round(v,2) for k,v in battery(RL).items()},flush=True)
gens=[scribe.Scribe(exemplar,params,random.Random(1000+s)).write(test) for s in range(30)]
runs=[(scribe.Metrics.whole_text_metrics(g,random.Random(s)),None,None) for s,g in enumerate(gens)]
rows=scribe.Comparison.compute_table_rows(real_full,errs,runs)
T=sum(r[6]**2 for r in rows)
print(variant,'19 Werte: T=',round(T,1),'Abweichler',[(r[1],round(r[6],1)) for r in rows if r[0]>=2],flush=True)
cs=[coupling(L_of(g),rng) for g in gens[:10]]; bs=[battery(L_of(g)) for g in gens[:4]]
print(variant,{k:round(st.mean(c[k] for c in cs),3) for k in cs[0]},{k:round(st.mean(b[k] for b in bs),2) for k in bs[0]},flush=True)
