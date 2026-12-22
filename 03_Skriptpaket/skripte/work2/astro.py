import re,collections,random,math,statistics
random.seed(4)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
norm=lambda w: re.sub("e+","e",re.sub("^q","",w)).replace("sh","ch").replace("aiin","ain")
order=["f70v2","f70v1","f71r","f71v","f72r1","f72r2","f72r3","f72v3","f72v2","f72v1","f73r","f73v"]
sign={"f70v2":"Fische","f70v1":"Widder","f71r":"Widder","f71v":"Stier","f72r1":"Stier","f72r2":"Zwillinge","f72r3":"Krebs","f72v3":"Löwe","f72v2":"Jungfrau","f72v1":"Waage","f73r":"Skorpion","f73v":"Schütze"}
lab=collections.defaultdict(list); allw=collections.defaultdict(list); rings=collections.defaultdict(list)
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\d+[rv]\d?)\.\d+,(.)(\w\w)>\s*(.*)",l)
    if not m: continue
    f,cont,typ,txt=m.groups(); ws=clean(txt)
    if f in sign:
        allw[f]+=ws
        if typ=="Lz":
            if cont=="@" or not rings[f]: rings[f].append([])
            rings[f][-1].append(" ".join(ws)); lab[f]+=ws
def prof(ws):
    c=collections.Counter()
    for w in ws:
        s="^"+w+"$"; c.update(s[i:i+2] for i in range(len(s)-1))
    return c
def cos(a,b):
    k=set(a)&set(b); return sum(a[x]*b[x] for x in k)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
print("== Test 1: Zwillingsseiten desselben Zeichens ähnlicher als andere Nachbarseiten?")
for i in range(len(order)-1):
    a,b=order[i],order[i+1]; s=cos(prof(lab[a]),prof(lab[b]))
    print(f"   {sign[a]:9s}->{sign[b]:9s} {s:.3f}{'  <- gleiches Zeichen' if sign[a]==sign[b] else ''}")
print("== Test 2: Figur Nr. k im Ring – gleiche Beschriftung über Zeichen hinweg?")
seqs={f:[w for r in rings[f] for w in r] for f in order}
print("   Figuren je Seite:",{sign[f]+'/'+f:len(seqs[f]) for f in order})
def same_pos(shift):
    hit=tot=0
    for a in order:
        for b in order:
            if sign[a]==sign[b]: continue
            for k,x in enumerate(seqs[a]):
                j=k+shift
                if 0<=j<len(seqs[b]): tot+=1; hit+= norm(x.split()[0])==norm(seqs[b][j].split()[0]) if x and seqs[b][j] else 0
    return hit/tot
base=same_pos(0); sh=[same_pos(s) for s in range(-6,7) if s!=0]
print(f"   gleiche Position: {100*base:.2f}% gleiche Beschriftung | verschobene Positionen Ø {100*statistics.mean(sh):.2f}% (max {100*max(sh):.2f}%)")
print("== Test 3: 12 Speichen auf f67r1 als 12 Tierkreiszeichen?")
spokes=["otaldy","otoky","seeaiir","ykees","sosaiir","oteey","yto","sheosam","ykeeody","okeol","okeey","dalary"]
zod=["Widder","Stier","Zwillinge","Krebs","Löwe","Jungfrau","Waage","Skorpion","Schütze","Steinbock","Wassermann","Fische"]
vocab={z:set() for z in zod}
for f in order: vocab[sign[f]]|=set(norm(w) for w in allw[f])
def score(start,dirn): return sum(norm(spokes[i]) in vocab[zod[(start+dirn*i)%12]] for i in range(12))
res=[(score(s,d),s,d) for s in range(12) for d in (1,-1)]
best=max(res); print(f"   beste Zuordnung: {best[0]} Treffer (Start {zod[best[1]]}, Richtung {'+' if best[2]==1 else '-'}) | Ø über alle 24 Zuordnungen {statistics.mean(r[0] for r in res):.2f}")
nul=[]
for _ in range(2000):
    sp=spokes[:]; random.shuffle(sp)
    nul.append(max(sum(norm(sp[i]) in vocab[zod[(s+d*i)%12]] for i in range(12)) for s in range(12) for d in (1,-1)))
print(f"   Zufall (gemischte Speichen, beste von 24): Ø {statistics.mean(nul):.2f}, p(>= {best[0]}) = {sum(x>=best[0] for x in nul)/len(nul):.3f}")
print("   Speichenwörter, die überhaupt in einem Tierkreis vorkommen:",[(w,[z for z in zod if norm(w) in vocab[z]]) for w in spokes])
