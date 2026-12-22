import csv,random,math,collections,re,sys
import os;os.chdir('/home/claude/work8');exec(open('wp_lib.py').read());os.chdir('/home/claude/work9')
G={}
for r in csv.DictReader(open('/home/claude/dl6/naibbe-cipher/references/naibbe_tables.csv',encoding='utf-8-sig')): G[r['code']]=r['glyphs']
TAB=['alpha','beta1','beta2','beta3','gamma1','gamma2'];W={'alpha':20,'beta1':8,'beta2':8,'beta3':8,'gamma1':4,'gamma2':4}
uni={g for c,g in G.items() if c.startswith('unigram')}
toks=open('/home/claude/dl6/naibbe-cipher/respaced_plaintext/nathist_pre_encryption_respaced_plaintext.txt').read().split()
toks=[t for t in toks if re.fullmatch('[a-z]{1,2}',t)][:30000]
# Sandhi-Lift aus Voynich B
VB=zl('B'); s2=lambda w:w[:2]
P=collections.Counter();S=collections.Counter();rr=random.Random(5)
for l in VB:
    for a,b in zip(l,l[1:]): P[(a[-1],s2(b))]+=1
    for _ in range(5):
        m=l[:];rr.shuffle(m)
        for a,b in zip(m,m[1:]): S[(a[-1],s2(b))]+=1
def lift(e,s): return (P[(e,s)]+1)/(S[(e,s)]/5+1)
def options(t):
    out=[]
    if len(t)==1:
        for tb in TAB: out.append((G[f'unigram_{tb}_{t}'],W[tb]))
    else:
        for a in TAB:
            for b in TAB:
                g=G[f'prefix_{a}_{t[0]}']+G[f'suffix_{b}_{t[1]}']
                if g not in uni: out.append((g,W[a]*W[b]))
    return out
def encrypt(beta,seed=1):
    r=random.Random(seed);out=[];prev='#'
    for t in toks:
        if t[0] not in 'abcdefghilmnopqrstuxyz' or (len(t)==2 and t[1] not in 'abcdefghilmnopqrstuxyz'): continue
        try: opts=options(t)
        except KeyError: continue
        ws=[w*(lift(prev[-1],s2(g))**beta if prev!='#' else 1) for g,w in opts]
        g=r.choices([g for g,_ in opts],ws)[0]; out.append(g); prev=g
    return [out[i:i+9] for i in range(0,len(out),9)]
def coupling(L):
    E=collections.Counter();SH=collections.Counter();r=random.Random(2)
    for l in L:
        for a,b in zip(l,l[1:]): E[(a[-1],s2(b))]+=1
        for _ in range(5):
            m=l[:];r.shuffle(m)
            for a,b in zip(m,m[1:]): SH[(a[-1],s2(b))]+=1/5
    def mi(C):
        n=sum(C.values());A=collections.Counter();B=collections.Counter()
        for (a,b),c in C.items():A[a]+=c;B[b]+=c
        return sum(c/n*math.log2(c*n/(A[a]*B[b])) for (a,b),c in C.items() if c>0)
    return mi(E)-mi(SH)
def qrate(L):
    c=collections.defaultdict(lambda:[0,0])
    for l in L:
        for a,b in zip(l,l[1:]):
            k='y' if a[-1]=='y' else 'n/r/l/s' if a[-1] in 'nrls' else 'sonst'
            c[k][0]+=b.startswith('q');c[k][1]+=1
    return {k:round(100*v[0]/v[1],1) for k,v in c.items()}
src=open('rep.py').read()
for name in ['stream','calib_k','dists','summary']:
    m=re.search(r'def %s\(.*?(?=\ndef |\nprint)'%name,src,re.S); exec(m.group(0))
N=50000
res={}
cands={'Voynich B':VB}
for beta in [0,1,2,3]: cands[f'Naibbe-S β={beta}']=encrypt(beta)
for n,L in cands.items():
    k,e,w=run(L); sm=summary(L)
    print(f"{n:16s} Kopplung {coupling(L):.3f}  q% {qrate(L)}  Endung {e:5.1f} +Wort {w:5.1f}  lange Ketten {sm[5] if sm else '-'}  Wortlänge {sum(len(x) for l in L for x in l)/sum(map(len,L)):.2f}")
