import re,collections,math,random,itertools
meta={};words=collections.defaultdict(list)
for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
    m=re.match(r'<(f\w+)>\s+<!(.*)>',l)
    if m: meta[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2)));continue
    m=re.match(r'<(f\w+)\.\d+,.(\w)\w*>\s+(.*)',l)
    if not m or m.group(2)!='P': continue
    t=re.sub(r'<[^>]*>','',m.group(3));t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
    words[m.group(1)]+=[w for w in re.split(r'[.,]',t) if re.fullmatch('[a-z]+',w)]
pages=[p for p in words if len(words[p])>=60 and p in meta and all(k in meta[p] for k in 'ILHQ')]
order={p:i for i,p in enumerate(meta)}
qi={q:i for i,q in enumerate(sorted({meta[p]['Q'] for p in meta}))}
cnt={p:collections.Counter(words[p]) for p in pages}
df=collections.Counter(w for p in pages for w in cnt[p])
idf={w:math.log(len(pages)/df[w]) for w in df}
vec={}
for p in pages:
    v={w:(1+math.log(c))*idf[w] for w,c in cnt[p].items()};n=math.sqrt(sum(x*x for x in v.values()));vec[p]={w:x/n for w,x in v.items()}
cos=lambda a,b:sum(x*vec[b].get(w,0) for w,x in vec[a].items())
print('Seiten',len(pages),collections.Counter((meta[p]['I'],meta[p]['L'],meta[p]['H']) for p in pages).most_common(20))
# 1) Gestreute Kräuterseiten
for hand,lang in [('1','A'),('3','B')]:
    late=[p for p in pages if meta[p]['I']=='H' and meta[p]['H']==hand and meta[p]['L']==lang and qi[meta[p]['Q']]>=qi['O']]
    early=[p for p in pages if meta[p]['I']=='H' and meta[p]['H']==hand and meta[p]['L']==lang and qi[meta[p]['Q']]<qi['O']]
    other=[p for p in pages if meta[p]['I']!='H' and meta[p]['H']==hand and meta[p]['L']==lang]
    if not late: continue
    def avg(A,B): x=[cos(a,b) for a in A for b in B if a!=b]; return sum(x)/len(x),len(x)
    print(f'Hand {hand}/{lang}: späte Kräuterseiten {late}')
    print('   → frühe Kräuterseiten (weit weg)', [round(v,3) if isinstance(v,float) else v for v in avg(late,early)], 'Lagen',sorted({meta[p]["Q"] for p in early}))
    by=collections.defaultdict(list)
    for p in other: by[(meta[p]['I'],meta[p]['Q'])].append(p)
    for k,v in sorted(by.items()): print('   →',k,[round(x,3) if isinstance(x,float) else x for x in avg(late,v)])
