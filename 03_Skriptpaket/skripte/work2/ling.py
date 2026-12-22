import re,collections,random,math
random.seed(11)
Z="/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt"
def clean(t):
    t=re.sub(r"<[^>]*>|\{[^}]*\}","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t)
    return [w for w in re.split(r"[.,\-=]+",t) if re.fullmatch("[a-z]+",w)]
labels=collections.defaultdict(list); text=collections.defaultdict(list); sect={}
cur=None
for line in open(Z,errors="ignore"):
    m=re.match(r"<(f\w+?)>\s*<!.*\$I=(\w)",line)
    if m: cur=m.group(2); continue
    m=re.match(r"<(f[0-9]+[rv]\d?)\.\d+,.(\w\w?)\w*>\s*(.*)",line)
    if not m: continue
    f,t,txt=m.groups(); page=re.match(r"f\d+[rv]",f).group(0); sect[page]=cur
    (labels if t.startswith("L") else text)[page]+=clean(txt)
allt=collections.Counter(w for v in text.values() for w in v)
# Test 1: labels found in own page text vs other pages of same section
for S in ["P","H","Z","S","B"]:
    pg=[p for p in labels if sect.get(p)==S and labels[p] and text[p]]
    if len(pg)<3: continue
    own=tot=0; ctrl=[]
    for p in pg:
        for w in labels[p]:
            tot+=1; own+= w in text[p]
    for _ in range(200):
        c=0
        for p in pg:
            q=random.choice([x for x in pg if x!=p])
            c+=sum(w in text[q] for w in labels[p])
        ctrl.append(c)
    mc=sum(ctrl)/len(ctrl)
    print(f"Teil {S}: {len(pg):3d} Seiten, {tot:4d} Labels | im Text DERSELBEN Seite: {100*own/tot:4.1f}% | im Text einer ANDEREN Seite: {100*mc/tot:4.1f}% | p={sum(c>=own for c in ctrl)/len(ctrl):.3f}")
import json; json.dump({"labels":labels,"text":text,"sect":sect},open("zl.json","w"))
