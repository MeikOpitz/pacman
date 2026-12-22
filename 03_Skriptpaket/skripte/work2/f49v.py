import re,collections
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
rows=[];f=False;sym=None
for line in open(P,errors="ignore"):
    if line.startswith("<f49v>"): f=True; continue
    if f and re.match(r"<f\d+[rv]\d*>",line): break
    if not f or line.startswith("#"): continue
    m=re.match(r"<f49v\.(\d+),.(\w)\w*>\s*(.*)",line)
    if not m: continue
    n,t,body=m.groups(); body=body.strip()
    if t=="L": sym=re.sub(r"<[^>]*>","",body).strip(";")
    else:
        s=re.sub(r"<!.*?>","",body); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"\{([^}]*)\}",r"\1",s)
        ws=[w for w in re.split(r"[.,\s]+",s) if w]
        rows.append((sym,len(ws),sum(len(w) for w in ws),len(re.split(r"[.\s]+",s.replace(",","")))))
for i,(s,nw,nc,nsure) in enumerate(rows,1): print(f"Zeile {i:2d}  Zeichen {s:6s} Wörter {nw:2d}  Glyphen {nc:3d}")
g=collections.defaultdict(list)
for s,nw,nc,_ in rows: g[s].append((nw,nc))
print("--- gleiche Spaltenzeichen:")
for s,v in g.items():
    if len(v)>1: print(f"  {s:6s} Wörter {[a for a,_ in v]}  Glyphen {[b for _,b in v]}")
