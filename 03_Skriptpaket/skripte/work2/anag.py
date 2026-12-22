import re,json,random,collections
random.seed(3)
B="/home/claude/vdata/Voynich-public/R code/"
ita=re.findall(r"[a-z]+",open(B+"Historical_texts/original/Old Italian Rettorica.txt",errors="ignore").read().lower())
keys=set("".join(sorted(w)) for w in ita if len(w)>=2)
print("italienische Wortformen:",len(set(ita)))
V=[w for f,lg,s,ws in json.load(open('/home/claude/work/lines.json')) for w in ws if re.fullmatch('[a-z]+',w)]
P=[w for w in V][20000:20400]
G=re.findall(r"[a-z]+",open(B+"Gibberish_texts/TimmSchinner",errors="ignore").read().lower())[:400]
N=json.load(open("homo_4_0.3.json"))[:400]
LET="abcdefghilmnopqrstuvz"
def run(ws,name):
    gl=sorted(set("".join(ws)))
    m={g:random.choice(LET) for g in gl}
    def sc(m): return sum("".join(sorted(m[c] for c in w)) in keys for w in ws)/len(ws)
    s=sc(m)
    for it in range(4000):
        g=random.choice(gl); old=m[g]; m[g]=random.choice(LET); n=sc(m)
        if n>=s: s=n
        else: m[g]=old
    ex=[(w,"".join(m[c] for c in w)) for w in ws[:8]]
    print(f"{name:28s} Anagramm-Treffer {s:.1%}  Beispiele: {ex[:5]}")
run(P,"Voynich (400 Wörter)")
run(G,"Generator-Unsinn")
run(N,"Naibbe (verschl. Latein)")
R=["".join(random.choice("aeiouclnrst") for _ in range(len(w))) for w in P]
run(R,"Zufallsbuchstaben")
