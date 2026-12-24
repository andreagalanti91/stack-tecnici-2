import subprocess,sys,glob,os
import numpy as np
from PIL import Image
from scipy import ndimage as N
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/tmp/bc/w')
from tab import D
def f(p):
    subprocess.run(['pdftoppm','-r','400','-f',str(p),'-l',str(p),'-x','2030','-y','760','-W','1516','-H','620','-png','/tmp/bc/site/img/catalog_it.pdf',f'/tmp/bc/dis/r{p}'],check=True)
    n=glob.glob(f'/tmp/bc/dis/r{p}-*.png')[0];im=Image.open(n).convert('RGB');os.remove(n);a=np.asarray(im)
    m=(a<244).any(2);L,k=N.label(N.binary_dilation(m,iterations=3));sl=N.find_objects(L);keep=np.zeros_like(m)
    for i,s in enumerate(sl,1):
        w=s[1].stop-s[1].start;h=s[0].stop-s[0].start
        if w>700 and h>60:
            q=L==i; q[s[0].start+4:s[0].stop-4,s[1].stop-4:s[1].stop]=True; keep|=N.binary_fill_holes(q)
    ys,xs=np.where(keep);b=np.full_like(a,255);b[keep]=a[keep]
    al=(keep*255).astype('uint8');al=np.asarray(Image.fromarray(al))
    al=(N.binary_erosion(keep,iterations=3)*255).astype('uint8')
    o=Image.fromarray(np.dstack([b,al]),'RGBA').crop((xs.min(),ys.min(),xs.max(),ys.max()))
    o=o.crop(o.getbbox());o.save(f'/tmp/bc/dis/{p}.webp',quality=88,method=4);return p,o.size
with ThreadPoolExecutor(6) as e: R=list(e.map(f,[d['p'] for d in D]))
print(sorted(R,key=lambda r:r[1][1])[:6],sorted(R,key=lambda r:-r[1][1])[:12],[r for r in R if r[1][0]<1200])
