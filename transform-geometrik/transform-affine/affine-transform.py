import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

titik1 = np.float32([[10, 10], [10, 50], [50, 50]])
titik2 = np.float32([[10, 0], [20, 50], [50, 60]])

matriks = cv2.getAffineTransform(titik1, titik2)

hasil = cv2.warpAffine(citra, matriks, (citra.shape[1], citra.shape[0]))
gabung = np.hstack((citra, hasil))
cv2.imshow("Hasil", gabung)
cv2.waitKey(0)
cv2.destroyAllWindows()