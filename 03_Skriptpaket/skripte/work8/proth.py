exec(open('sandhi.py').read().split('res={}')[0])
import sys
def cv(ev,K=5,seed=3):
    r=random.Random(seed);idx=list(range(len(ev)));r.shuffle(idx);L=L0=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);g=[0,0]
        for i in idx:
            if i in te: continue
            c[ev[i][0]][ev[i][1]]+=1;g[ev[i][1]]+=1
        pg=(g[1]+1)/(sum(g)+2)
        for i in te:
            a=c[ev[i][0]];p=(a[1]+5*pg)/(sum(a)+5);x=ev[i][1]
            L-=math.log2(p if x else 1-p);L0-=math.log2(pg if x else 1-pg)
    return 100*(L0-L)/L0
def best(L):
    freq=collections.Counter(w for l in L for w in l)
    out=[]
    cands=collections.Counter(w[:k] for w in freq for k in (1,2) if len(w)>k+1)
    for P,_ in cands.most_common(60):
        ev=[];sh=[];r=random.Random(1)
        for l in L:
            for i,w in enumerate(l):
                if w.startswith(P) and freq[w[len(P):]]>=10 and freq[w]>=5: x=1
                elif freq[P+w]>=5 and freq[w]>=10: x=0
                else: continue
                prev=l[i-1][-2:] if i>0 else '#'
                o=r.choice(l[:i]+l[i+1:]) if len(l)>1 else '#'
                ev.append((prev,x));sh.append((o[-2:],x))
        if len(ev)<300 or sum(x for _,x in ev)<60: continue
        out.append((cv(ev)-cv(sh),P,len(ev)))
    out.sort(reverse=True);return out[:3]
res={}
for lg in 'AB': res['Voynich '+lg]=best(zl(lg))
for p in sorted(glob.glob('/home/claude/dl5/bible-corpus/bibles/*.xml'))+['/home/claude/dl8/Gaelic-PART.xml','/home/claude/dl8/Manx-PART.xml']:
    n=os.path.basename(p)[:-4].replace('-NT','').replace('-PART','')
    L=bible(p)
    if sum(map(len,L))<10000: continue
    res[n]=best(L)
for k,v in sorted(res.items(),key=lambda x:-(x[1][0][0] if x[1] else -9)):
    print(f"{k:12s}",[(round(a,1),P,n) for a,P,n in v])
