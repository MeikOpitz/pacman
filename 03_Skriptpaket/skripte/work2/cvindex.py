exec(open('common_pa.py').read())
import json,random,collections,math
def zl(join=True,lang=None):
    out=[];L=None
    for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
        m=re.match(r'<(f\w+)>\s+<!.*\$L=(\w)',l)
        if m: L=m.group(2);continue
        m=re.match(r'<(f\w+)\.\d+,([@+=*&~])(\w)\d*>\s+(.*)',l)
        if not m or m.group(3)!='P' or (lang and L!=lang): continue
        t=m.group(4);t=re.sub(r'<![^>]*>','',t);t=re.sub(r'<[^>]*>','',t)
        t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t);t=re.sub(r'@\d+;','?',t);t=re.sub(r'[{}]','',t)
        t=t.replace(',','' if join else '.')
        ws=[w for w in t.split('.') if re.fullmatch('[a-z]+',w)]
        if len(ws)>1: out.append(ws)
    return out
def cv_index(L,V,seed=1):
    cls=lambda ch:'V' if ch in V else 'C'
    P=[(cls(a[-1]),cls(b[0])) for l in L for a,b in zip(l,l[1:])]
    r=random.Random(seed);sh=collections.Counter()
    for _ in range(10):
        for l in L:
            m=l[:];r.shuffle(m);sh.update((cls(a[-1]),cls(b[0])) for a,b in zip(m,m[1:]))
    c=collections.Counter(P);lift={k:c[k]/(sh[k]/10) for k in c}
    idx=math.log(lift[('V','C')]*lift[('C','V')]/(lift[('V','V')]*lift[('C','C')]))
    return round(idx,3),{k:round(v,2) for k,v in sorted(lift.items())}
VV=set('aoey')
print('Voynich (Vokale nach Sukhotin a,o,e,y; q,k,t,… = Konsonant), nur sichere Leerzeichen:')
for lg in 'AB': print(' ',lg,cv_index(zl(True,lg),VV))
print('  dasselbe mit n als Vokal (wie Sukhotin):',cv_index(zl(True,'B'),VV|{'n'}))
for nm in ['Latin','Italian','German','French','English','Gälisch','Manx','Timm-Gen.','Naibbe']:
    L=[l for l in C[nm] if len(l)>1]
    print(f"  {nm:10s}",cv_index(L,set('aeiouy') if nm not in('Timm-Gen.','Naibbe') else VV))
