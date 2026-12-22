import re,collections,json
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
page=None;sec={};text=collections.defaultdict(list);labels=[]
def clean(s):
    s=re.sub(r"<[^>]*>","",s); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
    return [w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)]
for line in open(P,errors="ignore"):
    m=re.match(r"<(f\w+)>\s*<!.*\$I=(\w)",line)
    if m: page=m.group(1);sec[page]=m.group(2);continue
    m=re.match(r"<(f\w+)\.(\d+),.(\w)(\w)>\s*(.*)",line)
    if not m: continue
    pg,n,typ,sub,body=m.groups()
    ws=clean(body)
    if typ=="L": labels.append((pg,n,ws))
    else: text[pg]+=ws
allw=collections.Counter(w for p in text for w in text[p])
for pg,n,ws in labels:
    for w in ws: allw[w]+=1
res=[]
for pg,n,ws in labels:
    if sec.get(pg)!="P": continue
    for w in ws:
        if len(w)<5: continue
        hits=[(p,text[p].count(w),text[p].index(w)) for p in text if sec.get(p)=="H" and w in text[p]]
        if 1<=len(hits)<=2 and allw[w]<=6:
            res.append((w,pg,n,allw[w],hits))
for r in sorted(res,key=lambda r:r[3]): print(r)
print(len(res))
