exec(open('common_pa.py').read())
import collections,random,json
def bpe_cross(lines,merges=600,maxw=10000):
    # Zeilen begrenzen
    L=[];n=0
    for l in lines:
        L.append(l);n+=len(l)
        if n>=maxw: break
    seqs=[];spaces=[]
    for l in L:
        s=list("".join(l)); pos=set();c=0
        for w in l[:-1]: c+=len(w);pos.add(c)
        seqs.append(s);spaces.append(pos)
    for _ in range(merges):
        pc=collections.Counter()
        for s in seqs:
            for a,b in zip(s,s[1:]): pc[(a,b)]+=1
        if not pc: break
        (a,b),f=pc.most_common(1)[0]
        if f<3: break
        for i,s in enumerate(seqs):
            out=[];j=0
            while j<len(s):
                if j<len(s)-1 and s[j]==a and s[j+1]==b: out.append(a+b);j+=2
                else: out.append(s[j]);j+=1
            seqs[i]=out
    tot=0;cross=0;ctx=collections.Counter();ctxc=collections.Counter()
    for s,pos,l in zip(seqs,spaces,L):
        bounds=set();c=0
        for u in s[:-1]: c+=len(u);bounds.add(c)
        c=0
        for k,w in enumerate(l[:-1]):
            c+=len(w); tot+=1; x=c not in bounds; cross+=x
            key=(w[-1],l[k+1][0]); ctx[key]+=x; ctxc[key]+=1
    top=sorted(((ctx[k]/ctxc[k],ctxc[k],k) for k in ctxc if ctxc[k]>=50),reverse=True)[:5]
    return cross/tot,top
VB=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) if lg=='B']
VA=[[w for w in ws if re.fullmatch('[a-z]+',w)] for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) if lg=='A']
for name,ls in [('Voynich A',VA),('Voynich B',VB),('Latein',C['Latin']),('Italienisch',C['Italian']),('Deutsch',C['German']),('Gälisch',C['Gälisch']),('Timm-Gen.',C['Timm-Gen.']),('Naibbe',C['Naibbe'])]:
    for M in (300,1000):
        r,top=bpe_cross([l for l in ls if len(l)>1],M)
        print(f"{name:12s} Merges {M:4d}: Leerzeichen von gelernten Einheiten überbrückt {100*r:5.1f}%  häufigste: {[(k,round(p,2)) for p,n,k in top[:3]]}",flush=True)
