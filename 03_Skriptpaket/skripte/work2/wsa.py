import json,collections,sys,re,subprocess,math
import numpy as np
exec(open("hmm.py").read())
norm=lambda w: re.sub("e+","e",re.sub("^q","",w)).replace("sh","ch")
def prep_lm(lat,NV,tag):
    V=[w for w,_ in collections.Counter(lat).most_common(NV)]
    S_,T,pi=build_lm(lat,V)
    with open(f"wlm_{tag}.txt","w") as f:
        f.write("\n".join(f"{x:.6f}" for x in np.log(T).ravel())+"\n"+"\n".join(f"{x:.8f}" for x in pi)+"\n")
    return S_
def solve_words(W,NC,S_,tag,iters=30000000,seeds=(1,2,3),Wt=1.0,T0=2.0):
    C=collections.Counter(W); top=[w for w,_ in C.most_common(NC)]; ci={w:i for i,w in enumerate(top)}
    obs=[ci.get(w,NC) for w in W]
    with open(f"wseq_{tag}.txt","w") as f: f.write(f"{len(obs)} {NC+1} {len(S_)} {len(S_)-1}\n"+" ".join(map(str,obs))+f"\n1 {NC}\n")
    best=None
    for sd in seeds:
        out=subprocess.run(["./wsolver",f"wseq_{tag}.txt",f"wlm_{tag}.txt",str(iters),str(sd),str(Wt),str(T0)],capture_output=True,text=True).stdout.split("\n")
        sc=float(out[0]); key=list(map(int,out[1].split()))
        if best is None or sc>best[0]: best=(sc,key)
    return best[0],{top[j]:S_[best[1][j]] for j in range(NC)},C,top
if __name__=="__main__":
    mode=sys.argv[1]; NV=int(sys.argv[2]); NC=int(sys.argv[3])
    d=json.load(open("mixtruth2.json")); W=[norm(w) for w in d["words"]]
    inv={norm(c):w for w,cs in d["cb"].items() for c in cs}
    lat=latin_words(only_secreta=(mode=="ober"),bible=False)
    S_=prep_lm(lat,NV,mode+sys.argv[4])
    sc,dec,C,top=solve_words(W,NC,S_,mode+sys.argv[4],Wt=float(sys.argv[4]))
    ok=tot=0
    for c in top:
        if c in inv: tot+=C[c]; ok+=C[c]*(dec[c]==inv[c])
    nt=sum(1 for c in top[:60] if c in inv and dec[c]==inv[c])
    print(f"{mode}: Score {sc:.3f} | Codewort-Vorkommen richtig {100*ok/tot:.0f}% | von den 60 häufigsten Typen richtig: {nt}")
    print("  ",[(c,inv.get(c,'#'),dec[c]) for c in top[:30]])
