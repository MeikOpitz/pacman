import json,re,random,collections,math,statistics
random.seed(1)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def MI(ws,g):
    c=collections.Counter(ws);n=len(ws);p=collections.Counter(zip(ws,ws[g:]));m=sum(p.values())
    return sum(v/m*math.log2((v/m)/((c[a]/n)*(c[b]/n))) for (a,b),v in p.items())
def H2(ws):
    c=collections.Counter();b=collections.Counter()
    for w in ws:
        s=list(w)+[" "];c.update(s);b.update(zip(s,s[1:]))
    n=sum(c.values());nb=sum(b.values())
    return -sum(v/nb*math.log2(v/nb) for v in b.values())+sum(v/n*math.log2(v/n) for v in c.values())
def CMI(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);j=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in j.items())
def metrics(D):
    lines=[l[3] for l in D]; W=[w for l in lines for w in l]; n=len(W); C=collections.Counter(W)
    m={}
    m["Zeichen-Vorhersagbarkeit H2"]=H2(W)
    m["Wortlänge"]=sum(map(len,W))/n
    m["Typen/Token"]=len(C)/n
    m["Direkte Wiederholung %"]=100*sum(a==b for a,b in zip(W,W[1:]))/n
    m["Nachbar 1 Zeichen anders %"]=100*sum(a!=b and abs(len(a)-len(b))<=1 and lev(a,b)==1 for a,b in zip(W,W[1:]))/n
    base=MI(W,30); m["Wortzusammenhang Abst.1"]=MI(W,1)-base; m["Wortzusammenhang Abst.2"]=MI(W,2)-base
    cross=[(a[-1],b[0]) for l in lines for a,b in zip(l,l[1:])]; within=[(w[i],w[i+1]) for w in W for i in range(len(w)-1)]
    m["Leerzeichen-Verhältnis"]=CMI(cross)/CMI(within)
    def qrate(end):
        ev=[(b.startswith("q")) for l in lines for a,b in zip(l,l[1:]) if a.endswith(end) and (b.startswith("o") or b.startswith("qo"))]
        return 100*sum(ev)/max(1,len(ev))
    m["q nach -dy %"]=qrate("dy"); m["q nach -ar %"]=qrate("ar")
    # vertical
    hit=tot=0;hitr=0
    pg=collections.defaultdict(list)
    for f,lg,s,ws in D: pg[f].append(ws)
    for ls in pg.values():
        for a,b in zip(ls,ls[1:]):
            if len(a)<4 or len(b)<4: continue
            for i,w in enumerate(a):
                if len(w)<4: continue
                j=round(i/len(a)*len(b)); r=random.randrange(len(b)); tot+=1
                hit+=any(lev(w,b[k])<=1 for k in (j-1,j,j+1) if 0<=k<len(b))
                hitr+=any(lev(w,b[k])<=1 for k in (r-1,r,r+1) if 0<=k<len(b))
    m["Übereinander-Effekt (Prozentpunkte)"]=100*(hit-hitr)/tot
    # section predictability: leave-one-out nearest centroid on page word profiles
    pages={};psec={}
    for f,lg,s,ws in D:
        if s in "HBSPZ": pages.setdefault(f,collections.Counter()).update(ws); psec[f]=s
    pages={f:c for f,c in pages.items() if sum(c.values())>=50}
    cent=collections.defaultdict(collections.Counter)
    for f,c in pages.items(): cent[psec[f]].update(c)
    def cos(a,b):
        num=sum(a[k]*b.get(k,0) for k in a); return num/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
    ok=0
    for f,c in pages.items():
        best=max(cent,key=lambda s: cos(c,cent[s]-c if s==psec[f] else cent[s]))
        ok+= best==psec[f]
    m["Buchteil aus Wortschatz erkennbar %"]=100*ok/len(pages)
    # A vs B dialect: chedy share in B vs A
    A=[w for f,lg,s,ws in D if lg=="A" for w in ws]; Bw=[w for f,lg,s,ws in D if lg=="B" for w in ws]
    m["Dialekt-Unterschied chedy (B minus A, %)"]=100*(Bw.count("chedy")/len(Bw)-A.count("chedy")/len(A))
    return m
R=metrics(json.load(open("/home/claude/work/lines.json")) and [[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in json.load(open("/home/claude/work/lines.json"))])
G=metrics(json.load(open("gen.json")))
print(f"{'Messgröße':42s} {'Voynich':>9s} {'Generator':>9s}")
for k in R: print(f"{k:42s} {R[k]:9.3f} {G[k]:9.3f}")
json.dump({"R":R,"G":G},open("met.json","w"))
