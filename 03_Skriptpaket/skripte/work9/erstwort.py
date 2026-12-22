exec(open('kategorie.py').read().split("pages=[p")[0])
import random
first={};rest={}
for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
    m=re.match(r'<(f\w+)\.(\d+),.(\w)\w*>\s+(.*)',l)
    if not m or m.group(3)!='P': continue
    t=re.sub(r'<[^>]*>','',m.group(4));t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
    ws=[w for w in re.split(r'[.,]',t) if re.fullmatch('[a-z]+',w)]
    if ws and m.group(1) not in first: first[m.group(1)]=ws
H=[p for p in first if meta.get(p,{}).get('I')=='H' and len(words[p])>=40]
stem=lambda w:re.sub(r'^(q?o?)?(p|t|k|f|cph|cth|ckh|cfh)','',w)
def echo(sel):
    here=else_=0;n=0
    for p in H:
        w=sel(p)
        if not w or len(w)<3: continue
        n+=1
        here+=sum(stem(x)==w for x in words[p][3:])/len(words[p][3:])
        others=[q for q in H if q!=p]
        else_+=sum(sum(stem(x)==w for x in words[q]) for q in others)/sum(len(words[q]) for q in others)
    return round(here/max(else_,1e-9),2),n
print('Kräuterseiten',len(H))
print('Stamm des 1. Worts (ohne Galgen) auf eigener Seite / auf anderen Kräuterseiten:',echo(lambda p:stem(first[p][0])))
r=random.Random(1)
print('Kontrolle: Stamm eines zufälligen Worts der 1. Zeile:',[echo(lambda p:stem(r.choice(first[p][1:])) if len(first[p])>1 else None) for _ in range(5)])
print('Beispiele:',[(p,first[p][0],stem(first[p][0])) for p in H[:12]])
