import re,collections,random,math,statistics,sys
random.seed(3)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
def voy(hand,sec="H"):
    meta={};lines=[]
    for l in open(Z,errors="ignore"):
        m=re.match(r"<(f\d+[rv]\d?)>\s*<!(.*)>",l)
        if m: meta[m.group(1)]=dict(re.findall(r"\$(\w)=(\w)",m.group(2))); continue
        m=re.match(r"<(f\d+[rv]\d?)\.\d+,.(\w)\w>\s*(.*)",l)
        if m and m.group(2)=="P":
            f=m.group(1); md=meta.get(f,{})
            if md.get("H")==hand and md.get("I")==sec:
                ws=clean(m.group(3))
                if ws: lines.append(ws)
    return lines
# --- method: anchor-context lexicon induction
def analyse(A,B,minf=6,win=2,verbose=True,nperm=200):
    ca=collections.Counter(w for l in A for w in l); cb=collections.Counter(w for l in B for w in l)
    na=sum(ca.values()); nb=sum(cb.values())
    # anchors: frequent in both with similar rel freq
    anchors=[w for w in ca if ca[w]>=minf and cb[w]>=minf and 0.33<(ca[w]/na)/(cb[w]/nb)<3]
    anchors=sorted(anchors,key=lambda w:-(ca[w]+cb[w]))[:60]
    S=set(anchors)
    # specific words: frequent in one, rare in other (ratio >5)
    spa=[w for w in ca if ca[w]>=minf and (cb[w]/nb)/(ca[w]/na)<0.2]
    spb=[w for w in cb if cb[w]>=minf and (ca[w]/na)/(cb[w]/nb)<0.2]
    def ctx(lines,targets):
        V={t:collections.Counter() for t in targets}
        for l in lines:
            for i,w in enumerate(l):
                if w in V:
                    for j in range(max(0,i-win),min(len(l),i+win+1)):
                        if j!=i and l[j] in S: V[w][(j-i,l[j])]+=1
                    V[w][("pos", "first" if i==0 else "last" if i==len(l)-1 else "mid")]+=1
        return V
    def cos(a,b):
        k=set(a)&set(b); n=sum(a[x]*b[x] for x in k)
        return n/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())+1e-9)
    def best(VA,VB):
        sims={(u,v):cos(VA[u],VB[v]) for u in VA for v in VB}
        bu={u:max(VB,key=lambda v:sims[(u,v)]) for u in VA}; bv={v:max(VA,key=lambda u:sims[(u,v)]) for v in VB}
        mutual=[(u,bu[u],sims[(u,bu[u])]) for u in VA if bv[bu[u]]==u]
        return mutual,statistics.mean(sims[(u,bu[u])] for u in VA)
    VA=ctx(A,spa); VB=ctx(B,spb)
    if not VA or not VB: return None
    mutual,ms=best(VA,VB)
    # null: shuffle specific-word tokens among their positions within B (keeps freq, kills context link)
    nulls=[];nmut=[]
    posB=[(i,j) for i,l in enumerate(B) for j,w in enumerate(l) if w in VB]
    for _ in range(nperm):
        toks=[B[i][j] for i,j in posB]; random.shuffle(toks)
        B2=[list(l) for l in B]
        for (i,j),t in zip(posB,toks): B2[i][j]=t
        m2,s2=best(VA,ctx(B2,spb)); nulls.append(s2); nmut.append(len(m2))
    p=sum(x>=ms for x in nulls)/len(nulls)
    if verbose:
        print(f"  Anker {len(anchors)} | nur-A-Wörter {len(spa)} | nur-B-Wörter {len(spb)}")
        print(f"  Ø beste Kontextähnlichkeit {ms:.3f} vs Zufall {statistics.mean(nulls):.3f} (p={p:.3f}) | gegenseitige Paare {len(mutual)} vs Zufall {statistics.mean(nmut):.1f}")
    return mutual,ms,statistics.mean(nulls),p
if __name__=="__main__":
    A=voy("1");B=voy("2")
    print("Kräuterseiten Schreiber 1:",sum(map(len,A)),"Wörter; Schreiber 2:",sum(map(len,B)),"Wörter")
    r=analyse(A,B)
    if r:
        for u,v,s in sorted(r[0],key=lambda x:-x[2])[:15]: print(f"   {u:10s} <-> {v:10s} {s:.2f}")
