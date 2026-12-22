import sys; exec(open('cbsyn.py').read().split('for label')[0])
cnt=collections.Counter(words[:400000]); top=[w for w,_ in cnt.most_common(300)]
for nB in (2250,20000,100000):
    A=lines(words[:100000]); Bw=words[100000:100000+nB]
    swap={w:rnd() for w in top[60:]}; inv={v:k for k,v in swap.items()}
    print(f"Text B {nB} Wörter, A 100000:"); r=analyse(A,lines([swap.get(w,w) for w in Bw]),minf=6,nperm=20)
    ok=sum(inv.get(v)==u for u,v,s in r[0]); print(f"   richtig {ok}/{len(r[0])}")
