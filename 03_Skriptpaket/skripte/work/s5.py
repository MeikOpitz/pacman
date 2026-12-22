exec(open("s4.py").read().split('print("== Test A')[0])
import random
def MI(ws,gap):
    c=collections.Counter(ws);n=len(ws);p=collections.Counter(zip(ws,ws[gap:]));m=sum(p.values())
    return sum(v/m*math.log2((v/m)/((c[a]/n)*(c[b]/n))) for (a,b),v in p.items())
tim=re.findall(r"[a-z]+",open("/home/claude/vdata/Voynich-public/R code/Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:37000]
print("Satzbau-Abklingen: Info bei Abstand 1/2/3/5 minus Abstand 20")
for nm,ws in [("Voynich",VW),("Latein",lat),("Sinnlos-Gen",tim)]:
    base=MI(ws,20); print(f"  {nm:12s}",[round(MI(ws,g)-base,3) for g in (1,2,3,5)])
# paragraph-initial words in all sections (by line_number==1 of each folio-placement)
fw=collections.defaultdict(list)
for f,lg,s,ws in L: fw[s].append(ws[0] if ws else "")
allc=collections.Counter(VW)
# first word of every line vs first word of folio
fol={} 
for f,lg,s,ws in L:
    if f not in fol and ws: fol[f]=(s,ws[0])
for s in "HBSP":
    x=[w for (ss,w) in fol.values() if ss==s]
    if x: print(f"  Erstes Wort jeder Seite, Teil {s}: Einmal-Wörter {100*sum(allc[w]==1 for w in x)/len(x):.0f}%  (n={len(x)})")
