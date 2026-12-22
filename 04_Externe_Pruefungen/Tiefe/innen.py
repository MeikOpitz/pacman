exec(open('stress.py').read().split('V={n:')[0])
for mod in ['join','split','strict']:
 for lang in 'AB':
  R=defaultdict(list)
  for row in (D/'ZL3b.txt').read_text('latin1').splitlines():
   if re.match(r'<f\w+>',row): ok='$L='+lang+' ' in row
   m=re.match(r'<(f\w+)\.\d+,.P\d*>\s+(.*)',row)
   if not m or not ok:continue
   f,s=m.groups();s=re.sub('<[^>]*>','',s)
   if mod!='strict':
    s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
    s=re.sub('[{}]','',s).replace(',','.' if mod=='split' else '')
   w=s.split('.')
   if mod=='strict' and not all(re.fullmatch('[a-z]+',t) for t in w): continue
   R[f].append([t for t in w if re.fullmatch('[a-z]+',t)])
  B=[delta(sum(l,[])) for l in R.values() if len(sum(l,[]))>=60]
  print(mod,lang,'blocks',len(np.hstack(B)),np.mean(np.hstack(B)).round(3))
  for trim in [0,1]:
   V=[]
   for f,L in R.items():
    pairs=[]
    for l in L:
     if trim:l=l[1:-1]
     pairs.extend([[a==b for b in l[i+1:i+6]] for i,a in enumerate(l[:-5])])
    if pairs:V.append(np.r_[np.sum(pairs,0),len(pairs)])
   X=np.array(V);t=X.sum(0)
   def score(x):return (x[...,0]-x[...,1:5].mean(-1))*100/x[...,5]
   print(trim,int(t[-1]),(100*t[:-1]/t[-1]).round(3),round(score(t),3),np.quantile(score(X[rng.integers(len(X),size=(5000,len(X)))].sum(1)),[.025,.975]).round(3))
