import json,re,collections,math,random
random.seed(1)
L=json.load(open("/home/claude/work/lines.json"))
pages=collections.OrderedDict()
for f,lg,s,ws in L:
    l=[w for w in ws if re.fullmatch("[a-z]+",w)]
    if l: pages.setdefault(f,[]).append(l)
def H2seq(seq):
    c=collections.Counter(seq);b=collections.Counter(zip(seq,seq[1:]));n=len(seq);nb=n-1
    return -sum(v/nb*math.log2(v/nb) for v in b.values())+sum(v/n*math.log2(v/n) for v in c.values())
def test(name,extract,reps=200):
    seq_by_page=[extract(ls) for ls in pages.values()]
    obs=H2seq([x for s in seq_by_page for x in s]); null=[]
    for _ in range(reps):
        sh=[]
        for s in seq_by_page: s=s[:]; random.shuffle(s); sh+=s
        null.append(H2seq(sh))
    m=sum(null)/reps; p=sum(x<=obs for x in null)/reps
    print(f"{name:40s} H2={obs:.3f} | innerhalb Seite gemischt {m:.3f} | Ordnung über Seiteneffekt hinaus: {'JA' if p<0.01 else 'nein'} (p={p:.3f})")
test("1. Buchstabe jeder Zeile (Akrostichon)",lambda ls:[l[0][0] for l in ls])
test("1. Wort jeder Zeile",lambda ls:[l[0] for l in ls])
test("letzter Buchstabe jeder Zeile",lambda ls:[l[-1][-1] for l in ls])
test("1. Buchstabe jedes Wortes",lambda ls:[w[0] for l in ls for w in l])
test("letzter Buchstabe jedes Wortes",lambda ls:[w[-1] for l in ls for w in l])
test("nur Galgenzeichen (k,t,p,f)",lambda ls:[c for l in ls for w in l for c in w if c in "ktpf"])
test("nur e-Kettenlängen",lambda ls:[len(m) for l in ls for w in l for m in re.findall("e+",w)])
