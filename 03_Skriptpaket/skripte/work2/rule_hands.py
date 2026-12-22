import re,collections,math
P="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
meta=None; L=collections.defaultdict(list)
for line in open(P,errors="ignore"):
    m=re.match(r"<f\w+>\s*<!(.*)>",line)
    if m: d=dict(re.findall(r"\$(\w)=(\w+)",m.group(1))); meta=(d.get("L"),d.get("H"),d.get("I")); continue
    m=re.match(r"<f\w+\.\d+,.P\w*>\s*(.*)",line)
    if m and meta:
        s=re.sub(r"<[^>]*>","",m.group(1)); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s)
        L[meta].append([w for w in re.split(r"[.,\s]+",s) if re.fullmatch("[a-z]+",w)])
Y=("ey","y"); NRL=("aiin","ain","or","ar","al","ol","am")
def cls(w):
    if w.endswith(NRL): return "n"
    if w.endswith("dy"): return "dy"
    if w.endswith(Y): return "y"
    return "x"
def st(w): return "g" if w.startswith(("k","t")) else ("q" if w.startswith("q") else "o")
def stats(lines):
    c=collections.Counter();ce=collections.Counter();cs=collections.Counter();n=0
    for l in lines:
        for a,b in zip(l,l[1:]): e,s=cls(a),st(b); c[(e,s)]+=1;ce[e]+=1;cs[s]+=1;n+=1
    def lift(e,s):
        exp=ce[e]*cs[s]/n; return (c[(e,s)]/exp if exp else float('nan')), c[(e,s)], exp
    return n,lift
groups=collections.defaultdict(list)
for (lg,h,sec),ls in L.items(): groups[(lg,h)]+=ls
print(f"{'Sprache/Hand':14s}{'Paare':>7s} | k/t nach y   | k/t nach n/r/l | qo nach y   | qo nach n/r/l | qo nach -dy")
for key in sorted(groups,key=lambda k:(str(k[0]),str(k[1]))):
    n,lift=stats(groups[key])
    if n<800: continue
    r=[lift("y","g"),lift("n","g"),lift("y","q"),lift("n","q"),lift("dy","q")]
    print(f"{str(key):14s}{n:7d} | "+" | ".join(f"{a:4.2f}x ({b:3d})" for a,b,_ in r))
print("--- Dialekt B nach Sektion")
sec=collections.defaultdict(list)
for (lg,h,s),ls in L.items():
    if lg=="B": sec[s]+=ls
for s,ls in sec.items():
    n,lift=stats(ls)
    if n<800: continue
    r=[lift("y","g"),lift("n","g"),lift("y","q"),lift("n","q"),lift("dy","q")]
    print(f"{s:14s}{n:7d} | "+" | ".join(f"{a:4.2f}x ({b:3d})" for a,b,_ in r))
