exec(open('listen.py').read().rsplit("C={'Voynich B'",1)[0])
def syl(w): return re.findall(r'[^aeiouy]*[aeiouy]+(?:[^aeiouy]+$|[^aeiouy](?=[^aeiouy]))?',w) or [w]
for nm,files in [('Caesar',['caesar/gall1.txt','caesar/gall2.txt']),('Apicius',[f.replace(D,'') for f in sorted(glob.glob(D+'apicius/*'))])]:
    ws=[w for l in latin(files,40000) for w in l]
    S=[s for w in ws for s in syl(w)][:30000]; L=[S[i:i+10] for i in range(0,len(S),10)]
    Lt=[ch for w in ws for ch in w][:30000]; Lt=[Lt[i:i+10] for i in range(0,len(Lt),10)]
    print(nm,'Silben als Einheit: gleich×',round(stats(L)['gleich_x'],2),'| Buchstaben als Einheit: gleich×',round(stats(Lt)['gleich_x'],2))
it=[w for l in bible('/home/claude/dl5/bible-corpus/bibles/Italian.xml',30000) for w in l]
S=[s for w in it for s in syl(w)][:30000];print('Italienisch Silben gleich×',round(stats([S[i:i+10] for i in range(0,len(S),10)])['gleich_x'],2))
