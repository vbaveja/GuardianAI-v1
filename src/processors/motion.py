import cv2
from .base import Processor
class MotionProcessor(Processor):
    def __init__(self): self.prev=None
    def process(self,f,debug=False):
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);g=cv2.GaussianBlur(g,(21,21),0)
        if self.prev is None: self.prev=g; return f,{}
        d=cv2.absdiff(self.prev,g);self.prev=g
        t=cv2.threshold(d,25,255,cv2.THRESH_BINARY)[1];t=cv2.dilate(t,None,iterations=2)
        c,_=cv2.findContours(t,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        out=f.copy()
        for x in c:
            if cv2.contourArea(x)<700: continue
            X,Y,W,H=cv2.boundingRect(x);cv2.rectangle(out,(X,Y),(X+W,Y+H),(0,255,0),2)
        return (t if debug else out),{}
