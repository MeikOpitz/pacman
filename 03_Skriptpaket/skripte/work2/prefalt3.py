src=open('wf_markelov.py').read().split('print(f"Kräuter A')[0]
exec(src)
import collections,math,random
exec("def end"+open('prefalt.py').read().split("def end")[1].split("print(f\"{'Vorsilbe'")[0])
def score(D):
    global lines,freq
    lines=[l[3] for l in D];freq=collections.Counter(w for l in lines for w in l)
    out=[]
    for P in list('adklopqsty')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<300 or sum(e[2] for e in ev)<40: continue
        r=cv(ev,lambda e:end(e[0],2)); s=cv(events(P,True),lambda e:end(e[0],2)); out.append(r-s)
    out.sort();return len(out),out[len(out)//2],sum(o>10 for o in out)
print('Voynich Kräuter A1 echt:',score(R))
for nm,ex in [("Markelov f1+f8",VS.Transcription.words_of(train[:1])),("Markelov q-reich",VS.Transcription.words_of(train))]:
    for s in (1,2,3): print(nm,s,score(D_gen(ex,s)))
