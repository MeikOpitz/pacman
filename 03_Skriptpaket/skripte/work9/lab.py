import re,collections,random,math
random.seed(4)
rows=[]
for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
    m=re.match(r'<(f\w+)\.(\d+),.(\w+)>\s+(.*)',l)
    if not m: continue
    f,loc=m.group(1),m.group(3)
    t=re.sub(r'<[^>]*>','',m.group(4)); t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
    for w in re.split(r'[.,]',t):
        if re.fullmatch('[a-z]+',w): rows.append((f,loc[0],w))
P=[r for r in rows if r[1]=='P']; L=[r for r in rows if r[1]=='L']
def sec(f):
    n=re.match(r'f(\d+)',f); n=int(n.group(1)) if n else 0
    return 'Astro/Tierkreis' if 67<=n<=73 or f.startswith('fRos') else 'Pharma' if 87<=n<=102 else 'Bio' if 75<=n<=84 else 'Kräuter' if n<67 else 'andere'
idx=list(range(len(P)));random.shuffle(idx);held=set(idx[:len(P)//10])
train=[P[i][2] for i in range(len(P)) if i not in held]; test=[P[i][2] for i in held]
tri=collections.Counter();bi=collections.Counter();V=set('^$')
for w in train:
    s='^^'+w+'$'; V|=set(w)
    for i in range(2,len(s)): tri[s[i-2:i+1]]+=1;bi[s[i-2:i]]+=1
def lp(w):
    s='^^'+w+'$';t=0
    for i in range(2,len(s)): t-=math.log2((tri[s[i-2:i+1]]+0.1)/(bi[s[i-2:i]]+0.1*len(V)))
    return t/(len(w)+1)
fr=collections.Counter(train)
def stats(ws): x=sorted(lp(w) for w in ws); return round(sum(x)/len(x),3),len(x)
bylen=collections.defaultdict(list)
for w in test: bylen[len(w)].append(w)
rare=collections.defaultdict(list)
for w in test:
    if fr[w]<=1: rare[len(w)].append(w)
def matched(ws,pool):
    out=[]
    for w in ws:
        c=pool.get(len(w)) or pool.get(len(w)-1) or pool.get(len(w)+1)
        if c: out.append(random.choice(c))
    return out
labs=[w for _,_,w in L]
print('Bits/Zeichen (Trigramm aus Fließtext; höher = ungewöhnlicher)')
print(' Labels alle        ',stats(labs))
print(' Text (ausgelassen) ',stats(matched(labs,bylen)))
print(' Text seltene Wörter',stats(matched(labs,rare)))
for s in ['Kräuter','Pharma','Astro/Tierkreis','Bio']:
    ws=[w for f,_,w in L if sec(f)==s]
    if ws: print(f' Labels {s:16s}',stats(ws),' Text gleich lang',stats(matched(ws,bylen))[0],' seltene',stats(matched(ws,rare))[0])
# local echo
pages=collections.defaultdict(collections.Counter)
for f,_,w in P: pages[f][w]+=1
fall=collections.Counter(w for _,_,w in P)
def echo(items):
    loc=oth=0;n=0
    for f,w in items:
        if f not in pages or sum(pages[f].values())<30: continue
        here=pages[f][w]/sum(pages[f].values())
        rest=(fall[w]-pages[f][w])/(len(P)-sum(pages[f].values()))
        loc+=here;oth+=rest;n+=1
    return round(loc/oth,2) if oth else None,n
print('\nLokales Echo (Rate des Worts im Text derselben Seite / Rate auf allen anderen Seiten)')
print(' Labels           ',echo([(f,w) for f,_,w in L]))
ex=[]
for f,c in pages.items():
    ws=list(c.elements())
    for w in random.sample(ws,min(5,len(ws))):
        c2=c.copy();c2[w]-=1
        ex.append((f,w,c2))
loc=oth=0;n=0
for f,w,c2 in ex:
    tot=sum(c2.values())
    if tot<30: continue
    loc+=c2[w]/tot; oth+=(fall[w]-c[w] if False else fall[w]-pages[f][w])/(len(P)-sum(pages[f].values())); n+=1
print(' Textwörter (ohne sich selbst)',round(loc/oth,2),n)
for s in ['Kräuter','Pharma','Astro/Tierkreis','Bio']:
    print(' Labels',s,echo([(f,w) for f,_,w in L if sec(f)==s]))
# frequency-matched control
lab_items=[(f,w) for f,_,w in L if f in pages and sum(pages[f].values())>=30 and fall[w]>0]
bucket=lambda c:min(int(math.log2(c)),8)
tok_by_b=collections.defaultdict(list)
for f,_,w in P: tok_by_b[bucket(fall[w])].append((f,w))
def echo2(items,selfex):
    loc=oth=0
    for f,w in items:
        tot=sum(pages[f].values())-selfex; h=pages[f][w]-selfex
        loc+=h/tot; oth+=(fall[w]-pages[f][w])/(len(P)-sum(pages[f].values()))
    return round(loc/oth,2)
lab_in=[x for x in lab_items]
print('\nLabels, die im Text vorkommen:',len(lab_in),'Echo',echo2(lab_in,0))
res=[]
for _ in range(50):
    ctl=[]
    for f,w in lab_in:
        cand=[x for x in random.sample(tok_by_b[bucket(fall[w])],min(200,len(tok_by_b[bucket(fall[w])]))) if sum(pages[x[0]].values())>=30 and fall[x[1]]>pages[x[0]][x[1]]]
        if cand: ctl.append(random.choice(cand))
    res.append(echo2(ctl,1))
res.sort();print('Text-Wörter gleicher Häufigkeit (ohne sich selbst): Median',res[25],'Spanne',res[0],res[-1])
