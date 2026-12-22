exec(open('richtung.py').read().split("print(f\"{'Text'")[0])
def fq(L):   # vorwärts, nur q/o: Endung erklärt (minus Kontrolle), +ganzes Vorwort
    global lines,freq
    lines=L;freq=collections.Counter(w for l in L for w in l);globals().update(lines=L,freq=freq)
    ev=events('q');e2=cv(ev,lambda e:end(e[0],2));sh=cv(events('q',True),lambda e:end(e[0],2))
    ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2)); return round(e2-sh,1),round(ww-e2,1),len(ev)
def bdy(L):  # rückwärts, nur -dy/-y: Anfang des Folgeworts erklärt (über Stamm hinaus, minus Kontrolle), +ganzes Folgewort
    ev=bwd_events(L,'dy','y'); evs=bwd_events(L,'dy','y',True)
    s0=cv(ev,lambda e:e[1]); s1=cvb(ev,lambda e:e[1]+'|'+stt(e[0]),lambda e:e[1])
    c0=cv(evs,lambda e:e[1]); c1=cvb(evs,lambda e:e[1]+'|'+stt(e[0]),lambda e:e[1])
    s2=cvb(ev,lambda e:e[1]+'|'+e[0],lambda e:e[1]+'|'+stt(e[0]))
    return round((s1-s0)-(c1-c0),1),round(s2-s1,1),len(ev)
print(f"{'Text':22s} | q/o vorwärts: (Endung erklärt, +ganzes Vorwort, n) | -dy/-y rückwärts: (Folgeanfang erklärt, +ganzes Folgewort, n)")
for n,L in [('Voynich A',REAL['A']),('Voynich B',REAL['B'])]+[(f'Spielzeug {m} #{s}',toy(REAL['B'],m,s)) for m in ('vorwärts','rückwärts','keine') for s in (1,2)]:
    print(f"{n:22s} | {fq(L)} | {bdy(L)}",flush=True)
