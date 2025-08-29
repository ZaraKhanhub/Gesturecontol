import cv2 
import numpy as np
capture=cv2.VideoCapture(0)
if not capture.isOpened():
    print("Sorry! Failed to open webcam")
    exit()
while True:
    success,frame=capture.read()
    if not success:
        print("Uh-oh, try argain")
        break
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    lskin=np.array([0,20,70],dtype=np.uint8)
    uskin=np.array([20,255,255],dtype=np.uint8)
    mask=cv2.inRange(hsv,lskin,uskin)
    result=cv2.bitwise_and(frame,frame,mask=mask)
    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        maxcontour=max(contours,key=cv2.contourArea)
        if cv2.contourArea(maxcontour)>500:
            x,y,w,h=cv2.boundingRect(maxcontour)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(123,0,123),2)
    cv2.imshow("Original image",frame)
    cv2.imshow("Filtered image",result)
    if cv2.waitKey(1)& 0xFF==ord("q"):
        break
capture.release()
cv2.destroyAllWindows()