import cv2
from .base import Processor
class BlurProcessor(Processor):
    def process(self,f,debug=False): g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);return cv2.GaussianBlur(g,(11,11),0),{}
