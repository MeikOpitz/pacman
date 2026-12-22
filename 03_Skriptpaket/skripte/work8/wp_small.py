exec(open("wp_lib.py").read())
nA=sum(map(len,zl('A')));nB=sum(map(len,zl('B')));print('Voynich Wörter A',nA,'B',nB)
for n in ['Turkish','Hungarian','German','Latin','Italian','Finnish','Latvian','Czech']:
    for N in (nA,nB):
        L=bible(f'/home/claude/dl5/bible-corpus/bibles/{n}.xml',N)
        try: k,e,w=run(L); print(f"{n:10s} {N:6d} Präfixe {k:2d} Endung {e:5.1f} +Wort {w:5.1f}")
        except Exception: print(n,N,'zu wenig')
