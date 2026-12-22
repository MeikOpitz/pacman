from daten import *
import pandas as pd
def count(L):
 c=np.zeros(4,int)
 for w in L:
  c[0]+=max(0,len(w)-3)
  for a,b,x,y in zip(w,w[1:],w[2:],w[3:]):
   if a==y and b==x and a!=b:c[1]+=1
   if a==x and b==y and a!=b:c[2]+=1
   if a==b and x==y and a!=x:c[3]+=1
 return c
rows=[]
for n,w in docs():rows.append([n,n.split(' - ')[0],*count([w])])
for n,R in samples():rows.append([n,n,*count(R.values())])
df=pd.DataFrame(rows,columns='name g windows ABBA ABAB AABB'.split())
df.to_csv('spiegelvergleich.csv',index=False)
print(df.groupby('g').sum(numeric_only=True))
print(df.nlargest(6,'ABBA')[['name','ABBA']])
