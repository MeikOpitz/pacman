import sys,random,json
v=sys.argv[1];sys.argv=[sys.argv[0],v,'1','1']
exec(open('/home/claude/work6/fitB.py').read().split('fit.EvolutionarySearch.WORKERS')[0])
L_of=lambda b:[[J(w) for w in l] for l in scribe.Transcription.lines_of(b)]
params=json.load(open(f'/home/claude/work6/best_{v}_11.json'))['params']
json.dump([L_of(scribe.Scribe(exemplar,params,random.Random(1000+s)).write(test)) for s in range(6)],open(f'/home/claude/work9/mk_{v}.json','w'))
