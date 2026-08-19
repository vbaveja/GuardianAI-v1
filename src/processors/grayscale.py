import cv2
from .base import Processor
class GrayProcessor(Processor):
    def process(self,f,debug=False): return cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),{}
