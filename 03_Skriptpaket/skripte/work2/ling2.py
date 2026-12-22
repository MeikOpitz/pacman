import json,random,collections,re,math
random.seed(2)
D=json.load(open("zl.json")); labels,text,sect=D["labels"],D["text"],D["sect"]
def stem(w): return re.sub(r"(aiin|ain|dy|ey|y|ol|al|or|ar|am|l|r|m|s|o)$","",w) or w
print("Test 1b: Label-STAMM im Text (gebeugte Formen zugelassen)")
for S in ["P","Z","B"]:
    pg=[p for p in labels if sect.get(p)==S and labels[p] and text[p]]
    st={p:set(map(stem,text[p])) for p in pg}
    own=sum(stem(w) in st[p] for p in pg for w in labels[p]); tot=sum(len(labels[p]) for p in pg)
    ctrl=[sum(stem(w) in st[random.choice([x for x in pg if x!=p])] for p in pg for w in labels[p]) for _ in range(300)]
    print(f"  Teil {S}: eigene Seite {100*own/tot:4.1f}% | andere Seite {100*sum(ctrl)/len(ctrl)/tot:4.1f}% | p={sum(c>=own for c in ctrl)/len(ctrl):.3f}")
# Morphology: successor variety & paradigms
W=[w for v in text.values() for w in v]; C=collections.Counter(W)
print("\nTest 2: Paradigmen (Stämme mit vielen Endungen)")
ends=["aiin","ain","dy","ey","y","ol","al","or","ar","am","l","r","m","s"]
par=collections.defaultdict(set)
for w in C:
    for e in ends:
        if w.endswith(e) and len(w)>len(e)+1: par[w[:-len(e)]].add(e); break
big=sorted(par.items(),key=lambda x:-len(x[1]))[:8]
for s,e in big: print(f"  {s+'-':8s} {len(e):2d} Endungen: {' '.join(sorted(e))}")
# Does ending depend on NEXT word (agreement) or on stem? conditional entropy
pairs=[]
for v in text.values():
    for a,b in zip(v,v[1:]):
        ea=next((e for e in ends if a.endswith(e)),"_"); pairs.append((a,ea,b))
def H(c): n=sum(c.values()); return -sum(x/n*math.log2(x/n) for x in c.values())
def condH(keyf):
    g=collections.defaultdict(collections.Counter)
    for a,ea,b in pairs: g[keyf(a,b)][ea]+=1
    n=len(pairs); return sum(sum(c.values())/n*H(c) for c in g.values())
base=H(collections.Counter(ea for _,ea,_ in pairs))
print(f"\nTest 3: Wovon hängt die Endung ab? Unsicherheit der Endung: {base:.2f} Bit")
print(f"  wenn Stamm bekannt:          {condH(lambda a,b:a[:2]):.2f} Bit")
print(f"  wenn nächstes Wort bekannt:  {condH(lambda a,b:b[:2]):.2f} Bit")
