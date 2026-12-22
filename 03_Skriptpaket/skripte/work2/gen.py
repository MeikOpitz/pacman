import json,re,random,collections,math,statistics
random.seed(42)
L=json.load(open("/home/claude/work/lines.json"))  # [folio,lang,section,words]
L=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in L]
L=[l for l in L if l[3]]
real=L
pool=[w for l in L for w in l[3]]
PRE=["","o","q","ch","sh","d","y","s"]; ENDS=["dy","y","ey","aiin","ain","ol","al","or","ar","am","l","r","s"]
def mutate(w,prev):
    r=random.random()
    if r<0.2:   # e length
        m=list(re.finditer(r"e+",w))
        if m:
            x=random.choice(m); n=len(x.group())+random.choice([-1,1]); n=max(1,min(3,n))
            w=w[:x.start()]+"e"*n+w[x.end():]
    elif r<0.35: w=w.replace("k","#").replace("t","k").replace("#","t") if ("k" in w or "t" in w) else w
    elif r<0.6:
        e=next((e for e in ENDS if w.endswith(e)),None)
        if e and len(w)>len(e): w=w[:-len(e)]+random.choice(ENDS)
    elif r<0.8:
        core=re.sub(r"^(qo|q|o|ch|sh|d|y|s)","",w) or w
        w=random.choice(["o","qo","ch","sh","d","y",""])+core
    # q rule depending on previous ending
    if w.startswith("o") and prev and prev[-1]=="y" and random.random()<0.5: w="q"+w
    if w.startswith("qo") and prev and prev[-1] in "rnl" and random.random()<0.7: w=w[1:]
    return w if w else "o"
def generate():
    out=[]; lastpage=None
    for f,lg,s,ws in real:
        if f!=lastpage: mem=[random.choice(pool) for _ in range(8)]; above=[]; lastpage=f
        line=[]
        for i in range(len(ws)):
            prev=line[-1] if line else (out[-1][3][-1] if out and out[-1][0]==f else "")
            if above and random.random()<0.25:
                j=min(len(above)-1,round(i/len(ws)*len(above))); src=above[j]
            else: src=random.choice(mem[-60:])
            w=mutate(src,prev) if random.random()<0.75 else src
            line.append(w); mem.append(w)
        out.append([f,lg,s,line]); above=line
    return out
G=generate()
json.dump(G,open("gen.json","w"))
print("generiert:",sum(len(l[3]) for l in G),"Wörter; Beispiel:"," ".join(G[200][3]))
