import re,collections,itertools,random
random.seed(5)
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
lines=collections.defaultdict(list);sec={};page=None
for line in open(P,errors="ignore"):
    m=re.match(r"<(f\w+)>\s*<!.*\$I=(\w)",line)
    if m: page=m.group(1);sec[page]=m.group(2);continue
    m=re.match(r"<(f\w+)\.(\d+),.P\w*>\s*(.*)",line)
    if not m: continue
    s=re.sub(r"<[^>]*>","",m.group(3)); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
    lines[m.group(1)].append([w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)])
U=["cth","ckh","cph","cfh","ch","sh","ee","ii"]
def units(w,mode):
    if mode==0: return list(w)
    out=[];i=0
    while i<len(w):
        for u in U:
            if w.startswith(u,i): out.append(u);i+=len(u);break
        else: out.append(w[i]);i+=1
    return out
names={"f2r":["centaurea","fiordaliso"],"f9v":["viola"],"f3r":["polipodium","polipodio","felix"],"f20r":["anchusa","buglossa","lingua"]}
def cands(pg,mode): return {tuple(units(w,mode)) for l in lines[pg][:3] for w in l}
def consistent(pairs):
    f={};g={}
    for us,nm in pairs:
        for u,c in zip(us,nm):
            if f.setdefault(u,c)!=c or g.setdefault(c,u)!=u: return False
    return True
def count(pagemap,mode):
    opts=[]
    for pg,nms in pagemap.items():
        o=[(us,n) for us in cands(pg,mode) for n in nms if len(us)==len(n)]
        opts.append(o)
    # Anzahl Seiten-Kombinationen, die gemeinsam konsistent sind (mind. alle 4)
    c=0
    for combo in itertools.product(*opts):
        if consistent(combo): c+=1
    return c
H=[p for p in lines if sec.get(p)=="H" and len(lines[p])>=3]
for mode in (0,1):
    real=count(names,mode)
    ctrl=[]
    for _ in range(300):
        pgs=random.sample(H,4); ctrl.append(count(dict(zip(pgs,names.values())),mode))
    p=sum(c>=real for c in ctrl)/len(ctrl)
    print(f"Modus {'EVA-Zeichen' if mode==0 else 'Glyphen-Einheiten'}: echte Seiten {real} konsistente Lesungen, zufällige Seiten Mittel {sum(ctrl)/len(ctrl):.1f}, p={p:.2f}")
print("--- paarweise (je 2 Seiten)")
for mode in (0,1):
    ks=list(names)
    for a,b in itertools.combinations(ks,2):
        real=count({a:names[a],b:names[b]},mode)
        ctrl=[count(dict(zip(random.sample(H,2),[names[a],names[b]])),mode) for _ in range(150)]
        print(f"  Modus{mode} {a}+{b}: echt {real}, Zufall {sum(ctrl)/len(ctrl):.1f}, p={sum(c>=real for c in ctrl)/len(ctrl):.2f}")
