import cv2
import numpy as np

citra = cv2.imread("dasar-pengolahan-citra/img/goldhill-resize-4x.jpg")

ambang, biner = cv2.threshold(citra, 128, 255, cv2.THRESH_BINARY)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))

erosi = cv2.erode(citra, kernel)
tepi = citra - erosi

hasil = np.hstack((citra, tepi))

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()