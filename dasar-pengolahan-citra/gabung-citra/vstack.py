import cv2
import numpy as np


bGirl = cv2.imread("img/bGirl.jpg")
crop1 = bGirl[0:256, 0:512]

goldhill = cv2.imread("img/goldhill.jpg")
crop2 = goldhill[0:256, 0:512]

hasil = np.vstack((crop1, crop2))

cv2.imshow("Hstack", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()