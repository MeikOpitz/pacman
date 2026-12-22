import re,random,collections,sys
sys.argv=['x']; exec(open('cb.py').read().split('if __name__')[0])
random.seed(5)
x=open('/home/claude/dl5/bible-corpus/bibles/Latin.xml',errors='ignore').read()
segs=re.findall(r'<seg[^>]*>(.*?)</seg>',x,re.S)
words=[w for s in segs for w in re.findall(r'[a-z]+',s.lower())]
def lines(ws,n=8): return [ws[i:i+n] for i in range(0,len(ws),n)]
def rnd(): return ''.join(random.choice('ocheydaiklrst') for _ in range(random.randint(4,7)))
for label,offA,offB in [("gleiches Thema (fortlaufend)",0,7500),("anderes Thema (weit entfernt)",0,400000)]:
    A=lines(words[offA:offA+7500]); Bw=words[offB:offB+2250]
    print(label,"– gleiches Codebuch:"); analyse(A,lines(Bw),nperm=50)
    cnt=collections.Counter(words[:400000]); top=[w for w,_ in cnt.most_common(300)]
    for keep in (60,):
        swap={w:rnd() for w in top[keep:]}  # top-60 stay identical (Anker), rest get new codeword
        B=lines([swap.get(w,w) for w in Bw]); inv={v:k for k,v in swap.items()}
        print(label,f"– zweites Codebuch (Wörter ab Rang {keep} getauscht):")
        r=analyse(A,B,nperm=50)
        if r:
            ok=sum(inv.get(v)==u for u,v,s in r[0]); print(f"   richtig zugeordnete Paare {ok}/{len(r[0])}")
