import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/bangun_datar.webp", 0)
resized = cv2.resize(citra, (citra.shape[1] // 2, citra.shape[0] // 2))

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
erosi = cv2.erode(resized, kernel)
tepi = resized - erosi

hasil = np.hstack((resized, tepi))

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()