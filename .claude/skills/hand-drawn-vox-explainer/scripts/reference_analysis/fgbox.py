import cv2,sys,numpy as np
v,f0,f1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);x0,y0,x1,y1=[int(x) for x in sys.argv[4].split(',')]
cap=cv2.VideoCapture(v);cap.set(cv2.CAP_PROP_POS_FRAMES,f0)
for i in range(f0,f1+1):
  ok,F=cap.read();R=F[y0:y1,x0:x1].astype(int)
  bg=np.array([245,232,190]) # BGR approx pale blue
  bg=np.median(F[5:40,600:700].reshape(-1,3),0)
  m=np.abs(R-bg).sum(2)>45;ys,xs=np.nonzero(m)
  if len(xs)<50:print(i,'-');continue
  a,b=np.percentile(xs,[0.3,99.7]).astype(int)+x0;c,d=np.percentile(ys,[0.3,99.7]).astype(int)+y0
  print(i,f'{i/30:.3f}',(a,c,b,d),'w',b-a,'h',d-c,'cx',(a+b)//2)
