import json,re,collections,random,itertools
random.seed(2)
L=json.load(open('/home/claude/work/lines.json'))
V=collections.Counter(w for f,lg,s,ws in L for w in ws if re.fullmatch('[a-z]+',w))
VS=set(V)
# Lateinbuchstabe -> mögliche ähnlich aussehende EVA-Zeichen (großzügig)
M={'a':['a'],'o':['o'],'l':['l'],'i':['i'],'n':['n','in'],'r':['r'],'d':['d'],'s':['s','y'],'c':['e','c'],'e':['e'],'h':['h'],
   't':['t','ch'],'m':['m','in'],'p':['p'],'u':['ai','a'],'b':['b','d'],'x':['y'],'v':['v','y'],'g':['g','q'],'f':['f'],'k':['k']}
def forms(w):
    opts=[M.get(ch,[ch]) for ch in w]
    out=set()
    for comb in itertools.islice(itertools.product(*opts),4000):
        s=''.join(comb).replace('ch','ch'); out.add(s)
    return out
def score(words):
    hit=0
    for w in words:
        fs=forms(w); hit+=any(f in VS for f in fs)
    return hit/len(words)
mich="michiton oladabas multos te tccr cerc portas six marix mocix vix ahra maria valsch ubren so nim gaf mich poxleber umon potifer".split()
print("Michiton-Wörter, die sich in ein belegtes Voynich-Wort umlesen lassen:",f"{100*score(mich):.0f}%")
lat=re.findall(r'[a-z]+',open('/home/claude/dl5/bible-corpus/bibles/Latin.xml',errors='ignore').read().lower())
ger=re.findall(r'[a-z]+',open('/home/claude/dl5/bible-corpus/bibles/German.xml',errors='ignore').read().lower()) if __import__('os').path.exists('/home/claude/dl5/bible-corpus/bibles/German.xml') else []
L2=[len(w) for w in mich]
def ctrl(src,n=300):
    res=[]
    byl=collections.defaultdict(list)
    for w in set(src): byl[len(w)].append(w)
    for _ in range(n): res.append(score([random.choice(byl[k]) for k in L2]))
    return res
for name,src in [("Latein",lat),("Deutsch",ger)]:
    if not src: continue
    c=ctrl(src); m=100*score(mich)
    print(f"  Kontrolle {name} (gleiche Wortlängen): Ø {100*sum(c)/len(c):.0f}% | p={sum(x*100>=m for x in c)/len(c):.3f}")
for w in mich:
    hits=[(f,V[f]) for f in forms(w) if f in VS]
    print(f"   {w:9s} -> {sorted(hits,key=lambda x:-x[1])[:3]}")
print("oror im Manuskript:",V['oror'],"| sheey:",V['sheey'])
