import json,math,re,collections,glob,os,random
L=json.load(open("lines.json"))
vwords=[w for l in L for w in l[3] if re.fullmatch(r"[a-z]+",w)]
def ents(text):
    c=collections.Counter(text); n=sum(c.values())
    h1=-sum(v/n*math.log2(v/n) for v in c.values())
    b=collections.Counter(zip(text,text[1:])); nb=sum(b.values())
    h12=-sum(v/nb*math.log2(v/nb) for v in b.values())
    return h1,h12-h1,len(c)
def metrics(words,name):
    words=words[:37000]
    text=" ".join(words)
    h1,h2,a=ents(text)
    c=collections.Counter(words)
    wl=sum(map(len,words))/len(words)
    rep=sum(1 for x,y in zip(words,words[1:]) if x==y)/len(words)*100
    # zipf slope over ranks 10..1000
    fr=sorted(c.values(),reverse=True)
    xs=[math.log(i+1) for i in range(9,min(1000,len(fr)))]; ys=[math.log(fr[i]) for i in range(9,min(1000,len(fr)))]
    mx=sum(xs)/len(xs);my=sum(ys)/len(ys)
    sl=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    ttr=len(c)/len(words)
    print(f"{name:28s} Zeichen={a:3d} H1={h1:4.2f} H2|1={h2:4.2f} Wortlänge={wl:4.2f} Typen/Token={ttr:4.2f} Zipf={sl:5.2f} Wdh%={rep:4.2f}")
metrics(vwords,"VOYNICH (EVA, Takahashi)")
base="/home/claude/vdata/Voynich-public/R code/"
for p in ["Historical_texts/original/Latin_Aix","Historical_texts/original/Secreta_Secretorum_LAT","Historical_texts/original/Old Italian Rettorica.txt","Historical_texts/original/Secreta_Secretorum_ENG","Historical_texts/original/Hebrew_Mishneh","Historical_texts/original/Cirurgie","Historical_texts/original/Picatrix","Gibberish_texts/TimmSchinner"]:
    t=open(base+p,errors="ignore").read().lower()
    ws=re.findall(r"[^\W\d_]+",t)
    if len(ws)>3000: metrics(ws,os.path.basename(p)[:28])
