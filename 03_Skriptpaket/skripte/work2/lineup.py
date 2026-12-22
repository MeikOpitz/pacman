import re,glob,os,json,collections,math,random,unicodedata,statistics
exec(open("pred.py").read().split("R=json.load")[0])
def strip(s): return "".join(c for c in unicodedata.normalize("NFD",s) if unicodedata.category(c)!="Mn")
def light(D):
    lines=[l[3] for l in D]; W=[w for l in lines for w in l]; n=len(W); C=collections.Counter(W)
    c=collections.Counter();b=collections.Counter()
    for w in W: s=list(w)+[" "];c.update(s);b.update(zip(s,s[1:]))
    N=sum(c.values());NB=sum(b.values())
    H2=-sum(v/NB*math.log2(v/NB) for v in b.values())+sum(v/N*math.log2(v/N) for v in c.values())
    def CMI(p):
        a=collections.Counter(x for x,_ in p);bb=collections.Counter(y for _,y in p);j=collections.Counter(p);m=len(p)
        return sum(v/m*math.log2(v*m/(a[x]*bb[y])) for (x,y),v in j.items())
    cross=[(a[-1],bb[0]) for l in lines for a,bb in zip(l,l[1:])]; within=[(w[i],w[i+1]) for w in W for i in range(len(w)-1)]
    r,s=excess(D,lambda a,b:True,reps=2)
    return {"H2":H2,"Wortlänge":sum(map(len,W))/n,"Typen/Token":len(C)/n,"Zeichen":len(c)-1,"Wiederholung%":100*sum(a==bb for a,bb in zip(W,W[1:]))/n,"Leerzeichen":CMI(cross)/CMI(within),"Wortfolge":r-s}
def mk(ws): return [[f"p{i//300}","A","H",ws[i:i+8]] for i in range(0,len(ws),8)]
res={}
V=json.load(open("/home/claude/work/lines.json")); V=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in V]
res["VOYNICH"]=light(V)
for f in sorted(glob.glob("/home/claude/dl5/bible-corpus/bibles/*.xml")):
    t=open(f,errors="ignore").read()
    segs=re.findall(r"<seg[^>]*>(.*?)</seg>",t,re.S)
    txt=strip(" ".join(segs).lower())
    ws=re.findall(r"[a-z']+",txt); ws=[w.replace("'","") for w in ws if w.replace("'","")][:37000]
    if len(ws)<20000: continue
    res[os.path.basename(f)[:-4]]=light(mk(ws))
json.dump(res,open("lineup.json","w"))
keys=["H2","Wortlänge","Typen/Token","Wortfolge","Leerzeichen"]
mu={k:statistics.mean(r[k] for n,r in res.items() if n!="VOYNICH") for k in keys}
sd={k:statistics.pstdev(r[k] for n,r in res.items() if n!="VOYNICH") for k in keys}
dist={n:math.sqrt(sum(((r[k]-res["VOYNICH"][k])/sd[k])**2 for k in keys)) for n,r in res.items() if n!="VOYNICH"}
print(f"{'Sprache':16s} {'Abstand':>7s} "+" ".join(f"{k:>11s}" for k in keys))
print(f"{'VOYNICH':16s} {'':>7s} "+" ".join(f"{res['VOYNICH'][k]:11.3f}" for k in keys))
for n in sorted(dist,key=dist.get)[:12]+["…"]+sorted(dist,key=dist.get)[-3:]:
    if n=="…": print("   …"); continue
    print(f"{n:16s} {dist[n]:7.2f} "+" ".join(f"{res[n][k]:11.3f}" for k in keys))
print(f"\nSprachen getestet: {len(dist)}; Voynich-Rang bei H2 (niedrigster Wert = 1): {1+sum(r['H2']<res['VOYNICH']['H2'] for n,r in res.items() if n!='VOYNICH')}")
print("niedrigste H2:",sorted(((round(r['H2'],2),n) for n,r in res.items()))[:6])
