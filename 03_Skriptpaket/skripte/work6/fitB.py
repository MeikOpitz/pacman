import sys,random,json,collections,math
sys.path.insert(0,"/home/claude/dl7/markelov")
import voynich_scribe as scribe, other_languages_scribe as other, fit
variant=sys.argv[1]; gens=int(sys.argv[2]); fseed=int(sys.argv[3])
tl=scribe.Transcription.format(scribe.Transcription.load(scribe.TRANSCRIPTION))
B=scribe.Transcription.select_bifolia(tl,language="B",scribe="3",section="S")
train,test=B[0::2],B[1::2]
exemplar=scribe.Transcription.words_of(train[:1])[:fit.EXEMPLAR_WORDS]
J=lambda w:"".join(w)
trl=[[J(w) for w in l] for l in scribe.Transcription.lines_of(train)]
mc=collections.defaultdict(lambda:[0,0])
for l in trl:
    for a,b in zip(l,l[1:]):
        if b.lstrip('q').startswith('o'): mc[a[-2:]][0]+=b.startswith('q'); mc[a[-2:]][1]+=1
gq=sum(v[0] for v in mc.values())/sum(v[1] for v in mc.values())
def pq(prev): a=mc[J(prev)[-2:]]; return (a[0]+5*gq)/(a[1]+5)
orig_write=scribe.Scribe.write
def mut_write(self,layout):
    res=orig_write(self,layout); r=random.Random(self.rng.random())
    for b in res:
        for pg in b["pages"]:
            for ps,ws in pg["lines"]:
                for i in range(1,len(ws)):
                    w=ws[i]; s=J(w)
                    if s.lstrip('q').startswith('o'):
                        base=tuple(w[1:]) if w[0]=='q' else tuple(w)
                        ws[i]=(('q',)+base) if r.random()<pq(ws[i-1]) else base
    return res
if variant=="mut": scribe.Scribe.write=mut_write
fit.EvolutionarySearch.WORKERS=2; fit.EvolutionarySearch.RUNS_PER_CANDIDATE=8
fit.EvolutionarySearch.POPULATION=24; fit.EvolutionarySearch.SURVIVORS=6
P=fit.Parameters
ranges,default=dict(P.RANGES),dict(P.DEFAULT); ranges.update(P.HAND_RANGES); default.update(P.HAND_DEFAULT)
rng=random.Random(103)
target,errors=scribe.Metrics.jackknife(train,rng)
scale={k:max(errors[k],0.03*abs(target[k]),0.01) for k in target}
ctx=dict(layout=train,exemplar=exemplar,edit=None,target=target,scale=scale,stability=scribe.Metrics.calculate_spreads_between_bifolia(train),ranges=ranges,default=default)
best,loss=fit.EvolutionarySearch.run(ctx,variant,fseed,gens)
json.dump(dict(loss=loss,params=best[0]),open(f"best_{variant}_{fseed}.json","w"),indent=1)
print("FERTIG",variant,loss,flush=True)
