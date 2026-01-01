import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/hello-resize-2x.png", 0)

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
dilasi = cv2.dilate(citra, kernel, iterations= 4)

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
gradien = cv2.morphologyEx(citra, cv2.MORPH_GRADIENT, kernel)

hasil = np.vstack((dilasi, gradien))
cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()