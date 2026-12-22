import sys,random,math,collections,statistics as st,json
sys.path.insert(0,"/home/claude/dl7/markelov")
import voynich_scribe as V
P=V.HERE/"data"/"ZL3b-n.txt"
params=V.Scribe.load_params(V.HERE/"data"/"ZL3b-n.params.json")
tl=V.Transcription.format(V.Transcription.load(P))
hb=V.Transcription.select_bifolia(tl,language="A",scribe="1",section="H")
train,test=hb[0::2],hb[1::2]; ex=V.Transcription.words_of(train[:1])
J=lambda w:w if isinstance(w,str) else "".join(w)
def st_(w): w=J(w); return w[:2] if w.startswith('q') else w[:1]
# Anschlussregel NUR aus dem Trainingsteil gelernt: Lift(letztes Zeichen -> Wortanfang)
tr_lines=[[J(w) for w in l] for l in V.Transcription.lines_of(train)]
pc=collections.Counter();ca=collections.Counter();cb=collections.Counter()
for l in tr_lines:
    for a,b in zip(l,l[1:]): pc[(a[-1],st_(b))]+=1;ca[a[-1]]+=1;cb[st_(b)]+=1
N=sum(pc.values())
def lift(a,b): return ((pc[(a,b)]+1)/(ca[a]+len(cb)))/((cb[b]+1)/(N+len(cb)))
class JScribe(V.Scribe):
    K=4;BETA=1.0
    def write(self, layout):
        result=[]
        for bifolio in layout:
            if self.params["bifolio_habit_shift"]>0: self.habits.shift_at_new_bifolio(self.params["bifolio_habit_shift"],self.rng)
            bw=[self.choose_familiar_word(self.written) for _ in range(V.Scribe.WORDS_AT_HAND)]
            pages=[]
            for page in bifolio["pages"]:
                lines=[]
                for ps,ll in page["lines"]:
                    line=[]
                    for _ in range(len(ll)):
                        prev=line[-1] if line else None
                        cands=[]
                        for k in range(self.K if prev is not None else 1):
                            if self.rng.random()<self.params["p_sample"]: src=self.rng.choice(self.exemplar)
                            else:
                                pool=bw if self.rng.random()<self.params["p_local"] else self.written
                                src=self.choose_familiar_word(pool,prev)
                            w=src if self.rng.random()<self.params["p_unchanged"] else self.modify_chosen_word(src,prev)
                            cands.append(w)
                        if len(cands)>1:
                            a=J(prev)[-1]; ws=[lift(a,st_(c))**self.BETA for c in cands]
                            word=self.rng.choices(cands,weights=ws)[0]
                        else: word=cands[0]
                        line.append(word); self.habits.remember(word,prev)
                    lines.append((ps,self.decorate_line(line,ps))); bw+=line; self.written+=line; self.habits.fade_by_one_line()
                pages.append(dict(name=page["name"],lines=lines))
            result.append(dict(key=bifolio["key"],pages=pages))
        return result
def gen(cls,seed,K=4,beta=1.0):
    cls.K=K;cls.BETA=beta
    return cls(ex,params,random.Random(seed)).write(test)
