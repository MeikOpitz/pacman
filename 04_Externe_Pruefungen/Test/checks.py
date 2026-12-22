from experiment import *
import xml.etree.ElementTree as ET
T=json.load(open(root/'daten/takahashi_lines.json'))
T=[(f,g,t,[w for w in l if w]) for f,g,t,l in T]
exec('def stream'+src('work9/rep.py').split('def stream')[1].split('def summary')[0])
N=50000
def chains(name,L):
 s=stream(L)
 if len(s)<N: print(name,len(s),'short');return
 k=calib_k(s)
 print(name,len(s),k,len(dists(s,k*2)),*[len(dists(s,j)) for j in (16,20,24,28,32)])
@functools.lru_cache(None)
def one(a,b):return ed1(a,b)
def check(name,R):
 L=[l for f,l in R]
 P=[(a,b) for l in L for a,b in zip(l,l[1:])]
 Q=[(u[-1],v[0]) for (f,u),(g,v) in zip(R,R[1:]) if f==g]
 def gap(p):
  return [round(100*np.mean([b.startswith('q') for a,b in p if a[-1] in e]),2) for e in ('y','nrls')]
 print(name,len(P),gap(P),gap(Q),run(L),rep(L))
 chains(name,L)
 for width in [1,2]:
  groups=collections.defaultdict(list)
  for f,l in R:
   for j,(a,b) in enumerate(zip(l,l[1:])):groups[f,a[-width:],j==0,j==len(l)-2,j%2].append((a,b))
  mats=[]
  for pairs in groups.values():
   if len(set(a for a,b in pairs))<2:continue
   mats.append(np.array([[(one(a,b),a==b) for _,b in pairs] for a,_ in pairs],int))
  obs=sum(m.trace(axis1=0,axis2=1) for m in mats)
  null=np.zeros((1999,2),int)
  for m in mats:
   n=len(m);order=rng.random((len(null),n)).argsort(axis=1)
   null+=m[np.arange(n),order].sum(axis=1)
  print('suffix',width,'n',sum(map(len,mats)),'obs',obs,'null',null.mean(0),'p',(1+(null>=obs).sum(0))/2000)
for lang in 'AB':
 check('ZL'+lang,[(f,l) for f,t,l in zlp(lang) if len(l)>1])
 check('Tak'+lang,[(f,l) for f,g,t,l in T if g==lang and len(l)>1])
for name in ['Latin','Italian','German','English','French','Hungarian','Turkish','Gaelic-PART','Manx-PART']:
 p=Path(sys.argv[2])/(name+'.xml')
 chains(name,bible(p,60000))
 lines=[]
 for _,el in ET.iterparse(p):
  if el.tag.split('}')[-1]=='seg':
   l=re.findall(r'[^\W\d_]+',norm(''.join(el.itertext())))
   if len(l)>1:lines.append(l)
 chains(name+'XML',lines)
