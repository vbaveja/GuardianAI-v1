import cv2,time,numpy as np
from config import WINDOW_TITLE
class Display:
    def __init__(self): self.last=time.time()
    def show(self,o,p,mode):
        now=time.time();fps=1/(now-self.last);self.last=now
        if len(o.shape)==2:o=cv2.cvtColor(o,cv2.COLOR_GRAY2BGR)
        if len(p.shape)==2:p=cv2.cvtColor(p,cv2.COLOR_GRAY2BGR)
        combo=np.hstack((o,p));cv2.putText(combo,f"FPS:{fps:.1f}",(10,25),0,0.7,(0,255,0),2);cv2.putText(combo,f"Mode:{mode}",(180,25),0,0.7,(0,255,255),2);cv2.putText(combo,"1 Color 2 Gray 3 Blur 4 Edges 5 Motion D Debug Q Quit",(10,470),0,0.55,(255,255,255),1);cv2.imshow(WINDOW_TITLE,combo);return cv2.waitKey(1)&0xFF
