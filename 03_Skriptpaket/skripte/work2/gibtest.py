exec(open('common_pa.py').read())
import glob,math,random,collections,re
G=[]
docs={}
for p in sorted(glob.glob('/home/claude/dl9/gib/*.txt')):
    L=[re.findall(r"[a-z]+",norm(l)) for l in open(p,errors='ignore')]
    L=[l for l in L if len(l)>1]; docs[p]=L; G+=L
print('Kauderwelsch: Zeilen',len(G),'Wörter',sum(map(len,G)))
def sub(lines,n,seed):
    r=random.Random(seed); ls=lines[:]; out=[];c=0
    start=r.randrange(len(ls)); ls=ls[start:]+ls[:start]   # zusammenhängender Block
    for l in ls:
        out.append(l);c+=len(l)
        if c>=n: break
    return out
def junction(lines,reps=20):
    pairs=[(a[-1],b[0]) for l in lines for a,b in zip(l,l[1:])]
    def mi(P):
        n=len(P);ca=collections.Counter(a for a,b in P);cb=collections.Counter(b for a,b in P);cab=collections.Counter(P)
        return sum(v/n*math.log2(v*n/(ca[a]*cb[b])) for (a,b),v in cab.items())
    real=mi(pairs);sh=[]
    rr=random.Random(1)
    for _ in range(reps):
        P=[]
        for l in lines:
            m=l[:];rr.shuffle(m);P+=[(a[-1],b[0]) for a,b in zip(m,m[1:])]
        sh.append(mi(P))
    return real-sum(sh)/len(sh)
def battery(lines,minev=150,minpos=30):
    global freq
    globals()['lines']=lines;freq=collections.Counter(w for l in lines for w in l);globals()['freq']=freq
    exec("def events2"+open('dist2b.py').read().split("def events2")[1].split("def cvb2")[0],globals())
    exec("def cvb2"+open('dist2b.py').read().split("def cvb2")[1].split("for name in")[0],globals())
    a=[];b=[];c=[]
    for P in list('abcdefghijklmnopqrstuvwxyz')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<minev or sum(e[2] for e in ev)<minpos: continue
        e2=cv(ev,lambda e:end(e[0],2)); sh=cv(events(P,True),lambda e:end(e[0],2))
        ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2))
        ev2=events2(P); e1=lambda e:end(e[0],2)
        x=cvb2(ev2,e1,lambda e:''); y=cvb2(ev2,lambda e:e1(e)+'|'+e[1],e1)
        a.append(e2-sh);b.append(ww-e2);c.append(y-x)
    if not a: return None
    m=lambda v:sorted(v)[len(v)//2]
    return len(a),round(m(a),1),round(m(b),1),sum(x>0.5 for x in b),round(m(c),1),sum(x>0.5 for x in c)
N=sum(map(len,G))
print(f"\n{'Text':18s} Grenz-Kopplung(bit) | Vors. Endung | +Wort | +Wort(-2)")
def row(n,lines):
    j=junction(lines);bt=battery(lines)
    print(f"{n:18s} {j:8.3f}            | {bt}",flush=True)
row('Kauderwelsch (alle)',G)
for nm in ['Voynich','Latin','Italian','German','Gälisch','Timm-Gen.','Naibbe']:
    for s in (1,2): row(f'{nm} #{s}',sub(C[nm],N,s))
# je Person: nur Kopplung
js=[junction(L,10) for L in docs.values() if sum(map(len,L))>150]
js.sort();print('\nKauderwelsch je Person: Kopplung Median',round(js[len(js)//2],3),'Spanne',round(js[0],3),'bis',round(js[-1],3),'n=',len(js))
vs=[junction(sub(C['Voynich'],265,s),10) for s in range(20)];vs.sort()
ls=[junction(sub(C['Latin'],265,s),10) for s in range(20)];ls.sort()
print('Voynich 265-Wort-Stücke Median',round(vs[10],3),' Latein',round(ls[10],3))
