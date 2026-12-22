import os,json,glob,random,collections,sys
exec(open('metrics.py').read())
def ed1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def stats(L,seed=1):
    r=random.Random(seed)
    def cnt(LL):
        n=e0=e1=d2=0
        for l in LL:
            for i in range(1,len(l)):
                n+=1;a,b=l[i-1],l[i];e0+=a==b;e1+=ed1(a,b)
                if i>=2: d2+=l[i-2]==b
        return n,e0,e1,d2
    n,e0,e1,d2=cnt(L)
    sh=[0,0,0]
    for _ in range(5):
        LL=[x[:] for x in L];[r.shuffle(x) for x in LL];m,a,b,c=cnt(LL);sh[0]+=a/5;sh[1]+=b/5;sh[2]+=c/5
    return dict(n=n,gleich=100*e0/n,gleich_x=e0/max(sh[0],.5),fast=100*e1/n,fast_x=e1/max(sh[1],.5),abst2_x=d2/max(sh[2],.5))
C={'Voynich B':zl('B'),'Voynich A':zl('A')}
for p in sorted(glob.glob('/home/claude/dl5/bible-corpus/bibles/*.xml'))+['/home/claude/dl8/Gaelic-PART.xml','/home/claude/dl8/Manx-PART.xml']:
    n=os.path.basename(p)[:-4].replace('-NT','').replace('-PART','');L=bible(p,25000)
    if sum(map(len,L))>=15000: C[n]=L
B="/home/claude/vdata/Voynich-public/R code/"
chop=lambda ws,k=9:[ws[i:i+k] for i in range(0,len(ws),k)]
C['Timm']=chop(re.findall(r"[a-z]+",open(B+"Gibberish_texts/TimmSchinner",errors="ignore").read()))[:3000]
C['Naibbe']=chop(re.findall(r"[a-z]+",open("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt",errors="ignore").read()))[:3000]
ws=[]
for p in sorted(glob.glob('/home/claude/dl9/gib/*.txt')): ws+=re.findall(r"[a-z]+",open(p,errors='ignore').read().lower())
C['Kauderwelsch']=chop(ws)
R={n:stats(L) for n,L in C.items()}
json.dump(R,open('rep2.json','w'))
for n,d in sorted(R.items(),key=lambda x:-x[1]['gleich']):
    print(f"{n:13s} gleich {d['gleich']:5.2f}% (×{d['gleich_x']:5.1f})  fast-gleich {d['fast']:5.2f}% (×{d['fast_x']:4.1f})  Abstand2 ×{d['abst2_x']:4.1f}")
