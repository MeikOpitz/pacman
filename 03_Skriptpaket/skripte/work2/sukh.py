import json,re,collections,numpy as np
V=json.load(open('/home/claude/work/lines.json'))
def toks(w):
    w=w.replace('ch','C').replace('sh','S').replace('ckh','K').replace('cth','T').replace('cph','P').replace('cfh','F')
    return list(w)
words=[toks(w) for f,lg,s,ws in V for w in ws if re.fullmatch('[a-z]+',w)]
A=sorted({c for w in words for c in w})
ix={c:i for i,c in enumerate(A)}; M=np.zeros((len(A),len(A)))
for w in words:
    for a,b in zip(w,w[1:]):
        if a!=b: M[ix[a],ix[b]]+=1;M[ix[b],ix[a]]+=1
freq=collections.Counter(c for w in words for c in w)
keep=[c for c in A if freq[c]>=300]; ki=[ix[c] for c in keep]; M=M[np.ix_(ki,ki)]
s=M.sum(1).copy(); vow=[]
cons=set(range(len(keep)))
while True:
    cand=[i for i in cons]; i=max(cand,key=lambda j:s[j])
    if s[i]<=0: break
    vow.append(i); cons.remove(i)
    for j in cons: s[j]-=2*M[j,i]
print('Sukhotin-"Vokale":',[keep[i] for i in vow])
print('"Konsonanten":',[keep[i] for i in cons])
