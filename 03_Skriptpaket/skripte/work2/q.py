import re,collections,math,random
random.seed(2)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
lines=[]
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\w+?)\.\d+,.(P\w?)>\s*(.*)",l)
    if not m: continue
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",m.group(3)); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    ws=[w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
    if ws: lines.append(ws)
cnt=collections.Counter(w for ws in lines for w in ws)
# stems X with both X (starting o) and qX frequent
pairs={w for w in cnt if w.startswith("o") and cnt[w]>=5 and cnt.get("q"+w,0)>=5}
print("Wortpaare X / qX (je ≥5):",len(pairs))
ev=[]
for ws in lines:
    for i,w in enumerate(ws):
        if w in pairs or (w.startswith("q") and w[1:] in pairs):
            hasq=w.startswith("q"); prev=ws[i-1] if i>0 else "#ZEILENANFANG"
            nxt=ws[i+1] if i+1<len(ws) else "#ZEILENENDE"
            ev.append((hasq,prev,nxt,i,len(ws)))
print("Vorkommen:",len(ev),"| davon mit q: %.0f%%"%(100*sum(e[0] for e in ev)/len(ev)))
endf=lambda w: "#ANF" if w.startswith("#") else next((e for e in ("aiin","ain","dy","ey","y","ol","al","or","ar","am","l","r","m","s") if w.endswith(e)),"other")
def H(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values() if v)
def condH(key):
    g=collections.defaultdict(collections.Counter)
    for e in ev: g[key(e)][e[0]]+=1
    N=len(ev); return sum(sum(c.values())/N*H(c) for c in g.values()),g
base=H(collections.Counter(e[0] for e in ev))
for name,key in [("Endung Vorgängerwort",lambda e:endf(e[1])),("Position in Zeile",lambda e:"Anfang" if e[3]==0 else ("Ende" if e[3]==e[4]-1 else "Mitte")),("Anfang Folgewort",lambda e:e[2][:2]),("Welches Wort (Stamm)",lambda e:e[0] and None or None)]:
    if name.startswith("Welches"): continue
    h,g=condH(key)
    print(f"{name:22s}: Unsicherheit {base:.3f} → {h:.3f} Bit  (erklärt {100*(base-h)/base:.0f}%)")
    if name.startswith("Endung") or name.startswith("Position"):
        for k,c in sorted(g.items(),key=lambda x:-sum(x[1].values()))[:8]:
            n=sum(c.values()); print(f"     {k:8s} n={n:4d}  mit q: {100*c[True]/n:3.0f}%")
# shuffle control for prev-ending
h,_=condH(lambda e:endf(e[1]))
prevs=[e[1] for e in ev]; nulls=[]
for _ in range(200):
    random.shuffle(prevs); g=collections.defaultdict(collections.Counter)
    for e,p in zip(ev,prevs): g[endf(p)][e[0]]+=1
    N=len(ev); nulls.append(sum(sum(c.values())/N*H(c) for c in g.values()))
print(f"Kontrolle (Vorgänger zufällig): {sum(nulls)/len(nulls):.3f} Bit, min {min(nulls):.3f}")
