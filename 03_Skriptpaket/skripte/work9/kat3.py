exec(open('kat2.py').read().split("cells=collections")[0])
import statistics as st
r=random.Random(3)
res=collections.defaultdict(list)
for rep in range(5):
    samp={p:collections.Counter(r.sample(words[p],60)) for p in pages}
    def c2(a,b):
        A,B=samp[a],samp[b]; return sum(min(A[w],B[w]) for w in A)/60   # Anteil gemeinsamer Tokens
    for a,b in itertools.combinations(pages,2):
        if meta[a]['L']!=meta[b]['L'] or meta[a]['H']!=meta[b]['H']: continue
        d=abs(qi[meta[a]['Q']]-qi[meta[b]['Q']]); db='gleiche Lage' if d==0 else '1-2 Lagen' if d<=2 else '3-6' if d<=6 else '7+'
        res[(meta[a]['H'],meta[a]['I']==meta[b]['I'],db)].append(c2(a,b))
print('Gemeinsame Wörter in je 60-Wort-Proben (%), getrennt nach Hand')
for h in ['1','2','3']:
    for db in ['gleiche Lage','1-2 Lagen','3-6','7+']:
        s=res[(h,True,db)];o=res[(h,False,db)]
        if s and o: print(f"  Hand {h} {db:13s} gleiche Bildart {100*st.mean(s):5.1f} ({len(s)//5})  andere {100*st.mean(o):5.1f} ({len(o)//5})")
print('Bildarten je Hand:',{h:sorted(collections.Counter(meta[p]['I'] for p in pages if meta[p]['H']==h).items()) for h in '1235'})
