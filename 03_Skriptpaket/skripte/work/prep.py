import csv,sys,collections,json
f="/home/claude/vdata/Voynich-public/R code/Voynich_texts/interlinear_full_words.txt"
rows=list(csv.DictReader(open(f),delimiter="\t"))
H=[r for r in rows if r["transcriber"]=="H"]
print(len(rows),len(H))
lines=collections.OrderedDict()
for r in H:
    k=(r["folio"],r["placement"],r["line_number"])
    lines.setdefault(k,{"lang":r["language"],"sec":r["section"],"w":[]})["w"].append(r["word"])
json.dump([[k[0],v["lang"],v["sec"],v["w"]] for k,v in lines.items()],open("lines.json","w"))
print(len(lines)); print(collections.Counter(v["lang"] for v in lines.values()), collections.Counter(v["sec"] for v in lines.values()))
