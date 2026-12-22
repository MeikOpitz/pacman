import re,collections
exec(open('rule_hands.py').read().split('groups=')[0])
def fin(a):
    if a.endswith("y"): return "Vokal-Ende (-y)"
    if a[-1] in "nrlsm": return "Konsonant-Ende (n r l s m)"
    return None
def ini(b):
    if b.startswith("qo"): return "qo-"
    if b[0] in "oa": return "o-/a- (Vokal)"
    if b.startswith(("ch","sh")): return "ch-/sh-"
    if b[0] in "kt": return "k-/t-"
    if b[0] in "ds": return "d-/s-"
    if b[0]=="y": return "y-"
    return None
for name,lines in [("Dialekt A",[l for k,ls in L.items() if k[0]=="A" for l in ls]),("Dialekt B",[l for k,ls in L.items() if k[0]=="B" for l in ls])]:
    c=collections.Counter();cf=collections.Counter();ci=collections.Counter();n=0
    for l in lines:
        for a,b in zip(l,l[1:]):
            f,i=fin(a),ini(b)
            if f and i: c[(f,i)]+=1;cf[f]+=1;ci[i]+=1;n+=1
    print(name)
    for i in ["qo-","o-/a- (Vokal)","ch-/sh-","k-/t-","d-/s-","y-"]:
        print(f"   {i:15s}"+"  ".join(f"nach {f.split()[0]}: {c[(f,i)]/(cf[f]*ci[i]/n):4.2f}x ({c[(f,i)]})" for f in cf))
