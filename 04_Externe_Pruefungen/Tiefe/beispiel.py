exec(open('stress.py').read().split('V={n:')[0])
for n,w in docs():
 if not n.startswith('Modern - Italian - Literary'):continue
 j=delta(w)[:len(w)//3000*50].reshape(-1,50).mean(1).argmax()
 v=w[j*3000:(j+1)*3000]
 print(n,j+1,delta(v).mean(),v[:10],Counter(a for i,(a,b) in enumerate(zip(v,v[1:])) if a==b and i%60!=59))
