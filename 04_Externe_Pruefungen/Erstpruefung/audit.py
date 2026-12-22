from pathlib import Path
import numpy as np,sys
root=Path(sys.argv[1])
def src(n):
 return (root/'skripte'/n).read_text().replace('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',str(root/'daten/ZL3b.txt'))
exec(src('work8/sandhi.py').split('res={}')[0])
exec(src('work8/wp_lib.py').split('\n',1)[1])
exec(src('work9/zeile.py').split("for lang in")[0])
exec('def _mi'+src('work9/metrics.py').split('def _mi')[1].split('def js')[0])
exec('def glyphs'+src('work9/user_ideen.py').split('def glyphs')[1].split('corp=')[0])
rng=np.random.default_rng(42)
def rep(L):
 a=sum(x==y for l in L for x,y in zip(l,l[1:]))
 b=sum(sum(c*(c-1) for c in collections.Counter(l).values())/len(l) for l in L)
 return a,b,a/b if b else None
if len(sys.argv)>2:
 for p in sorted(Path(sys.argv[2]).glob('*.xml')):
  L=bible(p,21072)
  if sum(map(len,L))<20000:continue
  try:k,e,w=run(L)
  except IndexError:continue
  if k>=5:print(p.stem,k,e,w,rep(bible(p,25000)),flush=True)
 quit()
def perm(P,N):
 x,y=zip(*P)
 a=np.unique(x,return_inverse=True)[1].flatten()
 b=np.unique(y,return_inverse=True)[1].flatten()
 a*=b.max()+1
 def h(v):
  c=np.bincount(a+v);c=c[c>0]
  return c@np.log2(c)/len(v)
 v=h(b); z=np.array([h(rng.permutation(b)) for _ in range(N)])
 return v-z.mean(),(1+sum(z>=v))/(N+1)
for lang in 'AB':
 L=zl(lang);R=zlp(lang)
 print(lang,sum(map(len,L)),run(L),rep(L))
 P=[(a,b) for l in L for a,b in zip(l,l[1:])]
 Q=[(u[-1],v[0]) for (f,_,u),(g,t,v) in zip(R,R[1:]) if f==g and not t]
 for pairs in P,Q:
  print(len(pairs),perm([(a[-1],b[:2]) for a,b in pairs],1999))
  for ends in ['y','nrls']:
   z=[b.startswith('q') for a,b in pairs if a[-1] in ends]
   print(ends,sum(z),len(z),np.mean(z))
 for fn in full_,fl:
  T=[(fn(a),fn(b)) for a,b in P]
  print('MI',_mi(collections.Counter(T)),_coup(T,1))
 d=collections.defaultdict(list)
 for f,_,l in R:d[f].append(l)
 V=np.array([rep(ls)[:2] for ls in d.values()])
 a,b=V[rng.integers(len(V),size=(10000,len(V)))].sum(axis=1).T
 print('CI',np.quantile(a/b,[.025,.975]))
 for sep in ['.', '']:
  exec(src('work8/sandhi.py').split('res={}')[0].replace("replace(',','')","replace(',',"+repr(sep)+")"))
  print('separator',repr(sep),rep(zl(lang)))
