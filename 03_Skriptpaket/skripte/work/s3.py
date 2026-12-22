import json,re,math,collections
L=json.load(open("lines.json"))
W=[w for l in L for w in l[3] if re.fullmatch(r"[a-z]+",w)]
def H2(seqs):
    c=collections.Counter();b=collections.Counter()
    for s in seqs:
        s=list(s)+[" "]
        c.update(s); b.update(zip(s,s[1:]))
    n=sum(c.values());nb=sum(b.values())
    h1=-sum(v/n*math.log2(v/n) for v in c.values()); h12=-sum(v/nb*math.log2(v/nb) for v in b.values())
    return h1,h12-h1,len(c)
units=["aiiin","aiin","ain","iin","ckh","cth","cph","cfh","eee","ee","ch","sh","qo","dy","ol","or","ar","al"]
rx=re.compile("|".join(units)+"|.")
seg=[rx.findall(w) for w in W]
print("Original EVA:   H1=%.2f H2=%.2f Einheiten=%d"%H2(W))
print("Verbose-Annahme: H1=%.2f H2=%.2f Einheiten=%d"%H2(seg))
# frequency substitution onto Latin letters
lat=open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower()
lc=[ch for ch,_ in collections.Counter(re.sub(r"[^a-z]","",lat)).most_common()]
vc=[u for u,_ in collections.Counter(u for s in seg for u in s).most_common()]
m=dict(zip(vc,lc+["?"]*50))
f34=[l for l in L if l[0]=="f34r"][:3]
for l in f34:
    print("EVA  :", " ".join(l[3]))
    print("->Lat:", " ".join("".join(m[u] for u in rx.findall(w)) for w in l[3] if re.fullmatch(r"[a-z]+",w)))
latw=set(re.findall(r"[a-z]+",lat))
dec=["".join(m[u] for u in s) for s in seg]
print("Anteil 'echter' lateinischer Wörter nach Häufigkeits-Substitution: %.1f%%"%(100*sum(d in latw for d in dec)/len(dec)))
