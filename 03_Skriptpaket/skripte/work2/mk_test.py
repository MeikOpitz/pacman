src=open('wf_markelov.py').read().split('print(f"Kräuter A')[0]
exec(src)
GEN={}
for nm,ex in [('Markelov f1+f8',VS.Transcription.words_of(train[:1])),('Markelov q-reich',VS.Transcription.words_of(train))]:
    for sd in (1,2,3): GEN[f'{nm} #{sd}']=D_gen(ex,sd)
exec(open('common_pa.py').read().split("C={'Voynich'")[0])
exec("def end"+open('prefalt.py').read().split("def end")[1].split("print(f\"{'Vorsilbe'")[0])
exec(open('common_pa.py').read().split("def cvb")[1].join(["def cvb",""]) if False else "def cvb"+open('common_pa.py').read().split("def cvb")[1])
exec("def events2"+open('dist2b.py').read().split("def events2")[1].split("def cvb2")[0])
exec("def cvb2"+open('dist2b.py').read().split("def cvb2")[1].split("for name in")[0])
import statistics
def tests(D):
    global lines,freq
    lines=[l[3] for l in D];freq=collections.Counter(w for l in lines for w in l)
    a=[];b=[];c=[]
    for P in list('adklopqsty')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<300 or sum(e[2] for e in ev)<40: continue
        e2=cv(ev,lambda e:end(e[0],2)); sh=cv(events(P,True),lambda e:end(e[0],2))
        ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2))
        ev2=events2(P); e1=lambda e:end(e[0],2)
        x=cvb2(ev2,e1,lambda e:''); y=cvb2(ev2,lambda e:e1(e)+'|'+e[1],e1)
        a.append(e2-sh);b.append(ww-e2);c.append(y-x)
    m=lambda v:sorted(v)[len(v)//2]
    return len(a),m(a),m(b),sum(x>0.5 for x in b),m(c),sum(x>0.5 for x in c)
fmt=lambda n,r:print(f"{n:22s} Vors.{r[0]:2d} | Endung(-1) {r[1]:5.1f}% | +ganzes Wort(-1) {r[2]:+5.1f} ({r[3]}/{r[0]}) | +Wort(-2) {r[4]:+5.1f} ({r[5]}/{r[0]})",flush=True)
fmt('Voynich Kräuter A1',tests(R))
for k,D in GEN.items(): fmt(k,tests(D))
