exec(open('audit.py').read().split('if len(sys.argv)>2:')[0])
for lang in 'AB':
 for sep in ['', '.']:
  exec(src('work9/zeile.py').split("for lang in")[0].replace("replace(',','')","replace(',',"+repr(sep)+")"))
  R=zlp(lang);D=collections.defaultdict(lambda:np.zeros((2,2,2)))
  def add(f,i,a,b):
   if a[-1] in 'ynrls':D[f][i,int(a[-1]!='y'),int(b.startswith('q'))]+=1
  for (f,_,u),(g,t,v) in zip(R,R[1:]):
   if f!=g or t or len(v)<2:continue
   add(f,1,u[-1],v[0])
   for a,b in zip(v,v[1:]):add(f,0,a,b)
  V=np.array(list(D.values()))
  def diff(X):
   p=X[...,1]/X.sum(axis=-1)
   z=p[...,0]-p[...,1]
   return np.stack([z[...,0],z[...,1],z[...,0]-z[...,1]],axis=-1)
  print(lang,repr(sep),len(V),diff(V.sum(axis=0)),np.quantile(diff(V[rng.integers(len(V),size=(5000,len(V)))].sum(axis=1)),[.025,.975],axis=0))
for p in sorted(Path(sys.argv[2]).glob('*.xml')):
 L=bible(p,25000)
 if sum(map(len,L))<15000:continue
 W=sum(L,[])
 print(p.stem,rep(L)[2],rep([W[i:i+9] for i in range(0,len(W),9)])[2])
