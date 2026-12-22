exec(open('listen.py').read().rsplit("C={'Voynich B'",1)[0])
for lg in 'AB':
    L=zl(lg); obs=collections.Counter(); exp=collections.Counter(); r=random.Random(1)
    for l in L:
        for a,b in zip(l,l[1:]):
            if a==b: obs[a]+=1
        c=collections.Counter(l); n=len(l)
        for w,k in c.items():
            if n>1: exp[w]+=k*(k-1)/n   # expected adjacent identical pairs under random order
    tot=sum(obs.values());print('Sprache',lg,'gleiche Paare',tot,'erwartet',round(sum(exp.values()),1))
    for w,o in obs.most_common(10): print('  ',w,o,'erwartet',round(exp[w],1))
    words=set(obs)|set(exp); top=[w for w,_ in collections.Counter({w:exp[w] for w in words}).most_common(10)]
