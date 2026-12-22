import re,random,math,collections,glob,os,sys
sys.path.insert(0,'/home/claude/work8')
exec(open('/home/claude/work8/sandhi.py').read().split('\nres={}')[0])
B="/home/claude/vdata/Voynich-public/R code/"
def chop(ws,k=9): return [ws[i:i+k] for i in range(0,len(ws),k)]
C={'Voynich A':zl('A'),'Voynich B':zl('B')}
for n in ['Latin','Italian','German','English','French','Hungarian','Turkish']: C[n]=bible(f'/home/claude/dl5/bible-corpus/bibles/{n}.xml',60000)
C['Gälisch']=bible('/home/claude/dl8/Gaelic-PART.xml',60000); C['Manx']=bible('/home/claude/dl8/Manx-PART.xml',60000)
C['Timm-Generator']=chop(re.findall(r"[a-z]+",open(B+"Gibberish_texts/TimmSchinner",errors="ignore").read()))
C['Naibbe']=chop(re.findall(r"[a-z]+",open("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt",errors="ignore").read()))
for p in sorted(glob.glob('/home/claude/dl9/gib/*.txt'))[-4:]:
    C['Kauderwelsch '+os.path.basename(p)[:10]]=chop(re.findall(r"[a-z]+",open(p,errors='ignore').read().lower()))
N=int(sys.argv[1]) if len(sys.argv)>1 else 50000
def stream(lines):
    s=''.join(''.join(l) for l in lines); return s[:N]
def calib_k(s,target=0.10):
    for k in range(4,40):
        seen=set();r=0
        for i in range(len(s)-k+1):
            g=s[i:i+k]; r+=g in seen; seen.add(g)
        if r/(len(s)-k+1)<=target: return k
def dists(s,k):
    last={};D=[]
    for i in range(len(s)-k+1):
        g=s[i:i+k]
        if g in last: D.append(i-last[g])
        last[g]=i
    return D
def summary(lines,seed=1):
    s=stream(lines)
    if len(s)<N: return None
    k=calib_k(s); D=dists(s,k)
    near=sum(d<1500 for d in D)/len(D); far=sum(d>15000 for d in D)/len(D)
    # line-shuffled baseline (same k)
    r=random.Random(seed);L=lines[:];r.shuffle(L);s2=stream(L);D2=dists(s2,k)
    near2=sum(d<1500 for d in D2)/len(D2)
    # long repeats: k2 = 2k
    D3=dists(s,2*k); long_far=sum(d>15000 for d in D3)/max(1,len(D3))
    return k,len(D),near,far,near/near2,len(D3),long_far
print(f"{'Korpus':24s} k  Wdh   nah<1500 fern>15000 Lokalität  Wdh(2k) davon fern")
for n,L in C.items():
    r=summary(L)
    if r: k,nd,ne,fa,loc,n3,lf=r; print(f"{n:24s}{k:3d}{nd:6d}  {ne:6.2f}   {fa:6.2f}     {loc:6.2f}    {n3:6d}  {lf:6.2f}")
    else: print(n,'zu kurz')
