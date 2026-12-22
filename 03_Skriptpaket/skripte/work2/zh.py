import json,re,collections,math,random
from pypinyin import lazy_pinyin, Style
zh=open("zh.txt").read()[:40000]
py=[s for s in lazy_pinyin(zh) if re.fullmatch("[a-z]+",s)]
pyt=[s for s in lazy_pinyin(zh,style=Style.TONE3) if re.fullmatch("[a-z]+[1-5]?",s)]
tonemap={"1":"y","2":"dy","3":"ol","4":"aiin","5":""}
pyt2=[re.sub(r"[1-5]$",lambda m:tonemap[m.group()],s) for s in pyt]  # tone as suffix glyphs
exec(open("met.py").read().split("R=metrics")[0])
exec(open("pred.py").read().split("R=json.load")[0])
def mk(ws): return [[f"p{i//300}","AB"[(i//300)%2],"HB"[(i//300)%2],ws[i:i+8]] for i in range(0,len(ws),8)]
V=json.load(open("/home/claude/work/lines.json")); V=[[f,lg,s,[w for w in ws if re.fullmatch("[a-z]+",w)]] for f,lg,s,ws in V]
rows=[("Voynich",V),("Chinesisch Pinyin",mk(py[:37000])),("Chinesisch + Ton als Endung",mk(pyt2[:37000]))]
keys=["Zeichen-Vorhersagbarkeit H2","Wortlänge","Typen/Token","Direkte Wiederholung %","Nachbar 1 Zeichen anders %","Leerzeichen-Verhältnis"]
res={}
for n,D in rows:
    m=metrics(D); r,s=excess(D,lambda a,b:True,reps=3); m["Wortfolge-Info"]=r-s; res[n]=m
print(f"{'':30s}"+"".join(f"{n[:24]:>26s}" for n,_ in rows))
for k in keys+["Wortfolge-Info"]: print(f"{k:30s}"+"".join(f"{res[n][k]:26.3f}" for n,_ in rows))
