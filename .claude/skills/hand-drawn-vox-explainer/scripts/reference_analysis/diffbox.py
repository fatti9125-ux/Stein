import cv2,sys,numpy as np
v,base,f0,f1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
roi=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
cap=cv2.VideoCapture(v)
def g(i):
  cap.set(cv2.CAP_PROP_POS_FRAMES,i);ok,f=cap.read();return f
B=g(base).astype(int)
for i in range(f0,f1+1):
  F=g(i).astype(int);d=np.abs(F-B).sum(2)>60
  if roi: m=np.zeros_like(d);x0,y0,x1,y1=roi;m[y0:y1,x0:x1]=1;d=d&(m>0)
  ys,xs=np.nonzero(d)
  if len(xs)<30: print(i,'-');continue
  x0,x1=np.percentile(xs,[0.5,99.5]).astype(int);y0,y1=np.percentile(ys,[0.5,99.5]).astype(int)
  print(i,f'{i/30:.3f}',(x0,y0,x1,y1),'w',x1-x0,'h',y1-y0,'c',((x0+x1)//2,(y0+y1)//2),'n',len(xs))
