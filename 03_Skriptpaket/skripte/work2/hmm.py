import re,json,collections,math,random,glob,unicodedata,sys
import numpy as np
def clean(t):
    t="".join(c for c in unicodedata.normalize("NFD",t) if unicodedata.category(c)!="Mn").lower()
    return t
B="/home/claude/vdata/Voynich-public/R code/Historical_texts/original/"
def latin_words(include_secreta=False,only_secreta=False,bible=True):
    txt=""
    if only_secreta:
        txt=open(B+"Secreta_Secretorum_LAT",errors="ignore").read()
        ws=re.findall(r"[a-z]+",clean(txt).replace("j","i").replace("v","u").replace("ae","e")); return ws
    for f in ["Latin_Aix","Latin_Adso"]+(["Secreta_Secretorum_LAT"] if include_secreta else []): txt+=open(B+f,errors="ignore").read()+" "
    for f in glob.glob("/home/claude/dl3/lat_text_latin_library/apicius/*.txt"): txt+=open(f,errors="ignore").read()+" "
    for f in (glob.glob("/home/claude/dl5/bible-corpus/bibles/Latin.xml") if bible else []):
        t=open(f,errors="ignore").read(); txt+=" ".join(re.findall(r"<seg[^>]*>(.*?)</seg>",t,re.S))
    ws=re.findall(r"[a-z]+",clean(txt).replace("j","i").replace("v","u").replace("ae","e"))
    return ws
def build_lm(ws,V):
    vs=set(V); seq=[]
    for w in ws:
        if w in vs: seq.append(w)
        else: seq+= ["#SP"]*max(1,round(len(w)/1.75))
    S=V+["#SP"]; si={s:i for i,s in enumerate(S)}
    T=np.full((len(S),len(S)),0.1)
    for a,b in zip(seq,seq[1:]): T[si[a],si[b]]+=1
    T/=T.sum(1,keepdims=True)
    pi=np.bincount([si[s] for s in seq],minlength=len(S)).astype(float)+1; pi/=pi.sum()
    return S,T,pi
def em(obs,nobs,S,T,pi,iters=60,seed=0,fixedB=None):
    rng=np.random.default_rng(seed); N=len(S); L=len(obs)
    # init emissions: frequency-rank-matched noise
    Bm=rng.random((N,nobs))+0.5; Bm/=Bm.sum(1,keepdims=True)
    o=np.array(obs)
    for it in range(iters):
        al=np.zeros((L,N)); c=np.zeros(L)
        a=pi*Bm[:,o[0]]; c[0]=a.sum(); al[0]=a/c[0]
        for t in range(1,L):
            a=(al[t-1]@T)*Bm[:,o[t]]; c[t]=a.sum(); al[t]=a/c[t]
        be=np.ones(N); gam_acc=np.zeros((N,nobs))
        g=al[-1]*be; gam_acc[:,o[-1]]+=g/g.sum()
        for t in range(L-2,-1,-1):
            be=(T@(Bm[:,o[t+1]]*be))/c[t+1]
            g=al[t]*be; gam_acc[:,o[t]]+=g/g.sum()
        G_last=gam_acc.copy()
        Bm=gam_acc+1e-3; Bm/=Bm.sum(1,keepdims=True)
        ll=np.log(c).sum()
    return Bm,ll,G_last
