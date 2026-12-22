exec(open('common_pa.py').read())
import numpy as np,json,collections,random
V=json.load(open('/home/claude/work/lines.json'))
VB=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,l,s,ws in V if l=='B']
VA=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,l,s,ws in V if l=='A']
def stt(w): return w[:2] if w.startswith('q') else w[:1]
def analyse(L,ne=8,ns=8,seed=1):
    P=[(a[-1],stt(b)) for l in L for a,b in zip(l,l[1:])]
    ce=collections.Counter(a for a,_ in P);cs=collections.Counter(b for _,b in P)
    E=[e for e,_ in ce.most_common(ne)];S=[s for s,_ in cs.most_common(ns)]
    # Zufallserwartung durch Mischen innerhalb der Zeile
    r=random.Random(seed);sh=collections.Counter()
    for _ in range(10):
        for l in L:
            m=l[:];r.shuffle(m);sh.update((a[-1],stt(b)) for a,b in zip(m,m[1:]))
    c=collections.Counter(P)
    M=np.array([[math.log((c[(e,s)]+1)/(sh[(e,s)]/10+1)) for s in S] for e in E])
    w=np.array([ce[e] for e in E],float);w/=w.sum()
    Mc=M-M.mean(1,keepdims=True)                      # Zeileneffekt (Endungshäufigkeit) entfernen
    Mc=Mc-(w[:,None]*Mc).sum(0,keepdims=True)         # Spalteneffekt entfernen
    U,s,Vt=np.linalg.svd(np.sqrt(w)[:,None]*Mc,full_matrices=False)
    var=s**2/ (s**2).sum()
    side={e:round(float(U[i,0]),2) for i,e in enumerate(E)}
    return round(var[0],2),round(var[1],2),round(float((s**2).sum()),3),side,S
print(f"{'Text':12s} 1.Komp 2.Komp Gesamtstärke | Endungen auf Achse 1")
for name,L in [('Voynich A',VA),('Voynich B',VB),('Latein',C['Latin']),('Italienisch',C['Italian']),('Deutsch',C['German']),('Französisch',C['French']),('Gälisch',C['Gälisch']),('Manx',C['Manx']),('Timm-Gen.',C['Timm-Gen.']),('Naibbe',C['Naibbe'])]:
    v1,v2,tot,side,S=analyse([l for l in L if len(l)>1])
    print(f"{name:12s} {v1:5.2f}  {v2:5.2f}  {tot:8.3f}    | {dict(sorted(side.items(),key=lambda x:x[1]))}",flush=True)
def cols(L,ne=8,ns=10):
    P=[(a[-1],stt(b)) for l in L for a,b in zip(l,l[1:])]
    ce=collections.Counter(a for a,_ in P);cs=collections.Counter(b for _,b in P)
    E=[e for e,_ in ce.most_common(ne)];S=[s for s,_ in cs.most_common(ns)]
    r=random.Random(1);sh=collections.Counter()
    for _ in range(10):
        for l in L:
            m=l[:];r.shuffle(m);sh.update((a[-1],stt(b)) for a,b in zip(m,m[1:]))
    c=collections.Counter(P)
    return {s:{e:round((c[(e,s)]+1)/(sh[(e,s)]/10+1),2) for e in ['y','o','l','r','n','s']} for s in S}
for n,L in [('B',VB),('A',VA)]:
    print('\nLift (beobachtet/zufällig) Sprache',n,'— Spalten: Endung des Vorworts')
    for s,d in cols(L).items(): print(f"  Anfang {s:3s}",d)
