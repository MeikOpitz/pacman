import re,glob,os,math,random,collections,unicodedata,json
def norm(s): return "".join(c for c in unicodedata.normalize("NFD",s.lower()) if not unicodedata.combining(c))
def bible(p,N=40000):
    t=open(p,errors="ignore").read();segs=re.findall(r"<seg[^>]*>(.*?)</seg>",t,flags=re.S)
    out=[];n=0
    for s in segs:
        l=re.findall(r"[a-z]+",norm(s))
        if len(l)>1: out.append(l);n+=len(l)
        if n>N:break
    return out
def zl(lang):
    out=[];L=None
    for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
        m=re.match(r'<(f\w+)>\s+<!.*\$L=(\w)',l)
        if m: L=m.group(2);continue
        m=re.match(r'<(f\w+)\.\d+,([@+=*&~])(\w)\d*>\s+(.*)',l)
        if not m or m.group(3)!='P' or L!=lang: continue
        t=m.group(4);t=re.sub(r'<[^>]*>','',t);t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t);t=re.sub(r'[{}]','',t).replace(',','')
        ws=[w for w in t.split('.') if re.fullmatch('[a-z]+',w)]
        if len(ws)>1: out.append(ws)
    return out
def sukhotin(L):
    M=collections.defaultdict(collections.Counter)
    for l in L:
        for w in l:
            for a,b in zip(w,w[1:]):
                if a!=b: M[a][b]+=1;M[b][a]+=1
    letters=[c for c in M if sum(M[c].values())>50]
    s={c:sum(M[c][d] for d in letters) for c in letters};V=set()
    while True:
        c=max((x for x in letters if x not in V),key=lambda x:s[x],default=None)
        if c is None or s[c]<=0: break
        V.add(c)
        for d in letters:
            if d not in V: s[d]-=2*M[d][c]
    return V
def metrics(L,V,seed=1):
    cls=lambda ch:'V' if ch in V else 'C'
    r=random.Random(seed)
    P=collections.Counter();S=collections.Counter();E=collections.Counter();SH=collections.Counter()
    for l in L:
        for a,b in zip(l,l[1:]): P[(cls(a[-1]),cls(b[0]))]+=1;E[(a[-1],b[0])]+=1
        for _ in range(5):
            m=l[:];r.shuffle(m)
            for a,b in zip(m,m[1:]): S[(cls(a[-1]),cls(b[0]))]+=1;SH[(a[-1],b[0])]+=1
    lift={k:P[k]/(S[k]/5) for k in P}
    idx=math.log(lift[('V','C')]*lift[('C','V')]/(lift[('V','V')]*lift[('C','C')]))
    def mi(C):
        n=sum(C.values());A=collections.Counter();B=collections.Counter()
        for (a,b),c in C.items():A[a]+=c;B[b]+=c
        return sum(c/n*math.log2(c*n/(A[a]*B[b])) for (a,b),c in C.items())
    Ec=collections.Counter({k:v/5 for k,v in SH.items()})
    return idx,mi(E)-mi(Ec),lift
res={}
for lg in 'AB':
    L=zl(lg);V=sukhotin(L);res['Voynich '+lg]=(metrics(L,V)[:2],''.join(sorted(V)))
for p in sorted(glob.glob('/home/claude/dl5/bible-corpus/bibles/*.xml'))+['/home/claude/dl8/Gaelic-PART.xml','/home/claude/dl8/Manx-PART.xml']:
    n=os.path.basename(p)[:-4].replace('-NT','').replace('-PART','')
    L=bible(p)
    if sum(map(len,L))<20000: continue
    V=sukhotin(L);res[n]=(metrics(L,V)[:2],''.join(sorted(V)))
json.dump(res,open('/home/claude/work8/sandhi.json','w'))
for k,((i,m),v) in sorted(res.items(),key=lambda x:-x[1][0][0]): print(f"{k:14s} CV-Index {i:6.2f}  Kopplung {m:.3f} bit  Vokale {v}")
