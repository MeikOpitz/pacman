exec(open('stress.py').read().split('V={n:')[0])
R=[]
def add(name,g,v):
 for k in [1,10,50,100]:
  z=v[:len(v)//k*k].reshape(-1,k).mean(1)
  if len(z):R.append(dict(name=name,g=g,n=k*60,x=z.round(6).tolist()))
for n,w in docs():add(n,'Fantasietext' if n.startswith('Gibberish') else 'Bedeutung',delta(w))
for n,A in samples():add(n,'Voynich',np.hstack([delta(w) for w in A.values() if len(w)>=60]))
for p in ['Indonesian','Turkish','Latin']:
 s=' '.join(''.join(el.itertext()) for _,el in ET.iterparse(Path(sys.argv[4])/(p+'.xml')) if el.tag.split('}')[-1]=='seg')
 for how,t in [('getrennt',s),('verbunden',s.replace('-',''))]:add(p+' · '+how,'Zusatz',delta(words(t)))
for n in [60,600,3000,6000]:
 for g in ['Bedeutung','Fantasietext','Voynich','Zusatz']:
  L=[r for r in R if r['n']==n and r['g']==g];v=[x for r in L for x in r['x']]
  print(n,g,len(L),len(v),sum(x>=0 for x in v))
Path('Abstand.html').write_text(Path('vorlage.html').read_text().replace('DATEN',json.dumps(R)))
