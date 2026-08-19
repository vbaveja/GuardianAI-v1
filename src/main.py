import cv2
from camera import Camera
from display import Display
from processors.color import ColorProcessor
from processors.grayscale import GrayProcessor
from processors.blur import BlurProcessor
from processors.edges import EdgeProcessor
from processors.motion import MotionProcessor
cam=Camera();disp=Display();cam.start();mode="color";debug=False
pro={"color":ColorProcessor(),"gray":GrayProcessor(),"blur":BlurProcessor(),"edges":EdgeProcessor(),"motion":MotionProcessor()}
while True:
 f=cam.read();p,_=pro[mode].process(f.copy(),debug);k=disp.show(f,p,mode)
 if k==ord('1'):mode='color'
 elif k==ord('2'):mode='gray'
 elif k==ord('3'):mode='blur'
 elif k==ord('4'):mode='edges'
 elif k==ord('5'):mode='motion'
 elif k==ord('d'):debug=not debug
 elif k==ord('q'):break
cam.stop();cv2.destroyAllWindows()
