import re,collections,random,math,statistics
random.seed(7)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
norm=lambda w: re.sub("e+","e",re.sub("^q","",w)).replace("sh","ch").replace("aiin","ain")
labels=collections.defaultdict(list); rings=collections.defaultdict(list)
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f7[0-3][rv]\d?)\.\d+,.(\w\w)>\s*(?:<!(\d\d):(\d\d)>)?(.*)",l)
    if not m: continue
    f,typ,hh,mm,txt=m.groups()
    ang=None if hh is None else ((int(hh)%12)*30+int(mm)*0.5)
    ws=clean(txt)
    if typ=="Lz":
        for w in ws: labels[f].append((w,ang))
    elif typ.startswith("C") and ws and ang is not None:
        n=len(ws)
        for i,w in enumerate(ws): rings[f].append((w,(ang+360*i/n)%360))
pages=[f for f in labels if rings[f]]
print("Seiten",len(pages),"Beschriftungen",sum(len(labels[f]) for f in pages),"Ringwörter",sum(len(rings[f]) for f in pages))
def adiff(a,b): d=abs(a-b)%360; return min(d,360-d)
# 1) exact / normalized match rate same page vs other pages
for kind,key in [("exakt",lambda w:w),("Varianten zusammengelegt",norm)]:
    own=0;tot=0;oth=[]
    for f in pages:
        R=set(key(w) for w,_ in rings[f])
        for w,a in labels[f]: tot+=1; own+= key(w) in R
    for _ in range(300):
        c=0
        for f in pages:
            g=random.choice([p for p in pages if p!=f]); R=set(key(w) for w,_ in rings[g])
            c+=sum(key(w) in R for w,a in labels[f])
        oth.append(c)
    print(f"{kind:26s}: Beschriftung steht im Ring derselben Seite {own}/{tot} ({100*own/tot:.0f}%) | anderer Seite Ø {statistics.mean(oth)/tot*100:.0f}% | p={sum(o>=own for o in oth)/len(oth):.3f}")
# 2) angular proximity of matches
dif=[];rnd=[];ex=[]
for f in pages:
    for w,a in labels[f]:
        if a is None: continue
        hits=[ra for rw,ra in rings[f] if norm(rw)==norm(w)]
        if hits:
            d=min(adiff(a,h) for h in hits); dif.append(d); ex.append((f,w,round(a),[ (rw,round(ra)) for rw,ra in rings[f] if norm(rw)==norm(w)][:3]))
            rnd.append(statistics.mean(min(adiff(random.uniform(0,360),h) for h in hits) for _ in range(200)))
print(f"Treffer mit Winkel: {len(dif)} | Ø Winkelabstand Beschriftung↔Ringstelle {statistics.mean(dif):.0f}° | bei zufälliger Lage erwartet {statistics.mean(rnd):.0f}°")
better=sum(d<r for d,r in zip(dif,rnd)); n=len(dif); p=sum(math.comb(n,k) for k in range(better,n+1))/2**n
print(f"  näher als zufällig: {better}/{n} (Vorzeichentest p={p:.3f})")
print("Beispiele:",sorted(ex,key=lambda x:0)[:12])
print("\nNur längere Beschriftungen (≥5 Zeichen) mit Treffer im Ring derselben Seite:")
L=[];R=[]
for f in pages:
    for w,a in labels[f]:
        if a is None or len(w)<5: continue
        hits=[(rw,ra) for rw,ra in rings[f] if norm(rw)==norm(w)]
        if hits:
            d=min(adiff(a,h) for _,h in hits); r=statistics.mean(min(adiff(random.uniform(0,360),h) for _,h in hits) for _ in range(300))
            L.append(d);R.append(r); print(f"   {f:6s} Beschriftung {w:10s} bei {a:5.0f}° | Ring: {[(x,round(y)) for x,y in hits]} | Abstand {d:.0f}° (Zufall {r:.0f}°)")
n=len(L); b=sum(x<y for x,y in zip(L,R)); print(f"  {b}/{n} näher als zufällig; Ø {statistics.mean(L):.0f}° vs {statistics.mean(R):.0f}°")
