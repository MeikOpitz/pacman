import re, json,sys,numpy as np
from pathlib import Path
from collections import Counter,defaultdict
d=Path(sys.argv[1])/'daten'
pages=[str(i)+s for i in range(1,25) if i!=12 for s in 'rv'][1:]
q=np.repeat([0,1,2],[15,14,16])
features={a:[float(p in b) for p in pages] for a,*b in map(str.split,open('merkmale.txt'))}
Z=defaultdict(list);T=defaultdict(list)
for row in (d/'ZL3b.txt').read_text('latin1').splitlines():
 m=re.match(r'<f(\w+)\.\d+,.P\d*>\s+(.*)',row)
 if not m or m[1] not in pages:continue
 s=re.sub('<[^>]*>','',m[2]);s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
 Z[m[1]]+=[w for w in re.sub('[{},]','',s).split('.') if re.fullmatch('[a-z]+',w)]
for f,g,t,l in json.load(open(d/'takahashi_lines.json')):
 if f[1:] in pages:T[f[1:]]+=[w for w in l if w]
for R in [Z,T]:
 print('ZL' if R is Z else 'Takahashi',len(R),sum(map(len,R.values())))
 vocab=sorted(set(w for l in R.values() for w in l))
 X=np.array([[c[w] for w in vocab] for c in map(Counter,[R[p] for p in pages])],float)
 X=np.log1p(X)*np.log(46/(1+(X>0).sum(0)))
 X/=np.linalg.norm(X,axis=1)[:,None]
 K=X@X.T
 rng=np.random.default_rng(116)
 for name,y in features.items():
  Y=np.tile(y,(9999,1))
  for g in range(3):Y[:,q==g]=rng.permuted(Y[:,q==g],axis=1)
  Y=np.vstack([y,Y]);S=[]
  for g in range(3):
   a=q==g;b=~a
   v=Y[:,b];w=Y[:,a]
   scores=(v/v.sum(1,keepdims=True)-(1-v)/(1-v).sum(1,keepdims=True))@K[b][:,a]
   ranks=scores.argsort(axis=1).argsort(axis=1)+1
   n=w.sum(1);S.append(((w*ranks).sum(1)-n*(n+1)/2)/(n*(a.sum()-n)))
  avg=np.mean(S,axis=0)
  print(name,np.round(np.array(S)[:,0],3),round(avg[0],4),np.mean(avg>=avg[0]))
