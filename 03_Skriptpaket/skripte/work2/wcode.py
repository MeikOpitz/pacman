import re,random,json,collections,math
_ns=open("nomen.py").read(); exec(_ns[:_ns.index("def syll")]); exec(_ns[_ns.index("def emit"):_ns.index("V2=build")])
# Voynich glyph-bigram model to rank codeword "typicality"
Vt=json.load(open("/home/claude/work/lines.json")); VW=[w for f,lg,s,ws in Vt for w in ws if re.fullmatch("[a-z]+",w)]
bg=collections.Counter(); ug=collections.Counter()
for w in VW:
    s="^"+w+"$"; ug.update(s[:-1]); bg.update(s[i:i+2] for i in range(len(s)-1))
def lp(w):
    s="^"+w+"$"; return sum(math.log((bg[s[i:i+2]]+0.1)/(ug[s[i]]+3)) for i in range(len(s)-1))
base=list({p+s for p in pre for s in suf}|{g for c,g in G.items() if c.startswith("unigram_")})
ext=set(base)
for _ in range(2): ext|={mutate(x) for x in ext}
cand=sorted(ext,key=lambda w:-lp(w))   # most Voynich-typical first (short/common)
print("Codewort-Vorrat",len(cand),"Beispiele typischste:",cand[:12])
cw=collections.Counter(LW)
def make(h,mode):
    cb={}; it=iter(cand if mode=="typisch" else random.sample(cand,len(cand)))
    for wd,n in cw.most_common():
        cb[wd]=[next(it) for _ in range(h)]
    return emit([cb[w] for w in LW][:37000])
for h in (2,):
    for mode in ("typisch","zufällig"):
        out=make(h,mode); json.dump(out,open(f"wc_{h}_{mode}.json","w")); print(h,mode,len(set(out)))
# variant: frequency-proportional homophones (frequent words get more forms)
cb={}; it=iter(cand); mx=cw.most_common(1)[0][1]
for wd,n in cw.most_common():
    k=1+int(4*(n/mx)**0.5); cb[wd]=[next(it) for _ in range(k)]
out=emit([cb[w] for w in LW][:37000]); json.dump(out,open("wc_prop_typisch.json","w")); print("prop",len(set(out)))
