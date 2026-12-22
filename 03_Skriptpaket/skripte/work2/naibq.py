import json,collections
nb=json.load(open("homo_4_0.3.json")); lines=[nb[i:i+9] for i in range(0,len(nb),9)]
vocab=collections.Counter(nb)
pairs={w[1:] for w in vocab if w.startswith("qo") and vocab[w]>=5 and vocab[w[1:]]>=5}
print("Naibbe: Wörter",len(nb),"q-Anteil",round(sum(w.startswith('q') for w in nb)/len(nb),3),"X/qX-Paare",len(pairs))
c=collections.defaultdict(lambda:[0,0])
for l in lines:
    for a,b in zip(l,l[1:]):
        if (b.startswith("qo") and b[1:] in pairs) or b in pairs:
            k="-y" if a.endswith("y") else ("-n/r/l/s/m" if a[-1] in "nrlsm" else "-"+a[-1])
            c[k][0]+=b.startswith("q"); c[k][1]+=1
for k,(q,n) in sorted(c.items(),key=lambda x:-x[1][1])[:6]: print(f"  nach {k:10s} {q/n:.0%} q (n={n})")
