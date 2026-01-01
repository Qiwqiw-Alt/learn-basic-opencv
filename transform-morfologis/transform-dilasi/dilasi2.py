import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))

dilasi = cv2.dilate(citra, kernel, iterations = 3)

hasil = np.hstack((citra, dilasi))

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()