from experiment import *
D=sys.argv[2]+'/'
exec('def latin'+src('work9/listen.py').split('def latin')[1].split('def vert2')[0])
exec("C={'Voynich B'"+src('work9/listen.py').split("C={'Voynich B'")[-1].split('print(f')[0])
exec('def stream'+src('work9/rep.py').split('def stream')[1].split('def summary')[0])
for name,L in C.items():
 try:wp=run(L)
 except IndexError:wp=None
 print(name,sum(map(len,L)),rep(L),wp)
 for N in [20000,50000]:
  s=stream(L)
  if len(s)<N:continue
  k=calib_k(s)
  print(N,k,len(dists(s,k*2)),*[len(dists(s,j)) for j in (20,24,28,32)])
