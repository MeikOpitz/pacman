import json,collections,math,random
import numpy as np
d=json.load(open("mixtruth.json")); W=d["words"]; lab=d["labels"]
inv={}
for w,cs in d["cb"].items():
    for c in cs: inv[c]=w
C=collections.Counter(W); top=[w for w,_ in C.most_common(400)]
ctxw=[w for w,_ in C.most_common(300)]; ci={w:i for i,w in enumerate(ctxw)}; ti={w:i for i,w in enumerate(top)}
M=np.zeros((len(top),2*len(ctxw)))
for i,w in enumerate(W):
    if w not in ti: continue
    if i>0 and W[i-1] in ci: M[ti[w],ci[W[i-1]]]+=1
    if i+1<len(W) and W[i+1] in ci: M[ti[w],len(ctxw)+ci[W[i+1]]]+=1
P=M/ (M.sum(1,keepdims=True)+1e-9); Q=P.sum(0,keepdims=True)/len(top)
with np.errstate(divide="ignore",invalid="ignore"): PM=np.log(P/(Q+1e-12)); PM[~np.isfinite(PM)]=0; PM=np.maximum(PM,0)
X=PM/ (np.linalg.norm(PM,axis=1,keepdims=True)+1e-9); S=X@X.T; np.fill_diagonal(S,-1)
# for top codewords that are nomenclator words, is the most similar type its homophone?
ok=tot=0
for i,w in enumerate(top[:150]):
    if w not in inv: continue
    j=int(np.argmax(S[i])); tot+=1; ok+= inv.get(top[j])==inv[w] and top[j]!=w
print(f"Test: häufigste 150 Codewörter – ähnlichster Kontext-Nachbar ist sein Zwilling (gleiches Wort): {ok}/{tot} = {100*ok/tot:.0f}% (Zufall ≈ {100/len(top):.1f}%)")
