from daten import *
def measure(name,lines):
 P=[tuple(l[i-1:i+3]) for l in lines for i in range(1,len(l)-2) if l[i]==l[i+1]]
 M=[p for p in P if p[0]==p[-1] and p[0]!=p[1]]
 print(name,len(P),len(M),Counter(x[0] for x in M).most_common(4),M[:2])
for n,w in docs():
 if n.startswith('Modern - Italian - Literary'):
  print(w[:28]);measure(n,[w[:3000]]);measure('Rest',[w[3000:]])
for name,R in samples():
 measure(name,list(R.values()))
for g in 'AB':
 L=[]
 for row in (D/'ZL3b.txt').read_text('latin1').splitlines():
  if re.match(r'<f\w+>',row): ok='$L='+g+' ' in row
  m=re.match(r'<(f\w+)\.\d+,.P\d*>\s+(.*)',row)
  if not m or not ok:continue
  s=re.sub('<[^>]*>','',m[2]);s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
  L.append([w for w in re.sub('[{},]','',s).split('.') if re.fullmatch('[a-z]+',w)])
 measure(g,L)
