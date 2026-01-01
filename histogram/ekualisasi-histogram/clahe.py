import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg", 0)
clahe = cv2.createCLAHE(clipLimit= 12, tileGridSize= (8, 8))

ekual = clahe.apply(citra)
hasil = np.hstack((citra, ekual))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()