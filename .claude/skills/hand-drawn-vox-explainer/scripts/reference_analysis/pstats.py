import glob,os,statistics as st,sys
import numpy as np
from PIL import Image
P=sys.argv[1]; ev_rate=[]; gaps=[]; occ=[]; nblob=[]; leftw=[]
bg=np.array([197,236,245])
for d in sorted(glob.glob(P+'/fr/*')):
    ts=[float(l) for l in open(d+'/t.txt') if l.strip()]
    fs=sorted(glob.glob(d+'/*.jpg'))
    if len(ts)<2: continue
    ev=[ts[0]]
    for t in ts[1:]:
        if t-ev[-1]>0.35: ev.append(t)       # merge animation frames into one event
    dur=float(os.popen(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {P}/zip/Clips/{os.path.basename(d)}_*.mp4").read())
    ev_rate.append(len(ev)/dur); gaps+= [b-a for a,b in zip(ev,ev[1:])]
    for f in fs[::3]:
        a=np.asarray(Image.open(f).convert('RGB')).astype(int)[18:,:]
        m=(np.abs(a-bg).sum(2)>60)
        occ.append(m.mean())
        cols=m.mean(0); leftw.append(cols[:107].mean())
print('clips',len(ev_rate)); print('events per second median %.2f'%st.median(ev_rate))
print('gap between events: median %.2f s, p25 %.2f, p75 %.2f'%(st.median(gaps),np.percentile(gaps,25),np.percentile(gaps,75)))
print('frame occupancy below header: median %.2f p75 %.2f'%(st.median(occ),np.percentile(occ,75)))
print('left third occupancy median %.2f'%st.median(leftw))
a=np.asarray(Image.open(P+'/fr/002/001.jpg').convert('RGB'))[100,300]; print('bg sample',a)
