exec(open('eintraege.py').read().split('for i in [False,True]')[0])
for split in [False,True]:
 R=read(split);null=np.zeros(9999);V=[];n=0
 for f,L in R.items():
  F=[sum(l,[]) for l in L if len(sum(l,[]))>=4]
  a=np.array([l[0] for l in F])
  scores=np.array([[sim(u[1:],v[1:]) for u in F] for v in F])
  ix,jx=np.where(np.triu(a[:,None]==a,1))
  order=rng.random((len(null),len(a))).argsort(axis=1)
  null+=scores[order[:,ix],order[:,jx]].sum(1)
  n+=len(ix);V.append(scores[ix,jx].sum())
 print('first',sum(V)/n,null.mean()/n,(1+sum(null>=sum(V)))/10000)
 for lag in (1,2):
  rows=[]
  for f,L in R.items():
   pairs=[(i,x[1:-1]) for i,b in enumerate(L) for x in b]
   a=[];b=[]
   for (u,l),(v,m) in zip(pairs,pairs[lag:]):
    if min(len(l),len(m))<2:continue
    (a if u==v else b).append(sum(Counter(l)[w]*Counter(m)[w] for w in set(l)&set(m))/len(l)/len(m))
   if a and b:rows.append([np.mean(a),np.mean(b)])
  X=np.array(rows);print(lag,len(X),X.mean(0),sum(X[:,0]>X[:,1]))
