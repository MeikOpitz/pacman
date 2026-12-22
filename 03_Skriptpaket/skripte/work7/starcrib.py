import re,random,collections,json,sys
NAMES="""aldebaran algol alhabor rigel regulus spica arcturus antares capella procyon castor pollux vega wega altair deneb fomalhaut canopus achernar alioth mizar alcor dubhe merak benenas alferaz mirach menkar markab scheat algenib alphard alphecca alkaid alnath elnath alhena betelgeuze bellatrix rasalhague sirius pliades plejades vergilie taurus tauro toro taur aries gemini cancer leo virgo libra scorpio sagittarius capricornus aquarius pisces sol luna mars venus saturnus iupiter mercurius sole marte venere saturno giove mercurio orion perseus cassiopea andromeda pegasus draco hydra lyra aquila cygnus corona bootes auriga ursa stella astrum""".split()
U=lambda w:re.findall(r'cth|ckh|cph|cfh|ch|sh|.',w)
def labels():
    out=set();cur=None
    for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
        m=re.match(r'<(f\w+)>\s+<!.*\$I=(\w)',l)
        if m: cur=m.group(2);continue
        m=re.match(r'<(f\w+)\.\d+,.(Ls)>\s+(.*)',l)
        if m and cur=='A':
            t=re.sub(r'<[^>]*>','',m.group(3)); t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
            for w in re.split(r'[.,]',t):
                if re.fullmatch('[a-z]+',w) and len(U(w))>=3: out.add(w)
    return sorted(out)
def textwords():
    V=json.load(open('/home/claude/work/lines.json'));return sorted({w for f,l,s,ws in V for w in ws if re.fullmatch('[a-z]+',w) and len(U(w))>=3})
VOW=set('aoey')  # Sukhotin
def search(words,names,constrained,seed,iters=30000):
    r=random.Random(seed)
    W=[tuple(U(w)) for w in words]; byLen=collections.defaultdict(set)
    for n in names: byLen[len(n)].add(n)
    units=sorted({u for w in W for u in w})
    letters='abcdefghilmnopqrstuvxyz'; vow='aeiouy'; con=[c for c in letters if c not in vow]
    def allowed(u):
        if not constrained: return letters
        return vow if u in VOW else ''.join(con)
    M={u:r.choice(allowed(u)) for u in units}
    def score(M):
        hits=set()
        for w,o in zip(W,words):
            s=''.join(M[u] for u in w)
            if s in byLen[len(w)]: hits.add((o,s))
        return len(hits),hits
    best,bh=score(M)
    for it in range(iters):
        u=r.choice(units);old=M[u];M[u]=r.choice(allowed(u))
        s,h=score(M)
        if s>=best: best,bh=s,h
        else: M[u]=old
    return best,bh
L=labels(); T=textwords()
print('Sternetiketten (≥3 Einheiten):',len(L))
for constrained in (True,False):
    res=[search(L,NAMES,constrained,s) for s in range(4)]
    b=max(res,key=lambda x:x[0])
    nulls=[]
    for k in range(8):
        rr=random.Random(100+k); lens=collections.Counter(len(U(w)) for w in L)
        pool=collections.defaultdict(list)
        for w in T: pool[len(U(w))].append(w)
        samp=[w for n,c in lens.items() for w in rr.sample(pool[n],c)]
        nulls.append(max(search(samp,NAMES,constrained,s,15000)[0] for s in range(2)))
    print(f"Vokalklassen-Zwang={constrained}: beste Zuordnung trifft {b[0]} Namen {sorted(b[1])} | Zufallswörter: {sorted(nulls)}",flush=True)
