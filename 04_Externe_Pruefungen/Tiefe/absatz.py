from daten import *
def avg(x):return np.mean(x) if x else np.nan
def hit(x,y):
 return sum(a==b for a in x for b in y)/len(x)/len(y)*100
def compare(name,R):
 print(name)
 for width in [3,5,8]:
  V=[]
  for f,L in R.items():
   W=[sum(l,[]) for l in L]
   V.append([avg([hit(w[-width:],w[:width])-hit(w[-width:],v[:width]) for w,v in zip(W,W[1:]) if len(w)>=2*width and len(v)>=2*width])])
  test('last-first'+str(width),V)
 for skip in [0,1,2]:
  V=[]
  for f,L in R.items():
   row=[]
   for width in [3,5,8]:
    values=[]
    for i,B in enumerate(L):
     for j in range(len(B)-1):
      a,b=B[j],B[j+1]
      if skip:a,b=a[skip:-skip],b[skip:-skip]
      if len(a)>=width and len(b)>=width:values.append(hit(a[-width:],b[:width]))
    out=[]
    for a,b in zip(L,L[1:]):
     a,b=a[-1],b[0]
     if skip:a,b=a[skip:-skip],b[skip:-skip]
     if len(a)>=width and len(b)>=width:out.append(hit(a[-width:],b[:width]))
    row.append(avg(values)-avg(out))
   V.append(row)
  test('skip'+str(skip),V)
def test(k,V):
 for x in np.array(V).T:
  x=x[np.isfinite(x)]
  if len(x)<3:continue
  ci=np.quantile(rng.choice(x,(5000,len(x))).mean(1),[.025,.975])
  print(k,len(x),round(x.mean(),3),ci.round(3))
def corpus(path):
 r=defaultdict(list);j=0
 for p in path:
  s=p.read_text(errors='ignore')
  lines=re.split(r'\[\d+\]',s)[1:] if 'cato' in p.name else [v for v in s.splitlines() if not v.isupper()]
  for l in lines:
   w=words(l)
   if len(w)>=10:r[j//12].append([w[i:i+10] for i in range(0,len(w),10)]);j+=1
 return r
compare('ZL',read());compare('split',read(True))
compare('Apicius',corpus(sorted(latin.glob('apicius/*.txt'))))
compare('Cato',corpus([latin/'cato/cato.agri.txt']))
