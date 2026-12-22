import sys,collections
exec(open('restkarte.py').read().split('R=lifts(real)')[0])
vocab=collections.Counter(w for l in real for w in l)
# Gesamtmanuskript-Vokabular zum Nachschlagen
import json,re
allv=collections.Counter(w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w))
for S in (["k","t"],["qo"]):
    a=[0,0];b=[0,0]
    for l in real:
        for x,y in zip(l,l[1:]):
            if not any(y.startswith(s) for s in S): continue
            hit=allv[("y" if S!=["qo"] else "")+y]>0 if S!=["qo"] else allv["y"+y]>0
            if end(x) in ("-y","-ey","-dy"): a[0]+=hit;a[1]+=1
            else: b[0]+=hit;b[1]+=1
    print(S,"nächstes Wort mit y davor existiert: nach -y-Endung",f"{a[0]}/{a[1]}={a[0]/a[1]:.2f}","| nach anderen",f"{b[0]}/{b[1]}={b[0]/max(1,b[1]):.2f}")
yk=sum(v for w,v in allv.items() if w.startswith(("yk","yt")));kt=sum(v for w,v in allv.items() if w.startswith(("k","t")))
print("Wörter mit yk-/yt-:",yk," mit k-/t-:",kt)
