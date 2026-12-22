import re,sys,numpy as np
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
rng=np.random.default_rng(42)
def read(split=False):
 R=defaultdict(list)
 for row in (Path(sys.argv[1])/'daten/ZL3b.txt').read_text('latin1').splitlines():
  if re.match(r'<f\w+>',row): ok='$I=S ' in row
  m=re.match(r'<(f\w+)\.\d+,.P\d*>\s+(.*)',row)
  if not m or not ok:continue
  p,s=m.groups()
  if '<%>' in s or not R[p]:R[p].append([])
  s=re.sub('<[^>]*>','',s);s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
  R[p][-1].append([w for w in re.sub('[{}]','',s).replace(',','.' if split else '').split('.') if re.fullmatch('[a-z]+',w)])
 return R
def sim(u,v):
 return len(set(u)&set(v))/(len(set(u))*len(set(v)))**.5 if u and v else 0
def test(R):
 print('pages,entries',len(R),sum(map(len,R.values())))
 stats=[];obs=[];perms=np.zeros(4999)
 for f,L in R.items():
  F=[sum(l,[]) for l in L if len(sum(l,[]))>=4]
  a=np.array([l[0] for l in F])
  scores=np.array([[sim(u[1:],v[1:]) for u in F] for v in F])
  for i,j in combinations(range(len(F)),2):
   if a[i]==a[j]:
    obs.append(scores[i,j])
    if f=='f103r':print(f,a[i],i+1,j+1,sorted(set(F[i][1:])&set(F[j][1:])),round(scores[i,j],3))
    ix=rng.integers(len(F),size=len(perms));jx=(ix+rng.integers(1,len(F),size=len(perms)))%len(F)
    perms+=scores[ix,jx]
  V=[(k,l) for k,B in enumerate(L) for l in B]
  out=[]
  for trim in [0,1]:
   for lag in [1,2]:
    dif=[]
    for i in range(lag,len(V)-lag):
     (a,u),(b,v),(c,w)=[V[j] for j in (i-lag,i,i+lag)]
     if (a==b)==(c==b):continue
     if trim:u,v,w=[x[1:-1] for x in (u,v,w)]
     if min(map(len,[u,v,w]))<2:continue
     dif.append((sim(u,v)-sim(w,v))*(1 if a==b else -1))
    out.append(np.mean(dif) if dif else np.nan)
  stats.append(out)
 if obs:print('pairs observed random',len(obs),np.mean(obs),perms.mean()/len(obs))
 V=np.array(stats);print('contrast',np.nanmean(V,axis=0),'bootstrap',np.nanquantile(np.nanmean(V[rng.integers(len(V),size=(10000,len(V)))],axis=1),[.025,.975],axis=0))
for i in [False,True]:test(read(i))
A=defaultdict(list)
for p in sorted(Path(sys.argv[2]).glob('apicius/*.txt')):
 for row in p.read_text(errors='ignore').splitlines():
  w=re.findall('[a-z]+',row.lower())
  if not row.isupper() and len(w)>=10:A[p.name].append([w[i:i+10] for i in range(0,len(w),10)])
test(A)
