exec(open('nS2.py').read().split("if __name__")[0])
exec(open('rep2.py').read().split("C={'Voynich B'")[0].split("exec(open('metrics.py')")[1].split("\n",1)[1])
def vert(L,seed=1):
    r=random.Random(seed);hit=base=n=0
    for i in range(1,len(L)):
        prev=set(L[i-1]); far=set(L[r.randrange(0,len(L))])
        for w in L[i]: n+=1;hit+=w in prev;base+=w in far
    return hit/max(base,1)
sets={'Original':[json.load(open('realtest.json'))],'Markelov plain':json.load(open('mk_plain.json')),'Markelov mut':json.load(open('mk_mut.json')),
      'Naibbe-S':[gen(2,2,0,s) for s in range(4)]}
for n,Ls in sets.items():
    ds=[stats(L) for L in Ls]; vs=[vert(L) for L in Ls]
    m=lambda k:sum(d[k] for d in ds)/len(ds)
    print(f"{n:15s} gleich {m('gleich'):.2f}% ×{m('gleich_x'):.2f}  fast ×{m('fast_x'):.2f}  Abstand2 ×{m('abst2_x'):.2f}  Wort in Zeile darüber ×{sum(vs)/len(vs):.2f}")
