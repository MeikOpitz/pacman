exec(open("jar.py").read().split("def pre(")[0].replace('print("Gefäße mit','pass#').replace("for g in groups[:12]","for g in []"))
import random,collections
random.seed(9)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
near=lambda a,b: a!=b and lev(a,b)<=1 or (a!=b and (a.startswith(b) or b.startswith(a)) and abs(len(a)-len(b))<=2 and min(len(a),len(b))>=4)
# all labels per page with role
page=collections.defaultdict(list)
for g in groups:
    page[g["page"]].append(("J",g["jar"],id(g)))
    for i in g["items"]: page[g["page"]].append(("I",i,id(g)))
def count(pg):
    jo=jot=0
    for f,ls in pg.items():
        js=[x for x in ls if x[0]=="J"]; it=[x for x in ls if x[0]=="I"]
        for j in js:
            for i in it:
                jot+=1; jo+=near(j[1],i[1])
    return jo,jot
jo,jot=count(page)
ii=iit=0
for f,ls in page.items():
    it=[x[1] for x in ls if x[0]=="I"]
    for a in range(len(it)):
        for b in range(a+1,len(it)): iit+=1; ii+=near(it[a],it[b])
print(f"Fast identische Paare Gefäß↔Pflanze (gleiche Seite): {jo}/{jot} = {100*jo/jot:.2f}%")
print(f"Fast identische Paare Pflanze↔Pflanze (gleiche Seite): {ii}/{iit} = {100*ii/iit:.2f}%")
# permutation: pick random label on page as 'jar' role
obs=jo/jot; null=[]
for _ in range(3000):
    pg={}
    for f,ls in page.items():
        words=[x[1] for x in ls]; random.shuffle(words)
        nj=sum(x[0]=="J" for x in ls)
        pg[f]=[("J",w,0) for w in words[:nj]]+[("I",w,0) for w in words[nj:]]
    a,b=count(pg); null.append(a/b)
print(f"Zufall (beliebiges Label der Seite als 'Gefäß'): {100*sum(null)/len(null):.2f}% | p={sum(n>=obs for n in null)/len(null):.3f}")
print("Gefundene Paare:",[(j[1],i[1]) for f,ls in page.items() for j in ls if j[0]=="J" for i in ls if i[0]=="I" and near(j[1],i[1])])
