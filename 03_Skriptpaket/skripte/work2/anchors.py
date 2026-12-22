import re,collections
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
sec={};lab=collections.defaultdict(list);tot=collections.Counter();page=None
for line in open(P,errors="ignore"):
    m=re.match(r"<(f\w+)>\s*<!.*\$I=(\w)",line)
    if m: page=m.group(1);sec[page]=m.group(2);continue
    m=re.match(r"<(f\w+)\.(\d+),.(\w)(\w)>\s*(.*)",line)
    if not m: continue
    pg,n,t,sub,body=m.groups()
    s=re.sub(r"<[^>]*>","",body); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
    ws=[w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)]
    for w in ws: tot[w]+=1
    if t=="L":
        for w in ws: lab[w].append((pg,n,t+sub))
rows=[]
for w,occ in lab.items():
    pgs=sorted({p for p,_,_ in occ})
    if len(pgs)>=2 and len(w)>=4 and tot[w]<=12:
        rows.append((len(pgs),tot[w],w,[(p,sec.get(p),n,ty) for p,n,ty in occ]))
rows.sort(key=lambda r:(-r[0],r[1]))
print(len(rows),"Beschriftungswörter auf ≥2 Seiten (Länge ≥4, insgesamt ≤12x)")
for r in rows[:45]: print(r[2],"| Seiten",r[0],"| gesamt",r[1],"|",r[3])
