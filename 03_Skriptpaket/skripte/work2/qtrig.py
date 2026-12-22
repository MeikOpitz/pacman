import json,re,math,random,collections
random.seed(5)
V=json.load(open('/home/claude/work/lines.json'))
ev=[]  # (prev word or '#', prev2, word base, isq, lang)
for f,lg,s,ws in V:
    ws=[w for w in ws if re.fullmatch('[a-z]+',w)]
    for i,w in enumerate(ws):
        base=w[1:] if w.startswith('q') else w
        if not base.startswith('o'): continue      # nur Wörter, die q tragen könnten (qo-/o-)
        p=ws[i-1] if i>0 else '#'; p2=ws[i-2] if i>1 else '#'
        ev.append((p,p2,base,w.startswith('q'),lg))
print('Ereignisse',len(ev))
def end(w,k): return '#' if w=='#' else w[-k:]
feats={
 'nichts':lambda e:'',
 'Endung 1':lambda e:end(e[0],1),
 'Endung 2':lambda e:end(e[0],2),
 'Endung 3':lambda e:end(e[0],3),
 'ganzes Vorwort':lambda e:e[0],
 'Endung2 + Wort davor-Endung2':lambda e:end(e[0],2)+'|'+end(e[1],2),
 'Endung2 + eigener Stamm':lambda e:end(e[0],2)+'|'+e[2],
 'eigener Stamm':lambda e:e[2],
}
def cv(fn,backoff=None,K=5):
    idx=list(range(len(ev)));random.shuffle(idx);L=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);cb=collections.defaultdict(lambda:[0,0])
        for i in idx:
            if i in te: continue
            e=ev[i];c[fn(e)][e[3]]+=1
            if backoff: cb[backoff(e)][e[3]]+=1
        g=sum(1 for i in idx if i not in te and ev[i][3])/ (len(idx)-len(te))
        for i in te:
            e=ev[i];a=c[fn(e)]
            pb=g
            if backoff:
                b=cb[backoff(e)];pb=(b[1]+2*g)/(sum(b)+2)
            p=(a[1]+5*pb)/(sum(a)+5)
            p=p if e[3] else 1-p;L+=-math.log2(p)
    return L/len(ev)
base=cv(feats['nichts'])
print(f"{'Modell':32s} bit/Wort  erklärter Anteil")
for n,fn in feats.items():
    bo=feats['Endung 2'] if n not in('nichts','Endung 1','Endung 2','eigener Stamm') else (feats['nichts'] if n!='nichts' else None)
    l=cv(fn,bo); print(f"{n:32s} {l:.4f}   {100*(base-l)/base:5.1f}%")
print()
c=collections.defaultdict(lambda:[0,0])
for e in ev: c[end(e[0],1)][e[3]]+=1
for k,(a,b) in sorted(c.items(),key=lambda x:-sum(x[1]))[:10]: print(f"nach -{k:2s}: q-Anteil {b/(a+b):.2f}  (n={a+b})")
# Sprachen A vs B
for lg in 'AB':
    sub=[e for e in ev if e[4]==lg]; cc=collections.defaultdict(lambda:[0,0])
    for e in sub: cc[end(e[0],1)][e[3]]+=1
    print(lg,{k:round(b/(a+b),2) for k,(a,b) in cc.items() if a+b>150})
