import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")
matriks = cv2.getRotationMatrix2D((citra.shape[1] // 2, citra.shape[0] // 2), -15, 1)
hasil = cv2.warpAffine(citra, matriks, (citra.shape[1], citra.shape[0]))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()