exec(open("wp_lib.py").read())
res={}
for p in sorted(glob.glob('/home/claude/dl5/bible-corpus/bibles/*.xml'))+['/home/claude/dl8/Gaelic-PART.xml','/home/claude/dl8/Manx-PART.xml']:
    n=os.path.basename(p)[:-4].replace('-NT','').replace('-PART','')
    L=bible(p,21072)
    if sum(map(len,L))<20000: continue
    try:
        k,e,w=run(L)
        if k>=5: res[n]=(k,e,w)
    except Exception: pass
json.dump(res,open('wpB.json','w'))
ws=sorted(v[2] for v in res.values()); print(len(ws),'Sprachen; +Wort min',round(ws[0],1),'Median',round(ws[len(ws)//2],1))
for k,v in sorted(res.items(),key=lambda x:x[1][2])[:6]: print(k,[round(x,1) for x in v])
