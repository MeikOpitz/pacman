exec(open("maschine2.py").read().rsplit("if __name__",1)[0])
exec(open('rep.py').read().split("C={'Voynich A'")[0].split("exec(open('/home/claude/work8/sandhi.py')")[0].replace("import re,random,math,collections,glob,os,sys","import sys"))
src=open('rep.py').read()
for name in ['stream','calib_k','dists','summary']:
    m=re.search(r'def %s\(.*?(?=\ndef |\nprint)'%name,src,re.S); exec(m.group(0))
N=20000
def held(L):
    d=suite(L,bat=True); st=stats(L); sm=summary(L)
    return dict(Endung=d['Endung'],Wort=d['Wort'],Kopp_über=d['Kopp_über'],abst2=st['abst2_x'],fast=st['fast_x'],lange=sm[5] if sm else None)
best=(0.1,5,0.6,1.8,0.25,0.2,1.0)
rows={'Original':[TE],'Maschine':[gen2(*best,seed=s) for s in range(10,14)],
      'Markelov mut':json.load(open('mk_mut.json'))[:4]}
import csv
exec(open('nS2.py').read().split("if __name__")[0].split("exec(open('metrics.py').read())")[1].replace("TR=json.load","TR2=json.load"))
rows['Naibbe-S']=[gen(2,2,0,s) for s in range(4)]
for n,Ls in rows.items():
    ds=[held(L) for L in Ls]
    print(n,{k:round(sum(d[k] for d in ds)/len(ds),2) for k in ds[0]},flush=True)
json.dump([gen2(*best,seed=s) for s in range(20,28)],open('maschine_gens.json','w'))
