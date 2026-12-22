import re,collections,math,statistics,random
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
meta={};groups=collections.defaultdict(list);text=collections.defaultdict(list);pagetext=collections.defaultdict(list)
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)>\s*<!(.*)>",l)
    if m: meta[m.group(1)]=dict(re.findall(r"\$(\w)=(\w)",m.group(2))); continue
    m=re.match(r"<(f\d+[rv]\d?)\.(\d+),.(\w\w)>\s*(.*)",l)
    if not m: continue
    f=m.group(1); ws=clean(m.group(4)); sec=meta.get(f,{}).get("I","?")
    if not ws: continue
    if m.group(3).startswith("L"): groups[(f,m.group(3))].append(ws[0])
    elif m.group(3)[0] in "PCR": text[sec]+=ws; pagetext[f]+=ws
labels=[w for ws in groups.values() for w in ws]; ALL=[w for v in text.values() for w in v]
def surprise(ws,ref):
    best=(0,None)
    for k in (1,2,3):
        c=collections.Counter(w[:k] for w in ws if len(w)>=k)
        for p,n in c.items():
            base=max(sum(w.startswith(p) for w in ref)/len(ref),1e-4); N=len(ws)
            pv=sum(math.comb(N,i)*base**i*(1-base)**(N-i) for i in range(n,N+1)); s=-math.log10(max(pv,1e-300))
            if s>best[0]: best=(s,p)
    return best
def rate(p,W): return sum(w.startswith(p) for w in W)/max(1,len(W))
allp=collections.Counter(w[:k] for w in ALL for k in (1,2,3) if len(w)>k)
res=[]
for g,ws in groups.items():
    if len(ws)<8: continue
    s,p=surprise(ws,labels)
    if s<3: continue
    sec=meta.get(g[0],{}).get("I","?"); T=text.get(sec,[])
    if len(T)<500 or rate(p,ALL)==0: continue
    R=rate(p,T)/rate(p,ALL)
    base=rate(p,ALL); peers=[q for q in allp if len(q)==len(p) and q!=p and 0.5*base<=rate(q,ALL)<=2*base]
    pr=[rate(q,T)/rate(q,ALL) for q in peers]
    pct=sum(x<R for x in pr)/max(1,len(pr))
    res.append((g,sec,p,round(s,1),round(R,2),round(pct,2),len(pr)))
for r in sorted(res,key=lambda x:-x[3]): print(r)
pcts=[r[5] for r in res]; print("Mittleres Perzentil der Anreicherung im eigenen Abschnitt:",round(statistics.mean(pcts),2),"(Zufall 0.5), n =",len(pcts),
"| über 0.8:",sum(p>0.8 for p in pcts),"unter 0.2:",sum(p<0.2 for p in pcts))
