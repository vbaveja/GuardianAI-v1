from picamera2 import Picamera2
import cv2
from config import WIDTH,HEIGHT
class Camera:
    def __init__(self):
        self.picam2=Picamera2();cfg=self.picam2.create_preview_configuration(main={"size":(WIDTH,HEIGHT),"format":"RGB888"});self.picam2.configure(cfg)
    def start(self): self.picam2.start()
    def read(self):
        f=self.picam2.capture_array()
        return cv2.cvtColor(f,cv2.COLOR_RGBA2BGR) if len(f.shape)==3 and f.shape[2]==4 else f
    def stop(self): self.picam2.stop()
