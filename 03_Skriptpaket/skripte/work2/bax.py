import re,random,statistics
random.seed(5)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
pages={}
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv])\.\d+,.(\w)\w*>\s*(.*)",l)
    if not m: continue
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",m.group(3)); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    pages.setdefault(m.group(1),[]).extend(w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w))
# Bax-style consonant values (vowel signs dropped -> skeleton)
M=[("cth","t"),("ckh","k"),("cph","p"),("cfh","f"),("ch","x"),("sh","s"),("iin","n"),("in","n"),("k","k"),("t","t"),("d","t"),("p","p"),("f","f"),("r","r"),("l","l"),("n","n"),("m","m"),("s","s"),("q","k"),("g","")]
def skel(w):
    out="";i=0
    while i<len(w):
        for a,b in M:
            if w.startswith(a,i): out+=b;i+=len(a);break
        else: i+=1
    return out
def nsk(name):
    n=name.lower().replace("ph","f").replace("ch","x").replace("qu","k").replace("c","k").replace("j","").replace("y","").replace("h","")
    return re.sub(r"[aeiouwv]","",n)
plants={ # holdout: not used by Bax (except as noted)
 "f2v":["nymphaea","nenuphar","nilufar","nymphea"],
 "f5r":["paris","uva versa","herba paris","solanum quadrifolium"],
 "f6v":["ricinus","kiki","kerva","cataputia"],
 "f9v":["viola","iacea","herba trinitatis","flammula"],
 "f16r":["cannabis","canapa","qinnab","kanab"],
 "f17v":["tamus","vitis nigra","brionia","sigillum"],
 "f18r":["calendula","caltha","solsequium","sponsa solis"],
 "f2r":["centaurea","kentaurion","qanturiun","centaurium"],
 "f3v":["helleborus","elleboros","kharbaq","veratrum"],
 "f29v":["nigella","melanthion","shuniz","gith"],
}
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def sim(a,b): return 1-lev(a,b)/max(len(a),len(b),1)
def score(pg,names,k=6):
    ws=pages[pg][:k]
    return max(sim(skel(w),nsk(n)) for w in ws for n in names if skel(w) and nsk(n))
for name,keys in [("Bax-Pflanzen (Trainingsmenge)",["f2r","f3v","f29v"]),("Gegenprobe: neue Pflanzen",["f2v","f5r","f6v","f9v","f16r","f17v","f18r"])]:
    ranks=[]
    for pg in keys:
        own=score(pg,plants[pg]); others=[score(pg,plants[o]) for o in plants if o!=pg]
        r=1+sum(o>own for o in others); ranks.append(r)
        print(f"  {pg:5s} erste Wörter {' '.join(pages[pg][:6])}\n        Gerüst {[skel(w) for w in pages[pg][:6]]} | eigener Name {own:.2f}, Rang {r} von {len(plants)}")
    print(f"{name}: mittlerer Rang {statistics.mean(ranks):.1f} (Zufall: {(len(plants)+1)/2:.1f})\n")
