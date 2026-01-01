import cv2
import numpy as np
import math as m

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

matriks = np.float32([[1, 0.25, 0], [0, 1, 0]])

hasil = cv2.warpAffine(citra, matriks, (int(1.4 * citra.shape[1]), citra.shape[0]))

gab = np.hstack((citra, hasil))

cv2.imshow("hasil", gab)
cv2.waitKey(0)
cv2.destroyAllWindows()