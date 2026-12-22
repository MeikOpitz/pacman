from experiment import *
for lang in 'AB':
 P=[];Q=[];last=None;g=None
 for row in (root/'daten/ZL3b.txt').read_text('latin1').splitlines():
  if re.match(r'<f\w+>',row):
   last=None;g=re.search(r'\$L=(\w)',row);continue
  if not g or g[1]!=lang:continue
  m=re.match(r'<(f\w+)\.(\d+),(.P\d*)>\s+(.*)',row)
  if not m:continue
  f,j,t,s=m.groups();j=int(j)
  l=re.sub('<[^>]*>','',s).split('.')
  if last and last[:2]==(f,j-1) and t.startswith('+') and '<%>' not in s:Q.append((last[-1],l[0]))
  P.extend(zip(l,l[1:]));last=(f,j,l[-1])
 for name,p in [('in',P),('cross',Q)]:
  clean=[(a,b) for a,b in p if re.fullmatch('[a-z]+',a) and re.fullmatch('[a-z]+',b)]
  print(lang,name,len(clean))
  for e in ['y','nrls']:
   z=[b.startswith('q') for a,b in clean if a[-1] in e]
   print(e,sum(z),len(z),round(100*np.mean(z),3))
