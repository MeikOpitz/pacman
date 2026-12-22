import re,collections,math,random,sys
random.seed(5)
sys.path.insert(0,"/home/claude/ca"); from split import split
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
pages=collections.defaultdict(list); meta={}; cur=None
for line in open(P,errors="ignore"):
    m=re.match(r"<(f\w+)>\s*<!(.*)>",line)
    if m: cur=m.group(1); d=dict(re.findall(r"\$(\w)=(\w+)",m.group(2))); meta[cur]=(d.get("H"),d.get("I"),d.get("L")); continue
    m=re.match(r"<(f\w+)\.\d+,.P\w*>\s*(.*)",line)
    if m:
        s=re.sub(r"<[^>]*>","",m.group(2)); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
        pages[m.group(1)]+=[w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)]
def parts(w):
    if w.startswith("qo"): w=w[1:]
    s,e=split(w,"vokal"); return s,e
def mi(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);c=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
hands=collections.defaultdict(list)
for p,(h,sec,lg) in meta.items():
    if pages[p]: hands[h].append(p)
print("Hand | Sektionen (Seiten) | Stamm→Sektion | Endung→Sektion | ganzes Wort→Sektion  (Bit über Zufall, Zufall = Sektionen zwischen Seiten vertauscht)")
for h,ps in sorted(hands.items(),key=lambda x:str(x[0])):
    secs=collections.Counter(meta[p][1] for p in ps)
    if len([s for s,c in secs.items() if c>=5])<2: continue
    ps=[p for p in ps if secs[meta[p][1]]>=5]
    def score(lab,f):
        return mi([(lab[p],f(w)) for p in ps for w in pages[p]])
    lab={p:meta[p][1] for p in ps}
    res={}
    for nm,f in [("Stamm",lambda w:parts(w)[0]),("Endung",lambda w:parts(w)[1]),("Wort",lambda w:w[1:] if w.startswith("qo") else w)]:
        r=score(lab,f); perm=[]
        for _ in range(30):
            L=list(lab.values()); random.shuffle(L); perm.append(score(dict(zip(ps,L)),f))
        m=sum(perm)/len(perm); sd=(sum((x-m)**2 for x in perm)/len(perm))**.5
        res[nm]=(r-m,(r-m)/sd)
    print(f"  {h} | {dict((s,c) for s,c in secs.items() if c>=5)} | "+" | ".join(f"{res[k][0]:.3f} (z={res[k][1]:.0f})" for k in ["Stamm","Endung","Wort"]))
