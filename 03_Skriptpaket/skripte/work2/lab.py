import re,collections,random,math
random.seed(3)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
sec={};cur=None;rows=[]
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f[0-9]+[rv]\d?)>\s*<!.*\$I=(\w)",l)
    if m: sec[m.group(1)]=m.group(2); continue
    m=re.match(r"<(f[0-9]+[rv]\d?)\.\d+,.(L[a-z])>\s*(.*)",l)
    if not m: continue
    f,t,txt=m.groups()
    t2=re.sub(r"<[^>]*>|\{[^}]*\}","",txt); t2=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t2)
    for w in re.split(r"[.,\-=]+",t2):
        if re.fullmatch("[a-z]+",w): rows.append((f,sec.get(f,"?"),t,w))
pre=lambda w: next((p for p in ("qo","ok","ot","op","ch","sh","o","d","y","s") if w.startswith(p)),"_")
end=lambda w: next((e for e in ("aiin","ain","dy","ey","y","ol","al","or","ar","am","l","r","m","s") if w.endswith(e)),"_")
def table(sel,key):
    g=collections.defaultdict(collections.Counter)
    for f,s,t,w in rows:
        if sel(f,s,t): g[t][key(w)]+=1
    return g
def cramer_perm(sel,key,n=2000):
    data=[(t,key(w)) for f,s,t,w in rows if sel(f,s,t)]
    def chi(d):
        A=collections.Counter(a for a,_ in d);B=collections.Counter(b for _,b in d);J=collections.Counter(d);N=len(d)
        return sum((J[(a,b)]-A[a]*B[b]/N)**2/(A[a]*B[b]/N) for a in A for b in B)
    obs=chi(data);ts=[a for a,_ in data];vs=[b for _,b in data];c=0
    for _ in range(n):
        random.shuffle(vs); c+= chi(list(zip(ts,vs)))>=obs
    return obs,c/n,len(data)
print("Label-Typen nach Buchteil:",collections.Counter((t,s) for f,s,t,w in rows).most_common(14))
for name,sel in [("Bade-Teil: Frauen (Ln) vs. Röhren/Becken (Lt)",lambda f,s,t: s=="B" and t in("Ln","Lt")),
                 ("Rezeptteil: Gefäße (Lc) vs. Pflanzen (Lf)",lambda f,s,t: s=="P" and t in("Lc","Lf")),
                 ("Frauen-Labels Tierkreis (Lz) vs. Bad (Ln)",lambda f,s,t: t in("Lz","Ln"))]:
    for kn,key in [("Vorsilbe",pre),("Endung",end)]:
        chi,p,N=cramer_perm(sel,key); print(f"{name:48s} {kn:8s} n={N:4d} p={p:.3f}")
    g=table(sel,end)
    for t,c in g.items():
        n=sum(c.values()); print("    ",t,"Endungen:",{k:f"{100*v/n:.0f}%" for k,v in c.most_common(5)})
    g=table(sel,pre)
    for t,c in g.items():
        n=sum(c.values()); print("    ",t,"Vorsilben:",{k:f"{100*v/n:.0f}%" for k,v in c.most_common(5)})
import json
T=json.load(open("zl.json"))["text"]
tw=[w for p in T for w in T[p]]; lw=[w for f,s,t,w in rows]
for p in ["qo","ok","ot","ch","sh","d"]:
    print(f"Vorsilbe {p:3s}: Fließtext {100*sum(w.startswith(p) for w in tw)/len(tw):4.1f}% | Beschriftungen {100*sum(w.startswith(p) for w in lw)/len(lw):4.1f}%")
for e in ["aiin","dy","y","al","ar","ol"]:
    print(f"Endung  {e:4s}: Fließtext {100*sum(w.endswith(e) for w in tw)/len(tw):4.1f}% | Beschriftungen {100*sum(w.endswith(e) for w in lw)/len(lw):4.1f}%")
print()
tset=collections.Counter(tw)
labo=[w for w in set(lw) if w.startswith("o") and len(w)>=4]
txto=[w for w in tset if w.startswith("o") and len(w)>=4 and w not in set(lw)]
r1=sum(("q"+w) in tset for w in labo)/len(labo)
r2=sum(("q"+w) in tset for w in txto)/len(txto)
print(f"Beschriftungen mit o-: {len(labo)} | davon existiert 'q'+Wort im Fließtext: {100*r1:.0f}%")
print(f"Fließtext-Wörter mit o- (Kontrolle): {len(txto)} | 'q'+Wort existiert: {100*r2:.0f}%")
# frequency-matched control
import bisect
def fm(w): return tset.get(w,0)
ctrl=[]
for _ in range(500):
    s=0
    for w in labo:
        f=fm(w); cand=[x for x in txto if abs(tset[x]-f)<=max(1,f//3)] or txto
        s+=("q"+random.choice(cand)) in tset
    ctrl.append(s/len(labo))
print(f"Kontrolle mit gleicher Worthäufigkeit: {100*sum(ctrl)/len(ctrl):.0f}% | p={sum(c>=r1 for c in ctrl)/len(ctrl):.3f}")
print("Beispiele:",[(w,"q"+w,tset["q"+w]) for w in sorted(labo,key=lambda w:-tset.get("q"+w,0))[:10]])
