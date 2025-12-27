import os 
import cv2

input="Images"
output="BW-Imgs"

for filename in os.listdir(input):

    imgpath=os.path.join(input,filename)
    grayimg=cv2.imread(imgpath,0)

    if grayimg is None:
        print("Skipping",filename)
        continue

    cv2.imwrite(os.path.join(output,filename),grayimg)
    print("Converted : ",filename)