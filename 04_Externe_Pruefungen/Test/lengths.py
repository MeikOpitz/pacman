exec(open('corrected.py').read().split('g=sys.argv')[0])
exec('def stream'+src('work9/rep.py').split('def stream')[1].split('def summary')[0])
for g in 'AB':
 L=[l for f,t,l in clean(g) if len(l)>1]
 for N in [20000,50000]:
  s=stream(L);k=calib_k(s)
  print(g,N,len(s),k,len(dists(s,k*2)),[len(dists(s,j)) for j in [20,24,28,32]])
