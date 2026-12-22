exec(open('sandhi.py').read().split('res={}')[0])
def cvb(ev,fn,bo,K=5,seed=3):
    r=random.Random(seed);idx=list(range(len(ev)));r.shuffle(idx);L=L0=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);cb=collections.defaultdict(lambda:[0,0]);g=[0,0]
        for i in idx:
            if i in te: continue
            e=ev[i];c[fn(e)][e[2]]+=1;cb[bo(e)][e[2]]+=1;g[e[2]]+=1
        pg=(g[1]+1)/(sum(g)+2)
        for i in te:
            e=ev[i];b=cb[bo(e)];pb=(b[1]+5*pg)/(sum(b)+5);a=c[fn(e)];p=(a[1]+3*pb)/(sum(a)+3);x=e[2]
            L-=math.log2(p if x else 1-p);L0-=math.log2(pg if x else 1-pg)
    return 100*(L0-L)/L0
def run(L):
    freq=collections.Counter(w for l in L for w in l)
    cands=collections.Counter(w[:k] for w in freq for k in (1,2) if len(w)>k+1)
    E=[];W=[]
    for P,_ in cands.most_common(60):
        ev=[]
        for l in L:
            for i,w in enumerate(l):
                if w.startswith(P) and freq[w[len(P):]]>=10 and freq[w]>=5: x=1
                elif freq[P+w]>=5 and freq[w]>=10: x=0
                else: continue
                ev.append((l[i-1] if i>0 else '#',w,x))
        if len(ev)<300 or sum(e[2] for e in ev)<60: continue
        e2=cvb(ev,lambda e:e[0][-2:],lambda e:0)
        ew=cvb(ev,lambda e:e[0],lambda e:e[0][-2:])
        E.append(e2);W.append(ew-e2)
    E.sort();W.sort()
    return len(E),E[len(E)//2],W[len(W)//2]
res={}
for lg in 'AB': res['Voynich '+lg]=run(zl(lg))
for p in sorted(glob.glob('/home/claude/dl5/bible-corpus/bibles/*.xml'))+['/home/claude/dl8/Gaelic-PART.xml','/home/claude/dl8/Manx-PART.xml']:
    n=os.path.basename(p)[:-4].replace('-NT','').replace('-PART','')
    L=bible(p)
    if sum(map(len,L))<10000: continue
    try: res[n]=run(L)
    except Exception as ex: pass
json.dump(res,open('wortplus.json','w'))
for k,(n,e,w) in sorted(res.items(),key=lambda x:x[1][2]): print(f"{k:12s} Präfixe {n:2d}  Endung {e:5.1f}  +Wort {w:5.1f}")
