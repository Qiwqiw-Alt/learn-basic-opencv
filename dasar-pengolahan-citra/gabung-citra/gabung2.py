import cv2
import numpy as np

bGirl = cv2.imread("img/bGirl.jpg")
crop1 = bGirl[0:512, 0:512]

goldhill = cv2.imread("img/goldhill.jpg")
crop2 = goldhill[0:512, 0:512]
hasil = cv2.add(crop1, crop2)

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()