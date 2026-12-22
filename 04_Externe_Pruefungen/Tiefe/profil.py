from daten import *
import pandas as pd
def profile(W):
 v=np.array(W);return [np.mean(v[:-i]==v[i:]) for i in range(1,41)]
def run(N):
 rows=[]
 def add(name,group,l):
  if not l:return
  a=np.mean(l,0)*100
  rows.append([name,group,len(l),a[0],a[1:5].mean(),a[5:10].mean(),a[10:20].mean(),a[20:].mean(),a[0]-a[1:5].mean()])
 def blocks(w):
  if len(w)<N:return []
  ids=defaultdict(lambda:len(ids))
  v=np.array([ids[t] for t in w[:len(w)//N*N]]).reshape(-1,N)
  return np.stack([(v[:,:-i]==v[:,i:]).mean(1) for i in range(1,41)],1).tolist()
 for name,W in docs():add(name,name.split(' - ')[0],blocks(W))
 for name,R in samples():
  for f,w in R.items():add(name+f,name,blocks(w))
 df=pd.DataFrame(rows,columns='name group blocks d1 d2_5 d6_10 d11_20 d21_40 delta'.split())
 df.to_csv('profil'+str(N)+'.csv',index=False)
 print(N,df.groupby('group').size())
 print(df.groupby('group').mean(numeric_only=True).round(3))
 print(df.groupby('group').delta.agg(['min','median','max']).round(3))
if __name__=='__main__':
 for n in (60,100):run(n)
