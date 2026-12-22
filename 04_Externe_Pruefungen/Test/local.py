from experiment import *
T=json.load(open(root/'daten/takahashi_lines.json'))
for lang in 'AB':
 for name,L in [('ZL',zl(lang)),('Tak',[[w for w in l if w] for f,g,t,l in T if g==lang])]:
  for key in ['suffix','edges','both']:
   stats=[]
   for l in L:
    def group(w):
     return {'suffix':w[-2:],'edges':(w[0],w[-1]),'both':(w[:2],w[-1])}[key]
    pairs=[(i,j) for i in range(1,len(l)-2) for j in range(i+2,len(l)-1) if group(l[i])==group(l[j]) and l[i]!=l[j]]
    if not pairs:continue
    def score(i,j):
     return np.array([int(ed1(l[i],l[j+1])),int(l[i]==l[j+1]),int(ed1(l[i],l[j-1])),int(l[i]==l[j-1])])
    stats.append(sum((score(i,i)+score(j,j)-score(i,j)-score(j,i) for i,j in pairs))/len(pairs))
   V=np.array(stats);z=rng.choice([-1,1],(9999,len(V)))@V
   print(lang,name,key,len(V),V.sum(0).round(2),(1+(z>=V.sum(0)-1e-8).sum(0))/10000)
