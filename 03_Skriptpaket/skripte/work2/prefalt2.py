import re,math,random,collections,unicodedata,json
exec(open('prefalt.py').read().split("print(f\"{'Vorsilbe'")[0].split("V=json.load")[0])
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
src=open('prefalt.py').read()
fn_src=src.split("def end")[1].split("print(f\"{'Vorsilbe'")[0]
res={}
for name,ls in C.items():
    lines=ls;freq=collections.Counter(w for l in lines for w in l)
    exec("def end"+fn_src,globals())
    globals()['lines']=lines;globals()['freq']=freq
    out=[]
    for P in list('abcdefghijklmnopqrstuvwxyz')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<400 or sum(e[2] for e in ev)<60: continue
        r=cv(ev,lambda e:end(e[0],2)); s=cv(events(P,True),lambda e:end(e[0],2))
        out.append((round(r-s,1),P,len(ev)))
    out.sort(reverse=True)
    res[name]=out
    top=[x[0] for x in out]
    print(f"{name:10s} Vorsilben getestet {len(out):2d} | über 10%: {sum(t>10 for t in top):2d} | Median {sorted(top)[len(top)//2] if top else 0:5.1f}% | Top3 {out[:3]}")
J.dump(res,open('prefalt2.json','w'))
