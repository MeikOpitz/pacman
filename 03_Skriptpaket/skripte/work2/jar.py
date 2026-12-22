import re,random,statistics,collections
random.seed(4)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return re.sub(r"[^a-z]","",t)
groups=[];cur=None
for line in open(Z,errors="ignore"):
    m=re.match(r"<(f[0-9]+[rv]\d?)\.\d+,.(L[cf])>\s*(.*)",line)
    if not m:
        if re.match(r"<f\d",line) and cur: cur=None
        continue
    f,t,txt=m.groups(); w=clean(txt)
    if not w: continue
    if t=="Lc": cur={"page":f,"jar":w,"items":[]}; groups.append(cur)
    elif cur and cur["page"]==f: cur["items"].append(w)
groups=[g for g in groups if g["items"]]
print("Gefäße mit zugeordneten Pflanzen-Labels:",len(groups))
for g in groups[:12]: print(f"  {g['page']:7s} Gefäß {g['jar']:14s} → {' '.join(g['items'])}")
def pre(a,b):
    n=0
    for x,y in zip(a,b):
        if x!=y:break
        n+=1
    return n
def score(G,items): return statistics.mean(max(pre(g["jar"],i) for i in it) for g,it in zip(G,items))
obs=score(groups,[g["items"] for g in groups])
pool=[g["items"] for g in groups]
null=[]
for _ in range(2000):
    p=pool[:];random.shuffle(p);null.append(score(groups,p))
print(f"\nLängster gemeinsamer Wortanfang Gefäß↔eigene Pflanzen: {obs:.2f} Zeichen | mit fremden Pflanzen: {statistics.mean(null):.2f} | p={sum(n>=obs for n in null)/len(null):.3f}")
# same-page control (shuffle within page only)
bypage=collections.defaultdict(list)
for i,g in enumerate(groups): bypage[g["page"]].append(i)
null2=[]
for _ in range(2000):
    p=pool[:]
    for idx in bypage.values():
        s=[pool[i] for i in idx]; random.shuffle(s)
        for i,v in zip(idx,s): p[i]=v
    null2.append(score(groups,p))
print(f"Kontrolle nur innerhalb derselben Seite vertauscht: {statistics.mean(null2):.2f} | p={sum(n>=obs for n in null2)/len(null2):.3f}")
hits=[(g["jar"],[i for i in g["items"] if pre(g["jar"],i)>=3]) for g in groups]
print("Gefäße, deren Wortanfang (≥3 Zeichen) bei eigenen Pflanzen wiederkehrt:",[(j,h) for j,h in hits if h])
alltext=open(Z,errors="ignore").read()
print("\n'okaradag' sonst im Buch:",len(re.findall(r"okaradag",alltext))-1,"mal; Wörter mit 'g':",len(re.findall(r"[a-z]g[.,<\s]",alltext)))
def endc(ws): 
    c=collections.Counter(re.sub(r".*?(aiin|ain|dy|ey|y|ol|al|or|ar|am|l|r|m|s|d|g|o)$",r"\1",w) for w in ws); n=sum(c.values())
    return {k:round(100*v/n) for k,v in c.most_common(6)}
print("Endungen Gefäß-Labels:",endc([g["jar"] for g in groups]))
print("Endungen Pflanzen-Labels:",endc([i for g in groups for i in g["items"]]))
print("Anfänge Gefäß-Labels:",collections.Counter(g["jar"][:2] for g in groups).most_common(6))
print("Anfänge Pflanzen-Labels:",collections.Counter(i[:2] for g in groups for i in g["items"]).most_common(6))
