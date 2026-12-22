exec(open('audit.py').read().split('if len(sys.argv)>2:')[0])
import xml.etree.ElementTree as ET
def lines(p):
 n=0
 for _,el in ET.iterparse(p):
  if el.tag.split('}')[-1]!='seg':continue
  l=re.findall(r'[^\W\d_]+',norm(''.join(el.itertext())))
  if len(l)>1:
   yield l
   n+=len(l)
   if n>25000:break
for row in open('vergleich.txt'):
 name=row.split()[0];L=list(lines(Path(sys.argv[2])/(name+'.xml')))
 N=0;S=[]
 for l in L:
  S.append(l);N+=len(l)
  if N>21072:break
 try:k,e,w=run(S)
 except IndexError:k,e,w=0,None,None
 print(name,N,k,e,w,rep(L)[2],flush=True)
