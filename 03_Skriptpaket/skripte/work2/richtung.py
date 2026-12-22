exec(open('common_pa.py').read().split("C={'Voynich'")[0])
exec("def end"+open('prefalt.py').read().split("def end")[1].split("print(f\"{'Vorsilbe'")[0])
exec("def cvb"+open('common_pa.py').read().split("def cvb")[1])
import json,random,collections
ENDPAIRS=[('dy','y'),('ol','or'),('aiin','ain'),('al','ar'),('edy','eey'),('dy','l'),('y','ey')]
def stt(w): return w[:2] if w.startswith('q') else w[:1]
def fwd_stat(L):
    # S1: ganzes Vorwort über Endung hinaus, für Vorsilben-Wechsel des Folgeworts (wie R120)
    global lines,freq
    lines=L;freq=collections.Counter(w for l in L for w in l);globals().update(lines=L,freq=freq)
    out=[];base=[]
    for P in list('adklopqsty')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<300 or sum(e[2] for e in ev)<40: continue
        e2=cv(ev,lambda e:end(e[0],2)); sh=cv(events(P,True),lambda e:end(e[0],2))
        ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2)); out.append(ww-e2); base.append(e2-sh)
    m=lambda v:sorted(v)[len(v)//2] if v else float('nan')
    return round(m(base),1),round(m(out),1),sum(x>0.5 for x in out),len(out)
def bwd_events(L,e1,e2,shuffle=False):
    freq=collections.Counter(w for l in L for w in l);ev=[];r=random.Random(3)
    for l in L:
        for i,w in enumerate(l[:-1]):
            for a,b,x in ((e1,e2,1),(e2,e1,0)):
                if w.endswith(a) and len(w)>len(a):
                    stem=w[:-len(a)]
                    if freq[stem+a]>=5 and freq[stem+b]>=5:
                        nx=r.choice(l[:i]+l[i+1:]) if shuffle else l[i+1]
                        ev.append((nx,stem,x)); break
    return ev
def bwd_stat(L):
    a=[];b=[]
    for e1,e2 in ENDPAIRS:
        ev=bwd_events(L,e1,e2)
        if len(ev)<300 or min(sum(e[2] for e in ev),len(ev)-sum(e[2] for e in ev))<40: continue
        # Kontrolle: eigener Stamm als Grundmodell, dann Anfang des Folgeworts, dann ganzes Folgewort
        s0=cv(ev,lambda e:e[1]); s1=cvb(ev,lambda e:e[1]+'|'+stt(e[0]),lambda e:e[1])
        sh=cvb(bwd_events(L,e1,e2,True),lambda e:e[1]+'|'+stt(e[0]),lambda e:e[1])-cv(bwd_events(L,e1,e2,True),lambda e:e[1])
        s2=cvb(ev,lambda e:e[1]+'|'+e[0],lambda e:e[1]+'|'+stt(e[0]))
        a.append((s1-s0)-sh); b.append(s2-s1)
    m=lambda v:sorted(v)[len(v)//2] if v else float('nan')
    return round(m(a),1),round(m(b),1),sum(x>0.5 for x in b),len(b)
V=json.load(open('/home/claude/work/lines.json'))
REAL={lg:[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,l,s,ws in V if l==lg] for lg in 'AB'}
REAL={k:[l for l in v if len(l)>1] for k,v in REAL.items()}
# Spielzeugmodelle aus B: Reihenfolge zufällig, dann eine Regel in EINER Richtung
def learn_fwd(L):  # P(Anfangsform | Endung des Vorworts) für q/o
    t=collections.defaultdict(lambda:[0,0])
    for l in L:
        for a,b in zip(l,l[1:]):
            if b.lstrip('q').startswith('o'): t[a[-2:]][0]+=b.startswith('q');t[a[-2:]][1]+=1
    return t
def learn_bwd(L):  # P(Endung -dy statt -y | Anfang Folgewort)
    t=collections.defaultdict(lambda:[0,0])
    for l in L:
        for a,b in zip(l,l[1:]):
            if a.endswith('y'): t[stt(b)][0]+=a.endswith('dy');t[stt(b)][1]+=1
    return t
def toy(L,mode,seed):
    r=random.Random(seed);M=[l[:] for l in L];[r.shuffle(l) for l in M]
    tf,tb=learn_fwd(L),learn_bwd(L)
    for l in M:
        if mode=='vorwärts':
            for i in range(1,len(l)):
                if l[i].lstrip('q').startswith('o'):
                    a=tf[l[i-1][-2:]];p=(a[0]+3)/(a[1]+10);base=l[i].lstrip('q');l[i]=('q'+base) if r.random()<p else base
        else:
            for i in range(len(l)-1):
                w=l[i]
                if w.endswith('dy') or (w.endswith('y') and not w.endswith('dy')):
                    stem=w[:-2] if w.endswith('dy') else w[:-1]
                    a=tb[stt(l[i+1])];p=(a[0]+3)/(a[1]+10)
                    l[i]=stem+('dy' if r.random()<p else 'y')
    return M
print(f"{'Text':22s} | vorwärts: Endung→Anfang, +ganzes Vorwort | rückwärts: Anfang→Endungsform, +ganzes Folgewort")
def row(n,L): print(f"{n:22s} | {fwd_stat(L)} | {bwd_stat(L)}",flush=True)
row('Voynich A',REAL['A']); row('Voynich B',REAL['B'])
row('Spielzeug vorwärts',toy(REAL['B'],'vorwärts',1)); row('Spielzeug rückwärts',toy(REAL['B'],'rückwärts',1))
row('Spielzeug ohne Regel',toy(REAL['B'],'keine',1))
