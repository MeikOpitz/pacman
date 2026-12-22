from daten import *
import pandas as pd
def near(a,b):
 if abs(len(a)-len(b))>1:return False
 if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))==1
 if len(a)>len(b):a,b=b,a
 return any(a==b[:i]+b[i+1:] for i in range(len(b)))
def block(W):
 z=[]
 for d in [1,2,3,4,5,10,20]:
  P=list(zip(W,W[d:]))
  z.extend([sum(a==b for a,b in P)/len(P),sum(near(a,b) for a,b in P)/len(P)])
 return np.array(z)*100
def evaluate(x):
 y=np.mean(x,0).reshape(-1,2)
 return np.r_[y[0],y[1:5].mean(0),y[5],y[6],y[0]-y[1:5].mean(0)]
rows=[]
def record(name,g,B):
 if not B:return
 v=np.array([block(w) for w in B]);rows.append([name,g,len(B),*evaluate(v)])
for name,w in docs():
 if not name.startswith('Gibberish'):
  record(name,name.split(' - ')[0],[w[i:i+60] for i in range(0,min(len(w)-59,7200),60)])
G=[w[i:i+60] for n,w in docs() if n.startswith('Gibberish') for i in range(0,len(w)-59,60)]
record('Gibberish','Test',G[:120])
for name,R in samples():
 B=[w[i:i+60] for w in R.values() for i in range(0,len(w)-59,60)]
 record(name,'Test',[B[i] for i in np.linspace(0,len(B)-1,min(len(B),120),dtype=int)])
df=pd.DataFrame(rows,columns='name group blocks same near same2 near2 same10 near10 same20 near20 ds dn'.split())
df.to_csv('gleich.csv',index=False)
print(df.groupby('group').size());print(df.groupby('group').mean(numeric_only=True).round(3).to_string())
print(df[df.group=='Test'].round(3).to_string())
for k in ['ds','dn']:
 print(k,df[df.group!='Test'].nlargest(5,k)[['name','blocks',k]].to_string(index=False))
