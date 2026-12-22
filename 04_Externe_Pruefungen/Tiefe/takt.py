exec(open('innen.py').read().split('  B=')[0]+"""
  if mod=='join':
   T=defaultdict(list)
   for f,g,t,l in json.load(open(D/'takahashi_lines.json')):
    if g==lang:T[f].append([w for w in l if w])
  for name,U in ([('ZL',R),('Tak',T)] if mod=='join' else [('ZL',R)]):
   for cut in [0,1]:
    V=[]
    for f,L in U.items():
     C=np.zeros((2,8))
     for w in L:
      if cut:w=w[1:-1]
      for i in range(1,9):
       C[0,i-1]+=sum(a==b for a,b in zip(w,w[i:]))
       C[1,i-1]+=max(len(w)-i,0)
     V.append(C)
    X=np.array(V)
    def rates(M):return 100*M[...,0,:]/np.maximum(1,M[...,1,:])
    def contrast(x):return np.mean(x[...,1:6:2]-(x[...,:5:2]+x[...,2:7:2])/2,axis=-1)
    z=rates(X.sum(0));u=contrast(rates(X[rng.integers(len(X),size=(5000,len(X)))].sum(1)))
    print(mod,name,lang,cut,z.round(2),contrast(z).round(3),np.quantile(u,[.025,.975]).round(3))
""")
