import random
f49=("f o r y e @140 k s p o @192 y e @140 @164 p o @192 y e @140 d y e k y").split()
f57=("o l d r v x k m f @169 v t r @170 @171 y c @172 o l d r v x k m f @169 v t r @170 @171 y c @172").split()
f66=("y o s sh y d o f @169 x air d sh y f f y o d s f c @172 x t o @195 l r").split()
def cls(g):
    if g.startswith("@"): return "S"          # Sonderzeichen als Klasse
    return {"e":"c"}.get(g,g)                 # e und c gleichsetzen
def local(a,b):
    a=[cls(x) for x in a]; b=[cls(x) for x in b]
    H=[[0]*(len(b)+1) for _ in range(len(a)+1)]; best=0
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1):
            s=2 if a[i-1]==b[j-1] else -1
            H[i][j]=max(0,H[i-1][j-1]+s,H[i-1][j]-2,H[i][j-1]-2); best=max(best,H[i][j])
    return best
random.seed(1)
for nm,(a,b) in {"f49v ↔ f57v":(f49,f57),"f49v ↔ f66r":(f49,f66),"f66r ↔ f57v (Kontrolle, bekannt verwandt)":(f66,f57)}.items():
    s=local(a,b); null=[]
    for _ in range(3000):
        x=a[:]; random.shuffle(x); null.append(local(x,b))
    print(f"{nm:42s} Ausrichtungs-Wert {s:2d} | Zufall {sum(null)/len(null):.1f}, p = {sum(v>=s for v in null)/len(null):.3f}")
# Motiv: Paar + Sonderzeichen
for nm,seq in [("f49v",f49),("f57v",f57[:17]),("f66r",f66)]:
    mot=[" ".join(seq[i-2:i+1]) for i,g in enumerate(seq) if g.startswith("@") and i>=2]
    print(f"{nm}: Zeichenpaar vor Sonderzeichen: {mot}")
