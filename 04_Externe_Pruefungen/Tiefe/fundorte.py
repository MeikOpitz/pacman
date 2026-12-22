from daten import *
for lang in 'AB':
 ps=[]
 for row in (D/'ZL3b.txt').read_text('latin1').splitlines():
  if re.match(r'<f\w+>',row): ok='$L='+lang+' ' in row
  m=re.match(r'<(f\w+\.\d+),.P\d*>\s+(.*)',row)
  if not m or not ok:continue
  s=re.sub('<[^>]*>','',m[2]);s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
  l=[w for w in re.sub('[{},]','',s).split('.') if re.fullmatch('[a-z]+',w)]
  for i in range(1,len(l)-2):
   if l[i]!=l[i+1]:continue
   if l[i-1]==l[i+2]!=l[i]:print(row)
   rem=l[:i]+l[i+2:]
   ps.append(sum(x*(x-1) for a,x in Counter(rem).items() if a!=l[i])/len(rem)/(len(rem)-1))
 print(lang,len(ps),sum(ps))
