import json,collections,sys,re
exec(open("wsa.py").read().split('if __name__')[0])
lat=latin_words(only_secreta=True,bible=False)
W=[f"c{abs(hash(w))%10**8}" for w in lat[:37000]]   # pure 1:1 word code
inv={f"c{abs(hash(w))%10**8}":w for w in lat[:37000]}
pass
for Wt in (1.0,5.0):
    S_=prep_lm(lat,150,f"pure{Wt}"); sc,dec,C,top=solve_words(W,150,S_,f"pure{Wt}",Wt=Wt)
    ok=sum(C[c] for c in top if dec[c]==inv[c]); tot=sum(C[c] for c in top)
    print(f"Reiner Wortcode, Sprachmodell kennt den Text (W={Wt}): {100*ok/tot:.0f}% der Vorkommen | richtig unter den 60 häufigsten: {sum(1 for c in top[:60] if dec[c]==inv[c])}",flush=True)
