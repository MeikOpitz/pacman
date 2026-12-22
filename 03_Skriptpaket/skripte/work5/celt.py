import re,glob,json,collections,math,random,unicodedata
random.seed(7)
def norm(s): return "".join(c for c in unicodedata.normalize("NFD",s.lower()) if not unicodedata.combining(c))
def bible(path):
    t=open(path,errors="ignore").read()
    segs=re.findall(r"<seg[^>]*>(.*?)</seg>",t,flags=re.S)
    L=[re.findall(r"[a-z]+",norm(s)) for s in segs]; L=[l for l in L if len(l)>1]
    out=[];n=0
    for l in L:
        out.append(l);n+=len(l)
        if n>30000: break
    return out
def mi(p):
    n=len(p);a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);c=collections.Counter(p)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def junc(L,k):
    f=lambda b: ("q" if b.startswith("q") else b[:k])
    P=[(a[-1],f(b)) for l in L for a,b in zip(l,l[1:])]; s=[]
    for _ in range(5):
        LL=[l[:] for l in L]; [random.shuffle(l) for l in LL]; s.append(mi([(a[-1],f(b)) for l in LL for a,b in zip(l,l[1:])]))
    return mi(P)-sum(s)/len(s)
sets={}
for p in glob.glob("/home/claude/dl5/bible-corpus/bibles/*.xml")+glob.glob("/home/claude/dl8/*.xml"):
    nm=p.split("/")[-1].replace(".xml","")
    L=bible(p)
    if sum(len(l) for l in L)>8000: sets[nm]=L
V=json.load(open('/home/claude/work/lines.json'))
sets["== VOYNICH A"]=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in V if lg=="A"]
sets["== VOYNICH B"]=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in V if lg=="B"]
res=[(n,junc(L,1),junc(L,2),sum(len(l) for l in L)) for n,L in sets.items()]
json.dump(res,open("celt.json","w"))
res.sort(key=lambda x:-x[1])
for i,(n,a,b,w) in enumerate(res,1): print(f"{i:2d}. {n:22s} 1.Buchst. {a:.3f}  2 Buchst. {b:.3f}  ({w} Wörter)")
