import re,collections,json,random,math
exec(open("pred.py").read().split("R=json.load")[0])
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
hand={};lang={};sec={}
for l in open(Z,errors="ignore"):
    m=re.match(r"<(f\w+?)>\s*<!(.*)>",l)
    if m:
        h=re.search(r"\$H=(\w)",m.group(2)); hand[m.group(1)]=h.group(1) if h else "?"
        g=re.search(r"\$L=(\w)",m.group(2)); lang[m.group(1)]=g.group(1) if g else "?"
        s=re.search(r"\$I=(\w)",m.group(2)); sec[m.group(1)]=s.group(1) if s else "?"
L=json.load(open("/home/claude/work/lines.json"))
base=lambda f: re.match(r"f\d+[rv]\d?",f).group(0)
byh=collections.defaultdict(list)
for f,lg,s,ws in L:
    h=hand.get(f,hand.get(base(f),"?")); byh[h].append([f,lg,s,ws])
print({h:(sum(len(x[3]) for x in v),collections.Counter(lang.get(x[0],"?") for x in v).most_common(2),collections.Counter(x[2] for x in v).most_common(3)) for h,v in byh.items()})
g=re.compile(r"^(qo|o|y|d|l|s)?(ch|sh)?(k|t|ckh|cth|p|f)?(ch|sh)?(e|ee|eee)?(dy|y|d|aiin|ain|al|ar|ol|or|am|l|r|s|o)?$")
def qrate(D,end):
    ev=[b.startswith("q") for f,lg,s,ws in D for a,b in zip(ws,ws[1:]) if a.endswith(end) and (b.startswith("o") or b.startswith("qo"))]
    return 100*sum(ev)/max(1,len(ev)),len(ev)
print(f"\n{'Hand':4s} {'Wörter':>7s} {'Baukasten':>9s} {'q nach -dy':>10s} {'q nach -ar':>10s} {'q nach -aiin':>12s} {'Wortfolge-Info':>14s}")
for h in sorted(byh):
    D=byh[h]; W=[w for x in D for w in x[3] if re.fullmatch("[a-z]+",w)]
    if len(W)<2000: continue
    bk=100*sum(bool(g.match(w)) for w in W)/len(W)
    qd=qrate(D,"dy");qa=qrate(D,"ar");qi=qrate(D,"aiin")
    r,s=excess(D,lambda a,b:True,reps=4)
    print(f"{h:4s} {len(W):7d} {bk:8.0f}% {qd[0]:9.0f}% {qa[0]:9.0f}% {qi[0]:11.0f}% {r-s:+13.2f}")
