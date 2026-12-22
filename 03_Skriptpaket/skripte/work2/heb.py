import json,re,collections,math
H="/home/claude/vdata/Voynich-public/R code/Historical_texts/cleaned/"
def rd(n): return open(H+n,encoding="utf-8",errors="ignore").read()
def toks(t): return [w for w in re.findall(r"[^\W\d_]+",t.lower().replace("־"," "))][:37000]
L=json.load(open('/home/claude/work/lines.json'))
T={"VOYNICH":[w for f,lg,s,ws in L for w in ws if re.fullmatch('[a-z]+',w)][:37000],
   "Hebräisch (Genesis)":toks(rd("Hebrew_Bereshit")),"Hebräisch (Maimonides)":toks(rd("Hebrew_Mishneh")),
   "Latein (Secreta)":toks(rd("Secreta_Secretorum_LAT")),"Spanisch (Picatrix)":toks(rd("Picatrix")),
   "Italienisch (Rettorica)":toks(rd("Rettorica"))}
for n in ["German","English","Czech"]:
    x=open(f"/home/claude/dl5/bible-corpus/bibles/{n}.xml",errors="ignore").read()
    T[n+" (Bibel)"]=toks(" ".join(re.findall(r"<seg[^>]*>(.*?)</seg>",x,re.S)))
def H2(ws):
    c=collections.Counter();b=collections.Counter()
    for w in ws: s=" "+w; c.update(s); b.update(zip(s,s[1:]))
    N=sum(c.values());NB=sum(b.values())
    return -sum(v/NB*math.log2(v/NB) for v in b.values())+sum(v/N*math.log2(v/N) for v in c.values())
def prod(ws,side):
    C=collections.Counter(ws); ok=0;n=0
    for w,k in C.items():
        if len(w)<3: continue
        n+=k; r=w[1:] if side=="pre" else w[:-1]
        ok+=k*(C[r]>=5)
    return ok/n
def topfirst(ws):
    C=collections.Counter(ws); f=collections.Counter()
    for w,k in C.items():
        if len(w)>=3 and C[w[1:]]>=5: f[w[0]]+=k
    tot=sum(f.values()); return " ".join(f"{a}:{100*v/tot:.0f}%" for a,v in f.most_common(4))
print(f"{'Text':26s} {'Wörter':>6s} {'Zeichen':>7s} {'Wortlänge':>9s} {'H2':>5s} {'Präfix-abtrennbar':>17s} {'Suffix-abtrennbar':>17s}  häufigste abtrennbare Anfangszeichen")
for n,ws in T.items():
    print(f"{n:26s} {len(ws):6d} {len(set(''.join(ws))):7d} {sum(map(len,ws))/len(ws):9.2f} {H2(ws):5.2f} {100*prod(ws,'pre'):16.1f}% {100*prod(ws,'suf'):16.1f}%  {topfirst(ws)}")
