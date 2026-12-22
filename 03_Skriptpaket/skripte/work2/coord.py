import re,random,json,sys,collections
sys.argv=["x"]; exec(open("nctx.py").read().split('if __name__')[0])
random.seed(21)
pre_pool=sorted(set(g for c,g in G.items() if c.startswith("prefix_")),key=lambda x:random.random())
suf_pool=sorted(set(g for c,g in G.items() if c.startswith("suffix_")),key=lambda x:random.random())
src=open("/home/claude/vdata/Voynich-public/R code/Historical_texts/original/Secreta_Secretorum_LAT",errors="ignore").read()
txt=clean(src)
V="aeiouy"
def units_letters(t): return list(t)
def units_syll(t):
    # CV(C) syllables: onset consonant cluster (max 2) + vowel nucleus (+ final consonant if before consonant or end)
    out=[];i=0
    while i<len(t):
        j=i
        while j<len(t) and t[j] not in V and j-i<2: j+=1
        on=t[i:j]; k=j
        while k<len(t) and t[k] in V and k-j<2: k+=1
        nu=t[j:k]
        if k<len(t) and t[k] not in V and (k+1>=len(t) or t[k+1] not in V): co=t[k]; k+=1
        else: co=""
        if not nu: out.append((on,"",co) if on else (t[i],"","")); i=max(k,i+1); continue
        out.append((on,nu,co)); i=k
    return out
def encode(units,rowkey,colkey,H,lam=1.5,K=5):
    rows={};cols={};pi=0;si=0
    for r in sorted(set(rowkey(u) for u in units)):
        rows[r]=[pre_pool[(pi+h)%len(pre_pool)] for h in range(H)]; pi+=H
    for c in sorted(set(colkey(u) for u in units)):
        cols[c]=[suf_pool[(si+h)%len(suf_pool)] for h in range(H)]; si+=H
    out=[]
    for u in units:
        cands=[random.choice(rows[rowkey(u)])+random.choice(cols[colkey(u)]) for _ in range(K)]
        prev=out[-1] if out else ""
        out.append(random.choices(cands,weights=[lift(prev,c)**lam for c in cands])[0])
    return out,len(rows),len(cols)
LET=units_letters(txt)
CONS=set("bcdfghlmnpqrstvxz")
rowL=lambda u: "V" if u in V else u
colL=lambda u: u if u in V else "C"
SY=units_syll(txt)
rowS=lambda u: u[0] or "-"
colS=lambda u: u[1]+u[2]
for name,units,rk,ck,H in [("Buchstaben-Tabelle",LET,lambda u:u,lambda u:"x",1),("Silben-Tabelle Konsonant×Vokal, 2 Formen",SY,rowS,colS,2),("Silben-Tabelle, 3 Formen",SY,rowS,colS,3),("Silben-Tabelle, 4 Formen",SY,rowS,colS,4)]:
    if name.startswith("Buchstaben"):
        # letter: row = letter group (5x5 polybius)
        L="abcdefghilmnopqrstuvxyz"; pos={c:(i//5,i%5) for i,c in enumerate(L)}
        out,nr,nc=encode(units,lambda u:pos.get(u,(4,4))[0],lambda u:pos.get(u,(4,4))[1],3)
    else:
        out,nr,nc=encode(units,rk,ck,H)
    json.dump(out[:37000],open("coord_"+str(abs(hash(name))%10000)+".json","w"))
    print(name,"| Zeilen",nr,"Spalten",nc,"| Wörter",len(out),"| Datei","coord_"+str(abs(hash(name))%10000)+".json")
