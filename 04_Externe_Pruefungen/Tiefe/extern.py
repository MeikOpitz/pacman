exec(open('stress.py').read().split('V={n:')[0])
import itertools
def segments(p):
 for _,el in ET.iterparse(p):
  if el.tag.split('}')[-1]=='seg':yield ''.join(el.itertext())
out=[]
for p in sorted(Path(sys.argv[4]).glob('*.xml')):
 s=' '.join(itertools.islice(segments(p),3000))
 for mod,t in [('split',s),('join',s.replace('-',''))]:
  w=words(t)[:24000]
  if len(w)<6000:continue
  l=delta(w);out.append([p.stem,mod,len(w),l.mean(),*l[:len(l)//100*100].reshape(-1,100).mean(1)])
F=pd.DataFrame(out,columns=['name','mod','n','value','a','b','c','d'])
F.to_csv('extern.csv',index=False)
for k,g in F.groupby('mod'):
 print(k,len(g),g.nlargest(7,'value').round(3).to_string(index=False))
