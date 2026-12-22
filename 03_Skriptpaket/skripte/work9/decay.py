exec(open('vert.py').read().split("print('Voynich B'")[0])
def sim_at(L,d,seed=1,n=1500):
    r=random.Random(seed);h=b=0
    for _ in range(n):
        i=r.randrange(0,len(L)-d);A=set(L[i]);B=L[i+d]
        h+=sum(w in A for w in B);b+=len(B)
    return h/b
def curve(L):
    s=[sim_at(L,d) for d in (1,5,30,150,600)]
    return [round(x/s[-1],2) for x in s]
Bt="/home/claude/vdata/Voynich-public/R code/"
T=chopL([re.findall(r"[a-z]+",open(Bt+"Gibberish_texts/TimmSchinner",errors="ignore").read())],10)
print('Abstand (Zeilen):     1     5    30   150  (geteilt durch 600)')
print('Voynich B',curve(zl('B')));print('Voynich A',curve(zl('A')))
for n in ['Latin','Italian','German','English','Turkish']:
    print(n,curve(chopL(bible(f'/home/claude/dl5/bible-corpus/bibles/{n}.xml',40000))))
print('Gaelic',curve(chopL(bible('/home/claude/dl8/Gaelic-PART.xml',40000))))
print('Timm',curve(T[:2500]))
nb=chopL([re.findall(r"[a-z]+",open("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt",errors="ignore").read())],10)
print('Naibbe',curve(nb[:2500]))
