from daten import *
def show(name,L):
 c=Counter();E=0
 for l in L:
  if len(l)<4:continue
  C=Counter(l);v=[n*(n-1) for n in C.values()]
  E+=(sum(v)**2-sum(x*x for x in v))/len(l)/(len(l)-1)/(len(l)-2)
  for a,b,x,y in zip(l,l[1:],l[2:],l[3:]):
   if a==y and b==x and a!=b:c['ABBA']+=1
   if a==x and b==y and a!=b:c['ABAB']+=1
   if a==b and x==y and a!=x:c['AABB']+=1
 print(name,c,round(E,3))
for lang in 'AB':
 for mod in ['join','split','raw']:
  L=[]
  for row in (D/'ZL3b.txt').read_text('latin1').splitlines():
   if re.match(r'<f\w+>',row): ok='$L='+lang+' ' in row
   m=re.match(r'<(f\w+)\.\d+,.P\d*>\s+(.*)',row)
   if not m or not ok:continue
   s=re.sub('<[^>]*>','',m[2])
   if mod!='raw':s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s);s=re.sub('[{}]','',s).replace(',','.' if mod=='split' else '')
   L.append([w if re.fullmatch('[a-z]+',w) else '#'+str(i) for i,w in enumerate(s.split('.'))])
  show(lang+mod,L)
 show('Tak'+lang,[l for f,g,t,l in json.load(open(D/'takahashi_lines.json')) if g==lang and all(l)])
