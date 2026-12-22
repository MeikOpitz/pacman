exec(open('audit.py').read().split('if len(sys.argv)>2:')[0])
for lang in 'AB':
 L=zl(lang)
 def score():
  return _mi(collections.Counter((a[-1],b[:2]) for l in L for a,b in zip(l,l[1:])))
 r=random.Random(44);v=score();z=[]
 for _ in range(499):
  for l in L:r.shuffle(l)
  z.append(score())
 print(lang,v,np.mean(z),v-np.mean(z),(1+sum(x>=v for x in z))/500)
