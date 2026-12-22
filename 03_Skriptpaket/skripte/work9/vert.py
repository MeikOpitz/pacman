exec(open('rep3.py').read().split("sets={")[0])
def vert2(L,seed=1,k=40):
    # baseline: line 20-40 positions away (same text region), excludes topic locality partly
    r=random.Random(seed);hit=base=0
    for i in range(1,len(L)-k):
        prev=set(L[i-1]);far=set(L[i+r.randrange(10,k)])
        for w in L[i]: hit+=w in prev;base+=w in far
    return round(hit/max(base,1),2)
chopL=lambda L,k=10:(lambda ws:[ws[i:i+k] for i in range(0,len(ws),k)])([w for l in L for w in l])
print('Voynich B',vert2(zl('B')),'| A',vert2(zl('A')))
for n in ['Latin','Italian','German','English','French','Hungarian','Turkish','Indonesian','Vietnamese']:
    L=bible(f'/home/claude/dl5/bible-corpus/bibles/{n}.xml',25000); print(n,'Verse',vert2(L),'10er-Zeilen',vert2(chopL(L)))
for n in ['Gaelic-PART','Manx-PART']:
    L=bible(f'/home/claude/dl8/{n}.xml',25000); print(n,vert2(L),vert2(chopL(L)))
print('Original Test',vert2(json.load(open('realtest.json'))),'Markelov mut',[vert2(L) for L in json.load(open('mk_mut.json'))[:3]],'Naibbe-S',[vert2(gen(2,2,0,s)) for s in range(2)])
