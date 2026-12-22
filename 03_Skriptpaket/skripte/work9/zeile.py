import re,collections,math,random
def zlp(lang):
    out=[];L=None;cur=None
    for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
        m=re.match(r'<(f\w+)>\s+<!.*\$L=(\w)',l)
        if m: L=m.group(2);continue
        m=re.match(r'<(f\w+)\.\d+,([@+=*&~])(\w)\d*>\s+(.*)',l)
        if not m or m.group(3)!='P' or L!=lang: continue
        t=m.group(4);newpar=m.group(2)=='@' or '<%>' in t
        t=re.sub(r'<[^>]*>','',t);t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t);t=re.sub(r'[{}]','',t).replace(',','')
        ws=[w for w in t.split('.') if re.fullmatch('[a-z]+',w)]
        if ws: out.append((m.group(1),newpar,ws))
    return out
s2=lambda w:w[:2]
def js(a,b):
    k=set(a)|set(b);na=sum(a.values());nb=sum(b.values());s=0
    for x in k:
        p=a[x]/na;q=b[x]/nb;m=(p+q)/2
        s+=(p*math.log2(p/m) if p else 0)+(q*math.log2(q/m) if q else 0)
    return s/2
for lang in 'BA':
    R=zlp(lang)
    after=collections.defaultdict(collections.Counter);linit=collections.Counter();cross=collections.defaultdict(collections.Counter)
    for i,(f,np,ws) in enumerate(R):
        if i>0 and R[i-1][0]==f and not np: linit[s2(ws[0])]+=1; cross[R[i-1][2][-1][-1]][s2(ws[0])]+=1
        for a,b in zip(ws,ws[1:]): after[a[-1]][s2(b)]+=1
    ends=[e for e in after if sum(after[e].values())>=300]
    print('Sprache',lang,'| Zeilenanfänge',sum(linit.values()))
    d={e:js(linit,after[e]) for e in ends}
    mid=sum((after[e] for e in ends),collections.Counter())
    print('  JS Zeilenanfang vs. Anfang nach Endung:',{e:round(v,3) for e,v in sorted(d.items(),key=lambda x:x[1])},' vs. alle mitten:',round(js(linit,mid),3))
    pair=[js(after[a],after[b]) for a in ends for b in ends if a<b]
    print('  zum Vergleich JS zwischen Endungen: min',round(min(pair),3),'median',round(sorted(pair)[len(pair)//2],3))
    # Does the previous line's ending predict next line start? MI cross vs within
    def mi(C):
        n=sum(sum(c.values()) for c in C.values());A=collections.Counter();B=collections.Counter()
        for a,c in C.items():
            for b,v in c.items():A[a]+=v;B[b]+=v
        return sum(v/n*math.log2(v*n/(A[a]*B[b])) for a,c in C.items() for b,v in c.items())
    def shuf(C,seed=1):
        r=random.Random(seed);pairs=[(a,b) for a,c in C.items() for b,v in c.items() for _ in range(v)]
        bs=[b for _,b in pairs];r.shuffle(bs);D=collections.defaultdict(collections.Counter)
        for (a,_),b in zip(pairs,bs): D[a][b]+=1
        return D
    for nm,C in [('innerhalb Zeile',after),('über Zeilenumbruch',cross)]:
        print(f'  Kopplung {nm}: {mi(C)-sum(mi(shuf(C,s)) for s in range(5))/5:.3f} bit')
    top=linit.most_common(8); print('  häufigste Zeilenanfänge',top)
    print('  dieselben mitten:',[(k,mid[k]) for k,_ in top][:8], 'von',sum(mid.values()))
