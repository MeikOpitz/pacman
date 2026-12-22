import sys,random,json,copy,collections
sys.argv=[sys.argv[0],'plain','1','1']
exec(open('/home/claude/work6/fitB.py').read().split('fit.EvolutionarySearch.WORKERS')[0])
import os;os.chdir('/home/claude/work9');exec(open('nS2.py').read().split("if __name__")[0])
inv=set()
for b in test:
    for pg in b["pages"]:
        for ps,ws in pg["lines"]:
            for w in ws: inv|=set(w)
inv=sorted(inv,key=len,reverse=True); print('Glypheninventar',inv)
def tok(s):
    out=[];i=0
    while i<len(s):
        for g in inv:
            if s.startswith(g,i): out.append(g);i+=len(g);break
        else: out.append(s[i]);i+=1
    return tuple(out)
def wrap(lines):
    T=copy.deepcopy(test);it=iter(lines)
    for b in T:
        for pg in b["pages"]:
            pg["lines"]=[(ps,[tok(w) for w in next(it)]) for ps,ws in pg["lines"]]
    return T
real_full,errs=scribe.Metrics.jackknife(test,random.Random(103))
def T19(gens):
    runs=[(scribe.Metrics.whole_text_metrics(g,random.Random(s)),None,None) for s,g in enumerate(gens)]
    rows=scribe.Comparison.compute_table_rows(real_full,errs,runs)
    return round(sum(r[6]**2 for r in rows),1),[(r[1],round(r[6],1)) for r in rows if abs(r[6])>=2]
for name,beta,bl in [('Naibbe',0,0),('Naibbe-S',1.5,1.5),('Naibbe-S2',2,2)]:
    gens=[wrap(gen(beta,bl,0,s)) for s in range(8)]
    print(name,'T=',*T19(gens),flush=True)
for v in ['plain','mut']:
    params=json.load(open(f'/home/claude/work6/best_{v}_11.json'))['params']
    if v=='mut': scribe.Scribe.write=mut_write
    gens=[scribe.Scribe(exemplar,params,random.Random(1000+s)).write(test) for s in range(8)]
    print('Markelov',v,'T=',*T19(gens),flush=True)
