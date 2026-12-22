import re,random,math,json,collections,sys,unicodedata
import pandas as pd
d=pd.read_csv("/home/claude/dl6/naibbe-cipher/references/naibbe_tables.csv")
G=dict(zip(d.code,d.glyphs)); UNI={g for c,g in G.items() if c.startswith("unigram_")}
W={'alpha':20,'beta1':8,'beta2':8,'beta3':8,'gamma1':4,'gamma2':4}
deck=[]; 
def draw():
    global deck
    if not deck: deck=[t for t,n in W.items() for _ in range(n)]; random.shuffle(deck)
    return deck.pop()
def clean(t):
    t="".join(c for c in unicodedata.normalize("NFD",t) if unicodedata.category(c)!="Mn").lower()
    t=re.sub(r"[^a-z]","",t).replace("w","uu").replace("j","i").replace("k","c")
    return t
# Voynich transition preferences end->start (from real text)
ENDK=("aiin","ain","dy","ey","y","ol","al","or","ar","am","l","r","m","s","n","o","d")
PREK=("qo","ch","sh","ok","ot","o","d","y","s","a","k","t","p","l","c")
endk=lambda w: next((e for e in ENDK if w.endswith(e)),w[-1])
startk=lambda w: next((s for s in PREK if w.startswith(s)),w[0])
V=json.load(open("/home/claude/work/lines.json"))
T=collections.defaultdict(collections.Counter); SC=collections.Counter()
for f,lg,s,ws in V:
    ws=[w for w in ws if re.fullmatch("[a-z]+",w)]
    for a,b in zip(ws,ws[1:]): T[endk(a)][startk(b)]+=1; SC[startk(b)]+=1
NS=sum(SC.values())
def lift(prev,w):
    if not prev: return 1.0
    c=T[endk(prev)]; n=sum(c.values())
    if n<30: return 1.0
    return ((c[startk(w)]+1)/(n+len(PREK)))/((SC[startk(w)]+1)/(NS+len(PREK)))
def candidate(tok):
    if len(tok)==1: return G[f"unigram_{draw()}_{tok}"]
    while True:
        w=G[f"prefix_{draw()}_{tok[0]}"]+G[f"suffix_{draw()}_{tok[1]}"]
        if w not in UNI: return w
def encrypt(text,lam,K):
    t=clean(text); toks=[];i=0
    while i<len(t):
        if i==len(t)-1 or random.random()<17/36: toks.append(t[i]); i+=1
        else: toks.append(t[i:i+2]); i+=2
    out=[]
    for tok in toks:
        cands=[candidate(tok) for _ in range(K)]
        prev=out[-1] if out else ""
        wts=[lift(prev,c)**lam for c in cands]
        out.append(random.choices(cands,weights=wts)[0])
    return out
if __name__=="__main__":
    lam=float(sys.argv[1]);K=int(sys.argv[2]);random.seed(11)
    src=open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read()
    words=re.findall(r"[A-Za-z]+",src)
    cw=[]
    for i in range(0,len(words),9):
        cw+=encrypt(" ".join(words[i:i+9]),lam,K)
        if len(cw)>=37000: break
    json.dump(cw[:37000],open(f"nctx_{lam}_{K}.json","w")); print("Wörter",len(cw))
