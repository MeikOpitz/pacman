exec(open('jscribe.py').read())
import math
exec(open('common_pa.py').read().split("C={'Voynich'")[0])
exec("def end"+open('prefalt.py').read().split("def end")[1].split("print(f\"{'Vorsilbe'")[0])
exec("def cvb"+open('common_pa.py').read().split("def cvb")[1])
exec("def events2"+open('dist2b.py').read().split("def events2")[1].split("def cvb2")[0])
exec("def cvb2"+open('dist2b.py').read().split("def cvb2")[1].split("for name in")[0])
import voynich_scribe as V
J=lambda w:w if isinstance(w,str) else "".join(w)
def L_of(b): return [[J(w) for w in l] for l in V.Transcription.lines_of(b)]
def coupling(L,rng):
    def mi(P):
        n=len(P);a_=collections.Counter(x for x,_ in P);b_=collections.Counter(y for _,y in P);c=collections.Counter(P)
        return sum(v/n*math.log2(v*n/(a_[x]*b_[y])) for (x,y),v in c.items())
    P=[(a[-1],st_(b)) for l in L for a,b in zip(l,l[1:])]
    sh=[]
    for _ in range(10):
        LL=[l[:] for l in L];[rng.shuffle(l) for l in LL];sh.append(mi([(a[-1],st_(b)) for l in LL for a,b in zip(l,l[1:])]))
    q=lambda e:(lambda xs:sum(xs)/max(1,len(xs)))([b.startswith('q') for l in L for a,b in zip(l,l[1:]) if a.endswith(e)])
    W=[w for l in L for w in l]
    return dict(kopplung=mi(P)-st.mean(sh),q_ges=sum(w.startswith('q') for w in W)/len(W),q_dy=q('dy'),q_y=q('y'),q_ol=q('ol'),q_n=q('n'))
def battery(L):
    global lines,freq
    lines=L;freq=collections.Counter(w for l in L for w in l)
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
def markelov19(runs_bif,real_full,errs,rng):
    runs=[(V.Metrics.whole_text_metrics(b,rng),None,None) for b in runs_bif]
    rows=V.Comparison.compute_table_rows(real_full,errs,runs)
    T=sum(r[6]**2 for r in rows); bad=[(r[1],round(r[6],1)) for r in rows if abs(r[0])>=2]
    return round(T,1),bad
rng=random.Random(5)
realB=test; real_full,errs=V.Metrics.jackknife(realB,random.Random(V.STATISTICS_SEED))
RL=L_of(realB)
print('ORIGINAL', {k:round(v,3) for k,v in coupling(RL,rng).items()}, {k:round(v,2) for k,v in battery(RL).items()},flush=True)
for name,K,beta in [('Markelov (ohne Regel)',1,0.0),('mit Regel K=4 b=1',4,1.0),('mit Regel K=4 b=2',4,2.0),('mit Regel K=8 b=2',8,2.0)]:
    gens=[gen(JScribe,s,K,beta) for s in (1,2,3,4,5,6)]
    cs=[coupling(L_of(g),rng) for g in gens]; bs=[battery(L_of(g)) for g in gens[:3]]
    C_={k:round(st.mean(c[k] for c in cs),3) for k in cs[0]}; B_={k:round(st.mean(b[k] for b in bs),2) for k in bs[0]}
    T,bad=markelov19(gens,real_full,errs,rng)
    print(name,C_,B_,'| 19 Markelov-Werte: T=',T,'Abweichler',bad,flush=True)
