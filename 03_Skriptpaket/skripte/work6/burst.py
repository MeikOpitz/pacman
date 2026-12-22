exec(open('ek19.py').read().split("for name,beta,bl in")[0])
import json,math,collections
pg=[]
for bi,b in enumerate(test):
    for pi,p in enumerate(b["pages"]):
        for ps,ws in p["lines"]: pg.append((bi,pi))
RL=[[J(w) for w in l] for l in scribe.Transcription.lines_of(test)]
assert len(pg)==len(RL)
def conc(L):
    pc=collections.defaultdict(collections.Counter);size=collections.Counter()
    for (k,l) in zip(pg,L):
        for w in l: pc[w][k]+=1;size[k]+=1
    N=sum(size.values());G=[];strong=0;n=0
    for w,c in pc.items():
        t=sum(c.values())
        if t<5: continue
        n+=1
        g=2*sum(v*math.log(v/(t*size[k]/N)) for k,v in c.items())
        G.append(g/t)
        if max(c.values())/t>=0.6: strong+=1
    return round(sum(G)/len(G),3),round(strong/n,3),n
print('Original',conc(RL))
M=json.load(open('/home/claude/work9/maschine_gens.json'))
print('Maschine',[conc(L) for L in M[:4]])
MK=json.load(open('/home/claude/work9/mk_mut.json'))
print('Markelov',[conc(L) for L in MK[:4]])
import random
for s in range(2):
    words=[w for l in RL for w in l];random.Random(s).shuffle(words);it=iter(words)
    print('Original gemischt',conc([[next(it) for _ in l] for l in RL]))
