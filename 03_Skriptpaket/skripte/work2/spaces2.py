exec(open('common_pa.py').read().split("C={'Voynich'")[0])
exec("def end"+open('prefalt.py').read().split("def end")[1].split("print(f\"{'Vorsilbe'")[0])
exec("def cvb"+open('common_pa.py').read().split("def cvb")[1])
exec("def events2"+open('dist2b.py').read().split("def events2")[1].split("def cvb2")[0])
exec("def cvb2"+open('dist2b.py').read().split("def cvb2")[1].split("for name in")[0])
def zl(mode):
    out=[]
    for l in open('/home/claude/dl2/voynich-units/data/voynich-units/ZL3b.txt',encoding='latin-1'):
        m=re.match(r'<(f\w+)\.\d+,([@+=*&~])(\w)\d*>\s+(.*)',l)
        if not m or m.group(3)!='P': continue
        t=m.group(4);t=re.sub(r'<![^>]*>','',t);t=re.sub(r'<[^>]*>','',t)
        t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t);t=re.sub(r'@\d+;','?',t);t=re.sub(r'[{}]','',t)
        t=t.replace(',','' if mode=='join' else '.')
        ws=[w for w in t.split('.') if re.fullmatch('[a-z]+',w)]
        if len(ws)>1: out.append(ws)
    return out
def tests(L):
    global lines,freq
    lines=L;freq=collections.Counter(w for l in L for w in l)
    a=[];b=[];c=[]
    for P in list('adklopqsty')+['ch','sh','qo']:
        ev=events(P)
        if len(ev)<400 or sum(e[2] for e in ev)<60: continue
        e2=cv(ev,lambda e:end(e[0],2)); sh=cv(events(P,True),lambda e:end(e[0],2))
        ww=cvb(ev,lambda e:e[0],lambda e:end(e[0],2))
        ev2=events2(P); e1=lambda e:end(e[0],2)
        x=cvb2(ev2,e1,lambda e:''); y=cvb2(ev2,lambda e:e1(e)+'|'+e[1],e1)
        a.append(e2-sh);b.append(ww-e2);c.append(y-x)
    m=lambda v:sorted(v)[len(v)//2]
    return len(a),round(m(a),1),round(m(b),1),sum(x>0.5 for x in b),round(m(c),1),sum(x>0.5 for x in c)
print('ZL, alle Leerzeichen als Grenze :',tests(zl('split')))
print('ZL, unsichere Leerzeichen getilgt:',tests(zl('join')))
