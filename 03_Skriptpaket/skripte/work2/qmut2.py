import re,collections
exec(open('rule_hands.py').read().split('groups=')[0])
def run(lines,name):
    vocab=collections.Counter(w for l in lines for w in l)
    pairs={w[1:] for w in vocab if w.startswith("qo") and vocab[w]>=5 and vocab[w[1:]]>=5}
    c=collections.defaultdict(lambda:[0,0])
    for l in lines:
        for i,b in enumerate(l):
            base=b[1:] if b.startswith("qo") and b[1:] in pairs else (b if b in pairs else None)
            if base is None: continue
            if i==0: k="(Zeilenanfang)"
            else:
                a=l[i-1]; k="-"+a[-1] if a[-1]!="y" else ("-dy" if a.endswith("dy") else ("-ey" if a.endswith("ey") else ("-hy" if a.endswith("hy") else "-y sonst")))
            c[k][0]+=b.startswith("q"); c[k][1]+=1
    print(name)
    for k,(q,n) in sorted(c.items(),key=lambda x:-x[1][0]/max(1,x[1][1])):
        if n>=25: print(f"   {k:15s} {q/n:5.0%} q   (n={n})")
run([l for k,ls in L.items() if k[0]=="B" for l in ls],"Dialekt B")
run([l for k,ls in L.items() if k[0]=="A" for l in ls],"Dialekt A")
