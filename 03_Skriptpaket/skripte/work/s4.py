import json,re,math,collections,random
random.seed(1)
B="/home/claude/vdata/Voynich-public/R code/Historical_texts/original/"
L=json.load(open("lines.json"))
VW=[w for l in L for w in l[3] if re.fullmatch(r"[a-z]+",w)]
def H(seqs):
    c=collections.Counter();b=collections.Counter()
    for s in seqs:
        s=list(s)+[" "];c.update(s);b.update(zip(s,s[1:]))
    n=sum(c.values());nb=sum(b.values())
    h1=-sum(v/n*math.log2(v/n) for v in c.values());h12=-sum(v/nb*math.log2(v/nb) for v in b.values())
    return h1,h12-h1
def words(p): return re.findall(r"[a-z]+",open(B+p,errors="ignore").read().lower().replace("j","i").replace("v","u"))[:37000]
lat=words("Secreta_Secretorum_LAT"); ita=words("Old Italian Rettorica.txt")
def row(n,ws): h1,h2=H(ws); print(f"{n:42s} H1={h1:.2f} H2={h2:.2f} Wortl={sum(map(len,ws))/len(ws):.2f}")
print("== Test A: Kodierungs-Hypothesen (Ziel Voynich: H2≈2.15, Wortl≈5.1)")
row("Voynich",VW)
for nm,ws in [("Latein",lat),("Italienisch",ita)]:
    row(nm+" normal",ws)
    row(nm+" ohne Vokale (Abjad)",[re.sub("[aeiou]","",w) or w for w in ws])
    row(nm+" nur Vokale",[re.sub("[^aeiou]","",w) or "x" for w in ws])
    # syllable -> verbose code: each syllable becomes fixed 2-3 glyph code from small alphabet
    syl=collections.Counter(s for w in ws for s in re.findall(r"[^aeiou]*[aeiou]+(?:[^aeiou](?![aeiou]))?",w))
    al="oeachydklrt"; codes={}
    for i,(s,_) in enumerate(syl.most_common()):
        codes[s]=al[i%len(al)]+al[(i//len(al))%len(al)]
    enc=["".join(codes.get(s,"q") for s in re.findall(r"[^aeiou]*[aeiou]+(?:[^aeiou](?![aeiou]))?",w)) or "q" for w in ws]
    row(nm+" Silbencode (2 Zeichen/Silbe)",enc)
# word-level mutual information: language has syntax -> MI between neighbours
def MI(ws,gap=1):
    c=collections.Counter(ws);n=len(ws)
    p=collections.Counter(zip(ws,ws[gap:]));np_=sum(p.values())
    return sum(v/np_*math.log2((v/np_)/((c[a]/n)*(c[b]/n))) for (a,b),v in p.items())
def MIrel(ws):
    sh=ws[:];random.shuffle(sh); return MI(ws)-MI(sh)
print("\n== Test B: Gibt es Satzbau? (Info zwischen Nachbarwörtern minus Zufallsbaseline, Bits)")
tim=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:37000]
for nm,ws in [("Voynich",VW),("Latein",lat),("Italienisch",ita),("Sinnlos-Generator",tim)]:
    print(f"  {nm:18s} {MIrel(ws):.3f}")
print("\n== Test C: Themen-Wortschatz? (Anteil Wörter, die nur in einem Buchteil vorkommen, unter Wörtern mit ≥10 Vorkommen)")
sec=collections.defaultdict(collections.Counter)
for f,lg,s,ws in L:
    for w in ws:
        if re.fullmatch(r"[a-z]+",w): sec[w][s]+=1
fr=[w for w in sec if sum(sec[w].values())>=10]
for s in "HBSA":
    tot=sum(sec[w][s] for w in fr)
    top=sorted(fr,key=lambda w:-(sec[w][s]/sum(sec[w].values()))*math.log(sec[w][s]+1))[:6]
    print(f"  Teil {s}: typische Wörter",top)
print("\n== Test D: Erste Wörter von Pflanzenseiten (Kandidaten für Pflanzennamen)")
firsts=collections.OrderedDict()
for f,lg,s,ws in L:
    if s=="H" and f not in firsts and ws: firsts[f]=ws[0]
fw=list(firsts.values()); allc=collections.Counter(VW)
print("  Beispiele:",fw[:12]); print(f"  davon Einmal-Wörter im ganzen Buch: {100*sum(allc[w]==1 for w in fw)/len(fw):.0f}%  (Buchdurchschnitt aller Vorkommen: {100*sum(1 for w in VW if allc[w]==1)/len(VW):.0f}%)")
print("  beginnen mit Galgen-Zeichen (k,t,p,f): %.0f%%"%(100*sum(w[0] in 'ktpf' for w in fw)/len(fw)))
