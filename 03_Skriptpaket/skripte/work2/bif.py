import re,collections,math,random,statistics as st
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
meta={};words=collections.defaultdict(list);page=None
for line in open(P,errors="ignore"):
    m=re.match(r"<(f\d+)([rv])(\d?)>\s*<!(.*)>",line)
    if m:
        fol,side,sub,h=m.groups(); page=fol+side+sub
        d=dict(re.findall(r"\$(\w)=(\w+)",h)); d["fol"]=int(fol[1:]); meta[page]=d; continue
    m=re.match(r"<(f\w+)\.\d+,.P\w*>\s*(.*)",line)   # nur Fließtext
    if m and page:
        s=re.sub(r"<[^>]*>","",m.group(2)); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
        words[m.group(1)]+= [w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)]
pages=[p for p in words if len(words[p])>=60]
def vec(ws,mode):
    if mode=="w": return collections.Counter(ws)
    c=collections.Counter()
    for w in ws:
        s="^"+w+"$"
        for i in range(len(s)-1): c[s[i:i+2]]+=1
    return c
def cos(a,b):
    n=sum(a[k]*b[k] for k in a if k in b)
    return n/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
for mode in ["w","g"]:
    V={p:vec(words[p],mode) for p in pages}
    groups=collections.defaultdict(list)
    for i,a in enumerate(pages):
        for b in pages[i+1:]:
            A,B=meta[a],meta[b]
            if A["Q"]!=B["Q"] or A.get("H")!=B.get("H") or A.get("L")!=B.get("L") or A.get("I")!=B.get("I"): continue
            if A["fol"]==B["fol"]: k="gleiches Blatt"
            elif A.get("B")==B.get("B"): k="gleicher Bogen (Partner)"
            else: k="anderer Bogen, gl. Lage/Hand/Sektion"
            groups[k].append(cos(V[a],V[b]))
    print("Modus", "Wörter" if mode=="w" else "Zeichenpaare")
    for k,v in groups.items(): print(f"  {k:40s} n={len(v):4d} mittel={st.mean(v):.3f}")
    # Permutationstest Partner vs anderer Bogen
    a=groups["gleicher Bogen (Partner)"]; b=groups["anderer Bogen, gl. Lage/Hand/Sektion"]
    d=st.mean(a)-st.mean(b); allv=a+b; c=0
    for _ in range(5000):
        random.shuffle(allv)
        if st.mean(allv[:len(a)])-st.mean(allv[len(a):])>=d: c+=1
    print(f"  Partner-Effekt {d:+.3f}, p={c/5000:.4f}")
print("--- TF-IDF Wörter, mit und ohne Kontrolle")
df=collections.Counter(w for p in pages for w in set(words[p])); N=len(pages)
V={p:{w:c*math.log(N/df[w]) for w,c in collections.Counter(words[p]).items()} for p in pages}
def cos2(a,b):
    n=sum(a[k]*b[k] for k in a if k in b); return n/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())+1e-12)
for ctrl in [False,True]:
    g=collections.defaultdict(list)
    for i,a in enumerate(pages):
        for b in pages[i+1:]:
            A,B=meta[a],meta[b]
            if A["Q"]!=B["Q"]: continue
            if ctrl and (A.get("H")!=B.get("H") or A.get("L")!=B.get("L") or A.get("I")!=B.get("I")): continue
            if A["fol"]==B["fol"]: continue
            g[A.get("B")==B.get("B")].append(cos2(V[a],V[b]))
    a,b=g[True],g[False]; d=st.mean(a)-st.mean(b); allv=a+b; c=0
    for _ in range(5000):
        random.shuffle(allv)
        if st.mean(allv[:len(a)])-st.mean(allv[len(a):])>=d: c+=1
    print(f"  Kontrolle={ctrl}: Partner {st.mean(a):.3f} (n={len(a)}) vs andere {st.mean(b):.3f} (n={len(b)}), p={c/5000:.4f}")
