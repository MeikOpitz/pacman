exec(open('rep2.py').read().split("C={'Voynich B'")[0])
exec(open('vert.py').read().split("print('Voynich B'")[0].split("exec(open('rep3.py')")[0].replace("exec(","pass#("))
import unicodedata
D='/home/claude/dl10/lat_text_latin_library/'
def latin(files,N=30000):
    ws=[]
    for f in files:
        t=open(D+f,errors='ignore').read()
        t=unicodedata.normalize('NFD',t.lower()); t="".join(c for c in t if not unicodedata.combining(c)).replace('j','i').replace('v','u')
        for line in t.split('\n'):
            if 'latin library' in line or 'classics page' in line: continue
            ws+=re.findall(r'[a-z]+',line)
    ws=ws[:N]; return [ws[i:i+10] for i in range(0,len(ws),10)]
def vert2(L,seed=1,k=40):
    r=random.Random(seed);hit=base=0
    for i in range(1,len(L)-k):
        prev=set(L[i-1]);far=set(L[i+r.randrange(10,k)])
        for w in L[i]: hit+=w in prev;base+=w in far
    return hit/max(base,1)
import glob
C={'Voynich B':zl('B'),'Voynich A':zl('A'),
 'Apicius (Rezepte)':latin(sorted(glob.glob(D+'apicius/*')) and [f.replace(D,'') for f in sorted(glob.glob(D+'apicius/*'))]),
 'Plinius NH Buch 1 (Index)':latin(['pliny.nh1.txt']),
 'Notitia dign. (Ämterliste)':latin(['notitia1.txt','notitia2.txt']),
 'Hydatius Fasti (Namenliste)':latin(['hydatiusfasti.txt']),
 'Isidor 17 (Pflanzen)':latin(['isidore/17.txt']),
 'Isidor 10 (Glossar)':latin(['isidore/10.txt']),
 'Cato Agri (Anleitungen)':latin(['cato/cato.agri.txt']),
 'Columella 12 (Rezepte)':latin(['columella/columella.rr12.txt']),
 'Caesar Gall. (Prosa)':latin(['caesar/gall1.txt','caesar/gall2.txt','caesar/gall3.txt','caesar/gall4.txt']),
}
print(f"{'':28s}Wörter  gleich×  Abst2×  Zeile-darüber×  Endung  +Wort")
for n,L in C.items():
    d=stats(L); v=vert2(L)
    try: k,e,w=run(L); bat=f"{e:6.1f} {w:6.1f} ({k})"
    except Exception: bat='  zu klein'
    print(f"{n:28s}{sum(map(len,L)):6d}   {d['gleich_x']:5.2f}   {d['abst2_x']:5.2f}   {v:5.2f}         {bat}",flush=True)
