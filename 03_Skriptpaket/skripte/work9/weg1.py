exec(open('listen.py').read().rsplit("C={'Voynich B'",1)[0])
exec(open('rep.py').read().split("C={'Voynich A'")[0].split("exec(open('/home/claude/work8/sandhi.py')")[0].replace("import re,random,math,collections,glob,os,sys",""))
src=open('rep.py').read()
for name in ['stream','calib_k','dists','summary']:
    m=re.search(r'def %s\(.*?(?=\ndef |\nprint)'%name,src,re.S); exec(m.group(0))
N=50000
for n in ['Indonesian','Malagasy','Tagalog','Cebuano']:
    L=bible(f'/home/claude/dl5/bible-corpus/bibles/{n}.xml',40000)
    d=stats(L);k,e,w=run(L);sm=summary(L)
    L2=[l for l in L if len(l)>1]
    cin=_coup([(a[-1],s2(b)) for l in L2 for a,b in zip(l,l[1:])])
    print(f"{n:11s} gleich× {d['gleich_x']:.2f}  Endung {e:.1f} +Wort {w:.1f}  Kopplung {cin:.3f}  lange Ketten {sm[5]}")
print('Voynich B   gleich× 1.11  Endung 12.5 +Wort -1.4  Kopplung 0.24  lange Ketten 4')
