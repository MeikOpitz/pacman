import json,math,re,collections
L=json.load(open("lines.json"))
W=[w for l in L for w in l[3] if re.fullmatch(r"[a-z]+",w)]
C=collections.Counter(W)
print("Top20:",C.most_common(20))
# positional rigidity
pos=collections.defaultdict(lambda:[0,0,0])
for w in W:
    for i,ch in enumerate(w):
        pos[ch][0 if i==0 else (2 if i==len(w)-1 else 1)]+=1
print("Glyph: Anfang/Mitte/Ende %")
for ch,v in sorted(pos.items(),key=lambda x:-sum(x[1]))[:16]:
    n=sum(v);print(f"  {ch}: {100*v[0]/n:5.1f} {100*v[1]/n:5.1f} {100*v[2]/n:5.1f}  (n={n})")
# slot grammar coverage: prefix (q)?(o|y)? core (ch|sh|k|t|p|f|ckh|cth...) ... end (dy|y|aiin|ain|ol|al|ar|or|l|r|m|s)
g=re.compile(r"^(q|qo|o|y|d|s|ch|sh)?(o|a|e|ee|eee)?(k|t|p|f|ckh|cth|cph|cfh|ch|sh|l|r|d|s)?(e|ee|eee|o|a)?(dy|y|aiin|ain|aiiin|iin|in|ol|al|ar|or|l|r|m|s|d|dy|o)?$")
cov=sum(c for w,c in C.items() if g.match(w))/len(W)
print(f"Einfacher Wort-Bauplan (Präfix+Kern+Endung) erklärt {cov*100:.1f}% aller Wortvorkommen")
# line effects
first=collections.Counter(l[3][0][0] for l in L if l[3] and l[3][0])
last=collections.Counter(l[3][-1][-1] for l in L if l[3] and l[3][-1])
allf=collections.Counter(w[0] for w in W); alll=collections.Counter(w[-1] for w in W)
nl=len(L)
print("Zeilenanfang 'p'-Anteil:",round(100*first['p']/sum(first.values()),1),"% vs. sonst",round(100*allf['p']/len(W),1),"%")
print("Zeilenende 'm'-Anteil:",round(100*last['m']/sum(last.values()),1),"% vs. sonst",round(100*alll['m']/len(W),1),"%")
# A vs B
A=collections.Counter(w for l in L if l[1]=="A" for w in l[3]);B=collections.Counter(w for l in L if l[1]=="B" for w in l[3])
for w in ["chedy","shedy","qokeedy","qokedy","chol","chor","daiin","ol","qokain","cthy"]:
    print(f"  {w:8s} A:{1000*A[w]/sum(A.values()):5.1f}‰  B:{1000*B[w]/sum(B.values()):5.1f}‰")
# near-duplicate neighbours (edit distance 1)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def ed1(a,b): return a!=b and abs(len(a)-len(b))<=1 and lev(a,b)==1
nb=sum(1 for x,y in zip(W,W[1:]) if ed1(x,y))
print(f"Nachbarwörter, die sich nur um 1 Zeichen unterscheiden: {100*nb/len(W):.1f}%")

lat=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read().lower())[:37000]
print(f"Latein zum Vergleich: {100*sum(1 for x,y in zip(lat,lat[1:]) if ed1(x,y))/len(lat):.1f}%")
