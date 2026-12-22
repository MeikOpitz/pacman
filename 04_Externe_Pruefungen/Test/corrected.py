import experiment as ex
from experiment import *
pages=dict(re.findall(r'^<(f\w+)>.*\$L=(\w)',(root/'daten/ZL3b.txt').read_text('latin1'),re.M))
def clean(lang):return [(f,t,l) for f,t,l in zlp(lang) if pages.get(f)==lang]
ex.zlp=clean
g=sys.argv[2]
print(Counter(f for f,t,l in zlp(g) if f not in pages for w in l))
L=[l for f,t,l in clean(g) if len(l)>1]
print(sum(map(len,L)),run(L),rep(L),measure(L,set()))
if g in 'AB':
 import os
 os.chdir('clean')
 experiment(g)
