import re,random,json,collections,math
exec(open("pred.py").read().split("R=json.load")[0])
random.seed(3)
B="/home/claude/vdata/Voynich-public/R code/"
txt=open(B+"Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower()
txt=re.sub(r"[^a-z]+"," ",txt)
sym=[c if c!=" " else "_" for c in txt][:37000]
freq=collections.Counter(sym)
def make(types_target,zipf):
    # Homophone je Zeichen proportional zur Häufigkeit
    tot=sum(freq.values()); var={}
    for c,n in freq.items(): var[c]=[c+"".join(chr(97+int(d)) for d in str(i)) for i in range(max(1,round(types_target*n/tot)))]
    out=[]
    for c in sym:
        v=var[c]
        if zipf: w=[1/(i+1) for i in range(len(v))]; out.append(random.choices(v,w)[0])
        else: out.append(random.choice(v))
    return out
def D(ws,lw=8): return [[f"p{i//300}","x","x",ws[i:i+lw]] for i in range(0,len(ws),lw)]
def ex(ws):
    r,s=excess(D(ws),lambda a,b:True,reps=4); return r-s
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)][:37000]
print(f"Voynich: {len(set(V))} Wortformen, Wortfolge-Info {ex(V):.3f} Bit")
for lab,t,z in [("1 Wort je Buchstabe (keine Varianten)",1,False),("Varianten, ~800 Formen, Zipf",800,True),("Varianten, ~8000 Formen, Zipf",8000,True),("Varianten, ~8000 Formen, gleich verteilt",8000,False)]:
    ws=make(t,z) if t>1 else sym
    C=collections.Counter(ws)
    print(f"{lab:42s}: {len(C):5d} Formen | Wortfolge-Info {ex(ws):.3f} Bit | häufigste Form {100*C.most_common(1)[0][1]/len(ws):.1f}% | Einmal-Formen {sum(v==1 for v in C.values())/len(C):.2f}")
C=collections.Counter(V); print(f"Voynich: häufigste Form {100*C.most_common(1)[0][1]/len(V):.1f}% | Einmal-Formen {sum(v==1 for v in C.values())/len(C):.2f}")
print("Klartextumfang, falls 1 Wort = 1 Buchstabe: ~",len(V)//6,"lateinische Wörter")

def gain_lag(P,rng,k):
    keys=list(P); rng.shuffle(keys); tr=set(keys[:len(keys)//2])
    uni=collections.Counter(); big=collections.Counter(); ctx=collections.Counter()
    for f in tr:
        for l in P[f]:
            uni.update(l)
            for a,b in zip(l,l[k:]): big[(a,b)]+=1; ctx[a]+=1
    V_=len(uni)+1; N=sum(uni.values()); pu=lambda w:(uni[w]+0.5)/(N+0.5*V_)
    g=0;n=0
    for f in keys[len(keys)//2:]:
        for l in P[f]:
            for a,b in zip(l,l[k:]): g+=math.log2(((big[(a,b)]+2*pu(b))/(ctx[a]+2))/pu(b)); n+=1
    return g/max(n,1)
def prof(ws,lw=12):
    P=pages_of(D(ws,lw)); S=shuffle_pages(P,random.Random(9)); out=[]
    for k in (1,2,3,4):
        out.append(sum(gain_lag(P,random.Random(r),k)-gain_lag(S,random.Random(r),k) for r in range(3))/3)
    return out
lat=re.findall(r"[a-z]+",txt)[:37000]
print("Ordnung nach Abstand 1/2/3/4 Wörter:")
for lab,ws in [("Voynich",V),("Wort=Buchstabe, 6000 Formen",make(8000,True)),("Wort=Buchstabe, 800 Formen",make(800,True)),("Latein (Wörter)",lat)]:
    print(f"  {lab:30s}",[round(x,3) for x in prof(ws)])
