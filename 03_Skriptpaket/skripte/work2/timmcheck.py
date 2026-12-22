import re,json,collections,math,random
random.seed(2)
B="/home/claude/vdata/Voynich-public/R code/"
V=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in json.load(open('/home/claude/work/lines.json'))]
T=[re.findall(r"[a-z]+",l) for l in open(B+"Gibberish_texts/TimmSchinner",errors="ignore")]
T=[l for l in T if l]
def end(w):
    for e in ["aiin","ain","dy","ey","y","ol","or","ar","al"]:
        if w.endswith(e): return e
    return "x"
def mi(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);c=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def run(lines,name):
    pairs=[(end(l[i]),l[i+1][:1] if not l[i+1].startswith("qo") else "q") for l in lines for i in range(len(l)-1)]
    m=mi(pairs); ys=[y for _,y in pairs]; sh=[]
    for _ in range(20):
        random.shuffle(ys); sh.append(mi([(x,y) for (x,_),y in zip(pairs,ys)]))
    q=collections.defaultdict(lambda:[0,0])
    for x,y in pairs: q[x][0]+=y=="q"; q[x][1]+=1
    rates={e:round(q[e][0]/q[e][1]*100) for e in ["dy","ey","y","ol","aiin","ar"] if q[e][1]>50}
    n=sum(len(l) for l in lines)
    print(f"{name:10s} Wörter {n:6d} | Ende→nächster Anfang: {m-sum(sh)/len(sh):.3f} Bit über Zufall | q-Anteil nach Endung %: {rates}")
run(V,"Voynich");run(T,"Timm")
