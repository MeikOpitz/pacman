import json,csv,re,random,collections,math,sys
exec(open('metrics.py').read())
G={}
for r in csv.DictReader(open('/home/claude/dl6/naibbe-cipher/references/naibbe_tables.csv',encoding='utf-8-sig')): G[r['code']]=r['glyphs']
TAB=['alpha','beta1','beta2','beta3','gamma1','gamma2'];W={'alpha':20,'beta1':8,'beta2':8,'beta3':8,'gamma1':4,'gamma2':4}
uni={g for c,g in G.items() if c.startswith('unigram')}
toks=[t for t in open('/home/claude/dl6/naibbe-cipher/respaced_plaintext/nathist_pre_encryption_respaced_plaintext.txt').read().split() if re.fullmatch('[a-z]{1,2}',t)]
TR=json.load(open('realtrain.json'));TE=json.load(open('realtest.json'))
P=collections.Counter();S=collections.Counter();r0=random.Random(5)
for l in TR:
    for a,b in zip(l,l[1:]): P[(a[-1],s2(b))]+=1
    for _ in range(5):
        m=l[:];r0.shuffle(m)
        for a,b in zip(m,m[1:]): S[(a[-1],s2(b))]+=1
lift=lambda e,s:(P[(e,s)]+1)/(S[(e,s)]/5+1)
mid_s=collections.Counter(s2(w) for l in TR for w in l[1:-1]);ls=collections.Counter(s2(l[0]) for l in TR if len(l)>2)
mid_e=collections.Counter(w[-1] for l in TR for w in l[1:-1]);le=collections.Counter(l[-1][-1] for l in TR if len(l)>2)
nl=sum(ls.values());nm=sum(mid_s.values());ne=sum(le.values());nme=sum(mid_e.values())
LI=lambda s:((ls[s]+0.5)/nl)/((mid_s[s]+0.5)/nm)
LE=lambda e:((le[e]+0.5)/ne)/((mid_e[e]+0.5)/nme)
def options(t):
    if len(t)==1: return [(G[f'unigram_{tb}_{t}'],W[tb]) for tb in TAB]
    return [(G[f'prefix_{a}_{t[0]}']+G[f'suffix_{b}_{t[1]}'],W[a]*W[b]) for a in TAB for b in TAB if G[f'prefix_{a}_{t[0]}']+G[f'suffix_{b}_{t[1]}'] not in uni]
def norm(g): return re.sub('e+','e',g.replace('sh','ch'))
def vary(g,r):
    ops=[]
    if 'ch' in g: ops.append(lambda x:x.replace('ch','sh',1))
    if 'sh' in g: ops.append(lambda x:x.replace('sh','ch',1))
    if re.search('(?<!e)e(?!e)',g): ops.append(lambda x:re.sub('(?<!e)e(?!e)','ee',x,count=1))
    if 'ee' in g: ops.append(lambda x:x.replace('ee','e',1))
    return r.choice(ops)(g) if ops else g
def gen(beta,bl,pv,seed):
    r=random.Random(seed);k=r.randrange(0,len(toks)-9000);out=[]
    for l in TE:
        line=[];prev=None
        for j in range(len(l)):
            while True:
                t=toks[k];k+=1
                try: opts=options(t);break
                except KeyError: continue
            def wgt(g,w):
                x=w*((lift(prev[-1],s2(g))**beta) if prev else LI(s2(g))**bl)
                if j==len(l)-1: x*=LE(g[-1])**bl
                return x
            g=r.choices([g for g,_ in opts],[wgt(g,w) for g,w in opts])[0]
            if r.random()<pv: g=vary(g,r)
            line.append(g);prev=g
        out.append(line)
    return out
if __name__=='__main__':
    rev=collections.defaultdict(set)
    for t in set(toks):
        try:
            for g,_ in options(t): rev[norm(g)].add(t)
        except KeyError: pass
    print('Tabelle unter Normalisierung: Formen',len(rev),'mehrdeutig',sum(len(v)>1 for v in rev.values()))
    for beta,bl,pv in [(1.5,0,0),(1.5,1.5,0),(1.5,1.5,0.4),(2,2,0.4)]:
        show(f'NS b{beta} l{bl} v{pv}',[suite(gen(beta,bl,pv,s)) for s in range(3)])
