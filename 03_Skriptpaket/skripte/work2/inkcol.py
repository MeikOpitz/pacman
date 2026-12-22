from PIL import Image, ImageFilter
import numpy as np, sys
def analyse(path, regions):
    img=Image.open(path).convert("RGB")
    bg=img.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(8))
    I=np.asarray(img).astype(float)+1; Bg=np.asarray(bg).astype(float)+1
    A=-np.log10(np.clip(I/Bg,1e-3,1))           # Absorption je Kanal
    tot=A.sum(2)
    out={}
    for name,(x0,x1,y0,y1) in regions.items():
        a=A[y0:y1,x0:x1].reshape(-1,3); t=tot[y0:y1,x0:x1].reshape(-1)
        m=t>np.percentile(t,92)                 # dunkelste 8 % = Tinte
        if m.sum()<30: continue
        r=a[m]; ratio_g=np.median(r[:,1]/r[:,0]); ratio_b=np.median(r[:,2]/r[:,0])
        out[name]=(ratio_g,ratio_b,np.median(t[m]),m.sum())
        print(f"  {name:24s} G/R {ratio_g:.3f}  B/R {ratio_b:.3f}  Stärke {np.median(t[m]):.3f}  (Pixel {m.sum()})")
    return out
if __name__=="__main__":
    analyse(sys.argv[1],{"Ziffern 1-5":(380,465,150,530),"Spalte neben Ziffern":(550,625,150,530),"Spalte darunter":(550,625,540,880),"Haupttext":(645,700,150,880)})
