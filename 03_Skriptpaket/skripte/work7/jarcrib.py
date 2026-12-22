exec(open('starcrib.py').read().split("L=labels()")[0])
NAMES2="""aloe aloes rosa rose viola salvia ruta mentha menta anetum anisum feniculum fenicolo coriandrum cumino ciminum piper pepe zinziber zenzero gariofilum crocus zafferano croco myrrha mirra thus incenso mastix mastice camphora canfora galbanum opium opio castoreum ambra muscus musco nardus nardo spica cinamomum cannella cassia reubarbaro reum scamonea euforbio elleboro helleborus coloquintida agaricus sena senna polipodio sticados lavandula ysopus issopo origanum maiorana thymus timo calamintha pulegium nepeta betonica verbena centaurea plantago malva altea absinthium assenzio artemisia ruta sabina sambucus ebulus urtica papaver lactuca portulaca endivia cicoria borago buglossa melissa salvia rosmarinus lilium iris gladiolo acorus calamus galanga zedoaria cubebe macis nux noce oleum olio mel miele acetum aceto vinum vino aqua acqua sal sale cera sapo hanf minze salbei raute fenchel anis kümmel pfeffer ingwer safran myrrhe weihrauch kampfer veilchen rose lilie wermut beifuß eibisch malve wegerich""".split()
def jarlabels():
    out=set();cur=None
    for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
        m=re.match(r'<(f\w+)>\s+<!.*\$I=(\w)',l)
        if m: cur=m.group(2);continue
        m=re.match(r'<(f\w+)\.\d+,.(L\w*)>\s+(.*)',l)
        if m and cur=='P':
            t=re.sub(r'<[^>]*>','',m.group(3)); t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
            for w in re.split(r'[.,]',t):
                if re.fullmatch('[a-z]+',w) and len(U(w))>=3: out.add(w)
    return sorted(out)
L=jarlabels(); T=textwords()
print('Gefäß-/Pflanzenteil-Etiketten:',len(L))
for constrained in (True,False):
    b=max((search(L,NAMES2,constrained,s) for s in range(4)),key=lambda x:x[0])
    nulls=[]
    for k in range(8):
        rr=random.Random(200+k); lens=collections.Counter(len(U(w)) for w in L); pool=collections.defaultdict(list)
        for w in T: pool[len(U(w))].append(w)
        samp=[w for n,c in lens.items() for w in rr.sample(pool[n],c)]
        nulls.append(max(search(samp,NAMES2,constrained,s,15000)[0] for s in range(2)))
    print(f"Vokalklassen-Zwang={constrained}: {b[0]} Treffer {sorted(b[1])} | Zufallswörter: {sorted(nulls)}",flush=True)
