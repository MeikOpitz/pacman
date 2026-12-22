from daten import *
from itertools import groupby
def show(name,L):
 sims=np.zeros((19999,3),int)
 for l in L:
  if len(l)<4 or sum(n>=2 for n in Counter(l).values())<2:continue
  x=np.unique(l,return_inverse=True)[1].reshape(-1)
  for k in range(3):
   if k==0:
    t=np.tile(x,(len(sims),1));idx=[i for i in range(1,len(x)-1) if x[i-1]!=x[i]!=x[i+1]];t[:,idx]=rng.permuted(t[:,idx],axis=1)
   else:
    runs=[list(g) for _,g in groupby(x)]
    if not any(len(r)>1 for r in runs):continue
    ix=np.tile(np.arange(len(runs)),(len(sims),1))
    if k==1:ix=rng.permuted(ix,axis=1)
    else:ix[:,1:-1]=rng.permuted(ix[:,1:-1],axis=1)
    vals=np.array([r[0] for r in runs]);lens=np.array([len(r) for r in runs])
    t=np.repeat(vals[ix].ravel(),lens[ix].ravel()).reshape(len(sims),-1)
   a,b,c,d=[t[:,i:i+len(l)-3] for i in range(4)]
   sims[:,k]+=((a==d)&(b==c)&(a!=b)).sum(1)
 if name=='Araw':globals()['old']=sims
 if name=='Braw':
  z=old+sims;print(z.mean(0),(1+(z>=7).sum(0))/20000)
exec(("for lang in 'AB':"+open('muster.py').read().split("for lang in 'AB':")[1]).replace("['join','split','raw']","['raw']").split(" show('Tak'")[0])
