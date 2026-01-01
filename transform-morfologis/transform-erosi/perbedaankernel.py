import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/hello-resize-2x.png", 0)

kernelA = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
kernelB = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
kernelC = cv2.getStructuringElement(cv2.MORPH_CROSS, (5, 5))

erosiA = cv2.erode(citra, kernelA)
erosiB = cv2.erode(citra, kernelB)
erosiC = cv2.erode(citra, kernelC)

baris1 = np.hstack((citra, erosiA))
baris2 = np.hstack((erosiB, erosiC))
hasil = np.vstack((baris1, baris2))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()