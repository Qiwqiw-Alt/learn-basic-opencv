import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/hello-resize-2x.png")

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))

dilasi = cv2.dilate(citra, kernel, iterations= 3)
erosi = cv2.erode(dilasi, kernel, iterations= 3)

hasil = np.vstack((citra, dilasi, erosi))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()