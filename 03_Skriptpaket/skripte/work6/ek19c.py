exec(open('ek19.py').read().split("for name,beta,bl in")[0])
import json
gens=[wrap(L) for L in json.load(open('/home/claude/work9/maschine_clean_gens.json'))]
print('Maschine T=',*T19(gens),flush=True)
