import sys,random,json
variant=sys.argv[1]
sys.argv=[sys.argv[0],variant,'1','1']
src=open('/home/claude/work6/fitB.py').read().split('fit.EvolutionarySearch.WORKERS')[0]
exec(src)
sys.path.insert(0,'/home/claude/work9');import os;os.chdir('/home/claude/work9');exec(open('metrics.py').read())
L_of=lambda b:[[J(w) for w in l] for l in scribe.Transcription.lines_of(b)]
RL=L_of(test); json.dump(RL,open('/home/claude/work9/realtest.json','w')); json.dump(L_of(train),open('/home/claude/work9/realtrain.json','w'))
if variant=='plain': show('Original',[suite(RL)])
params=json.load(open(f'/home/claude/work6/best_{variant}_11.json'))['params']
gens=[L_of(scribe.Scribe(exemplar,params,random.Random(1000+s)).write(test)) for s in range(4)]
show('Markelov-'+variant,[suite(g) for g in gens])
