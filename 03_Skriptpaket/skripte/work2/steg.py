import json,re,collections,math,random
random.seed(1)
L=json.load(open("/home/claude/work/lines.json"))
lines=[[w for w in ws if re.fullmatch("[a-z]+",w)] for f,lg,s,ws in L]; lines=[l for l in lines if l]
def H2seq(seq):
    c=collections.Counter(seq);b=collections.Counter(zip(seq,seq[1:]));n=len(seq);nb=len(seq)-1
    h1=-sum(v/n*math.log2(v/n) for v in c.values()); h12=-sum(v/nb*math.log2(v/nb) for v in b.values())
    return h12-h1
def test(name,seq,reps=200):
    obs=H2seq(seq); null=[]
    for _ in range(reps):
        s=seq[:]; random.shuffle(s); null.append(H2seq(s))
    m=sum(null)/reps; p=sum(x<=obs for x in null)/reps
    print(f"{name:46s} n={len(seq):6d} H2={obs:.3f} | gemischt {m:.3f} | Ordnung: {'JA' if p<0.01 else 'nein'} (p={p:.3f})")
test("1. Buchstabe jeder Zeile (Akrostichon)",[l[0][0] for l in lines])
test("1. Wort jeder Zeile",[l[0] for l in lines])
test("letzter Buchstabe jeder Zeile",[l[-1][-1] for l in lines])
test("1. Buchstabe jedes Wortes",[w[0] for l in lines for w in l])
test("letzter Buchstabe jedes Wortes",[w[-1] for l in lines for w in l])
test("Galgenzeichen-Folge (k,t,p,f)",[c for l in lines for w in l for c in w if c in "ktpf"])
for k in (2,3,5,7):
    s="".join(w for l in lines for w in l)
    test(f"jedes {k}. Zeichen",list(s[::k]))
# word-initial-letter stream: real word level info?
init=[w[0] for l in lines for w in l]
