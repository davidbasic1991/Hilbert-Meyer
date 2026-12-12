import subprocess, glob, os, sys
from PIL import Image
os.makedirs('/tmp/fl', exist_ok=True)
for f in glob.glob('/tmp/fl/*'): os.remove(f)
subprocess.run(['pdftoppm','-r','20','-gray','-png','/home/claude/pdf/book.pdf','/tmp/fl/p'],check=True)
low=[]
for f in sorted(glob.glob('/tmp/fl/p-*.png')):
    n=int(f.split('-')[-1][:-4]); im=Image.open(f).convert('L'); w,h=im.size
    if n<4: continue
    # skip full-bleed (openers): mean darkness
    px=im.load()
    dark=sum(1 for y in range(0,h,4) for x in range(0,w,4) if px[x,y]<120)/((h//4)*(w//4))
    if dark>0.3: continue
    # content area rows between y=22mm..216mm
    y0=int(22/240*h); y1=int(216/240*h)
    last=y0
    for y in range(y0,y1):
        if any(px[x,y]<200 for x in range(int(w*0.16),int(w*0.84))): last=y
    fill=(last-y0)/(y1-y0)
    if fill<0.45: low.append((n,round(fill,2)))
print(len(low),'low pages',low)
