exec(open('audit.py').read().split('if len(sys.argv)>2:')[0])
import csv,itertools,functools
from collections import Counter
exec('def ed1'+src('work9/rep2.py').split('def ed1')[1].split('def stats')[0])
meta={m[1]:m[2] for m in re.finditer(r'^<(f\w+)>\s+<!.*?\$Q=(\w)',(root/'daten/ZL3b.txt').read_text('latin1'),re.M)}
def model(train):
 d=dict(globals(),TR=train)
 a=src('work9/maschine.py').split('TE=json.load')[1].split('\n',1)[1].split('def gen(')[0]
 b=src('work9/maschine2.py').split('\n',1)[1].split('if __name__')[0].replace('def lp(', '@functools.lru_cache(None)\ndef lp(').replace('r.choices(V,Wt)','r.choices(V,cum_weights=cum)')
 exec(a+b,d)
 d['cum']=list(itertools.accumulate(d['Wf']))
 return d
def measure(L,train):
 W=[w for l in L for w in l];n=len(W);C=Counter(W)
 P=[(a,b) for l in L for a,b in zip(l,l[1:])]
 def q(e):
  z=[b.startswith('q') for a,b in P if a[-1] in e];return sum(z)/max(len(z),1)*100
 def frac(z):return 100*sum(z)/len(z)
 return dict(tokens=n,length=n/len(L),qgap=q('y')-q('nrls'),m=frac([l[-1].endswith('m') for l in L]),repeat=100*rep(L)[0]/len(P),near=frac([ed1(a,b) for a,b in P]),types=100*len(C)/n,single=100*sum(x==1 for x in C.values())/n,new=frac([w not in train for w in W]),wordlen=sum(map(len,W))/n,unique_pairs=100*len(set(P))/len(P),top=100*sum(x for w,x in C.most_common(10))/n)
def experiment(lang):
 R=[(meta[f],l) for f,t,l in zlp(lang) if len(l)>1]
 groups=[[],[],[]];sizes=[0]*3
 for q,n in Counter(q for q,l in R for _ in l).most_common():
  i=sizes.index(min(sizes));groups[i].append(q);sizes[i]+=n
 with open(lang+'.csv','w') as out:
  writer=None
  for i,G in enumerate(groups):
   train=[l for q,l in R if q not in G];test=[l for q,l in R if q in G]
   d=model(train)
   for kind in ['Original','Maschine','Layout','OhneMutation','Zufall']:
    for seed in range(1 if kind=='Original' else 12):
     r=random.Random(600+i*100+seed)
     d['TE']=test if kind=='Layout' else r.choices(train,k=len(test))
     if kind=='Original':L=test
     elif kind=='Zufall':L=[r.choices(d['V'],cum_weights=d['cum'],k=len(l)) for l in d['TE']]
     else:L=d['gen2'](.1,5,0 if kind=='OhneMutation' else .6,1.8,.25,.2,1,seed=7000+100*i+seed)
     row=dict(group=lang,fold=i,quires=''.join(G),model=kind,seed=seed,**measure(L,d['voc']))
     if writer is None:writer=csv.DictWriter(out,fieldnames=row);writer.writeheader()
     writer.writerow(row)
    out.flush()
if __name__=='__main__':experiment(sys.argv[2])
