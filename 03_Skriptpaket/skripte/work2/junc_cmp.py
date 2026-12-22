import re,json,collections,math,random,sys
random.seed(4)
exec(open('rule_hands.py').read().split('groups=')[0])
B="/home/claude/vdata/Voynich-public/R code/"
def textlines(path,lw=9):
    ws=re.findall(r"[a-z]+",open(path,errors="ignore").read().lower())[:30000]
    return [ws[i:i+lw] for i in range(0,len(ws),lw)]
def mi(pairs):
    n=len(pairs);a=collections.Counter(x for x,_ in pairs);b=collections.Counter(y for _,y in pairs);c=collections.Counter(pairs)
    return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def ini(w): return "q" if w.startswith("q") else w[0]
def junction(lines):
    P=[(a[-1],ini(b)) for l in lines for a,b in zip(l,l[1:])]
    sh=[]
    for _ in range(10):
        LL=[l[:] for l in lines]; [random.shuffle(l) for l in LL]
        sh.append(mi([(a[-1],ini(b)) for l in LL for a,b in zip(l,l[1:])]))
    return mi(P)-sum(sh)/len(sh), len(P)
sets={"Voynich A":[l for k,ls in L.items() if k[0]=="A" for l in ls],
      "Voynich B":[l for k,ls in L.items() if k[0]=="B" for l in ls]}
import glob
for f in sorted(glob.glob(B+"Historical_texts/original/*"))[:40]:
    nm=f.split("/")[-1]
    if any(x in nm.lower() for x in ["lat","ital","germ","deut","fren","engl","span","cat","occ","heb","arab","greek","czech"]): sets[nm[:28]]=textlines(f)
sets["Timm-Generator"]=textlines(B+"Gibberish_texts/TimmSchinner")
nb=json.load(open("homo_4_0.3.json")); sets["Naibbe (Latein verschl.)"]=[nb[i:i+9] for i in range(0,min(len(nb),30000),9)]
res=[(n,*junction(ls)) for n,ls in sets.items() if sum(len(l) for l in ls)>3000]
for n,v,k in sorted(res,key=lambda x:-x[1]): print(f"{n:30s} {v:.3f} Bit  (Paare {k})")
