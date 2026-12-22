from experiment import *
p=next(root.glob('ergebnisse/runden*'))
tr,te=[json.load(open(p/('real'+s+'.json'))) for s in ['train','test']]
d=model(tr);d['TE']=te
exec('def stats'+src('work9/rep2.py').split('def stats')[1].split("C={'Voynich B'")[0])
def calc(L):
 a=measure(L,d['voc']);b=stats(L)
 return list(a.values())+[b['gleich_x'],b['fast_x']]
print(*measure(te,d['voc']), 'repX nearX')
print('real',np.round(calc(te),3))
v=np.array([calc(d['gen2'](.1,5,.6,1.8,.25,.2,1,seed=s)) for s in range(10,30)])
for fn in [np.mean,np.min,np.max]:print(fn.__name__,np.round(fn(v,axis=0),3))
