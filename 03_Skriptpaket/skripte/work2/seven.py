import random
S={
 "f49v Spalte":"f o r y e @140 k s p o @192 y e @140 @164 p o @192 y e @140 d y e k y",
 "f66r Spalte":"y o s sh y d o f @169 x air d sh y f f y o d s f c @172 x t o @195 l r t o x p d",
 "f57v Ring (4x17)":"o l d r v x k m f @169 v t r @170 @171 y I @172 o l d r v x k m f @169 v t r @170 @171 y c @172 o l d r v x k m f @169 v t r @170 @171 y c @172 o l d r v x k m f @169 v t r @170 @171 y c @172",
 "f76r Rand":"s d q s o l k r s",
 "f75v Rand":"s l l o r s",
 "f69r Sternpunkte":"y d o l s e",
}
def prof(c,L): return [sum(c[i]==c[i+l] for i in range(len(c)-l)) for l in range(1,L+1)]
random.seed(2)
for nm,s in S.items():
    c=s.split(); L=min(20,len(c)-3)
    if L<3: print(f"{nm:18s} zu kurz ({len(c)})"); continue
    p=prof(c,L); best=max(range(L),key=lambda i:p[i])
    nmax=[]
    for _ in range(5000):
        x=c[:]; random.shuffle(x); nmax.append(max(prof(x,L)))
    pv=sum(v>=p[best] for v in nmax)/len(nmax)
    print(f"{nm:18s} Länge {len(c):2d} | stärkster Abstand {best+1:2d} ({p[best]} Treffer) | Abstand 7: {p[6] if L>=7 else '-'} | p = {pv:.3f}")
# Kommen die f49v-Zyklusglieder in derselben Reihenfolge woanders vor?
cyc=["y","e","p","o","r"]
for nm,s in S.items():
    c=s.split(); hits=[i for i in range(len(c)-1) if c[i]=="p" and c[i+1]=="o"] ; ye=[i for i in range(len(c)-1) if c[i]=="y" and c[i+1] in("e","c")]
    print(f"  {nm:18s} 'p o' an {hits} | 'y e/c' an {ye}")
