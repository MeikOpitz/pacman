exec(open('naibbeS.py').read().split("N=50000")[0])
import math
VA=zl('A')
def encrypt2(beta,pq,seed=1):
    r=random.Random(seed);out=[];prev='#'
    for t in toks:
        try: opts=options(t)
        except KeyError: continue
        ws=[w*(lift(prev[-1],s2(g))**beta if prev!='#' else 1) for g,w in opts]
        g=r.choices([g for g,_ in opts],ws)[0]
        if prev.endswith('y') and g.startswith('o') and r.random()<pq: g='q'+g
        out.append(g); prev=g
    return [out[i:i+9] for i in range(0,len(out),9)]
def H(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
def feats(L):
    ws=[w for l in L for w in l][:20000]
    lens=collections.Counter(min(len(w),12) for w in ws)
    uni=collections.Counter(ch for w in ws for ch in '^'+w+'$');bi=collections.Counter(a+b for w in ws for a,b in zip('^'+w,w+'$'))
    h2=H(bi)-H(uni)
    st=collections.Counter(w[0] for l in L for w in l[1:-1]); ls=collections.Counter(l[0][0] for l in L if len(l)>2)
    en=collections.Counter(w[-1] for l in L for w in l[1:-1]); le=collections.Counter(l[-1][-1] for l in L if len(l)>2)
    def js(a,b):
        k=set(a)|set(b);na=sum(a.values());nb=sum(b.values());s=0
        for x in k:
            p=a[x]/na;q=b[x]/nb;m=(p+q)/2
            s+= (p*math.log2(p/m) if p else 0)+(q*math.log2(q/m) if q else 0)
        return s/2
    return dict(len=sum(len(w) for w in ws)/len(ws),lens=lens,TTR=len(set(ws[:15000]))/15000,h2=h2,
                anfang=js(st,ls),ende=js(en,le),hapax=sum(1 for w,c in collections.Counter(ws).items() if c==1)/len(ws))
def jsd(a,b):
    k=set(a)|set(b);na=sum(a.values());nb=sum(b.values());s=0
    for x in k:
        p=a[x]/na;q=b[x]/nb;m=(p+q)/2
        s+=(p*math.log2(p/m) if p else 0)+(q*math.log2(q/m) if q else 0)
    return s/2
C={'Voynich B':VB,'Voynich A':VA,'Naibbe':encrypt2(0,0),'Naibbe-S 1,5':encrypt2(1.5,0),'Naibbe-S 1+q':encrypt2(1,0.6),'Naibbe-S 1,5+q':encrypt2(1.5,0.5)}
FB=feats(VB)
print(f"{'':16s}Wortl  JS-Länge TTR   Hapax  h2    Zeilenanf Zeilenende Kopplung  q(y/nrls)   Endung +Wort")
for n,L in C.items():
    f=feats(L);k,e,w=run(L);q=qrate(L)
    print(f"{n:16s}{f['len']:.2f}  {jsd(f['lens'],FB['lens']):.3f}   {f['TTR']:.2f}  {f['hapax']:.2f}  {f['h2']:.2f}  {f['anfang']:.3f}     {f['ende']:.3f}     {coupling(L):.3f}   {q['y']}/{q['n/r/l/s']}  {e:5.1f} {w:5.1f}")
