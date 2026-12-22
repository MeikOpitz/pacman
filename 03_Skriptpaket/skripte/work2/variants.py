import json,re,collections,random
import numpy as np
random.seed(1)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def analyse(W,name,inv=None):
    C=collections.Counter(W); top=[w for w,_ in C.most_common(400)]
    ctxw=[w for w,_ in C.most_common(300)]; ci={w:i for i,w in enumerate(ctxw)}; ti={w:i for i,w in enumerate(top)}
    M=np.zeros((len(top),2*len(ctxw)))
    for i,w in enumerate(W):
        if w not in ti: continue
        if i>0 and W[i-1] in ci: M[ti[w],ci[W[i-1]]]+=1
        if i+1<len(W) and W[i+1] in ci: M[ti[w],len(ctxw)+ci[W[i+1]]]+=1
    P=M/(M.sum(1,keepdims=True)+1e-9); Q=P.mean(0,keepdims=True)
    with np.errstate(divide="ignore",invalid="ignore"): PM=np.log(P/(Q+1e-12)); PM[~np.isfinite(PM)]=0; PM=np.maximum(PM,0)
    X=PM/(np.linalg.norm(PM,axis=1,keepdims=True)+1e-9); S=X@X.T
    n=len(top)
    var=[(i,j) for i in range(n) for j in range(i+1,n) if lev(top[i],top[j])==1]
    oth=[(i,j) for i in range(n) for j in range(i+1,n) if lev(top[i],top[j])>=3 and abs(C[top[i]]-C[top[j]])<0.5*max(C[top[i]],C[top[j]])]
    sv=np.mean([S[i,j] for i,j in var]); so=np.mean([S[i,j] for i,j in random.sample(oth,min(3000,len(oth)))])
    np.fill_diagonal(S,-1); nn=[lev(top[i],top[int(np.argmax(S[i]))])<=1 for i in range(150)]
    print(f"{name:24s} Kontext-Ähnlichkeit: Schreibvarianten (1 Zeichen) {sv:.3f} | fremde Wörter {so:.3f} | Verhältnis {sv/so:.2f} | ähnlichster Kontext ist eine Schreibvariante: {100*sum(nn)/150:.0f}%")
    return S,top
V=json.load(open("/home/claude/work/lines.json")); vw=[w for f,lg,s,ws in V for w in ws if re.fullmatch("[a-z]+",w)]
S,top=analyse(vw,"Voynich")
lat=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower())[:37000]
analyse(lat,"Latein (Kontrolle)")
analyse(json.load(open("mixtruth.json"))["words"],"Codebuch-Modell")
ts=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:37000]
analyse(ts,"Unsinn Timm")
# show Voynich examples of variant pairs with highest context similarity
n=len(top); pairs=sorted([(S[i,j],top[i],top[j]) for i in range(n) for j in range(i+1,n) if lev(top[i],top[j])==1],reverse=True)[:12]
print("Voynich: Schreibvarianten mit ähnlichstem Kontext:",[(a,b,round(s,2)) for s,a,b in pairs])
