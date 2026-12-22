import json,re,collections,math,random,sys
def pages_of(D):
    P=collections.OrderedDict()
    for f,lg,s,ws in D: P.setdefault(f,[]).append([w for w in ws if re.fullmatch("[a-z]+",w)])
    return P
def shuffle_pages(P,rng):
    out={}
    for f,ls in P.items():
        ws=[w for l in ls for w in l]; rng.shuffle(ws); it=iter(ws); out[f]=[[next(it) for _ in l] for l in ls]
    return out
def gain(P,rng,alpha=2.0,filt=lambda a,b:True):
    keys=list(P); rng.shuffle(keys); tr=set(keys[:len(keys)//2])
    uni=collections.Counter(); big=collections.Counter(); ctx=collections.Counter()
    for f in tr:
        for l in P[f]:
            uni.update(l)
            for a,b in zip(l,l[1:]): big[(a,b)]+=1; ctx[a]+=1
    V=len(uni)+1; N=sum(uni.values())
    pu=lambda w:(uni[w]+0.5)/(N+0.5*V)
    g=0;n=0
    for f in keys[len(keys)//2:]:
        for l in P[f]:
            for a,b in zip(l,l[1:]):
                if not filt(a,b): continue
                pb=(big[(a,b)]+alpha*pu(b))/(ctx[a]+alpha)
                g+=math.log2(pb/pu(b)); n+=1
    return g/n
def excess(D,filt,reps=6):
    P=pages_of(D); r=[]; s=[]
    for k in range(reps):
        r.append(gain(P,random.Random(k),filt=filt)); s.append(gain(shuffle_pages(P,random.Random(100+k)),random.Random(k),filt=filt))
    return sum(r)/reps, sum(s)/reps
R=json.load(open("/home/claude/work/lines.json")); G=json.load(open("gen.json"))
B="/home/claude/vdata/Voynich-public/R code/"
def lat(p):
    t=open(B+p,errors="ignore").read().lower(); ws=re.findall(r"[a-z]+",t)[:37000]
    return [[f"p{i//400}","L","L",ws[i:i+10]] for i in range(0,len(ws),10)]
TS=lat("Gibberish_texts/TimmSchinner"); LA=lat("Historical_texts/original/Secreta_Secretorum_LAT"); IT=lat("Historical_texts/original/Old Italian Rettorica.txt")
for nm,f in [("alle Paare",lambda a,b:True),("ohne Kurzwörter ≤2",lambda a,b:len(a)>2 and len(b)>2)]:
    print("==",nm)
    for tn,D in [("Voynich",R),("Mein Generator",G),("Timm-Schinner",TS),("Latein",LA),("Italienisch",IT)]:
        r,s=excess(D,f); print(f"   {tn:15s} Gewinn durch Vorwort {r:.3f} Bit | nach Mischen {s:.3f} | echte Wortfolge-Info {r-s:+.3f}")
