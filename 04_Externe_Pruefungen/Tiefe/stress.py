from daten import *
import pandas as pd,xml.etree.ElementTree as ET
def delta(w):
 ids=defaultdict(lambda:len(ids))
 a=np.array([ids[x] for x in w[:len(w)//60*60]]).reshape(-1,60)
 d=np.array([(a[:,i:]==a[:,:-i]).mean(1)*100 for i in range(1,6)])
 return d[0]-d[1:].mean(0)
V={n:[delta(w) for w in R.values() if len(w)>=60] for n,R in samples()}
for n,B in V.items():
 v=np.hstack(B);L=np.array([[b.sum(),len(b)] for b in B]);a,b=L[rng.integers(len(B),size=(10000,len(B)))].sum(1).T
 print(n,len(v),v.mean(),np.quantile(a/b,[.025,.975]))
def stress(data):
 out=[]
 for n,l in data:
  for size in [1,10,50,100]:
   if len(l)<size:continue
   v=l[:len(l)//size*size].reshape(-1,size).mean(1)
   out.append([n,size,len(v),np.mean(v>=-.1),np.mean(v>=0),np.max(v)])
 return pd.DataFrame(out,columns=['name','blocks','chunks','above','nonnegative','max'])
B=[(n,delta(w)) for n,w in docs() if not n.startswith('Gibberish')]
for label,data in [('controls',B),('ms',[(n,np.hstack(v)) for n,v in V.items()])]:
 f=stress(data);f.to_csv(label+'.csv',index=False)
 print(f.groupby('blocks').agg({'name':'size','chunks':'sum','above':'mean','nonnegative':'mean','max':'max'}))
 print(f[f.blocks==100].nlargest(4,'max').to_string(index=False))
for p in ['Indonesian','Turkish','Latin']:
 s=' '.join(''.join(el.itertext()) for _,el in ET.iterparse(Path(sys.argv[4])/(p+'.xml')) if el.tag.split('}')[-1]=='seg')
 for treatment,t in [('split',s),('join',s.replace('-',''))]:
  w=words(t);print(p,treatment,len(w),delta(w).mean(),delta(w[:6000]).mean())
