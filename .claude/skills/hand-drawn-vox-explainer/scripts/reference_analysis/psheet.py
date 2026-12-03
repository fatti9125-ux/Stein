import sys,os,glob
from PIL import Image,ImageDraw
P=sys.argv[1]; os.makedirs(P+'/sheets',exist_ok=True)
for d in sorted(glob.glob(P+'/fr/*')):
    n=os.path.basename(d); fs=sorted(glob.glob(d+'/*.jpg')); ts=[l.strip() for l in open(d+'/t.txt')]
    cols=6; rows=(len(fs)+cols-1)//cols
    S=Image.new('RGB',(cols*320,rows*196),'white'); dr=ImageDraw.Draw(S)
    for i,f in enumerate(fs):
        x,y=(i%cols)*320,(i//cols)*196; S.paste(Image.open(f),(x,y)); dr.text((x+3,y+182),f"#{i+1} {float(ts[i]) if i<len(ts) else 0:.2f}s",fill=(200,0,0))
    S.save(f'{P}/sheets/c{n}.jpg',quality=80)
# overview: last frame of every clip
fs=[sorted(glob.glob(d+'/*.jpg'))[-1] for d in sorted(glob.glob(P+'/fr/*'))]
for k in range(0,len(fs),48):
    S=Image.new('RGB',(8*240,6*150),'white'); dr=ImageDraw.Draw(S)
    for i,f in enumerate(fs[k:k+48]):
        x,y=(i%8)*240,(i//8)*150; S.paste(Image.open(f).resize((240,135)),(x,y)); dr.text((x+3,y+136),os.path.basename(os.path.dirname(f)),fill=(200,0,0))
    S.save(f'{P}/sheets/overview{k//48}.jpg',quality=82)
