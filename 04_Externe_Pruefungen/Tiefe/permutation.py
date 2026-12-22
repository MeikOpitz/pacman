from daten import *
def show(name,L):
 sims=np.zeros(49999,int);obs=0;counts=[]
 for l in L:
  if len(l)<4 or sum(n>=2 for n in Counter(l).values())<2:continue
  x=np.unique(l,return_inverse=True)[1].reshape(-1)
  def score(t):
   a,b,c,d=[t[:,i:i+len(l)-3] for i in range(4)]
   return ((a==d)&(b==c)&(a!=b)).sum(1)
  obs+=score(x[None,:])[0]
  sims+=score(rng.permuted(np.tile(x,(len(sims),1)),axis=1))
 print(name,obs,sims.mean(),np.quantile(sims,[.025,.975]),(1+sum(sims>=obs))/50000)
 if name=='Araw':globals()['old']=sims
 if name=='Braw':print('pooled',np.mean(old+sims),(1+sum(old+sims>=7))/50000)
exec("for lang in 'AB':"+open('muster.py').read().split("for lang in 'AB':")[1])
