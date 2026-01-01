import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")
hasil = cv2.flip(citra, -1)
gab = np.hstack((citra, hasil))

cv2.imshow("Hasil", gab)
cv2.waitKey(0)
cv2.destroyAllWindows()