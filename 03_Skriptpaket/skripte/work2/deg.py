import random,statistics,math
src=open("astro.py").read(); exec(src[:src.index('print("== Test 1')])
T={ "Widder":("MMMMMMMMFMMMMMMFFFFFFFMMMMMMMM","DDDLLLLLDDDDDDDDLLLLVVVVLLLLLV",[6,11,16,23,29],[19]),
 "Stier":("FFFFFMMMMMMFFFFFFMMMMFFFMMMMMM","DDDLLLLVVVVVLLLVVVVVLLLLLLLLDD",[5,12,24,25],[3,15,27]),
 "Zwillinge":("FFFFFMMMMMMMMMMMFFFFFFMMMMFFFF","LLLLDDDLLLLLVVVVDLLLLLDDDDDVVV",[2,12,17,26,30],[11]),
 "Krebs":("MMFFFFFFMMFFMMMMMMMMMMMFFFFMMM","LLLLLLLLLLLLDDVVVVSSLLLLLLLLVV",[12,17,23,26,30],[1,2,3,4,15]),
 "Löwe":("MMMMMFFFMMMMMMMFFFFFFFFMMMMMMM","DDDDDDDDDDSSSSSSSSSSVVVVVLLLLL",[6,13,15,22,23,28],[2,5,7,19]),
 "Jungfrau":("FFFFFFFFMMMMFFFFFFFFMMMMMMMMMM","DDDDDLLLVVLLLLLLSSSSSSVVVVVDDD",[8,13,16,21,22],[3,14,20]),
 "Waage":("MMMMMFFFFFFFFFFMMMMMFFFFFFFMMM","LLLLLDDDDDLLLLLLLLDDDLLLLLLVVV",[1,7,20,30],[3,15,21]),
 "Skorpion":("MMMMFFFFFFFFFFMMMFFFFFFFMMMMMM","DDDLLLLLVVVVVVLLLLLLLLSSVVVVDD",[9,10,22,23,27],[7,18,20]),
 "Schütze":("MMFFFMMMMMMMFFFFFFFFFFFFMMMMMM","LLLLLLLLLDDDLLLLLLLSSSSLLLLLLL",[7,12,15,24,27,30],[13,20])}
pagesof={}
for f in order: pagesof.setdefault(sign[f],[]).append(f)
def seq(z,ringrev,dirrev):
    rs=[r for f in pagesof[z] for r in rings[f]]
    if ringrev: rs=rs[::-1]
    s=[x.split()[0] if x else "" for r in rs for x in r]
    return s[::-1] if dirrev else s
targets={"männlich":lambda z,d:T[z][0][d]=="M","hell":lambda z,d:T[z][1][d]=="L","dunkel":lambda z,d:T[z][1][d]=="D",
         "leer/rauchig":lambda z,d:T[z][1][d] in "VS","Grube":lambda z,d:d+1 in T[z][2],"Glück":lambda z,d:d+1 in T[z][3]}
feats={"ot- statt ok-":lambda w:(True if w.startswith("ot") else False if w.startswith("ok") else None),
       "endet auf -y":lambda w:w.endswith("y"),"lang (>=6)":lambda w:len(w)>=6,"enthält a":lambda w:"a" in w}
def phi(pairs):
    n=len(pairs); a=sum(x for x,_ in pairs); b=sum(y for _,y in pairs); c=sum(x and y for x,y in pairs)
    den=math.sqrt(a*(n-a)*b*(n-b)) or 1; return (n*c-a*b)/den
def stats(S):
    out={}
    for fn,F in feats.items():
        for tn,G in targets.items():
            p=[]
            for z,s in S.items():
                for d,w in enumerate(s[:30]):
                    v=F(w)
                    if v is not None: p.append((v,G(z,d)))
            out[(fn,tn)]=phi(p)
    return out
variants=[(a,b) for a in (0,1) for b in (0,1)]
obs={v:stats({z:seq(z,*v) for z in T}) for v in variants}
best=max(((abs(r),v,k,r) for v,o in obs.items() for k,r in o.items()))
print("Stärkster Zusammenhang:",best[2],"Variante",best[1],f"phi={best[3]:+.3f}")
for v in variants:
    top=sorted(obs[v].items(),key=lambda x:-abs(x[1]))[:3]; print("  Variante",v,[(k,round(r,3)) for k,r in top])
nul=[]
for _ in range(500):
    m=0
    for v in variants:
        S={}
        for z in T: s=seq(z,*v); random.shuffle(s); S[z]=s
        m=max(m,max(abs(r) for r in stats(S).values()))
    nul.append(m)
print(f"Zufall (Beschriftungen gemischt, bestes von {len(variants)*len(feats)*len(targets)} Kombinationen): Ø {statistics.mean(nul):.3f}, p = {sum(x>=best[0] for x in nul)/len(nul):.3f}")
