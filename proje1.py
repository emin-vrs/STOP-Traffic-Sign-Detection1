# -*- coding: utf-8 -*-
"""
Created on Tue Dec 30 20:25:22 2025

@author: Mehmetemin
"""


import cv2
import numpy as np
liste1=["stop1.jpg","stop2.jpg","stop3.jpg","stop4.jpg","stop5.jpg"]
for j in range(5):
    redlower1= np.array([160, 50, 50])
    redupper1= np.array([180, 255,255])
    redlower2= np.array([0, 100, 50])
    redupper2= np.array([10,255,255])
    img=cv2.imread(liste1[j])
    blurred= cv2.GaussianBlur(img,(5,5),0)
    hsv=cv2.cvtColor(blurred,cv2.COLOR_BGR2HSV)
    cv2.imshow("hsv",hsv)
    mask=cv2.inRange(hsv,redlower1,redupper1)
    mask=cv2.erode(mask,None,iterations=2)
    mask=cv2.dilate(mask,None,iterations=2)

    mask2=cv2.inRange(hsv,redlower2,redupper2)
    mask2=cv2.erode(mask2,None,iterations=2)
    mask2=cv2.dilate(mask2,None,iterations=2)

    mask3=cv2.bitwise_or(mask,mask2)
    contours,a= cv2.findContours(mask3,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    font = cv2.FONT_HERSHEY_SIMPLEX
    max_alan=1
    for i in contours :
        e=0.01*cv2.arcLength(i,True)
        approx=cv2.approxPolyDP(i,e,True)
        
        # cv2.drawContours(mask3,[approx],0,(255,0,0))
        ln1= len(approx)
        x = approx.ravel()[0]
        y = approx.ravel()[1]
        
        if ln1>6:
            x,y,w,h = cv2.boundingRect(i)
            if w*h>max_alan:
               max_alan=w*h
               x1,y1,w1,h1,i1=x,y,w,h,i
               found=True
               
            # cv2.putText(img,"s", (x, y), font, 1, (255, 0, 0), 2)
       

        
    if found==True:
        cv2.rectangle(img, (x1,y1), (x1 + w1, y1 + h1), (0, 255, 0), 2)
        m=cv2.moments(i1) # m bir sözlük veri tipindedir 
        center_x=int(m["m10"]/m["m00"])
        center_y=int(m["m01"]/m["m00"])
        cv2.circle(img,(center_x,center_y),10,(0,37,87),-1)
        print(f" x:{center_x},y:{center_y}")
        
    cv2.imshow("Maske Sonucu", mask3)         
    cv2.imshow("Kutulu Sonuc",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

