import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg", 0)

kernelA = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
kernelB = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
kernelC = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))

dilasiA = cv2.dilate(citra, kernelA)
dilasiB = cv2.dilate(citra, kernelB)
dilasiC = cv2.dilate(citra, kernelC)

baris1 = np.hstack((citra, dilasiA))
baris2 = np.hstack((dilasiB, dilasiC))
hasil = np.vstack((baris1, baris2))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()