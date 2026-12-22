exec(open('naibbeS.py').read().split("N=50000")[0])
import collections
rev=collections.defaultdict(set)
for t in set(toks):
    try:
        for g,_ in options(t): rev[g].add(t)
    except KeyError: pass
amb=sum(len(v)>1 for v in rev.values()); print('Glyphenwörter',len(rev),'mehrdeutig',amb)
L=encrypt(1.5); flat=[w for l in L for w in l]
dec=[next(iter(rev[w])) if len(rev[w])==1 else '?' for w in flat]
print('entschlüsselt:',''.join(dec[:60]))
print('Kopplung',round(coupling(L),3),'q%',qrate(L),'Battery',run(L))
