import json,re,random,collections,sys
exec(open("gen.py").read().split("def generate")[0])
ENDK=("aiin","ain","dy","ey","y","ol","al","or","ar","am","l","r","m","s","n","o","d")
PREK=("qo","ch","sh","ok","ot","o","d","y","s","a","k","t","p","l","c")
endk=lambda w: next((e for e in ENDK if w.endswith(e)),w[-1])
startk=lambda w: next((s for s in PREK if w.startswith(s)),w[0])
T=collections.defaultdict(collections.Counter); byStart=collections.defaultdict(list)
for f,lg,s,ws in real:
    for a,b in zip(ws,ws[1:]): T[endk(a)][startk(b)]+=1
for w in set(pool): byStart[startk(w)].append(w)
def restart(w,prev):
    # swap the word's start to one preferred after prev's ending, keep the rest
    if not prev: return w
    c=T[endk(prev)]; 
    if not c: return w
    s=random.choices(list(c),weights=c.values())[0]
    rest=w[len(startk(w)):]
    if s in ("qo","ok","ot") or s in ("ch","sh"): return s+rest.lstrip("o") if s in ("ch","sh") else s+rest
    return s+rest
def generate(pv,pmut,win,pin,pr,seed):
    random.seed(seed); out=[]; lastpage=None; mem=[random.choice(pool) for _ in range(8)]
    for f,lg,s,ws in real:
        if f!=lastpage: above=[]; lastpage=f
        line=[]
        for i in range(len(ws)):
            prev=line[-1] if line else ""
            if above and random.random()<pv: src=above[min(len(above)-1,round(i/len(ws)*len(above)))]
            elif random.random()<pin: src=random.choice(pool)
            else: src=random.choice(mem[-win:])
            w=mutate(src,prev) if random.random()<pmut else src
            if random.random()<pr: w=restart(w,prev)
            if w==prev and random.random()<0.85: w=mutate(w,prev)
            line.append(w or "o"); mem.append(w or "o")
        out.append([f,lg,s,line]); above=line
    return out
a=sys.argv; json.dump(generate(float(a[1]),float(a[2]),int(a[3]),float(a[4]),float(a[5]),7),open("gen.json","w"))
