import re,json,math,random,collections,numpy as np
random.seed(1)
B="/home/claude/vdata/Voynich-public/R code/"
def rd(p,low=True):
    t=open(p,errors="ignore").read(); t=t.lower() if low else t
    return re.findall(r"[a-z]+",t)
V=json.load(open('/home/claude/work/lines.json'))
voy=[w for f,lg,s,ws in V for w in ws if re.fullmatch('[a-z]+',w)]
T={'Voynich':voy,
 'Latein (Secreta)':rd(B+"Historical_texts/original/Secreta_Secretorum_LAT"),
 'Latein (Picatrix)':rd(B+"Historical_texts/original/Picatrix"),
 'Italienisch':rd(B+"Historical_texts/original/Old Italian Rettorica.txt"),
 'Englisch (Secreta)':rd(B+"Historical_texts/original/Secreta_Secretorum_ENG"),
 'Timm-Generator':rd(B+"Gibberish_texts/TimmSchinner"),
 'Naibbe-Chiffre':rd("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt"),
}
N=min(len(v) for v in T.values()); N=min(N,30000)
def zipf(w):
    c=np.array(sorted(collections.Counter(w).values(),reverse=True),float)[:1000]
    r=np.arange(1,len(c)+1); return -np.polyfit(np.log(r),np.log(c),1)[0]
def heaps(w):
    s=set();xs=[];ys=[]
    for i,x in enumerate(w,1):
        s.add(x)
        if i%500==0: xs.append(math.log(i));ys.append(math.log(len(s)))
    return np.polyfit(xs,ys,1)[0]
def brevity(w):
    c=collections.Counter(w); ws=[k for k,v in c.items() if v>=2]
    f=np.array([math.log(c[k]) for k in ws]); L=np.array([len(k) for k in ws],float)
    rf=f.argsort().argsort(); rl=L.argsort().argsort(); return np.corrcoef(rf,rl)[0,1]
def mz(w,chunk=500):  # Montemurro-Zanette style: info of word distribution over chunks vs shuffled
    def H(seq):
        P=len(seq)//chunk; seq=seq[:P*chunk]; c=collections.Counter(seq); tot=0
        for k,n in c.items():
            if n<10: continue
            cnt=collections.Counter(i//chunk for i,x in enumerate(seq) if x==k)
            h=-sum(v/n*math.log2(v/n) for v in cnt.values()); tot+=n*h
        return tot
    idx=collections.defaultdict(list)
    seq=w; P=len(seq)//chunk; seq=seq[:P*chunk]
    real=0;shuf=0;c=collections.Counter(seq)
    pos=collections.defaultdict(list)
    for i,x in enumerate(seq): pos[x].append(i//chunk)
    sh=seq[:];random.shuffle(sh);pos2=collections.defaultdict(list)
    for i,x in enumerate(sh): pos2[x].append(i//chunk)
    for k,n in c.items():
        if n<10: continue
        for p,acc in ((pos[k],0),(pos2[k],1)):
            cnt=collections.Counter(p);h=-sum(v/n*math.log2(v/n) for v in cnt.values())
            if acc==0: real+=n*h
            else: shuf+=n*h
    return (shuf-real)/len(seq)
def dfa(w):
    c=collections.Counter(w); x=np.array([math.log(c[k]) for k in w]); y=np.cumsum(x-x.mean())
    ns=[16,32,64,128,256,512,1024]; F=[]
    for n in ns:
        m=len(y)//n; r=[]
        for i in range(m):
            seg=y[i*n:(i+1)*n]; t=np.arange(n); p=np.polyfit(t,seg,1); r.append(np.mean((seg-np.polyval(p,t))**2))
        F.append(math.sqrt(np.mean(r)))
    return np.polyfit(np.log(ns),np.log(F),1)[0]
print(f"{'Text':20s} {'Zipf':>5s} {'Heaps':>6s} {'Kürze':>6s} {'Themen-Info':>11s} {'Hurst':>6s}  (je {N} Wörter)")
for k,w in T.items():
    w=w[:N]; print(f"{k:20s} {zipf(w):5.2f} {heaps(w):6.2f} {brevity(w):6.2f} {mz(w):11.3f} {dfa(w):6.2f}")
