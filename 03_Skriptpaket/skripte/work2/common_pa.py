import re,math,random,collections,unicodedata,json
import json,re,math,random,collections
random.seed(9)
def norm(s): return "".join(c for c in unicodedata.normalize("NFD",s.lower()) if not unicodedata.combining(c))
def bible(p):
    t=open(p,errors="ignore").read();segs=re.findall(r"<seg[^>]*>(.*?)</seg>",t,flags=re.S)
    L=[re.findall(r"[a-z]+",norm(s)) for s in segs];out=[];n=0
    for l in L:
        if len(l)>1: out.append(l);n+=len(l)
        if n>40000:break
    return out
def chop(ws,k=9): return [ws[i:i+k] for i in range(0,len(ws),k)]
B="/home/claude/vdata/Voynich-public/R code/"
import json as J
V=J.load(open('/home/claude/work/lines.json'))
C={'Voynich':[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in V]}
for n in ['Latin','Italian','English','German','French']: C[n]=bible(f"/home/claude/dl5/bible-corpus/bibles/{n}.xml")
C['Gälisch']=bible("/home/claude/dl8/Gaelic-PART.xml");C['Manx']=bible("/home/claude/dl8/Manx-PART.xml")
C['Timm-Gen.']=chop(re.findall(r"[a-z]+",open(B+"Gibberish_texts/TimmSchinner",errors="ignore").read()))
C['Naibbe']=chop(re.findall(r"[a-z]+",open("/home/claude/dl6/naibbe-cipher/encrypted/nathist_output_ciphertext.txt",errors="ignore").read()))

def end(w,k): return '#' if w=='#' else w[-k:]
def events(P,shuffle=False):
    ev=[]
    for l in lines:
        L=l
        for i,w in enumerate(L):
            if w.startswith(P) and freq[w[len(P):]]>=10 and freq[w]>=5: b=w[len(P):];x=1
            elif freq[P+w]>=5 and freq[w]>=10: b=w;x=0
            else: continue
            if shuffle:
                p=random.choice(L[:i]+L[i+1:]) if len(L)>1 else '#'
            else: p=L[i-1] if i>0 else '#'
            ev.append((p,b,x))
    return ev
def cv(ev,fn,K=5):
    idx=list(range(len(ev)));random.shuffle(idx);L=0;L0=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);g=[0,0]
        for i in idx:
            if i in te: continue
            c[fn(ev[i])][ev[i][2]]+=1;g[ev[i][2]]+=1
        pg=(g[1]+1)/(sum(g)+2)
        for i in te:
            a=c[fn(ev[i])];p=(a[1]+5*pg)/(sum(a)+5);x=ev[i][2]
            L+=-math.log2(p if x else 1-p);L0+=-math.log2(pg if x else 1-pg)
    return 100*(L0-L)/L0

def cvb(ev,fn,bo,K=5):
    idx=list(range(len(ev)));random.shuffle(idx);L=0;L0=0
    for k in range(K):
        te=set(idx[k::K]);c=collections.defaultdict(lambda:[0,0]);cb=collections.defaultdict(lambda:[0,0]);g=[0,0]
        for i in idx:
            if i in te: continue
            e=ev[i];c[fn(e)][e[2]]+=1;cb[bo(e)][e[2]]+=1;g[e[2]]+=1
        pg=(g[1]+1)/(sum(g)+2)
        for i in te:
            e=ev[i];b=cb[bo(e)];pb=(b[1]+5*pg)/(sum(b)+5);a=c[fn(e)];p=(a[1]+3*pb)/(sum(a)+3);x=e[2]
            L+=-math.log2(p if x else 1-p);L0+=-math.log2(pg if x else 1-pg)
    return 100*(L0-L)/L0