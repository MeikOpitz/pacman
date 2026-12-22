import re,collections,random
random.seed(1)
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
sec={};lab=collections.defaultdict(list);txt=[];page=None
for line in open(P,errors="ignore"):
    m=re.match(r"<(f\w+)>\s*<!.*\$I=(\w)",line)
    if m: page=m.group(1);sec[page]=m.group(2);continue
    m=re.match(r"<(f\w+)\.\d+,.(\w)\w*>\s*(.*)",line)
    if not m: continue
    s=re.sub(r"<[^>]*>","",m.group(3)); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
    ws=[w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)]
    if m.group(2)=="L": lab[sec[m.group(1)]]+=ws
    else: txt+=ws
Z=set(lab["Z"]);Bb=set(lab["B"]);H=set(lab["P"])
print({k:len(set(v)) for k,v in lab.items()})
def ov(a,b): return len(a&b)
obs={"Z-B":ov(Z,Bb),"Z-P":ov(Z,H),"B-P":ov(Bb,H)}
print("beobachtet",obs, "gemeinsam Z-B:",sorted(Z&Bb))
# Null: Labelmengen durch zufaellige Textwoerter gleicher Laenge ersetzen
bylen=collections.defaultdict(list)
for w in txt: bylen[len(w)].append(w)
def fake(S): return set(random.choice(bylen[len(w)]) for w in S)
res=collections.defaultdict(list)
for _ in range(2000):
    z,b,p=fake(Z),fake(Bb),fake(H)
    res["Z-B"].append(ov(z,b));res["Z-P"].append(ov(z,p));res["B-P"].append(ov(b,p))
for k in obs:
    r=res[k]; print(k,"erwartet",sum(r)/len(r),"p(>=obs)",sum(x>=obs[k] for x in r)/len(r))
