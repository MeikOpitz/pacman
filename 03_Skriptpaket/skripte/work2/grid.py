import re,json,collections,math
import numpy as np
exec(open("/home/claude/ca/split.py").read())
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)]
vp=[split(w,"vokal") for w in V]; vp=[(p,s) for p,s in vp if s]
a=collections.Counter(p for p,_ in vp); b=collections.Counter(s for _,s in vp)
S=[x for x,_ in a.most_common(25)]; E=[x for x,_ in b.most_common(30)]
M=np.array([[sum(1 for _ in ()) for _ in E] for _ in S],float)
j=collections.Counter(vp)
M=np.array([[j[(s,e)] for e in E] for s in S],float)
n=M.sum(); exp=np.outer(M.sum(1),M.sum(0))/n
zeros=[(S[i],E[k],int(exp[i,k])) for i in range(len(S)) for k in range(len(E)) if M[i,k]==0 and exp[i,k]>=10]
print(f"Abgedeckter Textanteil: {100*n/len(V):.0f}% | Strukturelle Nullen (erwartet >=10, beobachtet 0): {len(zeros)} von {len(S)*len(E)} Feldern")
print("Beispiele:",sorted(zeros,key=lambda x:-x[2])[:15])
# Zeilen-Profile clustern (Korrelation der Endungsverteilungen)
P=M/M.sum(1,keepdims=True); C=np.corrcoef(P)
import itertools
# einfache hierarchische Gruppierung: greedy nach Korrelation > 0.8
groups=[]
for i in np.argsort(-M.sum(1)):
    for g in groups:
        if np.mean([C[i,k] for k in g])>0.75: g.append(i); break
    else: groups.append([i])
print("\nStamm-Gruppen (gleiches Endungsprofil):")
for g in groups:
    prof=M[g].sum(0); top=[E[k] for k in np.argsort(-prof)[:6]]
    print("  ",[S[i] for i in g],"-> bevorzugt",top)
# Spalten-Gruppen
Q=(M/M.sum(0,keepdims=True)).T; C2=np.corrcoef(Q); cg=[]
for k in np.argsort(-M.sum(0)):
    for g in cg:
        if np.mean([C2[k,m] for m in g])>0.75: g.append(k); break
    else: cg.append([k])
print("\nEndungs-Gruppen:")
for g in cg: print("  ",[E[k] for k in g])
json.dump({"S":S,"E":E,"M":M.tolist()},open("grid.json","w"))
