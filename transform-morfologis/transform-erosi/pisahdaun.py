import cv2
import numpy as np

#salah gambarnya wak 
citra = cv2.imread("transform-morfologis/img/daun-resize-8x.jpg", 0)

#Konversi ke biner
ambang, biner = cv2.threshold(citra, 30, 255, cv2.THRESH_BINARY_INV)

kernelA = cv2.getStructuringElement(cv2.MORPH_RECT, (4, 4))
kernelB = cv2.getStructuringElement(cv2.MORPH_RECT, (6, 6))

erosiA = cv2.erode(biner, kernelA)
erosiB = cv2.erode(biner, kernelB)

hasil = np.hstack((citra, erosiA, erosiB))
cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()