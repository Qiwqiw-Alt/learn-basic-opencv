import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/hello-resize-2x.png", 0)

ambang, biner = cv2.threshold(citra, 128, 255, cv2.THRESH_BINARY)

kernelA = cv2.getStructuringElement(cv2.MORPH_RECT, (4, 4))
kernelB = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))

dilasiA = cv2.dilate(biner, kernelA)
dilasiB = cv2.dilate(biner, kernelB)

baris1 = np.hstack((citra, biner))
baris2 = np.hstack((dilasiA, dilasiB))

hasil = np.vstack((baris1, baris2))

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()