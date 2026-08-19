import cv2
from .base import Processor
class EdgeProcessor(Processor):
    def process(self,f,debug=False): g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);b=cv2.GaussianBlur(g,(5,5),0);return cv2.Canny(b,75,150),{}
