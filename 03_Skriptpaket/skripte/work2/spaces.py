import re,math,random,collections
P=[]  # (left word, right word, type, lang)
lang=None;pagesec=None
for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
    m=re.match(r'<(f\w+)>\s+<!.*\$L=(\w)',l)
    if m: lang=m.group(2);continue
    m=re.match(r'<(f\w+)\.\d+,([@+=*&~])(\w)\d*>\s+(.*)',l)
    if not m or m.group(3)!='P': continue      # nur Absatztext
    t=m.group(4)
    t=re.sub(r'<![^>]*>','',t); t=re.sub(r'<[^>]*>','',t)
    t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t); t=re.sub(r'@\d+;','?',t); t=re.sub(r'[{}]','',t)
    toks=re.split(r'([.,])',t)
    words=toks[0::2]; seps=toks[1::2]
    for i,s in enumerate(seps):
        a,b=words[i],words[i+1]
        if re.fullmatch('[a-z]+',a) and re.fullmatch('[a-z]+',b): P.append((a,b,s,lang))
cnt=collections.Counter(p[2] for p in P); print('Paare sicher(.)',cnt['.'],'unsicher(,)',cnt[','])
def mi(pairs):
    n=len(pairs);ca=collections.Counter(a for a,b in pairs);cb=collections.Counter(b for a,b in pairs);cab=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(ca[a]*cb[b])) for (a,b),v in cab.items())
def hb(pairs):
    cb=collections.Counter(b for a,b in pairs);n=len(pairs);return -sum(v/n*math.log2(v/n) for v in cb.values())
def corr(pairs,reps=200,seed=1):
    r=random.Random(seed);real=mi(pairs);bs=[b for a,b in pairs];sh=[]
    for _ in range(reps):
        r.shuffle(bs);sh.append(mi([(a,b) for (a,_),b in zip(pairs,bs)]))
    m=sum(sh)/reps;sd=(sum((x-m)**2 for x in sh)/reps)**.5
    return real-m,(real-m)/sd,hb(pairs)
freq=collections.Counter(w for a,b,s,lg in P for w in (a,b))
for typ in '.,':
    S=[(a,b) for a,b,s,lg in P if s==typ]
    # gleich große Stichprobe für faire Bias-Lage
    random.seed(7); Ssm=random.sample(S,min(len(S),cnt[','])) 
    j,z,h=corr([(a[-1],b[0]) for a,b in Ssm])
    j2,z2,h2=corr([(a[-2:],b[:2]) for a,b in Ssm],100)
    qy=[b.startswith('q') for a,b in S if a.endswith('y') and b.lstrip('q').startswith('o')]
    qn=[b.startswith('q') for a,b in S if a[-1] in 'nrsl' and b.lstrip('q').startswith('o')]
    glue=sum(1 for a,b in S if freq[a+b]>=3)/len(S)
    print(f"{'sicher' if typ=='.' else 'unsicher'}: n={len(Ssm)} Kopplung 1 Zeichen {j:.3f} bit (z={z:.0f}, {100*j/h:.1f}% von H) | 2 Zeichen {j2:.3f} bit ({100*j2/h2:.1f}%) | q nach -y {sum(qy)/len(qy):.2f} (n={len(qy)}), nach -n/r/s/l {sum(qn)/max(1,len(qn)):.2f} (n={len(qn)}) | zusammengeschrieben als bekanntes Wort: {100*glue:.1f}%")
# Anteil y->q an Kopplung je Typ
for typ in '.,':
    S=[(a[-1],b[0]) for a,b,s,lg in P if s==typ]; n=len(S)
    print(typ,'Anteil y|q-Paare',round(sum(1 for a,b in S if a=='y' and b=='q')/n,3))
