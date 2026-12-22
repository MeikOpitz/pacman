import re,collections,math
exec(open('rule_hands.py').read().split('groups=')[0])
def run(lines,name):
    vocab=collections.Counter(w for l in lines for w in l)
    # Paare X / qX, beide mindestens 5x
    pairs={w[1:] for w in vocab if w.startswith("qo") and vocab[w]>=5 and vocab[w[1:]]>=5}
    tot=collections.Counter(); qn=collections.Counter(); classn=collections.Counter()
    for l in lines:
        for a,b in zip(l,l[1:]):
            c=cls(a); classn[c]+=1
            base=b[1:] if b.startswith("qo") and b[1:] in pairs else (b if b in pairs else None)
            if base is None: continue
            tot[c]+=1; qn[c]+=b.startswith("q")
    N=sum(classn.values()); T=sum(tot.values())
    print(f"{name}: {len(pairs)} Wortpaare X/qX, {T} Vorkommen")
    for c in ["y","dy","n","x"]:
        share=tot[c]/T; base=classn[c]/N
        print(f"   nach {c:3s}: Lexem X+qX {tot[c]:5d} = {share/base:4.2f}x erwartet | davon mit q: {qn[c]/tot[c]:.0%}")
A=[l for k,ls in L.items() if k[0]=="A" for l in ls]; B=[l for k,ls in L.items() if k[0]=="B" for l in ls]
run(A,"Dialekt A"); run(B,"Dialekt B")
