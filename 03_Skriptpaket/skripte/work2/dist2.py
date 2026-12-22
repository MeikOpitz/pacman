exec(open('common_pa.py').read())
import math,random,collections
def evs(lines):
    E=[]
    for l in lines:
        for i in range(2,len(l)): E.append((l[i-2],l[i-1],l[i][:2]))
    return E
def cvm(E,fn,bo,K=5,a=2.0,b=5.0):
    random.seed(4);idx=list(range(len(E)));random.shuffle(idx);L=0;n=0
    V=len(set(e[2] for e in E))
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(collections.Counter);cb=collections.defaultdict(collections.Counter);g=collections.Counter()
        for i in idx:
            if i in te: continue
            e=E[i];c[fn(e)][e[2]]+=1;cb[bo(e)][e[2]]+=1;g[e[2]]+=1
        G=sum(g.values())
        for i in te:
            e=E[i];y=e[2];pg=(g[y]+1)/(G+V)
            bb=cb[bo(e)];pb=(bb[y]+b*pg)/(sum(bb.values())+b)
            cc=c[fn(e)];p=(cc[y]+a*pb)/(sum(cc.values())+a)
            L+=-math.log2(p);n+=1
    return L/n
def run(name,lines):
    E=evs(lines)
    e1=lambda e:end(e[1],2)
    H0=cvm(E,lambda e:'',lambda e:'')
    A=cvm(E,e1,lambda e:'')
    B=cvm(E,lambda e:e[1],e1)
    C=cvm(E,lambda e:e1(e)+'|'+end(e[0],2),e1)
    D=cvm(E,lambda e:e[1]+'|'+end(e[0],2),lambda e:e[1])
    print(f"{name:12s} n={len(E):6d}  Endung(-1) {100*(H0-A)/H0:5.1f}% | +ganzes Wort(-1) {100*(A-B)/H0:+5.2f} | +Endung(-2) {100*(A-C)/H0:+5.2f} | Wort(-1)+Endung(-2) über Wort(-1) {100*(B-D)/H0:+5.2f}",flush=True)
for n in ['Voynich','Latin','Italian','German','French','Gälisch','Manx','Timm-Gen.','Naibbe']: run(n,C[n])
