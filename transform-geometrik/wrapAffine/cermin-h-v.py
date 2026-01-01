import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

matriks = np.float32([[-1, 0, citra.shape[1]], [0, -1, citra.shape[0]]])

hasil = cv2.warpAffine(citra, matriks, (citra.shape[1], citra.shape[0]))

gab = np.hstack((citra, hasil))

cv2.imshow("Hasil", gab)
cv2.waitKey()
cv2.destroyAllWindows()