import json,collections,sys,time
import numpy as np
exec(open("hmm.py").read())
NV=int(sys.argv[1]); NC=int(sys.argv[2]); seeds=int(sys.argv[3])
import re
norm=lambda w: re.sub("e+","e",re.sub("^q","",w)).replace("sh","ch")
d=json.load(open(sys.argv[5])); W=[norm(w) for w in d["words"]]
inv={norm(c):w for w,cs in d["cb"].items() for c in cs}
mode=sys.argv[4]
lat=latin_words(only_secreta=(mode=='ober'),bible=(mode!='ohnebibel'))
V=[w for w,_ in collections.Counter(lat).most_common(NV)]
S,T,pi=build_lm(lat,V)
C=collections.Counter(W); top=[w for w,_ in C.most_common(NC)]; ci={w:i for i,w in enumerate(top)}
obs=[ci.get(w,NC) for w in W]
best=None; t0=time.time()
for sd in range(seeds):
    Bm,ll,Gm=em(obs,NC+1,S,T,pi,iters=40,seed=sd)
    if best is None or ll>best[1]: best=(Bm,ll,Gm)
Bm,ll,Gm=best
# decode each cipher type -> argmax_state P(state|type) ∝ P(type|state)*P(state)
Gn=Gm[:-1,:]  # exclude #SP
dec={top[j]:S[int(np.argmax(Gn[:,j]))] for j in range(NC)}
sp={top[j]:Gm[-1,j]/Gm[:,j].sum() for j in range(NC)}
ok=tot=0; rows=[]
for j,c in enumerate(top):
    if c in inv:
        tot+=C[c]; ok+=C[c]*(dec[c]==inv[c]); rows.append((c,inv[c],dec[c],round(sp[c],2)))
print(f"Latein-Vokabular {NV}, Voynich-Typen {NC}: Log-Likelihood {ll:.0f} | Codewort-Vorkommen richtig gelesen: {100*ok/tot:.0f}% | Zeit {time.time()-t0:.0f}s")
print("Beispiele (Codewort, Wahrheit, gelesen):",rows[:25])
