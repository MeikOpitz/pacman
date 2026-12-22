exec(open('listen.py').read().rsplit("C={'Voynich B'",1)[0])
import unicodedata
def mi_tokens(L,f,seed=1):
    P=[(f(a),f(b)) for l in L for a,b in zip(l,l[1:])]
    return _coup(P,seed)
def glyphs(w):  # EVA: treat ch/sh/cth/ckh/cph/cfh/ii.. as one glyph
    return re.findall(r'c[ktpf]h|[cs]h|ii+n|ii+r|.',w)
fl=lambda w:(lambda g:g[0]+'|'+g[-1])(glyphs(w)) if len(w)>1 else w
full_=lambda w:w
corp={'Voynich B':zl('B'),'Voynich A':zl('A')}
for n in ['Latin','Italian','German']: corp[n]=bible(f'/home/claude/dl5/bible-corpus/bibles/{n}.xml',25000)
corp['Apicius']=latin([f.replace(D,'') for f in sorted(glob.glob(D+'apicius/*'))])
print('Idee "nur erster+letzter Buchstabe": Nachbar-Information (bit, gemischt-korrigiert)')
for n,L in corp.items():
    a=mi_tokens(L,full_); b=mi_tokens(L,fl)
    st=stats([[fl(w) for w in l] for l in L])['gleich_x']
    print(f"  {n:10s} ganze Wörter {a:.3f}  nur Rand {b:.3f}  Anteil {b/a:5.2f}   gleiche Nachbarn (Randform) ×{st:.2f}")
# Spiegel: words reversed — does junction become stronger?
print('Spiegelverkehrt (Wörter und Reihenfolge umgedreht): Kopplung Ende->Anfang')
for n in ['Voynich B','Latin']:
    L=corp[n]; R=[[w[::-1] for w in l[::-1]] for l in L]
    f=lambda L:_coup([(a[-1],b[:2]) for l in L for a,b in zip(l,l[1:])])
    print(f"  {n:10s} normal {f(L):.3f}  gespiegelt {f(R):.3f}")
# Große Buchstaben: Galgenzeichen p/f/k/t nach Zeilentyp
rows=[];L=None;first=False
for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
    m=re.match(r'<(f\w+)\.\d+,([@+=*&~])(\w)\d*>\s+(.*)',l)
    if not m or m.group(3)!='P': continue
    t=m.group(4); par='<%>' in t or m.group(2)=='@'
    t=re.sub(r'<[^>]*>','',t);t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
    ws=[w for w in re.split(r'[.,]',t) if re.fullmatch('[a-z]+',w)]
    if ws: rows.append((par,ws))
c=collections.defaultdict(collections.Counter)
for par,ws in rows:
    k='Absatz-1. Zeile' if par else 'übrige Zeilen'
    for i,w in enumerate(ws):
        pos='1. Wort' if i==0 else 'Rest'
        for g in 'pfkt': c[(k,pos)][g]+=w.count(g)
        c[(k,pos)]['N']+=1
print('Galgenzeichen pro 100 Wörter:')
for k,v in sorted(c.items()): print('  ',k,{g:round(100*v[g]/v['N'],1) for g in 'pfkt'},'Wörter',v['N'])
