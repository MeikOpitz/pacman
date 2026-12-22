import re,json,collections,math,random,sys
random.seed(4)
sys.path.insert(0,"/home/claude/ca"); from split import split
txt=open("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt",errors="ignore").read()
NL=[re.findall(r"[a-z]+",l) for l in txt.splitlines() if l.strip()]
HM=json.load(open("homo_4_0.3.json")); HL=[HM[i:i+9] for i in range(0,len(HM),9)]
V=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in json.load(open('/home/claude/work/lines.json'))]
def mi(p):
    n=len(p);a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);c=collections.Counter(p)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
ini=lambda w:"q" if w.startswith("q") else w[0]
def junc(L):
    P=[(a[-1],ini(b)) for l in L for a,b in zip(l,l[1:])]; s=[]
    for _ in range(8):
        LL=[l[:] for l in L]; [random.shuffle(l) for l in LL]; s.append(mi([(a[-1],ini(b)) for l in LL for a,b in zip(l,l[1:])]))
    return mi(P)-sum(s)/len(s)
def blocked(W):
    sp=[split(w,"vokal") for w in W]; S=collections.Counter(s for s,e in sp);E=collections.Counter(e for s,e in sp);C=collections.Counter(sp);n=len(W)
    ts=[s for s,_ in S.most_common(20)]; te=[e for e,_ in E.most_common(20)]; tot=b=0
    for s in ts:
        for e in te:
            if S[s]*E[e]/n>=3: tot+=1; b+=C[(s,e)]==0
    return b/tot
def hapax(W): c=collections.Counter(W); return sum(v==1 for v in c.values())/len(c)
for name,L in [("Voynich",V),("Naibbe (Greshko, Original)",NL),("eigenes Modell homo_4_0.3",HL)]:
    W=[w for l in L for w in l][:34000]
    print(f"{name:28s} Kopplung {junc(L):.3f} Bit | gesperrt Stamm×Endung {blocked(W):.1%} | Hapax {hapax(W):.2f} | q-Anteil {sum(w.startswith('q') for w in W)/len(W):.3f}")
