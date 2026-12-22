import json,re,random,sys
exec(open("gen.py").read().split("def generate")[0])
def generate(pv,pmut,win,carry,seed):
    random.seed(seed); out=[]; lastpage=None; mem=[random.choice(pool) for _ in range(8)]
    for f,lg,s,ws in real:
        if f!=lastpage:
            if not carry: mem=[random.choice(pool) for _ in range(8)]
            above=[]; lastpage=f
        line=[]
        for i in range(len(ws)):
            prev=line[-1] if line else ""
            if above and random.random()<pv:
                j=min(len(above)-1,round(i/len(ws)*len(above))); src=above[j]
            elif random.random()<PIN: src=random.choice(pool)
            else: src=random.choice(mem[-win:])
            w=mutate(src,prev) if random.random()<pmut else src
            if w==prev and random.random()<0.85: w=mutate(w,prev)
            line.append(w); mem.append(w)
        out.append([f,lg,s,line]); above=line
    return out
pv,pmut,win,carry=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]=="1"; PIN=float(sys.argv[5])
json.dump(generate(pv,pmut,win,carry,7),open("gen.json","w"))
